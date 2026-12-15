---
title: connected
parent: GlassClient
grandparent: API リファレンス
nav_order: 1
---

# GlassClient.connected

```kotlin
val connected: StateFlow<Boolean>
```

## 概要

このクライアントが表すグラスの接続状態を監視できます。現在アプリが接続しているグラスを取得するときは `GlassManager.connectedDevice` を使います。

## 戻り値

`StateFlow<Boolean>`。接続中は `true`、未接続または切断後は `false` です。

## 使用例

<!-- snippet: GlassClient.connected -->
```kotlin
scope.launch {
    client.connected.collect { connected ->
        Log.d("sample", "connected: $connected")
    }
}
```
<!-- /snippet -->
