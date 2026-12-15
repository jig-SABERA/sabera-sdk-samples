---
title: createClientFromDeviceID
parent: GlassManager
grandparent: API リファレンス
nav_order: 14
---

# GlassManager.createClientFromDeviceID

```kotlin
fun createClientFromDeviceID(deviceId: String): GlassClient?
```

## 概要

デバイス ID からグラスのクライアントを取得します。接続も行う場合は、取得したクライアントを `connect()` に渡します。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `deviceId` | `String` | `deviceIdentifier` で取得できるデバイス ID。Android は MAC アドレス、iOS は UUID |

## 戻り値

`GlassClient?`。渡した ID が無効な場合や、OS から対象を取得できない場合は `null` です。

## 使用例

<!-- snippet: GlassManager.createClientFromDeviceID -->
```kotlin
val client = manager.createClientFromDeviceID(deviceId)
if (client != null) {
    manager.connect(client)
}
```
<!-- /snippet -->

## 関連

- [connect](connect.md)
