"""
Daily Reflection Tree — CLI Agent
===================================
Loads the tree from /tree/reflection-tree.json and walks it deterministically.

Rules:
  - No LLM at runtime. Zero API calls.
  - Same answers always produce the same path.
  - Every branch is decided by signal tallies, not randomness.

Usage:
  python agent.py
  python agent.py --tree ../tree/reflection-tree.json
"""

import json
import os
import sys
import time
import textwrap
import argparse
from datetime import datetime
from collections import Counter


# ─────────────────────────────────────────────
# TERMINAL COLOURS
# ─────────────────────────────────────────────

RESET   = "\033[0m"
BOLD    = "\033[1m"
DIM     = "\033[2m"
CYAN    = "\033[96m"
YELLOW  = "\033[93m"
GREEN   = "\033[92m"
RED     = "\033[91m"
BLUE    = "\033[94m"
MAGENTA = "\033[95m"
WHITE   = "\033[97m"

WIDTH       = 62       # wrap width for body text
SEPARATOR   = f"{DIM}{'─' * WIDTH}{RESET}"


# ─────────────────────────────────────────────
# DISPLAY HELPERS
# ─────────────────────────────────────────────

def wrap(text: str, indent: int = 2) -> str:
    """Wrap body text to WIDTH, preserving paragraph breaks."""
    prefix = " " * indent
    paragraphs = text.split("\n\n")
    wrapped = []
    for para in paragraphs:
        lines = textwrap.fill(para.strip(), width=WIDTH,
                              initial_indent=prefix,
                              subsequent_indent=prefix)
        wrapped.append(lines)
    return "\n\n".join(wrapped)


def print_sep():
    print(f"\n{SEPARATOR}\n")


def print_header(node_type: str, node_id: str):
    colour = {
        "start":      GREEN,
        "question":   CYAN,
        "reflection": YELLOW,
        "bridge":     BLUE,
        "summary":    MAGENTA,
        "end":        GREEN,
        "decision":   DIM,
    }.get(node_type, WHITE)
    label = node_type.upper()
    print(f"\n{colour}{BOLD}[ {label} ]{RESET}  {DIM}{node_id}{RESET}")


def pause(prompt: str = "  Press Enter to continue..."):
    print(f"\n{DIM}{prompt}{RESET}", end="")
    input()


# ─────────────────────────────────────────────
# STATE
# ─────────────────────────────────────────────

def fresh_state() -> dict:
    return {
        "axis1":   {"internal": 0, "external": 0},
        "axis2":   {"contribution": 0, "entitlement": 0},
        "axis3":   {"self": 0, "others": 0},
        "answers": {},   # node_id → chosen option text
        "path":    [],   # ordered list of visited node ids
    }


def apply_signal(state: dict, signal):
    if not signal:
        return
    try:
        axis, pole = signal.split(":")
        state[axis][pole] += 1
    except (ValueError, KeyError):
        pass


def get_dominant(state: dict, axis: str) -> str:
    poles = state[axis]
    # descending count; alphabetical tie-break for consistency
    ranked = sorted(poles.items(), key=lambda kv: (-kv[1], kv[0]))
    return ranked[0][0]


# ─────────────────────────────────────────────
# INTERPOLATION
# ─────────────────────────────────────────────

def interpolate(text: str, state: dict, interp_map: dict) -> str:
    # {NodeId.answer}
    for node_id, answer in state["answers"].items():
        text = text.replace(f"{{{node_id}.answer}}", answer)

    # {axisN.dominant} and {axisN.dominant_description}
    for axis in ("axis1", "axis2", "axis3"):
        dominant = get_dominant(state, axis)
        text = text.replace(f"{{{axis}.dominant}}", dominant)

        desc_key = f"{axis}.dominant_description"
        if desc_key in interp_map:
            desc = interp_map[desc_key].get(dominant, dominant)
            text = text.replace(f"{{{desc_key}}}", desc)

    return text


# ─────────────────────────────────────────────
# DECISION EVALUATION  (no eval, no exec)
# ─────────────────────────────────────────────

def resolve_ref(ref: str, state: dict) -> int:
    parts = ref.strip().split(".")
    if len(parts) == 2:
        return state.get(parts[0], {}).get(parts[1], 0)
    return 0


def evaluate_condition(cond: str, state: dict) -> bool:
    for op in (">=", "<=", "==", ">", "<"):
        if op in cond:
            left, right = cond.split(op, 1)
            a = resolve_ref(left, state)
            b = resolve_ref(right, state)
            return {">": a > b, ">=": a >= b, "==": a == b,
                    "<=": a <= b, "<": a < b}[op]
    return False


def route_decision(node: dict, state: dict) -> str:
    for condition in node["conditions"]:
        if evaluate_condition(condition["if"], state):
            return condition["target"]
    return node["conditions"][-1]["target"]


# ─────────────────────────────────────────────
# INPUT
# ─────────────────────────────────────────────

def prompt_choice(num_options: int) -> int:
    while True:
        try:
            raw = input(f"\n  {BOLD}Your choice (1–{num_options}): {RESET}").strip()
            val = int(raw)
            if 1 <= val <= num_options:
                return val
            print(f"  {RED}Enter a number between 1 and {num_options}.{RESET}")
        except ValueError:
            print(f"  {RED}Enter a number.{RESET}")


# ─────────────────────────────────────────────
# NODE HANDLERS
# ─────────────────────────────────────────────

def handle_start(node, state, interp_map, replay):
    print_header("start", node["id"])
    print_sep()
    print(f"{GREEN}{wrap(node['text'])}{RESET}")
    print_sep()
    pause("  Press Enter to begin...")
    return node["next"]


