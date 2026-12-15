---
title: sendTeleprompterStatus
parent: CommandManager
grandparent: API リファレンス
nav_order: 45
---

# CommandManager.sendTeleprompterStatus

```kotlin
fun sendTeleprompterStatus(
    status: CommandManager.TeleprompterStatus,
    mode: CommandManager.TeleprompterMode,
)
```

## 概要

読み上げの進行に合わせて、テレプロンプターの再生状態を表示モードとともに更新します。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `status` | `CommandManager.TeleprompterStatus` | `READY` / `STARTED` / `PAUSED` |
| `mode` | `CommandManager.TeleprompterMode` | `TELEPROMPT` / `TRANSCRIPT` / `TRANSLATION` |

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.sendTeleprompterStatus -->
<!-- WIP -->
<!-- /snippet -->

## 関連

- [sendTeleprompterTime](send-teleprompter-time.md)
