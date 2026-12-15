---
title: isConnecting
parent: GlassManager
grandparent: API リファレンス
nav_order: 19
---

# GlassManager.isConnecting

```kotlin
val isConnecting: StateFlow<Boolean>
```

## 概要

接続を試みている間だけ待機表示を出すときなどに使います。接続済みかどうかは `connectedDevice` で確認できます。

## 戻り値

`StateFlow<Boolean>`。接続を試みている間は `true` です。Android では再接続の試行も含みますが、試行回数を使い切って検出を待つ間は `false` です。iOS ではリンク切断後に OS が再接続を待つ間も `true` です。

## 使用例

<!-- snippet: GlassManager.isConnecting -->
```kotlin
scope.launch {
    manager.isConnecting.collect { connecting ->
        Log.d("sample", "connecting: $connecting")
    }
}
```
<!-- /snippet -->

## 関連

- [connectedDevice](connected-device.md)
