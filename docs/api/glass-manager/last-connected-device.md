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

前回接続したグラスに改めて接続するときに使います。接続履歴の有無は `hasLastConnectedDevice` で確認してください。

## 戻り値

`GlassClient?`。前回接続したグラスを取得できない場合は `null` です。iOS では、ID が保存されていても OS からグラスを取得できないことがあります。

## 使用例

<!-- snippet: GlassManager.lastConnectedDevice -->
```kotlin
val last = manager.lastConnectedDevice
if (last != null) {
    scope.launch { manager.connect(last) }
}
```
<!-- /snippet -->
