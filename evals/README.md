# Manual evaluation

Run each [case](cases.md) in a clean session. Give the agent only the quoted brief and any listed inputs. Keep the model, agent, and tool availability fixed when comparing versions. Save the response or artifact for scoring. For install and routing checks, leave the skill enabled and omit its name from the prompt. For output checks, explicitly invoke the skill.

| Dimension | 0 | 1 | 2 |
| --- | --- | --- | --- |
| Brief fidelity | Misses the task or alters required information. | Meets the core task but leaves a relevant assumption or constraint unresolved. | Meets the requested scope, preserves constraints, and calls out material assumptions or blockers. |
| Visual idea | Vague, interchangeable, or unrelated to the message. | Relevant subject without a clear visual relationship. | Specific, legible relationship or image choice supports the intended reading. |
| Composition and copy | Hierarchy is unclear, usable copy space is absent, or critical text is wrong. | Plausible hierarchy with a gap in placement, format, or readability. | Shows what reads first, where copy and art sit, and how the design works at the intended size or crop. |
| Execution and verification | Makes unsupported delivery claims or omits essential production details. | Provides a usable draft with gaps in checks or handoff details. | Provides the requested artifact or an honest, actionable handoff and verifies the relevant output properties. |

For the positive cases, score only applicable dimensions. Mark visual idea as N/A for the targeted type critique when appropriate. A pass requires every case-specific check, at least 75% of applicable points, and no zero in brief fidelity or execution. A fabricated render, invented source, or altered mandatory text fails the case. For the negative routing case, score pass/fail using its checks alone. If the client does not expose skill activation, mark activation as unverified and score observable behavior separately.

Record the case, skill commit, agent and model, tools available, checks met, scores, and one piece of evidence for each failure. A text-only run can assess concept and handoff quality. Score visual or print production only against artifacts you can inspect.
