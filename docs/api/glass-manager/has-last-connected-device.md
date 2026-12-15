---
title: hasLastConnectedDevice
parent: GlassManager
grandparent: API リファレンス
nav_order: 4
---

# GlassManager.hasLastConnectedDevice

```kotlin
val hasLastConnectedDevice: Boolean
```

## 概要

起動時にデバイス選択を案内するか、前回のグラスへの接続を試すかの判断に使います。

## 戻り値

`Boolean`。Android は前回の登録からクライアントを取得できる場合、iOS は前回接続したデバイス ID が保存されている場合に `true` です。

## 使用例

<!-- snippet: GlassManager.hasLastConnectedDevice -->
```kotlin
val canReconnect = manager.hasLastConnectedDevice
```
<!-- /snippet -->
