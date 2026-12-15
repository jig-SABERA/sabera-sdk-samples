---
title: connectedDevice
parent: GlassManager
grandparent: API リファレンス
nav_order: 2
---

# GlassManager.connectedDevice

```kotlin
val connectedDevice: StateFlow<GlassClient?>
```

## 概要

今このアプリが接続している1台のグラスを監視できます。コマンドを送るときは、ここから受け取ったクライアントを使います。

## 戻り値

`StateFlow<GlassClient?>`。送受信できるクライアントがない間は `null` です。

## 使用例

<!-- snippet: GlassManager.connectedDevice -->
```kotlin
scope.launch {
    manager.connectedDevice.collect { client ->
        if (client != null) {
            // 接続済み。ここで CommandManager を作る
        } else {
            // 未接続
        }
    }
}
```
<!-- /snippet -->
