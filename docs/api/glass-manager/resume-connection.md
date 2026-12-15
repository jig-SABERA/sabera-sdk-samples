---
title: resumeConnection
parent: GlassManager
grandparent: API リファレンス
nav_order: 11
---

# GlassManager.resumeConnection

```kotlin
suspend fun resumeConnection(): Boolean
```

## 概要

一時停止したグラスとの接続を再開するときに使います。接続できなければ一時停止が続き、再開を試し直せます。

## 戻り値

`Boolean`。`true` は再開の要求を受け付けたことを示します。接続の成否は `connectedDevice` で確認してください。

## 使用例

<!-- snippet: GlassManager.resumeConnection -->
```kotlin
val requested = manager.resumeConnection()
```
<!-- /snippet -->

## 関連

- [SDK アプリから公式アプリへ接続を切り替える](../../guides/connection-handoff.md)
- [pauseConnection](pause-connection.md)
- [isConnectionPaused](is-connection-paused.md)
- [connectedDevice](connected-device.md)
