---
title: registerDeviceFromIntent
parent: GlassManager
grandparent: API リファレンス
nav_order: 16
---

# GlassManager.registerDeviceFromIntent

```kotlin
fun registerDeviceFromIntent(data: Intent)
```

## 概要

Android の Companion Device Manager が返した選択結果を SDK に渡し、選択したグラスの出現を監視できるようにします。`BleDeviceSelector.onActivityResult()` を使っている場合は、その中で処理されます。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `data` | `Intent` | デバイス選択に成功したときに Android から返された `Intent` |

## 戻り値

`Unit`

## 使用例

<!-- snippet: GlassManager.registerDeviceFromIntent -->
```kotlin
manager.registerDeviceFromIntent(intent)
```
<!-- /snippet -->
