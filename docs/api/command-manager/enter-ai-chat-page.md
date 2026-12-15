---
title: enterAiChatPage
parent: CommandManager
grandparent: API リファレンス
nav_order: 14
---

# CommandManager.enterAiChatPage

```kotlin
fun enterAiChatPage()
```

## 概要

AI アシスタントの画面を開きます。

言語の設定と吹き出しの送り方は[AI アシスタントの使い方](../../pages/ai-chat.md)を参照してください。

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.enterAiChatPage -->
```kotlin
// AI アシスタント（AI チャットページ）をグラスに開かせる
commandManager.enterAiChatPage()
```
<!-- /snippet -->

## 関連

- [sendAiChatSenderText](send-ai-chat-sender-text.md)
- [sendAiChatLanguage](send-ai-chat-language.md)
