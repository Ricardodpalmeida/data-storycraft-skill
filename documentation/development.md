# Development checks

The installed skill is text only. Local checks use Python 3.10+ standard library plus the existing Bash and zip tools. From the repository root:

```bash
python3 scripts/check_docs.py
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
bash -n scripts/package.sh
git diff --check
```

The first command validates current local Markdown/HTML link paths and simple heading fragments, the package's three plain-scalar frontmatter fields, and the reference map. It deliberately does not implement a general YAML or Markdown parser, fetch external links, or scan historical model-output links. If metadata syntax changes, update the small shape check or use an established parser rather than extending a home-grown YAML grammar.

The unittest suite exercises checker failure cases, compiles the optional plotting snippet and runs the public packaging CLI in a disposable copy with synthetic developer pollution. The archive keeps its existing data-storycraft/ root with SKILL.md, README.md, LICENSE.txt and reference/*.md. The tested environment, cache, test, requirements and scratch-log pollution forms are excluded. This is not a symlink or untracked-file privacy boundary: the reference glob includes any matching local Markdown and zip follows symlinks. Package from a reviewed clean tree. Add future runtime assets explicitly to the package command and its regression test.

No runtime dependencies or Python developer packages are installed. Tests remove their temporary copies automatically; the public package command writes the ignored dist/data-storycraft.zip. Do not commit generated archives or caches.

## Evidence boundaries

These checks establish document/package consistency, not communication quality or model efficacy. The plotting example requires matplotlib in the chosen rendering environment; syntax checks alone do not validate its layout. Execute and inspect it at delivery size when making rendering claims. For a behavioral comparison use the [new outcome-focused cases](../evals/heldout/README.md); the [original protocol](evaluation.md) and [process record](process.md) remain historical evidence.

CI uses official [checkout v6.1.0](https://github.com/actions/checkout/tree/d23441a48e516b6c34aea4fa41551a30e30af803) and [setup-python v6.3.0](https://github.com/actions/setup-python/tree/ece7cb06caefa5fff74198d8649806c4678c61a1) pinned to upstream tag commits. Both use Node 24 and require runner v2.327.1 or later; the workflow targets GitHub-hosted ubuntu-latest. It runs the same local gates with read-only repository permissions and no packaging upload or release step.
