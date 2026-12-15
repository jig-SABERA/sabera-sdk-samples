---
title: enterTeleprompterPage
parent: CommandManager
grandparent: API リファレンス
nav_order: 9
---

# CommandManager.enterTeleprompterPage

```kotlin
fun enterTeleprompterPage()
```

## 概要

テレプロンプターの画面を開きます。原稿は画面を開いてから `sendTeleprompterContent()` で送ってください。

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.enterTeleprompterPage -->
```kotlin
// 開いてからでないと原稿は表示されない
commandManager.enterTeleprompterPage()
commandManager.sendTeleprompterContent("読み上げる原稿")
```
<!-- /snippet -->

## 関連

- [sendTeleprompterContent](send-teleprompter-content.md)
