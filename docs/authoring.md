---
title: ドキュメントの作り方
nav_order: 9
---

# ドキュメントの作り方

このサイトにページを追加するときは、以下のファイルを使います。

## 置き場所

| パス | 中身 |
|---|---|
| `docs/_config.yml` | Jekyll の設定 |
| `docs/Gemfile` | Jekyll とテーマ（just-the-docs）の固定 |
| `docs/index.md` / `getting-started.md` | トップと入門 |
| `docs/bluetooth-commands.md` | Bluetooth コマンド一覧と共通パケット形式 |
| `docs/bluetooth-commands/**` | コマンドごとのバイト配置。SDK の生成・受信処理と照合して編集します。 |
| `docs/pages/**` | グラスの画面ごとの使い方 |
| `docs/guides/**` | アプリ開発で使う手順 |
| `docs/api/**` | メソッドごとのページ。`scripts/gen-api-docs.py` が雛形を作ります。 |
| `docs/_sass/color_schemes/` | 配色。`sabera.scss` がライト、`sabera-dark.scss` がダーク |
| `docs/_sass/custom/custom.scss` | 前後リンクと配色切り替えボタンの見た目 |
| `docs/_includes/` | HTML の head、ヘッダー、フッターへの追加 |
| `scripts/gen-api-docs.py` | API ページの雛形を書き出す |
| `scripts/sync-snippets.py` | コード例を Kotlin から `docs/api/**` と `docs/pages/**` へ写す |
| `samples/kmp/snippets/` | コード例の Kotlin ソース。コンパイルと ktlint の対象です。 |

PR の作成時や更新時と `main` への push 時に、GitHub Actions がドキュメントをビルドします。

## 本文を書く

`docs/api/**` の Markdown を直接編集してください。説明を書く箇所には `<!-- WIP -->` があります。

雛形には次の3つの目印があります。

- `{: .warning } > このページは執筆中です。` はページを書き終えたら消してください。
- `<!-- WIP -->` は概要、引数の説明、使用例に置き換えてください。
- `<!-- snippet: ... -->` はコード例を同期する位置です。

本文は「です・ます」で書きます。見出し、表の項目名、API の識別子、画面上の表示はそのまま記載します。

API の概要には、目的や使う場面を短く書きます。引数・戻り値の詳細は各節に、操作の流れは利用ガイドに記載します。複数のページから使う仕様や制限は、該当する仕様書や利用ガイドにまとめてリンクします。

バージョンは、対応条件や配布物の特定など、番号が必要なときに記載します。API の追加・変更時期は [API 更新履歴](api-history.md) に記録します。

| 表記 | 用途 |
|---|---|
| SABERA App SDK | SDK の正式名 |
| SABERA グラス、グラス | 製品名と本文中での呼び方 |
| デバイス | OS や API が識別・登録する対象 |
| スマートフォン | グラスを操作する端末。OS や画面上の表示を説明するときは、実際の表記に従います。 |
| Bluetooth コマンド、バイト | 本文でコマンドや長さを説明するときの表記。`Byte` や `ByteArray` はコード上の型名です。 |

## ページへのリンク

Markdown のリンク先は `getting-started.md` のように `.md` で書いてください。GitHub 上でそのまま
開けます。公開サイトでは `jekyll-relative-links` が `.html` の URL に変換します。

## API へのリンク

公開 API の名前をバッククォートで囲むと、ビルド時に該当ページへのリンクに変わります。

```markdown
`connectToLastDevice()` は前回接続したデバイスに接続する。
`GlassManager` から `connectedDevice` を購読する。
```

`foo`、`foo()`、`Type.foo(bar: Baz)` のどの書き方でもリンクになります。`connected`
のように複数の型が持つ名前は、`GlassClient.connected` のように型名を付けてください。

コードブロックの中と、すでにリンクになっている箇所は変換の対象外です。

リンクへの変換は `_plugins/api_autolink.rb` が行います。対応表の `_data/api_links.yml` は
`scripts/gen-api-docs.py` が `SPEC` から生成します。

## メソッドを増やす

SDK に公開メソッドが増えたら `scripts/gen-api-docs.py` の `SPEC` に追加し、次のコマンドを実行してください。

```console
python3 scripts/gen-api-docs.py
```

