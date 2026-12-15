---
title: onDeviceDisappear
parent: GlassManager
grandparent: API リファレンス
nav_order: 15
---

# GlassManager.onDeviceDisappear

```kotlin
fun onDeviceDisappear(address: String)
```

## 概要

Android で、Companion Device Manager がグラスを見失ったことを SDK に伝えます。接続先とアドレスが一致した場合は接続状態を見直します。Bluetooth が有効で接続が続いている場合は、引き続き接続中として扱います。通常は SDK のサービスがこのメソッドを呼びます。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `address` | `String` | 見えなくなったグラスの MAC アドレス |

## 戻り値

`Unit`

## 使用例

<!-- snippet: GlassManager.onDeviceDisappear -->
```kotlin
manager.onDeviceDisappear(deviceId)
```
<!-- /snippet -->
