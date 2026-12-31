# UI Motion Quality Workbench

**デザインルール × 動くUI × 実画面での合格根拠**

[English](README.md) · [参照3件・固定SHA](docs/CATALOG.md) · [実画面QA](docs/QA.md) · [安全性](docs/SECURITY.md)

UI Skills（スキル探索/デザイン支援）、LottieFiles Motion Design Skill（動きの意図）、Claude Code Game Studios（brief→実ビルド→検証→引渡し）の3件を独立した技術参照として集約。上流のスキル・コード・素材は複製せず、実行もしません。既存アプリのデザインシステムや制作操作を維持し、実画面の確認なしに「完成」としないためのワークベンチです。

```mermaid
flowchart LR
 A[現行画面を保存] --> B[デザインルール]
 B --> C[動作・演出の意図]
 C --> D[実画面の証跡]
 D --> E[操作・アクセシビリティ]
 E --> F[実機リリースゲート]
 F --> G[人の採否判断]
```

標準ライブラリだけで動くPython 3.11以上の読み取り専用CLIで、レビューの計画・未記入チェックシート・証跡項目の記入漏れを検査できます。

```sh
python3 workbench.py validate
python3 workbench.py sources
python3 workbench.py plan --profile full-review
python3 workbench.py template --profile full-review > receipt.json
python3 workbench.py check receipt.json
python3 -m unittest discover -s tests -v
```

`check`は記入項目だけを確認します。画面・アクセシビリティ・性能・証跡ファイルの実測結果は検証しません。ブラウザや実アプリは起動しないため、製品の合格判定には使えません。空欄や不合格はexit 1、不正な書式はexit 2。MITはこの独自キットだけに適用します。

## 追加：Anti-Slop 10件と別系統デザインシステム

[10件の追加参照＋別枠Semi Design比較](docs/ANTI_SLOP.md) · [固定参照情報](anti_slop.lock.json)。元の3件・CLI・証跡フォーマットはそのままです。既存の単一デザインシステムを維持し、必要な参照だけ選択。Semi Designは別系統の比較候補であり混ぜません。上流実稼働、Figma変換、MCP接続、実画面の検証はしていません。

```sh
python3 annex.py validate
python3 annex.py plan --category review
python3 annex.py plan --category system --system semi-comparison
```

## 追加：公式デザインシステム6系統

[公式リンクと選定ルール](docs/OFFICIAL_DESIGN_SYSTEMS.md#日本語)：Apple HIG、Fluent 2、Ant Design、Material 3、Atlassian、IBM Carbon。製品ごとに主軸1系統を選び、KomaTsumugi StudioはFluent 2のまま維持します。OS固有の操作と見た目のテーマを分離し、Anti-Slopはレビューの補助として利用。新規スキル・依存・UI実装は追加していません。

## 追加：GUI品質検証3技術

[工程別の分類・最小検証案](docs/GUI_VERIFICATION_TOOLS.md) · [固定参照情報](gui_verification.lock.json)。デザイントークンの静的検査、複数画面サイズの実画面比較、アクセシビリティ・キーボード操作検査の3工程。上流実測・導入は未実施で、既存CLI・Studio本体は変更しません。
