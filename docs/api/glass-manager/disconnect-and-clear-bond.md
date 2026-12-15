---
title: disconnectAndClearBond
parent: GlassManager
grandparent: API リファレンス
nav_order: 13
---

# GlassManager.disconnectAndClearBond

```kotlin
suspend fun disconnectAndClearBond(glassClient: GlassClient)
```

## 概要

グラスとの接続を切り、前回接続したデバイスの記録を消します。Android では Companion Device Manager の登録を解除し、Bluetooth のペアリング情報も削除します。iOS では `disconnect()` と同じ切断処理を行います。OS のアクセサリ登録を削除するには `showDisconnectSheetIOS()` を使います。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `glassClient` | `GlassClient` | 接続を切るグラスのクライアント |

## 戻り値

`Unit`

## 使用例

<!-- snippet: GlassManager.disconnectAndClearBond -->
```kotlin
// ペアリング情報も消すため、次回はデバイス選択からやり直しになる
manager.disconnectAndClearBond(client)
```
<!-- /snippet -->

## 関連

- [disconnect](disconnect.md)