通常は既存の本文を残します。`--force` を指定すると本文も上書きするため、
特定のページだけ作り直すときは、対象のファイルを消してから通常どおり実行してください。

`SPEC` の `m()` に `summary` を書くと、執筆中の警告に代わって概要を表示します。
引数の説明は `("名前", "型", "説明")` の3要素で書いてください。`note` は本文の下に表示する注意書きです。

公開するシグネチャは、SDK の実装と配布物を照合して確かめます。Android では AAR の宣言を `javap` で確認できます。

```console
# SDK 1.2.1 の Android 向け AAR を取得する
sdk_version=1.2.1
curl -fsSL -o core.aar \
  "https://sdk.sabera.glass/maven/jp/jig/sabera/app/sdk/sabera-app-core-android/${sdk_version}/sabera-app-core-android-${sdk_version}.aar"
unzip -p core.aar classes.jar > classes.jar
javap -classpath classes.jar -public app.jigglass.glass.CommandManager
```

## コード例

コード例は `samples/kmp/snippets` の Kotlin ソースに書いてください。CI がコンパイルと ktlint を実行するため、
SDK の API とコード例が食い違っていれば検出できます。

Kotlin 側でコード例をマーカーで囲みます。

```kotlin
fun teleprompter(commandManager: CommandManager) {
    // #snippet CommandManager.sendTeleprompterContent
    commandManager.enterTeleprompterPage()
    commandManager.sendTeleprompterContent("読み上げる原稿")
    // #endsnippet
}
```

Markdown 側では、雛形のマーカーに同じ ID を指定します。

```markdown
<!-- snippet: CommandManager.sendTeleprompterContent -->
<!-- /snippet -->
```

次のコマンドでコード例を同期します。

```console
python3 scripts/sync-snippets.py
```

同期すると、`docs/api/**` と `docs/pages/**` にあるマーカーの間が Kotlin のコードブロックに置き換わります。
同じ ID のスニペットがない箇所はそのまま残ります。複数のページで同じコード例を使うときは、同じ ID を指定してください。

GitHub 上で Markdown を開いてもコード例が見えるように、同期結果はページのファイルに書き込みます。

## 引数名の検証

バイトコードの読み取りだけでは引数名が分からないため、
`samples/kmp/snippets/.../ArgumentNames.kt` で公開メソッドを名前付き引数で呼び出しています。

```kotlin
commandManager.sendMessage(name = "app", title = "title", time = 0L, text = "text")
```

引数名が実際の宣言とずれるとコンパイルに失敗します。同期用の `#snippet` マーカーを置いていないため、
このファイルは検証にだけ使います。

## ローカルで見る

```console
cd docs
bundle install
bundle exec jekyll serve
```

<http://127.0.0.1:4000/> を開いてください。ファイルを保存すると自動で再ビルドします。`_config.yml` を
変えたときは再起動が必要です。

テーマが Sass の `@import` と `darken()` を使っているため、ビルド時に非推奨の警告が出ます。

## コード例を自分で確かめる

```console
cd samples/kmp
./gradlew :snippets:compileDebugKotlin :snippets:ktlintCheck
cd - && python3 scripts/sync-snippets.py --check
```

CI（`.github/workflows/docs.yml`）も同じ3つを実行します。`--check` は Kotlin のコード例と `docs/` に
載っている内容が食い違っていれば失敗します。

## 配色

`docs/_sass/color_schemes/` の2ファイルには、Figma の `Color_App`（Light / Dark）と
`Color_SABERA_Brand` の値を直接書きます。`mix()` や `lighten()` で色を変えず、元のトークン名をコメントに残してください。

既定では OS の配色設定に従います。ヘッダーのボタンで配色を選ぶと、選択を `localStorage` に保存します。
just-the-docs の `color_scheme` はビルド時に1つだけ選べるため、ダーク配色用の CSS を別に出力し、
`media="(prefers-color-scheme: dark)"` で切り替えます。

## 前後リンク

ページ末尾の Prev / Next は `docs/_includes/footer_custom.html` が表示します。
`docs/_includes/nav_flat.html` はサイドバーと同じく `parent`、`grandparent`、`nav_order` から並び順を決めます。
Liquid に再帰がないため、階層は3段までです。
