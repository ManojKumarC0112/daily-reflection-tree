# Daily Reflection Tree

A fully deterministic, end-of-day reflection tool for employees. No LLM at runtime. Every path is auditable. Given the same answers, the same conversation always produces the same reflection.

Built as Part A (mandatory) + Part B (optional agent) of the DeepThought Fellowship simulation assignment.

---

## What This Is

An employee sits down at the end of the day and walks through a structured conversation — 9 questions, fixed options, no free text. The system routes them through three psychological axes, accumulates state signals, and produces a personalized reflection summary.

**No AI is called at runtime.** The intelligence is in the structure. The LLM was used to research psychology, critique questions, and pressure-test options — but the final product is a static JSON tree walked by simple code.

---

## How to Read the Tree

The tree lives in `/tree/reflection-tree.json`. Open it and you can trace every possible conversation path by following `target` fields in options and `conditions` in decision nodes.

The file has two sections:

### `metadata`
Documents the axes, their psychological sources, the state schema, and the signal rules. Read this first — it explains the logic before you trace the paths.

### `nodes`
An ordered array of nodes. Each node has a `type` that determines behavior:

| Type | Behavior | User interaction |
|---|---|---|
| `start` | Opens the session | None — auto-advances |
| `question` | Asks a question with fixed options | Employee picks one option |
| `decision` | Routes based on accumulated state | None — invisible, auto-advances |
| `reflection` | Shows a reframe based on the path taken | Employee reads, presses Enter |
| `bridge` | Transitions between axes with cross-axis framing | None — auto-advances |
| `summary` | End-of-session synthesis interpolated from actual path | Employee reads their summary |
| `end` | Closes the session | None |

### State and Signals
As the employee answers, each option with a `signal` field increments a counter:

```
signal: "axis1:internal"     →  state.axis1.internal += 1
signal: "axis1:external"     →  state.axis1.external += 1
signal: "axis2:contribution" →  state.axis2.contribution += 1
signal: null                 →  no counter incremented (neutral/observational)
```

Decision nodes compare these counters:
```json
{ "if": "axis1.internal > axis1.external", "target": "A1_REF_INT" }
```

Reflection and summary nodes use interpolation:
```
"You described today as '{A0_OPEN.answer}'..."
```
The `{A0_OPEN.answer}` placeholder is replaced with the employee's actual choice from that node.

---

## Tree Statistics

| Metric | Count | Required |
|---|---|---|
| Total nodes | 25 | 25+ |
| Question nodes | 10 | 8+ |
| Decision nodes | 3 | 3+ |
| Reflection nodes | 7 | 4+ |
| Bridge nodes | 2 | 2+ |
| Axes covered | 3 | All 3 |
| Options per question | 4 | 3–5 |
| Summary nodes | 1 | 1+ |
| Distinct conversation paths | 12 | — |

---

## The Three Axes

### Axis 1: Locus — Victim ↔ Victor
*Rotter's Locus of Control (1954) + Dweck's Growth Mindset (2006)*

Did the employee navigate the day, or did the day happen to them? The questions surface not just in-the-moment reaction but retrospective self-awareness — whether the employee can *see* agency looking back, even if they missed it in the moment.

### Axis 2: Orientation — Entitlement ↔ Contribution
*Organ's OCB (1988) + Campbell's Psychological Entitlement (2004)*

Was the employee's attention on what they gave or what they were owed? Entitlement is invisible to the person holding it — the questions are designed to surface it through behavioral moments, not self-report. Includes a deliberate **discomfort node** (A2_Q2) that asks whether the employee knowingly under-gave.

### Axis 3: Radius — Self-Centric ↔ Altrocentric
*Maslow's Self-Transcendence (1969) + Batson's Perspective-Taking (2011)*

Who occupied the employee's frame of concern? This axis includes a **three-way branch** (self dominant / tied / others dominant) because a tie has distinct psychological meaning — genuine balance, not ambiguity.

---

## AI Guardrails

LLMs were used during design only — for research, option critique, and persona testing. They were not used at runtime, and several AI outputs were explicitly rejected:

1. **Vague options rejected**: AI-generated options like "I did my best" and "I tried hard" were removed because they don't distinguish between poles. Replaced with behaviorally specific moments.
2. **Moralizing reflections rejected**: Early AI drafts included phrases like "you should try to..." and "it's important to..." — all removed. Reflections reframe, they do not prescribe.
3. **Leading option sets rejected**: AI initially generated Axis 3 options where 3 of 4 answers pushed `axis3:others` — making the branch statistically meaningless. Redesigned for balance.
4. **Generic summaries rejected**: "Great job reflecting!" style endings were replaced with a summary that names all three axis dominants, traces the causal chain between them, and closes with a confronting question — not a judgment.
5. **Signal mis-assignments corrected**: AI assigned the same `axis3:self` signal to both "absorbed in my own work" (self-focus) and "may have added friction to someone's day" (unintentional harm). These are distinct psychological states. The second was corrected to `null`.
6. **Ambiguous options reworded**: "Progress toward something bigger than today's tasks" was flagged as routing to `axis3:others` but would be picked by someone thinking about personal career goals. Reworded to "The team or project moving forward — not just my piece of it" to make the outward orientation explicit.

---

## Running the Agent (Part B)

```bash
# From the project root
python agent/agent.py

# Explicit tree path
python agent/agent.py --tree tree/reflection-tree.json
```

The agent is a pure Python rule-based state machine. No external dependencies, no LLM calls, no network requests. It loads the JSON, walks nodes, accumulates signals, evaluates conditions with manual string parsing (no `eval()`), and interpolates text from state.

Sample transcripts showing both extreme paths are in `/transcripts/`.

---

## Repository Structure

```
daily-reflection-tree/
├── tree/
│   ├── reflection-tree.json    ← Part A: the tree (main deliverable)
│   └── tree-diagram.md         ← Part A: visual branching diagram + 12-path table
├── agent/
│   └── agent.py                ← Part B: deterministic CLI agent
├── transcripts/
│   ├── persona-1-victor-contributing-altrocentric.md
│   └── persona-2-victim-entitled-selfcentric.md
├── write-up.md                 ← Part A: design rationale
└── README.md                   ← This file
```

---

## Design Philosophy

The tree is the product. The intelligence is in the structure, not the code.

A technically perfect JSON with shallow questions loses to a rough JSON with questions that make someone pause. This tree was designed to produce the pause — not the output.

*Built for the DeepThought Fellowship R1 assignment. April 2026.*
