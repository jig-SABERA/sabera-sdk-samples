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

Android でグラスとの接続を終了し、指定したグラスの Bluetooth ペアリング情報の削除を試みるときに使います。

{: .note }
> Android での接続先の記録と Companion Device Manager の登録は `disconnect()` と同様に扱います。iOS での動作は `disconnect()` と同じです。iOS のアクセサリ登録を解除する場合は `showDisconnectSheetIOS()` を使ってください。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `glassClient` | `GlassClient` | 接続を切るグラスのクライアント |

## 戻り値

`Unit`

## 使用例

<!-- snippet: GlassManager.disconnectAndClearBond -->
```kotlin
manager.disconnectAndClearBond(client)
```
<!-- /snippet -->

## 関連

- [disconnect](disconnect.md)
