---
title: deviceIdentifier
parent: GlassClient
grandparent: API リファレンス
nav_order: 3
---

# GlassClient.deviceIdentifier

```kotlin
val deviceIdentifier: String
```

## 概要

OS がこのグラスを識別するために使うデバイス ID です。Android では MAC アドレス、iOS では UUID を返します。

## 戻り値

デバイス ID を表す `String` です。

## 使用例

後から同じグラスのクライアントを取得する場合は、この値を `createClientFromDeviceID()` に渡します。

<!-- snippet: GlassClient.deviceIdentifier -->
<!-- /snippet -->
