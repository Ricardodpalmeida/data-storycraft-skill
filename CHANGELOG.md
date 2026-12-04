# Changelog

## 0.3.0 (2026-12-04)

- Separate data honesty from visual defaults; preserve arithmetic, missingness, scale and causal transparency while allowing audience-driven labels, gridlines, accents and deck structures.
- Reconcile axis and reference guidance, remove advice to hide contested metric definitions, and move the matplotlib starter into an optional reference with explicit label spacing and orientation.
- Retain recurring-report and iteration tactics while removing human-team training advice from the installed references.
- Add local documentation/package regression checks and CI, plus new unrun outcome-focused cases and a blind evaluation protocol. Clarify historical benchmark limits without changing recorded outputs or grades.
- Package the skill's documentation and license, excluding the tested non-payload developer artifacts; matching untracked reference Markdown and symlinks remain outside this filter's safety guarantee.
- Let constrained layout place the plotting starter's source footer below its x-axis label instead of overlapping it.
- Qualify reference-level accent, palette and direct-label prescriptions; require evidence-supported recommendations or explicit uncertainty, and reject blank/boolean descriptions in the local subset check.

## 0.2.7 (2026-12-01)

- Documentation only: Clarify the packaged README link to the complete worked example. Agent instructions, code, operational references, tests, templates, dependencies and configuration are unchanged.

## 0.2.6 (2026-11-16)

- Documentation only: Make the packaged README self-contained with a short overview and a direct link to its canonical ClawHub page. Agent instructions, code, operational references, examples, templates, dependencies and configuration are unchanged.

## 0.2.4 (2026-11-15)

- Documentation only: add a human-facing documentation index. Add quick-navigation links to the repository README. Agent instructions, references, scripts, templates, examples, dependencies and configuration are unchanged.

## 0.2.3 (2026-11-07)

Clarify data integrity and make the existing guidance more specific:

- Check source, period, units and denominators before choosing a message. Preserve missing values, label estimates, distinguish percentages from percentage points and leave unsupported amounts or dates open.
- The accent covers 10% of the ink at most and 3 elements at most (was "about 10%").
- Value labels and markers go on at most 3 points (was "the few points").
- The final check asks which reader question each element answers (was "earn its place").
- The decluttering reference opens when a chart has more than 5 series or still has a legend (was "feels busy").

The published benchmark scores remain those of the earlier versions. No new comparative model benchmark is claimed for 0.2.3.

## 0.2.2 (2026-11-01)

Sharper wording for the rules that still slipped on Luna at low reasoning with 0.2.1 (19/22, against 18/22 for 0.2.0 in the same round). SKILL.md is now 146 lines:

- The title example names an event in another domain, and the final check asks for the event the user named in the title.
- Every series gets a direct label, grey ones included.
- Decks follow a short skeleton in Output whose summary bullets are the later slide titles, and the final check counts them.
- The Big Idea template asks for the concrete ask, with its amount or date.
- The reconciliation check says to recompute every total, saving or growth figure from its inputs.

Luna at low reasoning, three runs per arm: 0.2.2 averaged 19.3/22 (19 to 20), 0.2.0 15.0/22 (13 to 17) and no skill 12.7/22 (12 to 13).

## 0.2.1 (2026-11-01)

Five fixes from a weak-model run (Luna at low reasoning: 17/22 with the skill, 13/22 without), about 80 more words in SKILL.md:

- Gridlines have no exception left: label the values readers need instead.
- Action titles keep the event ("after the June price increase"), which states timing, not cause; causal caveats go in the footnote.
- Slide text is one block that ends with the ask, never only in speaker notes.
- Reviews name the single biggest problem before any list, and the final check verifies it.
- Decks: write the slide titles first and reuse them, in order, as the executive summary bullets.
- The final check also asks whether derived figures reconcile with their inputs.

Verified on Claude Haiku at low reasoning: 22/22 with 0.2.1, 21/22 with 0.2.0, 15/22 without the skill (see `evals/RESULTS.md`).

## 0.2.0 (2026-10-31)

- Renamed the method credit from "Distilled from" to "Inspired by".
- Cut verbosity and duplication: 26% fewer words across the skill, SKILL.md down to 134 lines. Each rule now lives in one place, and references only add what SKILL.md does not already say.
- Declutter step now removes gridlines by default.
- New benchmark round with paired control groups on Claude Sonnet, Claude Haiku and Codex (see `evals/RESULTS.md`).
- README with banner, before/after examples, benchmark chart, MIT-0 license and author references.
- Added `scripts/make_banner.py` and `scripts/make_bench_chart.py`.
- Removed the chapter labels from the references and the reference map.
- README before-and-after pairs are now real outputs, each from one model at one reasoning level, with and without the skill; runs and prompts in `evals/examples`. Replaces the illustrative charts and `scripts/make_examples.py`.
- New benchmark round on Claude Haiku at medium reasoning: 21/22 with the skill against 16/22 without.
- New `documentation/` folder: how the skill was built, the evaluation protocol with models and reasoning levels, and the exact prompts for every arm.
- Install guide for Claude Code, Claude.ai, Codex, GitHub Copilot, Pi, Hermes Agent and OpenClaw.
- README describes the synthetic test data and the trap each scenario hides.

## 0.1.0 (2026-10-31)

First release.

- SKILL.md with mode check, a six-step workflow checklist, rules, output templates for creating and reviewing, a matplotlib starting point and a final check loop.
- Ten reference files, one per topic, loaded only when a task needs them.
- Three evaluation scenarios with inputs, assertions and graded outputs (see `evals/RESULTS.md`).
- Changes from iteration 1 of the evals:
  - The executive summary must mirror the slide titles in order, and the deck must close by restating the ask.
  - Markers and value labels are kept only on the points the message references.
  - The skill no longer prompts loading a second chart skill. It only says how to resolve conflicts when one is already loaded.
