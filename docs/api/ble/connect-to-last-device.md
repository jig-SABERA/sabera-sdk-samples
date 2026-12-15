---
title: BleCompanionDeviceService.connectToLastDevice
parent: BLE (Android)
grandparent: API リファレンス
nav_order: 1
---

# BleCompanionDeviceService.connectToLastDevice

```kotlin
fun BleCompanionDeviceService.Companion.connectToLastDevice(context: Context)
```

## 概要

Android で前回登録したグラスへの接続を、Companion Device Service に依頼します。接続先の登録がなければ接続しません。接続が完了したかどうかは `connectedDevice` で確認します。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `context` | `Context` | サービスを起動するための Android の `Context` |

## 戻り値

`Unit`

## 使用例

<!-- snippet: BleCompanionDeviceService.connectToLastDevice -->
```kotlin
BleCompanionDeviceService.connectToLastDevice(context)
```
<!-- /snippet -->