def handle_question(node, state, interp_map, replay):
    text = interpolate(node["text"], state, interp_map)

    print_header("question", node["id"])
    print_sep()

    if node.get("discomfort_node"):
        print(f"  {RED}⚠  This one might be uncomfortable.{RESET}\n")

    print(f"{BOLD}{wrap(text)}{RESET}\n")

    options = node["options"]
    for i, opt in enumerate(options, 1):
        print(f"  {CYAN}{i}.{RESET}  {opt['text']}")

    if replay is not None:
        idx = replay.pop(0)
        chosen = options[idx - 1]
        print(f"\n  {DIM}[replay] → {idx}. {chosen['text']}{RESET}")
        time.sleep(0.4)
    else:
        idx = prompt_choice(len(options))
        chosen = options[idx - 1]

    state["answers"][node["id"]] = chosen["text"]
    apply_signal(state, chosen.get("signal"))
    return chosen["target"]


def handle_reflection(node, state, interp_map, replay):
    text = interpolate(node["text"], state, interp_map)

    print_header("reflection", node["id"])
    print_sep()
    print(f"{YELLOW}{wrap(text)}{RESET}")
    print_sep()
    pause()
    return node["next"]


def handle_bridge(node, state, interp_map, replay):
    text = interpolate(node["text"], state, interp_map)

    print_header("bridge", node["id"])
    print_sep()
    print(f"{BLUE}{BOLD}{wrap(text)}{RESET}")
    print_sep()
    time.sleep(1.0)
    return node["next"]


def handle_decision(node, state, interp_map, replay):
    return route_decision(node, state)


def handle_summary(node, state, interp_map, replay):
    # Merge node-level interp_map with global
    local_map = node.get("interpolation_map", {})
    merged = {**interp_map, **local_map}
    text = interpolate(node["text"], state, merged)

    print_header("summary", node["id"])
    print_sep()
    print(f"  {MAGENTA}{BOLD}── Today's Reflection ──{RESET}\n")

    for para in text.split("\n\n"):
        print(f"{MAGENTA}{wrap(para.strip())}{RESET}\n")

    print_sep()

    # Transparent signal tally
    axis_labels = [
        ("axis1", "Locus (Axis 1)"),
        ("axis2", "Orientation (Axis 2)"),
        ("axis3", "Radius (Axis 3)"),
    ]
    print(f"  {DIM}How each branch was decided:{RESET}")
    for axis_key, label in axis_labels:
        poles  = state[axis_key]
        tally  = "  |  ".join(f"{p}: {v}" for p, v in poles.items())
        dom    = get_dominant(state, axis_key)
        print(f"  {DIM}{label}: {tally}  →  {RESET}{BOLD}{dom}{RESET}")

    print()
    pause("  Press Enter to close the session...")
    return node["next"]


def handle_end(node, state, interp_map, replay):
    print_header("end", node["id"])
    print_sep()
    print(f"{GREEN}{BOLD}{wrap(node['text'])}{RESET}")
    print_sep()
    print(f"  {DIM}Session complete — {datetime.now().strftime('%Y-%m-%d  %H:%M')}{RESET}\n")


# ─────────────────────────────────────────────
# TREE WALKER
# ─────────────────────────────────────────────

HANDLERS = {
    "start":      handle_start,
    "question":   handle_question,
    "reflection": handle_reflection,
    "bridge":     handle_bridge,
    "decision":   handle_decision,
    "summary":    handle_summary,
    "end":        handle_end,
}


def walk_tree(node_map: dict, interp_map: dict, state: dict, replay):
    current_id = "START"
    while current_id:
        node = node_map.get(current_id)
        if not node:
            print(f"\n{RED}ERROR: node '{current_id}' not found.{RESET}")
            break

        state["path"].append(current_id)
        handler = HANDLERS.get(node["type"])
        if not handler:
            print(f"\n{RED}ERROR: unknown type '{node['type']}' at '{current_id}'.{RESET}")
            break

        result = handler(node, state, interp_map, replay)

        if node["type"] == "end":
            break
        current_id = result


# ─────────────────────────────────────────────
# LOADER
# ─────────────────────────────────────────────

def load_tree(path: str):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    node_map = {n["id"]: n for n in data["nodes"]}

    # Extract interpolation_map from summary node for global use
    interp_map = {}
    for node in data["nodes"]:
        if node["type"] == "summary" and "interpolation_map" in node:
            interp_map = node["interpolation_map"]
            break

    return node_map, interp_map


# ─────────────────────────────────────────────
# ENTRYPOINT
# ─────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="Daily Reflection Tree — deterministic CLI agent"
    )
    parser.add_argument(
        "--tree",
        default=os.path.join(os.path.dirname(__file__), "..", "tree", "reflection-tree.json"),
        help="Path to reflection-tree.json",
    )
    parser.add_argument(
        "--replay",
        default=None,
        help="JSON file with list of integer choices for automated replay",
    )
    args = parser.parse_args()

    tree_path = os.path.abspath(args.tree)
    if not os.path.exists(tree_path):
        print(f"{RED}Tree file not found: {tree_path}{RESET}")
        sys.exit(1)

    node_map, interp_map = load_tree(tree_path)

    replay = None
    if args.replay:
        with open(os.path.abspath(args.replay), "r", encoding="utf-8") as f:
            replay = json.load(f)

    state = fresh_state()

    os.system("cls" if os.name == "nt" else "clear")
    walk_tree(node_map, interp_map, state, replay)


if __name__ == "__main__":
    main()
