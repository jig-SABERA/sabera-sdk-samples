---
title: cancelPendingPackets
parent: GlassClient
grandparent: API リファレンス
nav_order: 10
---

# GlassClient.cancelPendingPackets

```kotlin
suspend fun cancelPendingPackets()
```

## 概要

このクライアントの送信キューで待機しているパケットを取り消します。すでに書き込みを始めたパケットや、グラスに届いたパケットには影響しません。

## 戻り値

`Unit`

## 使用例

連続送信を打ち切るときは、新しいパケットを追加する処理を止めてから `cancelPendingPackets()` を呼びます。

<!-- snippet: GlassClient.cancelPendingPackets -->
<!-- /snippet -->
