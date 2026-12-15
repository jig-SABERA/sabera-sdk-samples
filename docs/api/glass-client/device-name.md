---
title: deviceName
parent: GlassClient
grandparent: API リファレンス
nav_order: 2
---

# GlassClient.deviceName

```kotlin
val deviceName: String?
```

## 概要

OS が取得したこのグラスの名前です。画面に機器名を表示するときに使えます。

## 戻り値

`String?`。名前を取得できていない場合は `null` です。

## 使用例

<!-- snippet: GlassClient.deviceName -->
```kotlin
Log.d("sample", "${client.deviceName} (${client.deviceIdentifier})")
```
<!-- /snippet -->
