---
title: sendCommandAndAwaitWrite
parent: GlassClient
grandparent: API リファレンス
nav_order: 12
---

# GlassClient.sendCommandAndAwaitWrite

```kotlin
suspend fun sendCommandAndAwaitWrite(command: ByteArray): Boolean
```

## 概要

SDK のクライアントでは送信キューの順番を待ち、BLE の書き込み結果を返します。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `command` | `ByteArray` | 送るコマンド |

## 戻り値

`Boolean`

## 使用例

<!-- snippet: GlassClient.sendCommandAndAwaitWrite -->
<!-- WIP -->
<!-- /snippet -->

## 関連

- [sendCommand](send-command.md)
