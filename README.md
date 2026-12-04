<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.jpg">
  <img alt="data-storycraft: turn analysis into charts, slides and reports that make the point. A field of grey lines with one blue line rising to a label that reads 'the point'." src="assets/banner-light.jpg">
</picture>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT-0" src="https://img.shields.io/badge/license-MIT--0-1F5AA6?style=flat-square"></a>
  <img alt="Agent Skill" src="https://img.shields.io/badge/Agent%20Skill-SKILL.md-18191B?style=flat-square">
  <img alt="Works with Claude Code, Claude.ai and Codex" src="https://img.shields.io/badge/works%20with-Claude%20Code%20%C2%B7%20Claude.ai%20%C2%B7%20Codex-6B7280?style=flat-square">
</p>

<p align="center">
  <a href="#quick-start">Quick start</a> · <a href="#before-and-after">Before and after</a> · <a href="#how-it-works">How it works</a> · <a href="#benchmarks">Benchmarks</a> · <a href="#what-is-inside">Package contents</a>
</p>

Most charts show data. Few make a point. **data-storycraft** is an Agent Skill that makes your coding agent work like a data storyteller: it starts from the audience and the decision, picks the chart that is easiest to read, strips the clutter, uses emphasis to make the message clear, writes the takeaway as the title, and structures decks so the slide titles alone tell the story.

Inspired by Storytelling with Data by Cole Nussbaumer Knaflic.

## Quick start

```bash
npx skills add Ricardodpalmeida/data-storycraft-skill
```

