# Visual QA and release gate / UI品質の合格基準

This is an original review workflow, not a copied upstream skill. Apply the existing product's approved design system first; choose rules from external sources only if they fit the task. Preserve functionality, data, keyboard focus and user control before visual redesign.

## 1. Baseline and scope

Record exact source SHA, environment, browser/app version, theme, language, viewport, device scale, route, input and expected outcome. Keep a screenshot and reproducible interaction of the current version. Review and fix one feature at a time; retain a rollback point. Do not replace approved flows without approval.

## 2. Design and real screen comparison

- Compare semantic tokens, spacing, vertical rhythm, typography hierarchy, alignment, icon/label pairing and contrast on static states. Use a single product design system rather than layering multiple token sets.
- Capture actual screen states at 1440, 1280, 768, 390 and 320 CSS px or the product's supported widths. Record viewport dimensions, browser, zoom and theme. Check both languages if supported. Include dialog, empty, loading, error, dense data and long labels. Desktop and mobile layouts should avoid unintended overflow, clipping, controls hidden beneath sticky UI and unintentional text truncation. Use actual screenshots plus DOM dimensions, not just source code.
- Record keyboard traversal, visible focus, focus restoration, Escape, accessible labels and status feedback; verify meaningful text-not-color-only error states. Automated audits alone do not establish accessibility conformance.

## 3. Motion and reduced-motion

Motion should clarify state change rather than compete with the content. Choose a small set of consistent timing/easing tokens. Compare default and `prefers-reduced-motion: reduce`. Remove unnecessary parallax, scale/translational transitions and infinite ambient loops under reduced-motion while preserving state feedback. Never require animation to complete for a control to function. Test repeated input, interrupted transitions and focus restoration. Record before/after frame timings under fixed hardware/viewport. Test browser-specific support; do not claim 60fps from a CSS property alone.

Avoid significant flashes, excessive oscillation, motion that hides unreadable controls, and misleading loading animations. A decorative animation failure must not break core operation. For Lottie or other media exports, verify file playback and asset rights separately; no Creator MCP connection is assumed.

## 4. Recovery and release gates

| Gate | Evidence expected | Reject when |
|---|---|---|
| Baseline | Approved before screenshot + fixed revision | Baseline missing or incomparable |
| Design | Actual annotated screenshots, token diff | Unapproved visual or functional regression |
| Responsive | Viewport measurements + screenshots | Overflow, clipped controls, unusable mobile |
| Keyboard | Recorded sequence, focus states/labels | Trap, invisible focus, unlabelled essential control |
| Motion | Actual playback + interaction sequence | Broken interruption, hidden feedback |
| Reduced-motion | Browser preference independently checked and playback evidence | Nonessential movement or loss of feedback |
| Recovery | Actual cancel/retry and restart observations | Lost user state, silent failures |
| Performance | Timing/memory/browser trace with comparable baseline | Unexplained regression outside agreed budget |
| Release | Real app and browser build/run/save/reopen/export evidence, independent human review | Synthetic-only claims of live model/API/native UI success |

矩形の見た目が同じでも、実際に操作・保存・再表示できなければ合格とはしない。原画/ユーザー素材や個人情報の入った画面は公共のリポジトリに掲載しない。証跡は検証対象ごとに記録し、既存の正式リリースや実機環境への更新は別判断とする。

The receipt checker only checks fields and never reads referenced artifacts; it cannot verify the statements in the receipt. No automated release action is included.
