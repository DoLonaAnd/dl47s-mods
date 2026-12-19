# DL47s Mods

自作MODのまとめリポジトリです。各MODは個別のリポジトリで、Minecraftのバージョンごとのフォルダに分けて管理しています。

## MOD一覧

| MOD | 1.7.10 | 1.10.2 | 1.12.2 |
|---|---|---|---|
| [DL47s RedPower](https://github.com/DoLonaAnd/dl47s-redpower) | 2.1.1 | 2.1.1 | 2.7.0 |
| [DL47s Farmers](https://github.com/DoLonaAnd/dl47s-farmers) | 1.0.1 | — | 1.1.0 |
| [Anchor Points](https://github.com/DoLonaAnd/anchor-points) | 1.1.0 | 1.1.0 | 1.3.0 |
| [Mega Stacks](https://github.com/DoLonaAnd/mega-stacks) | 1.0.2 | 1.0.2 | 1.0.4 |
| [GUI Scale Plus](https://github.com/DoLonaAnd/gui-scale-plus) | 1.0.0 | 1.0.0 | 1.0.1 |
| [Player Locator](https://github.com/DoLonaAnd/player-locator) | 1.0.0 | — | 1.0.0 |
| [Solar RF](https://github.com/DoLonaAnd/solar-rf) | — | 1.0.0 | — |
| [FE-RF Compat](https://github.com/DoLonaAnd/fe-rf-compat) | — | 1.0.0 | — |
| [Helix Stacker](https://github.com/DoLonaAnd/helix-stacker) | — | 1.3.0 | — |
| [Mass Builder](https://github.com/DoLonaAnd/mass-builder) | — | 1.0.0 | — |
| [All-Breaker Control Panel](https://github.com/DoLonaAnd/all-breaker-control-panel) | — | 1.6.0 | — |
| [MW Parts Lookup](https://github.com/DoLonaAnd/mw-parts-lookup) | — | 1.0.0 | — |

完成したjarは各MODのリポジトリの Releases にあります（タグ: `<Minecraftバージョン>-v<MODバージョン>`）。

## このリポジトリの中身

| フォルダ | 内容 |
|---|---|
| `mods/` | 各MODリポジトリ（サブモジュール） |
| `art/` | テクスチャ・アイコンを描くスクリプト |
| `site/` | MOD図鑑サイトとマニュアルPDFを作るスクリプト |
| `tools/` | ビルド・jar作成スクリプト（手元の環境用） |
| `template/` | 新しいMODを作るときのひな形 |

全部まとめて取得するとき:

```
git clone --recurse-submodules https://github.com/DoLonaAnd/dl47s-mods
```

## 決まりごと

- jarのファイル名はバージョンなしで固定（例: `dl47sredpower.jar`）。modid・MOD名は変えない。バージョンは `mcmod.info` で管理（Prismで同じMODとして上書きされるようにするため）。
- 新機能を足したらマイナー版、修正だけならパッチ版を上げる（例: 2.6.0 → 2.6.1）。
- 変更は各MODの `CHANGELOG.md` に書く。

## ライセンス

MIT License
