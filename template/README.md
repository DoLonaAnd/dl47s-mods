# 新しいMOD

1. GitHubに空のリポジトリを作る（例: `gh repo create DoLonaAnd/<名前> --public`）
2. このフォルダの中身をコピーし、`<Minecraftバージョン>/src/main/java` にソース、`src/main/resources` に `mcmod.info` とアセットを置く
3. README.md・CHANGELOG.md を書く
4. `dl47s-mods` に `git submodule add https://github.com/DoLonaAnd/<名前> mods/<名前>` で追加し、README の一覧に1行足す
5. Project「DL47s Mods」にリンクする（`gh project link <番号> --owner DoLonaAnd --repo DoLonaAnd/<名前>`）
