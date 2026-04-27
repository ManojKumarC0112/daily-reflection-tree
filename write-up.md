# Daily Reflection Tree — Design Write-Up

## Why These Questions

The hardest part of this assignment was not the JSON. It was answering this question:

> What makes a question make someone *pause* — rather than just click through?

I came to one answer: **a question that contains a hidden mirror.** Each option in this tree is a real moment a person can recognize themselves in — not an abstract category, but a specific texture of behavior. The difference between "I felt frustrated" and "I waited to see what would happen" is not moral. It is structural — two different positions relative to agency.

The three axes were not treated as three independent quizzes. They were treated as a single conversation that progresses inward then outward:

- **Axis 1 (Locus)** starts with the raw reaction — what the person *did*, then what they *thought*, then whether they can *retrospectively see a choice*. This three-step sequence matters because locus of control is not always visible in the moment. The third question — "was there a moment you had more choice than you realized?" — specifically targets *retrospective self-awareness*, which is a different cognitive act than *in-the-moment response*. This distinction comes directly from Rotter's original scale, which measures stable attribution patterns rather than single reactions.

- **Axis 2 (Orientation)** builds on Axis 1's finding. If you recognized agency in Axis 1, Axis 2 asks whether you *used* that agency to contribute or to protect. The bridge explicitly names this shift. The questions target behavioral moments, not self-reported values — because entitlement is invisible to the person holding it. No one selects "I feel entitled." They select "I felt my effort went unacknowledged" — which is the same thing, just at the correct resolution.

- **Axis 3 (Radius)** builds on both. It asks: given what you did and how you oriented it — *for whom?* This axis is grounded in Maslow's 1969 self-transcendence paper (not the commonly cited 1943 hierarchy) and Batson's work on perspective-taking as a cognitive skill. The key design decision was to include a "just getting through it" option with an honest `axis3:self` signal — because on difficult days, survival mode is real, and a tree that pretends otherwise loses credibility.

---

## How I Designed the Branching

The core branching logic uses a **signal-accumulation model** rather than a single-question binary split. Each question contributes +1 to a pole counter. Decision nodes compare totals.

Key trade-offs made:

1. **Ties route to the positive pole.** A tie on Axis 1 (2 internal, 2 external) routes to the internal reflection. The reasoning: a tie means the person is not *clearly* externalizing. Routing them to a "you feel like a victim" reflection on ambiguous data would be a false negative — and psychologically harmful.

2. **Neutral options carry no signal.** On A0_OPEN (the opening priming question) and some mid-axis options, the answer carries no axis signal — it is observational only, stored for interpolation. This was a deliberate design choice to avoid forcing every response into a binary pole when the behavior described is genuinely neutral.

3. **Axis 3 has a three-way branch** (others dominant, tied, self dominant). This is the only axis where I added a third branch because a tie on Axis 3 has distinct psychological meaning — it reflects genuine balance rather than ambiguity. Someone who thinks equally about themselves and others is in a different state than someone who clearly defaults to one.

4. **A3_Q3 includes a genuinely uncomfortable option** ("I may have added friction to their day — not intentionally, but honestly"). This option carries `null` signal — deliberately. Adding friction to someone's day is not the same psychological state as being absorbed in your own work. They should not be collapsed into the same pole. The discomfort is preserved; the mis-labeling is not.

---

## Psychological Sources

| Concept | Source | How It Shaped the Design |
|---|---|---|
| Locus of Control | Rotter, J.B. (1954) | Axis 1's entire structure; the distinction between in-the-moment reaction and retrospective attribution |
| Growth Mindset | Dweck, C. (2006) | A1_Q3 — the question that asks whether the employee can retrospectively identify agency |
| Organizational Citizenship Behavior | Organ, D.W. (1988) | Axis 2's contribution pole — specifically the "discretionary effort beyond formal requirements" framing |
| Psychological Entitlement | Campbell et al. (2004) | Axis 2's entitlement options — "carried more than my share," "felt unacknowledged" are lifted from the entitlement construct |
| Self-Transcendence | Maslow, A. (1969) | Axis 3's structure — the question is not "did you help others?" but "who occupied your frame of concern?" |
| Perspective-Taking | Batson, C.D. (2011) | A3_Q3 — the question that asks about *impact on one other person*, forcing perspective-taking as a cognitive act |

---

## What I Would Improve With More Time

1. **Per-axis follow-up depth.** The current tree uses 3 questions per axis uniformly. A more sophisticated version would use adaptive depth — asking a fourth question only when the first three produce a tie or low-confidence signal. This would make the conversation feel more responsive.

2. **Cross-axis pattern language in the summary.** The current summary already traces the causal chain across all three axes — "the person who loses agency often stops contributing; the person who stops contributing often stops seeing others." A more sophisticated version would name the specific combination the person landed on and offer a targeted observation about that particular pattern, rather than a universal chain that applies to all paths.

3. **A closing question before the summary.** Before routing to the summary, I would add a final open-ended framing question — not to collect data, but to anchor the session: "Given all of that — what's one thing you'd do differently tomorrow?" This would be stored but not analyzed, giving the employee something concrete to carry out rather than just a reflection to read.

4. **A "return" node.** For employees who use this tool daily, the tree could reference the previous session's summary — "Yesterday you described the day as X. Today you said Y. That shift is worth noticing." This requires state persistence across sessions, which is beyond the current scope.

---

*All design decisions above were made before writing a single line of JSON. The tree was sketched on paper, tested mentally against three different employee personas (tired-but-engaged, genuinely frustrated, high-performing contributor), and revised twice before encoding.*
