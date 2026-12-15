---
title: sendTeleprompterContent
parent: CommandManager
grandparent: API リファレンス
nav_order: 10
---

# CommandManager.sendTeleprompterContent

```kotlin
fun sendTeleprompterContent(content: String)
fun sendTeleprompterContent(content: String, percent: Int)
```

## 概要

テレプロンプターに原稿を送ります。200バイトを超える分は分割して送ります。`percent` がある呼び出しでは、スクロールバーの位置も指定できます。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `content` | `String` | 表示する原稿 |
| `percent` | `Int` | スクロールバーの位置（0..100） |

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.sendTeleprompterContent -->
```kotlin
commandManager.enterTeleprompterPage()
commandManager.sendTeleprompterContent("読み上げる原稿")
```
<!-- /snippet -->

## 関連

- [enterTeleprompterPage](enter-teleprompter-page.md)
- [sendTeleprompterLine](send-teleprompter-line.md)
