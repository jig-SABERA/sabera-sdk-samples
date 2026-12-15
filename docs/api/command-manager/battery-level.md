---
title: batteryLevel
parent: CommandManager
grandparent: API リファレンス
nav_order: 68
---

# CommandManager.batteryLevel

```kotlin
val batteryLevel: StateFlow<Int?>
```

## 概要

アプリでグラスのバッテリー残量を監視できます。取り直す場合は `requestSystemStatus()` を呼んでください。

## 戻り値

`StateFlow<Int?>`。残量は 0〜100 パーセントです。未取得、切断中、範囲外の値を受け取った場合は `null` です。

## 使用例

<!-- snippet: CommandManager.batteryLevel -->
```kotlin
scope.launch {
    commandManager.batteryLevel.collect { level ->
        Log.d("sample", level?.let { "$it%" } ?: "未取得")
    }
}
```
<!-- /snippet -->

## 関連

- [requestSystemStatus](request-system-status.md)
- [charging](charging.md)
