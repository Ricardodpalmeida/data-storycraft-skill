# New outcome-focused cases

Status: authored, unrun model cases. These synthetic cases were not used in the historical benchmark; they are prospective holdouts for execution, not independent evidence about the revised skill. Their author has seen them. Freeze the cases and candidate commit before any model runs; after tuning against a result, treat that case as a regression and use fresh cases for later generalization claims.

[cases.json](cases.json) includes arithmetic/percentage-point reconciliation, causal timing with missing data, dense lookup and contested definitions, chronological decks with bar-scale integrity, and two negative exploratory triggers. The outcome criteria accept different chart types and natural response structures.

## Paired and blind execution

- Use fresh isolated sessions with the same configured model, effort, user prompt, tools and inputs across the skill and control arms. Give only the prompt to each arm; keep outcomes for the grader. Do not copy private user data or add paid inference.
- For positive cases, supply the candidate skill to one arm and no skill to the control. For negative cases, expose only normal skill discovery metadata to the tested arm, without explicitly instructing it to load this skill. Capture actual discovery/read events; prose alone cannot prove that it did not load.
- Randomize anonymized output IDs and arm order before a separate grader sees the prompt, outcomes and artifacts. Keep the arm key separate until grading is fixed. Wording may reveal an arm, so report possible unblinding.
- Grade each outcome independently with supporting evidence. Inspect rendered charts at delivery size if produced; a specification cannot earn rendered-readability credit. Score factual integrity and usability separately from optional style preferences; do not reward a fixed context block, accent quota or executive-summary mirror.
- Record candidate commit, model/effort, run count, prompts, tool availability, output paths, per-outcome grades and disagreements. Report all failures and unavailable checks. Use repeat runs if resources allow; a small sample supports only narrow conclusions.

No new efficacy, trigger-accuracy or renderer scores are claimed by these fixtures or by static CI. Historical results remain in [RESULTS.md](../RESULTS.md).
