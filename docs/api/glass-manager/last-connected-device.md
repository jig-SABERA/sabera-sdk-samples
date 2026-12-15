---
title: lastConnectedDevice
parent: GlassManager
grandparent: API リファレンス
nav_order: 3
---

# GlassManager.lastConnectedDevice

```kotlin
val lastConnectedDevice: GlassClient?
```

## 概要

前回接続したグラスのクライアントを取得します。iOS ではデバイス ID を保存していても、OS からグラスを取得できないと `null` になります。接続履歴の有無は `hasLastConnectedDevice` で確認してください。

## 戻り値

`GlassClient?`。前回接続したグラスを取得できない場合は `null` です。

## 使用例

<!-- snippet: GlassManager.lastConnectedDevice -->
```kotlin
val last = manager.lastConnectedDevice
if (last != null) {
    scope.launch { manager.connect(last) }
}
```
<!-- /snippet -->
