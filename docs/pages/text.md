---
title: 汎用テキスト表示
parent: ページごとの使い方
nav_order: 4
---

# 汎用テキスト表示

専用の画面がない情報をテキストで表示するときに使います。

## 開いて送る

`enterEmptyScreenPage()` で画面を開き、`sendEmptyScreenContent()` で本文を送ります。200バイトを超える分は SDK が分割して送ります。送るたびに表示が置き換わります。

<!-- snippet: pages.empty-screen -->
```kotlin
commandManager.enterEmptyScreenPage()
commandManager.sendEmptyScreenContent("好きな文字列をそのまま出せる")
```
<!-- /snippet -->

## やめる

`enterHomePage()` で画面を閉じます。

文字を置く位置も指定したいときは [分割レイアウト](layout.md) や [自由配置キャンバス](canvas.md) を使ってください。

## 関連 API

- `enterEmptyScreenPage()`
- `sendEmptyScreenContent(content: String)`
