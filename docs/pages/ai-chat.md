---
title: AI アシスタント
parent: ページごとの使い方
nav_order: 3
---

# AI アシスタント

質問と回答を吹き出しで並べます。回答の生成はアプリで行い、グラスには本文と状態を送ります。

## 開く

グラスは画面を開くときに、言語に合うフォントを選びます。`sendAiChatLanguage()` を送ってから `enterAiChatPage()` を呼んでください。言語コードは `"JPN"`、`"ENG"`、`"CHS"`、`"CHT"` などの3文字です。

## 吹き出しを送る

`sendAiChatSenderText()` は吹き出しの話し手と本文を送ります。質問には `USER`、回答には `AI` を指定します。`AI` のときに `model` を渡すと、モデル名も表示します。

回答を送り始める前に `sendAiChatSenderStatus()` で `AI` と `GENERATING` を送ります。回答を送り終えたら `sendAiChatStatus(COMPLETE)` を呼んでください。それまでグラスは生成中と表示します。

<!-- snippet: pages.ai-chat -->
```kotlin
// フォントを先に確定させるため、開く前に言語を送る
commandManager.sendAiChatLanguage("JPN")
commandManager.enterAiChatPage()

commandManager.sendAiChatSenderText(sender = CommandManager.AiChatSender.USER, text = question)
commandManager.sendAiChatSenderStatus(
    sender = CommandManager.AiChatSender.AI,
    status = CommandManager.AiChatStatus.GENERATING,
)
commandManager.sendAiChatSenderText(sender = CommandManager.AiChatSender.AI, text = answer)
commandManager.sendAiChatStatus(CommandManager.AiChatStatus.COMPLETE)
```
<!-- /snippet -->

1パケットに収まらない長文は `sendAiChatText()` で続きを送れます。`sendAiChatSenderText()` で先に話し手を指定して、吹き出しを作ってください。

## 消す・やめる

<!-- snippet: pages.ai-chat-clear -->
```kotlin
commandManager.clearAiChat()
```
<!-- /snippet -->

`clearAiChat()` はファームウェア 1.1.0 以降で使えます。それより前のバージョンでは表示が残るため、`clearAiChatLegacy()` で改行を送り、表示を空にしてください。

ページを離れるときは `enterHomePage()` を呼びます。

## 関連 API

- `sendAiChatLanguage(languageCode: String)`
- `enterAiChatPage()`
- `sendAiChatSenderText(sender: CommandManager.AiChatSender, text: String, model: CommandManager.AiChatModel?)`
- `sendAiChatSenderStatus(sender: CommandManager.AiChatSender, status: CommandManager.AiChatStatus, model: CommandManager.AiChatModel?)`
- `sendAiChatStatus(status: CommandManager.AiChatStatus)`
- `sendAiChatText(text: String)`
- `clearAiChat()`
- `clearAiChatLegacy()`
