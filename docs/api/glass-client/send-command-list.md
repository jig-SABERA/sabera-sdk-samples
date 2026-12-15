---
title: sendCommandList
parent: GlassClient
grandparent: API リファレンス
nav_order: 8
---

# GlassClient.sendCommandList

```kotlin
suspend fun sendCommandList(command: List<ByteArray>)
```

## 概要

グラスに複数の Bluetooth コマンドを送ります。リストの先頭から順に `sendCommand()` に渡します。各コマンドの書き込み結果を確認する場合は `sendCommandAndAwaitWrite()` を使います。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `command` | `List<ByteArray>` | 送信順に並べた Bluetooth コマンドのパケット |

## 戻り値

`Unit`

## 使用例

送るパケットを順に並べた `List<ByteArray>` を用意し、`sendCommandList()` に渡します。

<!-- snippet: GlassClient.sendCommandList -->
<!-- /snippet -->

## 関連

- [Bluetooth コマンドリスト](../../bluetooth-commands.md)
- [sendCommand](send-command.md)
