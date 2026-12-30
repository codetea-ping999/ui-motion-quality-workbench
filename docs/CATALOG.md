# Source catalog / 参照3件

Reviewed 2026-12-30T15:26:43+00:00 (metadata/source only).

## ibelick/ui-skills

UI engineering skill registry and playbook; Ibelick skills live in separately linked ibelick/skills.
UIデザインエンジニア向けスキルレジストリ。作者本人のスキルは別ibelick/skills。

- Pinned README: [57ab9d0af39e4bc22bd46aae34e085b3a99cc15c](https://github.com/ibelick/ui-skills/blob/57ab9d0af39e4bc22bd46aae34e085b3a99cc15c/README.md)
- Stable release: [v0.2.3](https://github.com/ibelick/ui-skills/releases/tag/v0.2.3) · `4d766c65fc3c63c611ecbc375882231152dea8c4`
- License (GitHub metadata): MIT
- Runtime: Reviewed main package.json Node >=22.19.0, CLI/network registry and MCP endpoint; stable v0.2.3 predates main 0.2.4.
- 実行要件: 現行mainはNode 22.19以上。CLI/外部registry/MCP。安定v0.2.3は確認したmain 0.2.4より古い。
- Review: Registry is not one design system. Review exact skill publisher, license, scripts and permissions; no auto-fetch.
- 注意: 単一デザインシステムではない。配布元・権利・スクリプト・権限の個別確認。自動取得しない。
- Supplementary: [package.json](https://github.com/ibelick/ui-skills/blob/57ab9d0af39e4bc22bd46aae34e085b3a99cc15c/package.json), [DESIGN.md](https://github.com/ibelick/ui-skills/blob/57ab9d0af39e4bc22bd46aae34e085b3a99cc15c/DESIGN.md)

## LottieFiles/motion-design-skill

Implementation-independent motion design: intent, timing, easing, choreography and accessibility guidance.
実装方式非依存のモーション設計。意図・タイミング・イージング・演出順序・アクセシビリティ。

- Pinned README: [d77a9fc8cb371cab1ba5420df5bfd232cd14c9bb](https://github.com/LottieFiles/motion-design-skill/blob/d77a9fc8cb371cab1ba5420df5bfd232cd14c9bb/README.md)
- Stable release: none returned by GitHub latest-release endpoint
- License (GitHub metadata): MIT
- Runtime: README describes skill installer for agent harnesses. No latest stable GitHub Release. Rendered media requires separate Creator MCP per README.
- 実行要件: READMEはスキル導入を案内。GitHub安定Releaseなし。メディア出力は別Creator MCPが必要。
- Review: External Creator MCP is optional; accounts/network/credit costs require review. Reduced-motion behavior needs real browser tests.
- 注意: Creator MCPは任意、アカウント/通信/費用を確認。reduced-motionは実ブラウザで検査。
- Supplementary: [skills/motion-design/SKILL.md](https://github.com/LottieFiles/motion-design-skill/blob/d77a9fc8cb371cab1ba5420df5bfd232cd14c9bb/skills/motion-design/SKILL.md), [skills/motion-design/director/context-adaptation.md](https://github.com/LottieFiles/motion-design-skill/blob/d77a9fc8cb371cab1ba5420df5bfd232cd14c9bb/skills/motion-design/director/context-adaptation.md)

## Donchitos/Claude-Code-Game-Studios

Game prototyping workflow and multi-role template: brief, build, scripted browser checks and handover.
ゲーム試作のbrief・ビルド・実ブラウザ検査・引渡しを分けるテンプレート。

- Pinned README: [abc0de79d6ceb0b5d7aa693945849b3937afbe6a](https://github.com/Donchitos/Claude-Code-Game-Studios/blob/abc0de79d6ceb0b5d7aa693945849b3937afbe6a/README.md)
- Stable release: [v1.3.0](https://github.com/Donchitos/Claude-Code-Game-Studios/releases/tag/v1.3.0) · `abc0de79d6ceb0b5d7aa693945849b3937afbe6a`
- License (GitHub metadata): MIT
- Runtime: Claude Code, Python 3, Bash; Node.js and jq recommended. Windows requires Bash for hooks. v1.3.0 matches reviewed main.
- 実行要件: Claude Code、Python 3、Bash。Node.js、jq推奨。WindowsのhookにはBash必要。v1.3.0は確認mainと一致。
- Review: Hooks run on session/read/write/commit/push and affect permissions. Do not copy settings into an existing project. Upstream game/engine claims are not app proof.
- 注意: セッション/読み書き/commit/push hookと権限に注意。既存設定へ複写しない。上流ゲーム実績は本アプリ動作証明ではない。

## Linked publisher (supplementary, not a fourth requested entry)

[ibelick/skills](https://github.com/ibelick/skills/tree/301548b627b2415413756e85203f1cd1d47b77b4) · `301548b627b2415413756e85203f1cd1d47b77b4` · ui-skills README links to separate skills repository; metadata and directory names only.
