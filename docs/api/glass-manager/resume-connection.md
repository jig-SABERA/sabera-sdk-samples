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

登録済みのグラスへの接続再開を要求する。true は要求を受け付けたことを示す。接続できたかどうかは connectedDevice で確認する。接続できなければ一時停止が続き、再開をやり直せる。

## 戻り値

`Boolean`

## 使用例

<!-- snippet: GlassManager.resumeConnection -->
```kotlin
val requested = manager.resumeConnection()
```
<!-- /snippet -->

## 関連

- [SDKアプリから公式アプリへ接続を切り替える](../../guides/connection-handoff.md)
- [pauseConnection](pause-connection.md)
- [isConnectionPaused](is-connection-paused.md)
- [connectedDevice](connected-device.md)
