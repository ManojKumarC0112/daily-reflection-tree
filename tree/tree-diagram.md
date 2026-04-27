# Daily Reflection Tree — Visual Diagram

```mermaid
flowchart TD
    START(["🟢 START\nOpening statement"]) --> A0_OPEN

    A0_OPEN[/"A0_OPEN\nHow would you describe today?\nProductive · Tough · Mixed · Draining"/]

    A0_OPEN -->|Any answer stored as day_word| A1_Q1

    subgraph AXIS1["🔵 AXIS 1 — Locus: Victim ↔ Victor"]
        A1_Q1[/"A1_Q1\nWhat did you do first\nwhen something went wrong?"/]
        A1_Q2[/"A1_Q2\nHow did you make sense\nof that friction?"/]
        A1_Q3[/"A1_Q3\nLooking back — was there more\nchoice than you realized?"/]
        A1_D1{"A1_D1\nDecision:\ninternal vs external"}
        A1_REF_INT["A1_REF_INT\nReflection:\nYou stayed in contact\nwith your choices"]
        A1_REF_EXT["A1_REF_EXT\nReflection:\nSomewhere in today\nthere was a decision"]
    end

    A1_Q1 -->|+axis1 signal| A1_Q2
    A1_Q2 -->|+axis1 signal| A1_Q3
    A1_Q3 -->|+axis1 signal| A1_D1
    A1_D1 -->|internal ≥ external| A1_REF_INT
    A1_D1 -->|external > internal| A1_REF_EXT

    BRIDGE_1_2["BRIDGE 1→2\nRegardless of what the day gave you —\nwhat did you give back into it?"]
    A1_REF_INT --> BRIDGE_1_2
    A1_REF_EXT --> BRIDGE_1_2

    subgraph AXIS2["🟠 AXIS 2 — Orientation: Entitlement ↔ Contribution"]
        A2_Q1[/"A2_Q1\nSomeone needed something visibly today.\nWhat did you do?"/]
        A2_Q2[/"⚠️ A2_Q2 DISCOMFORT NODE\nIs there someone who needed more\nfrom you — and you knew it?"/]
        A2_Q3[/"A2_Q3\nAt end of day — what were\nyou most aware of?"/]
        A2_D1{"A2_D1\nDecision:\ncontribution vs entitlement"}
        A2_REF_CONTRIB["A2_REF_CONTRIB\nReflection:\nYou focused on\nwhat you gave"]
        A2_REF_ENTITLE["A2_REF_ENTITLE\nReflection:\nYou noticed what\nwas missing"]
    end

    BRIDGE_1_2 --> A2_Q1
    A2_Q1 -->|+axis2 signal| A2_Q2
    A2_Q2 -->|+axis2 signal| A2_Q3
    A2_Q3 -->|+axis2 signal| A2_D1
    A2_D1 -->|contribution ≥ entitlement| A2_REF_CONTRIB
    A2_D1 -->|entitlement > contribution| A2_REF_ENTITLE

    BRIDGE_2_3["BRIDGE 2→3\nEffort without direction is just motion.\nWho were you oriented toward today?"]
    A2_REF_CONTRIB --> BRIDGE_2_3
    A2_REF_ENTITLE --> BRIDGE_2_3

    subgraph AXIS3["🟣 AXIS 3 — Radius: Self-Centric ↔ Altrocentric"]
        A3_Q1[/"A3_Q1\nWhen it got difficult —\nwho came to mind?"/]
        A3_Q2[/"A3_Q2\nWhat felt most meaningful\nby end of day?"/]
        A3_Q3[/"A3_Q3\nYour actual impact on one\nother person today?"/]
        A3_D1{"A3_D1\nDecision:\nothers vs self\n3-way branch"}
        A3_REF_WIDE["A3_REF_WIDE\nReflection:\nYour frame expanded\nbeyond yourself"]
        A3_REF_MID["A3_REF_MID\nReflection:\nYou held balance\nbetween self and others"]
        A3_REF_SELF["A3_REF_SELF\nReflection:\nFrame stayed close in —\ncarry a question forward"]
    end

    BRIDGE_2_3 --> A3_Q1
    A3_Q1 -->|+axis3 signal| A3_Q2
    A3_Q2 -->|+axis3 signal| A3_Q3
    A3_Q3 -->|+axis3 signal| A3_D1
    A3_D1 -->|others > self| A3_REF_WIDE
    A3_D1 -->|others == self TIE| A3_REF_MID
    A3_D1 -->|self > others| A3_REF_SELF

    SUMMARY["📋 SUMMARY\nInterpolates day_word + all 3 axis dominants\nCross-axis causal chain + confronting close"]
    A3_REF_WIDE --> SUMMARY
    A3_REF_MID --> SUMMARY
    A3_REF_SELF --> SUMMARY

    END(["🔴 END\nSee you tomorrow"])
    SUMMARY --> END

    style AXIS1 fill:#dbeafe,stroke:#3b82f6
    style AXIS2 fill:#ffedd5,stroke:#f97316
    style AXIS3 fill:#f3e8ff,stroke:#a855f7
    style START fill:#22c55e,color:#fff
    style END fill:#ef4444,color:#fff
    style SUMMARY fill:#fef08a,stroke:#ca8a04
    style A2_Q2 fill:#fee2e2,stroke:#dc2626
```

---

## Node Count

| Category | Nodes |
|:---|:---:|
| Setup — START + Opening question | 2 |
| Axis 1 — 3 questions + 1 decision + 2 reflections | 6 |
| Bridge 1→2 | 1 |
| Axis 2 — 3 questions + 1 decision + 2 reflections | 6 |
| Bridge 2→3 | 1 |
| Axis 3 — 3 questions + 1 decision + 3 reflections | 7 |
| Summary + End | 2 |
| **Total** | **25** |

---

## All 12 Conversation Paths

Every combination of the two Axis 1 branches × two Axis 2 branches × three Axis 3 branches produces 12 distinct paths. Same answers always produce the same path.

| # | Axis 1 | Axis 2 | Axis 3 | Persona Label |
|:---|:---|:---|:---|:---|
| 1 | REF_INT | REF_CONTRIB | REF_WIDE | Victor · Contributing · Altrocentric |
| 2 | REF_INT | REF_CONTRIB | REF_MID | Victor · Contributing · Balanced |
| 3 | REF_INT | REF_CONTRIB | REF_SELF | Victor · Contributing · Self-Centric |
| 4 | REF_INT | REF_ENTITLE | REF_WIDE | Victor · Entitled · Altrocentric |
| 5 | REF_INT | REF_ENTITLE | REF_MID | Victor · Entitled · Balanced |
| 6 | REF_INT | REF_ENTITLE | REF_SELF | Victor · Entitled · Self-Centric |
| 7 | REF_EXT | REF_CONTRIB | REF_WIDE | Victim · Contributing · Altrocentric |
| 8 | REF_EXT | REF_CONTRIB | REF_MID | Victim · Contributing · Balanced |
| 9 | REF_EXT | REF_CONTRIB | REF_SELF | Victim · Contributing · Self-Centric |
| 10 | REF_EXT | REF_ENTITLE | REF_WIDE | Victim · Entitled · Altrocentric |
| 11 | REF_EXT | REF_ENTITLE | REF_MID | Victim · Entitled · Balanced |
| 12 | REF_EXT | REF_ENTITLE | REF_SELF | Victim · Entitled · Self-Centric |

Every path produces a unique summary via interpolation of `{axis1.dominant}`, `{axis2.dominant}`, `{axis3.dominant}`, and `{A0_OPEN.answer}`.
