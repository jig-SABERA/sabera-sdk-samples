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

指定したグラスとの接続を終了し、前回の接続先を記録から外すときに使います。

{: .note }
> Android では、このアプリの Companion Device Manager の全登録の解除を試みます。登録を残して接続を他のアプリに譲る場合は `pauseConnection()` を使ってください。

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
