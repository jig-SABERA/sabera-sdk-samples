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

グラスのバッテリー残量を 0〜100 パーセントで通知します。値を取得していないとき、切断中、範囲外の値を受信したときは `null` です。接続後に SDK が一度状態を要求します。取り直す場合は `requestSystemStatus()` を呼んでください。

## 戻り値

`StateFlow<Int?>`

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
