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

接続を試している間は `true`、試行が終わると `false` です。接続済みかどうかは `connectedDevice` で確認できます。Android では接続処理と再接続の試行中が `true` です。試行回数を使い切り、グラスの検出を待っている間は `false` です。iOS では接続処理中と、リンク切断後に OS が再接続を待っている間が `true` です。

{: .note }
> SDK 1.1.2 以降で使えます。

## 戻り値

`StateFlow<Boolean>`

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
