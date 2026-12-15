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

吹き出しの話し手と本文をまとめて送ります。質問には `USER`、回答には `AI` を指定します。1パケットに収まらない長文は `sendAiChatText()` で続きを送ってください。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `sender` | `CommandManager.AiChatSender` | 吹き出しの主体 |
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
