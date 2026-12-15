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

指定したクライアントを使って、グラスへの接続を試みます。Android で自分で接続先を指定する場合などに使います。接続してコマンドを使える状態になったかどうかは `connectedDevice` を監視してください。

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
