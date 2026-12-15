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

AI アシスタントの画面を開きます。本文のフォントは言語で変わるため、画面を開く前に `sendAiChatLanguage()` を呼んでください。吹き出しは `sendAiChatSenderText()` で送ります。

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
