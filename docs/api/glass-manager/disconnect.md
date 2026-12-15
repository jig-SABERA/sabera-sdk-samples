---
title: disconnect
parent: GlassManager
grandparent: API リファレンス
nav_order: 9
---

# GlassManager.disconnect

```kotlin
suspend fun disconnect(glassClient: GlassClient)
```

## 概要

指定したグラスとの接続を切り、前回接続したデバイスの記録を消します。Android では Companion Device Manager の登録も解除します。登録を保ったまま接続を他のアプリに譲る場合は `pauseConnection()` を使います。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `glassClient` | `GlassClient` | 接続を切るグラスのクライアント |

## 戻り値

`Unit`

## 使用例

<!-- snippet: GlassManager.disconnect -->
```kotlin
manager.disconnect(client)
```
<!-- /snippet -->

## 関連

- [disconnectAndClearBond](disconnect-and-clear-bond.md)
