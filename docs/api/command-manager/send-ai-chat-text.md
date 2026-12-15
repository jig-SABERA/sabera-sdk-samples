---
title: sendAiChatText
parent: CommandManager
grandparent: API リファレンス
nav_order: 15
---

# CommandManager.sendAiChatText

```kotlin
fun sendAiChatText(text: String)
```

## 概要

AI アシスタントの画面に本文を送ります。質問と回答のどちらの吹き出しに表示するか指定したいときは `sendAiChatSenderText()` を使ってください。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `text` | `String` | 表示する本文 |

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.sendAiChatText -->
```kotlin
commandManager.enterAiChatPage()
commandManager.sendAiChatText("今日の天気は？")
```
<!-- /snippet -->

## 関連

- [enterAiChatPage](enter-ai-chat-page.md)
- [sendAiChatSenderText](send-ai-chat-sender-text.md)
