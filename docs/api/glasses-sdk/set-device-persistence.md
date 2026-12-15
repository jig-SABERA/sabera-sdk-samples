---
title: setDevicePersistence
parent: GlassesSDK
grandparent: API リファレンス
nav_order: 3
---

# GlassesSDK.setDevicePersistence

```kotlin
fun setDevicePersistence(persistence: SdkDevicePersistence)
```

## 概要

SDK が前回接続したデバイス ID を読み書きする先を指定します。既定ではメモリに保存するため、アプリのプロセスが終了すると ID は失われます。次の起動でも使う場合は、起動時にアプリの永続ストレージを使う実装を設定してください。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `persistence` | `SdkDevicePersistence` | 前回接続したデバイス ID の保存先 |

## 戻り値

`Unit`

## 使用例

<!-- snippet: GlassesSDK.setDevicePersistence -->
```kotlin
GlassesSDK.setDevicePersistence(SharedPrefsDevicePersistence(application))
```
<!-- /snippet -->
