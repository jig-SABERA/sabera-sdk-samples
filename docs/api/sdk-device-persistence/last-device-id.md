---
title: lastDeviceId
parent: SdkDevicePersistence
grandparent: API リファレンス
nav_order: 1
---

# SdkDevicePersistence.lastDeviceId

```kotlin
var lastDeviceId: String?
```

## 概要

`setDevicePersistence()` に渡す実装で、SDK からの保存と読み取りを受け付けます。

## 戻り値

`String?`。記録がない場合や記録を消す場合の値は `null` です。

## 使用例

<!-- snippet: SdkDevicePersistence.lastDeviceId -->
```kotlin
override var lastDeviceId: String?
    get() = prefs.getString("last_device_id", null)
    set(value) {
        prefs.edit().putString("last_device_id", value).apply()
    }
```
<!-- /snippet -->
