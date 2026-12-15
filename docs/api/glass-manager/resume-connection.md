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

登録済みのグラスへの接続再開を要求します。`true` は要求を受け付けたことを示します。接続できたかどうかは `connectedDevice` で確認してください。接続できなければ一時停止が続き、再開を試し直せます。

## 戻り値

`Boolean`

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
