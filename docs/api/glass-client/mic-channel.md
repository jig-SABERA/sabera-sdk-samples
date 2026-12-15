---
title: micChannel
parent: GlassClient
grandparent: API リファレンス
nav_order: 6
---

# GlassClient.micChannel

```kotlin
val micChannel: StateFlow<Int?>
fun setMicChannel(channel: Int?)
```

## 概要

`openGlassMic()` でマイクを開くときに使うチャンネルを設定します。現在の設定は `micChannel` で確認し、変更するときは `setMicChannel()` を呼びます。通常のクライアントの初期値は `2` です。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `channel` | `Int?` | 指定するチャンネル（`0`、`1`、`2`）。従来のマイクコマンドを使う場合は `null` |

## 戻り値

`micChannel` は設定値を保持する `StateFlow<Int?>` です。`setMicChannel()` の戻り値は `Unit` です。

## 使用例

従来のマイクコマンドを使う場合は、マイクを開く前に `setMicChannel(null)` を呼びます。

<!-- snippet: GlassClient.micChannel -->
<!-- /snippet -->
