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

## Added: Anti-Slop and alternative system annex

[Ten Anti-Slop references + separate Semi Design comparison](docs/ANTI_SLOP.md) · [Pinned annex evidence](anti_slop.lock.json). Original three-source catalog, CLI and receipt schema are unchanged. The annex recommends retaining a single existing design system and using targeted references only after review. Semi Design is an alternative, not an extra style layer. All references are metadata/source-review only; no upstream tools ran.

```sh
python3 annex.py validate
python3 annex.py plan --category review
python3 annex.py plan --category system --system semi-comparison
```

## Official design systems (six documentation references)

[Selection rules and official links](docs/OFFICIAL_DESIGN_SYSTEMS.md): Apple HIG, Fluent 2, Ant Design, Material 3, Atlassian, and IBM Carbon. Select one primary reference per product; KomaTsumugi Studio retains Fluent 2. Separate platform behavior from visual theming, and use Anti-Slop for verification rather than style replacement. No new package, skill or UI implementation is included.

## GUI verification tools (three additional references)

[Verification stages and test plan](docs/GUI_VERIFICATION_TOOLS.md) · [Pinned metadata](gui_verification.lock.json): design-token linting, responsive screenshot review, and accessibility/keyboard checks. Source-reviewed only; use one independent QA tool at a time, without mixing design systems or changing the product.
