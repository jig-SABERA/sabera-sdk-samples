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

翻訳の画面を開きます。言語と訳文を送る手順は [翻訳の使い方](../../pages/translate.md)を参照してください。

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
