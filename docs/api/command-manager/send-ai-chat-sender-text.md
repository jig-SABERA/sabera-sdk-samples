---
title: sendAiChatSenderText
parent: CommandManager
grandparent: API リファレンス
nav_order: 17
---

# CommandManager.sendAiChatSenderText

```kotlin
fun sendAiChatSenderText(
    sender: CommandManager.AiChatSender,
    text: String,
    model: CommandManager.AiChatModel? = null,
)
```

## 概要

AI アシスタントの画面に吹き出しを追加します。長い本文は `sendAiChatText()` で続けて送れます。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `sender` | `CommandManager.AiChatSender` | 話し手。質問は `USER`、回答は `AI` |
| `text` | `String` | 表示する本文 |
| `model` | `CommandManager.AiChatModel?` | `AI` のときに表示する生成モデル |

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.sendAiChatSenderText -->
<!-- WIP -->
<!-- /snippet -->

## 関連

- [sendAiChatText](send-ai-chat-text.md)
