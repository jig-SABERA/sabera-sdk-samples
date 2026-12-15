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

同じグラスを再取得するときなどに使う、OS 上の識別子です。

## 戻り値

`String`。Android は MAC アドレス、iOS は UUID です。

## 使用例

後から同じグラスのクライアントを取得する場合は、この値を `createClientFromDeviceID()` に渡します。

<!-- snippet: GlassClient.deviceIdentifier -->
<!-- /snippet -->
