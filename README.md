# Agentic PSE Sources

*Citation verification, calibrated figure digitization, and optional Zotero library searches for scientists and engineers*

[![Validate PSE Sources](https://github.com/agentic-pse/pse-sources/actions/workflows/validate.yml/badge.svg)](https://github.com/agentic-pse/pse-sources/actions/workflows/validate.yml)

**Agentic PSE Sources** (`pse-sources`) works standalone in any repository.
Scientists and engineers can check BibTeX records against public registries
with `cite` and recover data from published figures with `digitize`.
Neither skill requires Zotero. The optional `zotero` skill uses the
[`pse-zotero` companion](pse-zotero/README.md) to search a library and inspect PDF evidence.
It is part of the Agentic PSE family and interoperates softly with core `pse`
and `pse-visualize` when installed through the shared hash-locked `plugin/kit/`
agreement.

![A reaction curve with calibration ticks and recovered points alongside a citation audit showing verified, mismatched, retracted, and unverified records](docs/gallery/images/sources-overview.png)

*Synthetic reaction data and fictional citations illustrate both workflows. [Reproduce the preview](docs/gallery/sources/render_sources_overview.py).*

## Skills

| Skill (`pse-sources:<skill>`) | Purpose |
|---|---|
| `cite` | Tool-agnostic BibTeX verification (`verify_citations.py`, retraction/DOI/metadata checks) and Better BibTeX snapshot synchronization (`sync_bibliography.py`) |
| `zotero` | Live Zotero library queries, retained corpus navigation, bounded paper acquisition, and approved Mathpix PDF-to-Markdown transcription via `pse-zotero` |
| `digitize` | Calibrated XY, bar-chart, and ternary figure digitization into CSV with provenance and QA overlays |

## Install

### Claude Code

```bash
claude plugin marketplace add https://github.com/agentic-pse/pse-sources.git
claude plugin install pse-sources@pse-sources
```

### Codex

```bash
codex plugin marketplace add https://github.com/agentic-pse/pse-sources.git
codex plugin add pse-sources@pse-sources
```

### Antigravity

```bash
git clone https://github.com/agentic-pse/pse-sources.git
agy plugin install ./pse-sources/plugin
```

### Any Agent / IDE (`SKILL.md` + `AGENTS.md`)

```bash
git clone https://github.com/agentic-pse/pse-sources.git
cd pse-sources
python3 install.py --target ~/.local/share/pse-sources
# Or install in flat layout:
# python3 install.py --layout flat --target ~/.claude/skills --packs sources
```

## Worked studies using core Agentic PSE

- [IDAES recycle convergence rescue](https://github.com/agentic-pse/agentic-pse/tree/main/examples/idaes-convergence-rescue)
- [HDA recycle global optimization and PC-SAFT vapor–liquid equilibrium](https://github.com/agentic-pse/agentic-pse/tree/main/examples/hda-recycle-optimization)

## Documentation

- [Install and use Agentic PSE Sources](plugin/README.md)
- [Architecture and design decisions](docs/ARCHITECTURE.md)
- [Plugin contributor guide](docs/CONTRIBUTING.md)
- [PSE Zotero companion package](pse-zotero/README.md)
