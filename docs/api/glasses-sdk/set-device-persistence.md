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

アプリを終了しても前回のグラスを記録しておくときに、起動時に保存先を設定します。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `persistence` | `SdkDevicePersistence` | 前回接続したデバイス ID の保存先。設定しない場合はメモリに保存し、アプリが終了すると ID は失われます。 |

## 戻り値

`Unit`

## 使用例

<!-- snippet: GlassesSDK.setDevicePersistence -->
```kotlin
GlassesSDK.setDevicePersistence(SharedPrefsDevicePersistence(application))
```
<!-- /snippet -->
