---
title: 翻訳
parent: ページごとの使い方
nav_order: 2
---

# 翻訳

訳文と言語ペアを表示します。翻訳はアプリで行い、結果をグラスに送ります。

## 開く

`enterTranslatePage()` で画面を開きます。`sendTranslateLanguage()` で言語ラベルを決めてから、`sendTranslateContent()` で本文を送ります。

## 訳文を送る

新しい訳文で表示を更新するには `sendTranslateContent()` を使います。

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

表示を消すときは `clearInscriptionText()` を使います。テレプロンプターでもこの API を使います。

画面を離れるときは `enterHomePage()` を呼びます。

## 関連 API

- `enterTranslatePage()`
- `sendTranslateLanguage()`
- `sendTranslateContent()`
- `clearInscriptionText()`
