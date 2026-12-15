---
title: enterTranslatePage
parent: CommandManager
grandparent: API リファレンス
nav_order: 11
---

# CommandManager.enterTranslatePage

```kotlin
fun enterTranslatePage()
```

## 概要

翻訳の画面を開きます。画面を開いたら、`sendTranslateLanguage()` で言語ペアを送り、`sendTranslateContent()` で本文を送ります。

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.enterTranslatePage -->
```kotlin
commandManager.enterTranslatePage()
commandManager.sendTranslateLanguage(source = "ENG", target = "JPN")
commandManager.sendTranslateContent("これは訳文です")
```
<!-- /snippet -->

## 関連

- [sendTranslateContent](send-translate-content.md)
- [sendTranslateLanguage](send-translate-language.md)
