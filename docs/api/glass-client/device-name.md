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

アプリの画面にグラスの機器名を表示するときに使います。

## 戻り値

`String?`。名前を取得できていない場合は `null` です。

## 使用例

<!-- snippet: GlassClient.deviceName -->
```kotlin
Log.d("sample", "${client.deviceName} (${client.deviceIdentifier})")
```
<!-- /snippet -->
