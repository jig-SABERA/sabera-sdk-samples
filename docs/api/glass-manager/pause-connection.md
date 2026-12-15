---
title: pauseConnection
parent: GlassManager
grandparent: API リファレンス
nav_order: 10
---

# GlassManager.pauseConnection

```kotlin
suspend fun pauseConnection(glassClient: GlassClient): Boolean
```

## 概要

グラスとの接続を一時停止し、別のアプリに譲るときに使います。

{: .note }
> 前回の接続先の記録、OS の登録、ペアリング情報は保持します。ファームウェアの更新中は呼ばないでください。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `glassClient` | `GlassClient` | `connectedDevice` から取得した、現在接続中のクライアント |

## 戻り値

`Boolean`。引数のグラスが現在の接続先でなければ `false` を返します。

## 使用例

<!-- snippet: GlassManager.pauseConnection -->
```kotlin
val paused = manager.pauseConnection(glassClient = client)
```
<!-- /snippet -->

## 関連

- [SDK アプリから公式アプリへ接続を切り替える](../../guides/connection-handoff.md)
- [resumeConnection](resume-connection.md)
- [isConnectionPaused](is-connection-paused.md)
