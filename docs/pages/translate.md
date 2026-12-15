---
title: 翻訳
parent: ページごとの使い方
nav_order: 2
---

# 翻訳

訳文と言語ペアを表示します。翻訳はアプリで行い、結果をグラスに送ります。

## 開く

`enterTranslatePage()` で画面を開きます。`sendTranslateLanguage()` で言語ラベルを決めてから、`sendTranslateContent()` で本文を送ります。

言語コードは `"ENG"` や `"JPN"` などの3文字です。言語ラベルの指定で画面は切り替わりません。

## 訳文を送る

訳文を送るたびに表示が置き換わります。長い本文は SDK が分割して送ります。

<!-- snippet: pages.translate -->
```kotlin
commandManager.enterTranslatePage()
commandManager.sendTranslateLanguage(source = "ENG", target = "JPN")
sentences.forEach { sentence ->
    // 送るたび全文が置き換わる
    commandManager.sendTranslateContent(sentence)
}
commandManager.clearInscriptionText()
```
<!-- /snippet -->

## 消す・やめる

表示を消すときは `clearInscriptionText()` を使います。テレプロンプターとグラス上のバッファを共有しています。

画面を離れるときは `enterHomePage()` を呼びます。

## 関連 API

- `enterTranslatePage()`
- `sendTranslateLanguage(source: String, target: String)`
- `sendTranslateContent(content: String)`
- `clearInscriptionText()`
