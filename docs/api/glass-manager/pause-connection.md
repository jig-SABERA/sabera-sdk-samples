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

端末登録とペアリング情報を残したまま、このアプリの接続を手放す。引数のグラスが現在の接続先でなければ false を返す。

{: .note }
> ファームウェアの更新中は呼ばない。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `glassClient` | `GlassClient` | 現在接続中のグラス |

## 戻り値

`Boolean`

## 使用例

<!-- snippet: GlassManager.pauseConnection -->
```kotlin
val paused = manager.pauseConnection(glassClient = client)
```
<!-- /snippet -->

## 関連

- [SDKアプリから公式アプリへ接続を切り替える](../../guides/connection-handoff.md)
- [resumeConnection](resume-connection.md)
- [isConnectionPaused](is-connection-paused.md)
