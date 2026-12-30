# UI Motion Quality Workbench

**Design discipline, purposeful motion, and evidence-led release gates.**

[日本語](README.ja.md) · [Source catalog](docs/CATALOG.md) · [QA workflow](docs/QA.md) · [Security](docs/SECURITY.md)

Three reviewed upstream repositories are organized as independent references: UI Skills for discovery and design engineering, LottieFiles Motion Design Skill for motion intent, and Claude Code Game Studios for brief-to-build evidence. Their reviewed commits are locked. No upstream code, skill content, artwork or animation is copied, installed or executed.

```mermaid
flowchart LR
 A[Approved baseline] --> B[Design rules]
 B --> C[Motion intent]
 C --> D[Actual screen evidence]
 D --> E[Accessibility and recovery]
 E --> F[Platform release gate]
 F --> G[Human acceptance]
```

The lightweight Python 3.11+ CLI requires only the standard library and makes no network requests. It prints a review plan, creates an empty evidence receipt or checks receipt fields for completeness. It **does not** launch a browser, inspect screenshots, verify evidence links, judge quality, approve releases or replace existing project design rules.

```sh
python3 workbench.py validate
python3 workbench.py sources
python3 workbench.py plan --profile full-review
python3 workbench.py template --profile full-review > receipt.json
python3 workbench.py check receipt.json
python3 -m unittest discover -s tests -v
```

An empty receipt exits status 1. A complete receipt means structurally filled fields only, never a passing product. Exit 2 indicates invalid data. MIT covers original workbench code and docs only. Each upstream retains its own terms.
