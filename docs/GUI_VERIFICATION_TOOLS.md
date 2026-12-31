# GUI verification tools / GUI品質の検証工程

Three independent candidates complement the [existing QA workflow](QA.md), not replace it. Source review as of 2026-12-31; [pinned metadata](../gui_verification.lock.json). Do not install all three blindly. The existing CLI, receipt schema, product source, and primary design system remain unchanged.

| Priority | Stage | Candidate and source | License / dependency |
|---|---|---|---|
| 1 | Static design-rule enforcement | [Stylelint declaration-strict-value](https://github.com/AndyOGo/stylelint-declaration-strict-value/blob/38f04fe6932f2dd567ab29e6512352bc4b1b4674/README.md) · [package metadata](https://github.com/AndyOGo/stylelint-declaration-strict-value/blob/38f04fe6932f2dd567ab29e6512352bc4b1b4674/package.json) | MIT; Node >=20.19.0, Stylelint >=16 <=18 in reviewed metadata |
| 2 | Rendered responsive review | [Responsively App](https://github.com/responsively-org/responsively-app/blob/d83165a9dba8228100fa76f0870ebcdce34a866f/README.md) | AGPL-3.0; separate Electron desktop app; optional localhost MCP |
| 3 | Accessibility and keyboard review | [IBM Equal Access](https://github.com/IBMa/equal-access/blob/0e8104c8ebdbfd7f909c2b7966bbfdeb292d2bfd/README.md) · [Node checker](https://github.com/IBMa/equal-access/blob/0e8104c8ebdbfd7f909c2b7966bbfdeb292d2bfd/accessibility-checker/README.md) | Apache-2.0; source setup Node 22, browser and checker rules |

## 1. Design tokens / デザイントークンの逸脱検出

Preserve the approved Fluent 2-based scale, current Studio colors and explicitly approved density exceptions. The plugin can require variables, functions or permitted literal values for designated properties. It does not automatically validate a token's numeric value or a rendered layout. Separate the token-definition validation from rules requiring token references at usage sites.

- Start with a disposable CSS fixture: approved spacing/color variables, an exception such as zero, an intentional hardcoded off-scale spacing value and an unapproved color.
- Configure only selected properties (e.g. gap, padding, margin, color). Verify good examples pass and deliberately incorrect examples fail. Check function/keyword exceptions to avoid false positives.
- Run report-only first on a copy of the approved product baseline, record counts and reviewed exceptions, then gate newly introduced violations. No auto-fix or wholesale token replacement.

Fluent 2を主軸に、既存の4px系の余白と承認済み例外を守る。変数の参照を強制する検査と、変数の定義値や実画面の比較は別の検査。初期段階は警告だけにして、既存画面を勝手に書き換えない。

## 2. Responsive visual QA / 実画面の比較

Responsively's README describes simultaneous viewport previews, screenshots and a local MCP endpoint while the app runs (127.0.0.1:12720). MCP screenshots can be reduced to 1000px width: record true CSS viewport and device pixel ratio, and obtain full-resolution screenshots separately for pixel-level comparisons. Electron previews do not substitute for Safari/WebKit, native Tauri or real mobile devices.

- Start using a synthetic local preview, not a signed-in browser session or production data. Compare the same approved page at 1440, 1280, 768, 390 and 320 CSS px where supported; use fixed zoom/theme/input fixtures.
- Capture the create, professional and conversation modes plus common gallery/settings. Compare text clipping, horizontal overflow, spacing, hidden controls, focus, loading/error and mode switching; quantify DOM widths independently.
- Record old/new screenshot pairs and reproducible navigation steps. Limit the MCP connection to the test profile/loopback; review app permissions, egress and package integrity separately. No account/session data in public evidence.
- Treat AGPL-3.0 as relevant to distribution/network deployment of modified covered software; use as a separate QA tool, not an automatically bundled dependency.

既存のChrome/Playwright検証を置き換えず、並べて比較するUIレビューの補助にする。MCPの縮小JPEGだけで正確な差分を測らない。Safari・ネイティブ版の合格は別扱い。

## 3. Accessibility / 操作とアクセシビリティ

IBM Equal Access offers an automated Node checker, baseline comparisons, local file scans and browser extensions with keyboard visualization. Use a specified WCAG rule set and document its version. The checker README discusses external rule/engine retrieval and a configurable rule server; inspect network behavior and use locally available reviewed rules when feasible. Do not relax product CSP or send user content as a shortcut.

- Use a synthetic page with known intentional failures (unnamed icon button, poor text contrast, invalid accessibility attributes) and matching corrected states. Confirm detection, fixes and regression reporting.
- Independently test keyboard Tab/Shift+Tab, visible focus, Escape, dialog focus containment/restoration, labels, reduced motion, screen-reader output where available, and non-color-only errors. Manual testing is still required.
- Integrate only after rule version, baseline exceptions, false positives, network behavior and actual test results are recorded. An absence of checker findings alone does not prove WCAG conformance.

アイコンだけのボタン、キーボードフォーカス、配色、エラー表示を重点確認。自動検査に加えて操作の手動検証を行う。実際のユーザーデータを外部へ送らない。

## Adoption order / 採用順

1. Token lint: cheap CPU-only fixture first.
2. Responsive snapshot comparison: use existing browser evidence plus the independent preview tool if it saves review time.
3. Accessibility checker: add automated regression plus manual interaction and screen-reader checks.

M1 Max 64 GB, RTX 4070 Ti SUPER 16 GB and an RTX 3090 candidate are all plausible environments for these CPU/browser QA tools; no dedicated GPU or AI API is required for core checks. No device has been measured yet. Before installation, verify exact release/package hashes, dependency advisories, package scripts, invisible Unicode and permissions, isolate the environment, and preserve existing user assets. Do not install, execute, fetch binary builds, or modify product/runtime as a side effect of this catalog. The workbench's own MIT license does not cover the upstream tools, their dependencies, binaries, models or assets. No model weights/assets are required by this annex itself.

The next Studio slice should use the user's currently approved GUI baseline, verify existing screens and shared state, compare at fixed viewport sizes, and separately test native app and project save/import portability. Do not make a release decision from these reference entries.