The [skills CLI](https://github.com/vercel-labs/skills) installs it for Claude Code, Codex, Cursor, GitHub Copilot, Gemini CLI, OpenCode and other agents that read Agent Skills. On OpenClaw:

```bash
openclaw skills install @ricardodpalmeida/data-storycraft --global
```

Then ask for what you need: "plot this CSV for my CFO", or "this slide is confusing, fix it". Claude.ai and per-project installs are under [Install](#install).

## Before and after

Real outputs, not mock-ups. Each row is one request run twice by the same model at the same reasoning level: once without the skill, once with it. Four rows use Claude Haiku at medium reasoning, the weakest setting tested. Every run, including the pairs not shown, is in [evals/examples](evals/examples) and [evals/results](evals/results).

| Run | Without the skill | With data-storycraft |
|:---|:---:|:---:|
| **Claude Haiku**<br>medium<br><sub>Ad spend vs sign-ups</sub> | <img src="assets/examples/01-ad-spend-haiku-without.png" alt="Bars and a line on two y-axes with a legend and gridlines"> | <img src="assets/examples/01-ad-spend-haiku-with.png" alt="Two aligned panels starting at zero, titled Since June, ad spend has more than doubled but sign-ups have grown only 3%"> |
| | Bars and a line on two y-axes, a legend and gridlines | Two panels on one time axis, both from zero, under the takeaway |
| **Claude Haiku**<br>medium<br><sub>Churn chart for a CFO</sub> | <img src="assets/examples/02-churn-haiku-without.png" alt="Line chart with gridlines, a shaded second half and a dotted Enterprise line"> | <img src="assets/examples/02-churn-haiku-with.png" alt="Line chart with Pro in orange and the other plans in grey, no gridlines"> |
| | A takeaway title, but gridlines, a shaded half and a dotted line compete with Pro | One accent on Pro, every other line grey, no gridlines |
| **Claude Haiku**<br>medium<br><sub>Feature satisfaction survey</sub> | <img src="assets/examples/03-satisfaction-haiku-without.png" alt="Diverging stacked bars with every segment labelled and a legend at the bottom"> | <img src="assets/examples/03-satisfaction-haiku-with.png" alt="100% stacked bars with Exports labelled in orange and a total dissatisfied column"> |
| | Every segment labelled and a legend to decode | Sorted bars, only Exports labelled, a total-dissatisfied column |
| **Claude Haiku**<br>medium<br><sub>Fix a confusing slide</sub> | <img src="assets/examples/04-slide-haiku-without.png" alt="Indexed line chart of reps and revenue"> | <img src="assets/examples/04-slide-haiku-with.png" alt="Two stacked panels of reps and revenue, both starting at zero"> |
| | Clean indexed lines, but the subtitle misstates the revenue range | Two panels from zero, every number matches the source |
| **Codex**<br>xhigh<br><sub>Fix a confusing slide</sub> | <img src="assets/examples/05-slide-codex-without.png" alt="Indexed lines in blue and orange with gridlines"> | <img src="assets/examples/05-slide-codex-with.png" alt="Indexed lines with reps in grey and revenue in orange"> |
| | Blue and orange compete for attention, gridlines stay | Reps in grey, revenue in the one accent |
| **Claude Sonnet**<br>xhigh<br><sub>Churn chart for a CFO</sub> | <img src="assets/examples/06-churn-sonnet-without.png" alt="Line chart titled Monthly churn rate by plan, 2025, with gridlines and shading"> | <img src="assets/examples/06-churn-sonnet-with.png" alt="Line chart titled Pro churn more than doubled right after the June price increase"> |
| | A topic title, gridlines and shading | The takeaway as the title, no gridlines, one accent |

These examples show outputs from the historical benchmark, not a comparison of the current instructions.

## How it works

The skill applies six steps to explanatory charts, slides, decks and reports. Exploratory analysis without a settled message is outside its scope.

1. Identify the audience, purpose and delivery; check the evidence before settling on a Big Idea.
2. Pick a visual for the comparison. Zero-based bars are a strong default; other chart and scale choices need clear encoding.
3. Remove decoration, keeping axes, light gridlines, legends or labels when they help readers.
4. Use restrained, accessible emphasis with consistent meanings across visuals.
5. Prefer a supported takeaway title, readable labels and visible units, sources and caveats.
6. Choose a story order for the audience, including chronological decks when appropriate.

Data honesty holds throughout: preserve missing values, recompute derived figures, disclose contradictions and scales, and avoid unsupported causal claims. Context blocks, accent quotas and verbatim slide-summary templates are not required. Reviews prioritize the biggest problem and concrete fixes.

## Benchmarks

Historical results below describe the tested versions, chiefly 0.2.0 through 0.2.2. The author graded unblinded outputs after repeated tuning on the same three scenarios. Several checks reward design conventions; causal honesty and the savings discrepancy were not directly graded. These scores do not establish current-model efficacy or improvement from the current revision. See the [limitations](documentation/evaluation.md#limitations) and the [new held-out evaluation plan](evals/heldout/README.md).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/benchmark-dark.png">
  <img alt="Dumbbell chart: without the skill, Claude Sonnet at xhigh passed 64% of checks, Claude Haiku 77% at xhigh and 73% at medium, Codex 73%; with the skill, 100% for all except Claude Haiku at medium with 95%." src="assets/benchmark-light.png">
</picture>

Three realistic tasks ran on three agents, Claude Haiku at two reasoning levels: a churn chart for a CFO, a fix for a confusing slide (3D pie, dual axis, truncated bars) and a six-slide executive deck written in Portuguese. Each agent is its own control group. Both arms use the same model, the same reasoning level, the same user message and the same inputs, so the skill is the only difference. Every run was an independent agent graded against 22 binary assertions, and every chart was checked by eye.

| Agent | Model | Reasoning | With skill | Without skill |
|---|---|---|---|---|
| Claude Sonnet | `claude-sonnet-5-5` | xhigh | 22/22 | 14/22 |
| Claude Haiku | `claude-haiku-5-5` | xhigh | 22/22 | 17/22 |
| Claude Haiku | `claude-haiku-5-5` | medium | 21/22 | 16/22 |
| Codex | `gpt-6-astra` | xhigh | 22/22 | 16/22 |

Weak settings shaped the latest versions. On the weakest one tested, each arm ran three times:

| Agent | Model | Reasoning | Skill | With skill | Without skill |
|---|---|---|---|---|---|
| Codex | `gpt-6-luna` | low | 0.2.2 | 19.3/22 (19 to 20) | 12.7/22 (12 to 13) |
| Codex | `gpt-6-luna` | low | 0.2.0 | 15.0/22 (13 to 17) | 12.7/22 (12 to 13) |

On Claude Haiku at low reasoning, 0.2.1 scored 22/22 against 15/22 without the skill ([details](evals/RESULTS.md#iteration-4-weak-models-021-and-022)).

These results belong to the versions tested. Version 0.2.3 adds wording and data-integrity checks; it has no new comparative model benchmark.

The test data was written for these evals, and each set hides a trap that a careless agent falls into:

| Scenario | Input | What it contains | The trap |
|---|---|---|---|
| Churn chart for a CFO | `churn_by_plan.csv` | Monthly churn for Basic, Pro and Enterprise across 2025, plus active Pro customers. Pro sits near 2.3% until June, jumps to 4.8% in July and stays near 6%; the other plans stay flat; Pro customers fall from 1,950 to 1,512. | The user asks to prove the price rise "is driving churn", but the file has no prices or revenue and the jump lands a month after June. The agent must chart the evidence honestly without claiming causation. |
| Fix a confusing slide | `bad_slide.py`, `bad_slide.png` | A "Market Overview 2025" slide: an exploded, shadowed pie of supplier share beside revenue bars and a sales-rep line on twin axes. Reps grow from 38 to 55 while quarterly revenue moves from $4.1M to $4.2M. | Every classic mistake at once: a pie, a second y-axis, a bar axis starting at 4.0, rainbow colors, rotated labels, legends over the data, a topic title with the wrong year, and an off-message chart sharing the slide. |
| Executive deck in Portuguese | `pilot_findings.md` | Notes from a three-month AI support-assistant pilot: 38% of contacts resolved without an agent, cost per contact down 22%, satisfaction unchanged, billing escalations up 15%, and a request for €180k to roll out to nine markets with €1.4M estimated annual savings. | The savings figure does not reconcile with the notes' own numbers (€0.90 × 2.1M contacts is about €1.9M), and the billing weakness must be shown rather than hidden. The deck must also come out in European Portuguese. |

All data is synthetic. The inputs are in [evals/inputs](evals/inputs) and the assertions in [evals/scenarios](evals/scenarios).

Four of the 22 assertions were marked as method-format checks, such as stating a Big Idea or mirroring summary bullets. Excluding them, historical scores were 18/18 with the skill against 14 (Sonnet), 16 (Haiku at xhigh and medium) and 15 (Codex). Several remaining checks still rewarded style choices such as removing gridlines or using one accent. These scores measure adherence to that rubric, not general communication quality; the Portuguese deck controls passed every non-format assertion. Each cell here is a single run. Scores and outputs are in [evals/RESULTS.md](evals/RESULTS.md); the protocol, the models and reasoning levels, and the exact prompts given to each arm are in [documentation/](documentation/).

## Install

The skill is a plain folder with a `SKILL.md`, so any agent that reads Agent Skills can use it. Get the folder once:

```bash
git clone https://github.com/Ricardodpalmeida/data-storycraft-skill
SKILL=data-storycraft-skill/skill/data-storycraft
```

Then copy it to where your agent looks for skills:

| Agent | For all your projects | For one project |
|---|---|---|
| Claude Code | `cp -r $SKILL ~/.claude/skills/` | `.claude/skills/` |
| Codex | `cp -r $SKILL ~/.codex/skills/` | `.codex/skills/` |
| GitHub Copilot | `cp -r $SKILL ~/.copilot/skills/` | `.github/skills/` |
| Pi | `cp -r $SKILL ~/.pi/agent/skills/` | `.pi/skills/` |
| Hermes Agent | `cp -r $SKILL ~/.hermes/skills/` | `.hermes/skills/` (run `hermes skills trust` first) |
| OpenClaw | `openclaw skills install @ricardodpalmeida/data-storycraft --global` | `openclaw skills install @ricardodpalmeida/data-storycraft` |
| Claude.ai | Run `scripts/package.sh` and upload `dist/data-storycraft.zip` as a custom skill in your Skills settings | |

Copilot, Pi and OpenClaw also read `~/.agents/skills/`, and Hermes can through `skills.external_dirs`, so one copy there can serve several agents. On Windows, use `%USERPROFILE%` in place of `~`.

Then ask for what you need: "plot this CSV for my CFO", "this slide is confusing, fix it", "structure a deck to get budget approved".

## What is inside

```
skill/data-storycraft/
├── SKILL.md                    workflow, data honesty, visual defaults, final check
└── reference/                  one file per topic, loaded on demand
    ├── context.md              audience, Big Idea, storyboarding
    ├── choosing-visuals.md     charts beyond the defaults
    ├── decluttering.md         Gestalt, alignment, contrast
    ├── focusing-attention.md   preattentive attributes, color
    ├── designing.md            emphasis, accessibility, acceptance
    ├── model-visuals.md        recipes for common charts
    ├── storytelling.md         three acts, delivery, clarity tactics
    ├── worked-example.md       all six steps on one dataset
    ├── case-studies.md         dark backgrounds, tangled lines, pie replacements
    └── plotting.md             optional matplotlib starter and label spacing
evals/                          scenarios, inputs, outputs and grading
documentation/                  how it was built, evaluation protocol, exact prompts
scripts/                        packaging and image generators
```

SKILL.md keeps the core method short and loads only the reference a task needs, following Anthropic's [skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices).

## Development checks

Run `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v` and `python3 scripts/check_docs.py`. Python 3.10+ and the existing Bash/zip packaging tools suffice; no runtime or developer Python packages are required. Checks cover current local links, the package's plain-scalar frontmatter, mapped references, snippet syntax and the real packaging CLI. They do not grade model behavior or rendered readability. See [development and evaluation notes](documentation/development.md).

## Credits

Inspired by Storytelling with Data by Cole Nussbaumer Knaflic.

## License

[MIT-0](LICENSE). Use, share, modify and redistribute it, including commercially, without an attribution requirement.

## Author

**Ricardo Almeida**, Senior AI Tech Lead and Architect and PhD student researching enterprise and solution architectures for generative AI, including multi-agent structures.

[Website](https://me.ricbits.cc/en/) · [LinkedIn](https://www.linkedin.com/in/ricardodpa/) · [GitHub](https://github.com/Ricardodpalmeida) · [ClawHub](https://clawhub.ai/ricardodpalmeida)

More skills by the same author:

| Skill | What it does |
|---|---|
| [data-storycraft](https://github.com/Ricardodpalmeida/data-storycraft-skill) | Turn analysis into charts, slides and reports that make the point |
| [Whetstone](https://github.com/Ricardodpalmeida/whetstone) | Scale your coding agent's engineering care to the risk of each change |
| [Excalidraw Diagrams](https://github.com/Ricardodpalmeida/openclaw-excalidraw-diagrams) | Draw clean, hand-drawn Excalidraw diagrams for Obsidian or excalidraw.com |
| [Book Capture for Obsidian](https://github.com/Ricardodpalmeida/book-capture-obsidian-skill) | Turn photos, ISBNs or Goodreads exports into Obsidian book notes |
| [Microsoft Learn MCP](https://github.com/Ricardodpalmeida/openclaw-mslearn-mcp) | Ground Microsoft answers in current Learn docs and code samples |
| [Multi-cloud Docs](https://github.com/Ricardodpalmeida/multicloud-docs) | Ground cloud and AI platform answers in each vendor's own current docs |
| [Self-Improvement Memory](https://github.com/Ricardodpalmeida/self-improvement-memory) | Remember what your agents tried, why, and whether it worked |
| [LadybugDB openCypher](https://clawhub.ai/ricardodpalmeida/skills/ladybug-opencypher-updated) | Work with LadybugDB property graphs using openCypher and Python |
