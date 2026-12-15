---
title: sendAiChatLanguage
parent: CommandManager
grandparent: API リファレンス
nav_order: 50
---

# CommandManager.sendAiChatLanguage

```kotlin
fun sendAiChatLanguage(languageCode: String)
```

## 概要

AI アシスタントの本文フォントをグラスが選ぶための言語を指定します。画面は切り替わりません。先にフォントが決まるよう、`enterAiChatPage()` の前に呼んでください。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `languageCode` | `String` | `"JPN"` / `"ENG"` / `"CHS"` / `"CHT"` 等の3文字 |

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.sendAiChatLanguage -->
<!-- WIP -->
<!-- /snippet -->

## 関連

- [enterAiChatPage](enter-ai-chat-page.md)
