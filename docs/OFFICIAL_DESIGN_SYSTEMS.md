# Official design systems / 公式デザインシステム6系統

[日本語](#日本語) · [English](#english) · [Anti-Slop annex](ANTI_SLOP.md) · [QA](QA.md)

Source review: 2026-12-31 (JST). These are six official documentation references, not six additional installed packages or upstream skills. The documentation is live, not a pinned software release. No assets, token tables or upstream code are redistributed; check each resource's terms before reuse. No product UI or catalog was changed.

## English

| Primary reference | Candidate product context | Review emphasis |
|---|---|---|
| [Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/) ([layout](https://developer.apple.com/design/human-interface-guidelines/layout), [principles](https://developer.apple.com/design/human-interface-guidelines/design-principles)) | Native iOS/macOS experiences | Platform conventions, resizable windows, disclosure, accessible input |
| [Microsoft Fluent 2](https://fluent2.microsoft.design/) | Cross-platform productivity and creative tools | Semantic tokens, controls and focus order, coherent state |
| [Ant Design](https://ant.design/docs/spec/introduce/) | Enterprise web forms and administration | Reusable components, dense task workflows, consistency |
| [Google Material 3](https://m3.material.io/) ([official implementation guide](https://developer.android.com/develop/ui/compose/designsystems/material3)) | Android-native and Material-based products | Color roles, typography, shape, adaptive navigation |
| [Atlassian Design System](https://atlassian.design/) | Collaborative workflows and issue/project tracking | Team-oriented interaction, tokens, accessible interfaces |
| [IBM Carbon](https://carbondesignsystem.com/) | Enterprise analytical tools and data-rich operations | Data visualization, components, foundations and patterns |

These application contexts are our suggested selection criteria, not claims that other contexts are unsupported. The Apple and Material homepages depend on JavaScript; the linked official supporting documents were used for substantive guidance.

### Select one, don't blend six

1. Preserve the existing product's approved design language and functional baseline. For a new product, choose **one** primary system based on platform, task density, interaction model and available implementation.
2. Record the decision, version of the implementation (if any), semantic token ownership, component mapping and accessibility criteria. Keep platform-specific system controls and required accessibility conventions; do not import another system's full token palette or components merely because they look appealing.
3. Use Anti-Slop references for review questions and motion evidence, not for replacing the selected system. Semi Design remains a separate comparison reference, not a seventh layer.
4. Review actual screens at target sizes, light/dark states, keyboard navigation, accessible labels, contrast and reduced motion. Include loading, empty, error, cancellation, recovery and saved-result states. Check task completion and regression evidence; no automatic aesthetic pass.
5. Stop on regressions or unclear authority. Compare in isolated copies; approve any primary-system migration explicitly.

### Studio-specific decision

Keep **Fluent 2** the primary reference for KomaTsumugi Studio. Retain its existing colors, HUD, navigation, gallery/settings, and functional workflows. Use the Studio's established 4 px base spacing with documented 2/6/10 px fine-density exceptions. These are product-specific choices, not official Fluent 2 requirements. Apple HIG is a reference for native macOS behavior and accessibility, not a proposed Studio theme migration.

Reuse a single semantic token/component vocabulary across creator, professional and conversational modes; preserve project state when switching. Review visual alignment, icon plus Japanese label clarity, focus and reduced motion. Demand actual screenshot and workflow evidence, and separately report browser/native/GPU test gaps.

## 日本語

確認日：2026年12月31日（日本時間）。上表の6件は公式ドキュメントへのリンクであり、6件のスキルや依存ライブラリの導入ではありません。Apple・MaterialのトップページはJavaScript依存のため、補足の公式文書でも内容を確認しました。各リンクは更新される文書であり、特定ソフトウェアの固定リリースではありません。

| 主参照 | 選択候補となる製品 | 確認する点 |
|---|---|---|
| Apple HIG | iOS/macOSネイティブ | OSの操作慣習、ウィンドウ、入力支援 |
| Fluent 2 | クロスプラットフォーム制作・業務ツール | 意味のあるトークン、部品、フォーカス、状態 |
| Ant Design | 業務Web・管理画面 | 一貫した部品、高密度な入力・作業 |
| Material 3 | Android・Material系製品 | 色の役割、文字、形、適応型ナビ |
| Atlassian | 共同作業・課題管理 | チームの操作、トークン、アクセシビリティ |
| IBM Carbon | 分析・データ中心の業務 | グラフ、基礎ルール、画面部品とパターン |

用途候補は本キットの提案であり、他用途に使えないという意味ではありません。

### 運用ルール：製品につき主軸は1つ

- 現行製品には承認された主軸を維持する。新規製品は対象OS、仕事の密度、操作、実装基盤で1系統選ぶ。
- デザイントークン・部品・アクセシビリティの担当と判断根拠を記録する。OS固有の操作やアクセシビリティ要件を守り、見た目を理由に別系統の色・余白・角丸・部品を混ぜない。
- Anti-Slopはレビューの補助であり、上書きするテーマではない。Semi Designは独立比較の位置づけを維持する。
- 実画面で幅、ライト/ダーク、Tab、ラベル、色の対比、動きの軽減設定、読み込み、空、エラー、取消、復旧、保存を確認する。実際の操作と回帰証跡がない限り合格としない。
- 回帰や不明点があれば差し戻し、別コピーで比較する。主軸変更は明示承認が必要。

### KomaTsumugi Studioへの適用方針

**Fluent 2を主軸に維持**し、現行の色、HUD、ナビ、ギャラリー・設定、制作機能を守る。既定の4 px基準と2/6/10 pxの細密調整例外はStudio固有の運用ルールであり、Fluent 2公式の規定とは断定しない。Apple HIGはmacOSのネイティブ操作やアクセシビリティの確認に限り参照し、Studio全体をApple風へ移行する提案ではない。

3モード（作品中心・プロ制作・対話）の共通部品とプロジェクト状態を維持。整列、アイコン＋短い日本語、フォーカス、動きの軽減を実画面で比較し、ブラウザ・ネイティブ・GPUの検証済み/未確認は別々に報告する。

公式文書・素材・コードは再配布せず、利用条件は各提供元で確認します。今回の追加は資料のみであり、実装・インストール・実機検証は行っていません。
