---
title: connect
parent: GlassManager
grandparent: API リファレンス
nav_order: 8
---

# GlassManager.connect

```kotlin
suspend fun connect(glassClient: GlassClient)
```

## 概要

Android などで、アプリが接続先を決めてグラスへの接続を試みるときに使います。接続後のクライアントは `connectedDevice` で取得できます。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `glassClient` | `GlassClient` | `createClientFromDeviceID()` や `lastConnectedDevice` で取得した接続先のクライアント |

## 戻り値

`Unit`

## 使用例

<!-- snippet: GlassManager.connect -->
```kotlin
manager.connect(client)
```
<!-- /snippet -->

## 関連

- [disconnect](disconnect.md)
- [showAutomaticSelectionDialog](show-automatic-selection-dialog.md)
