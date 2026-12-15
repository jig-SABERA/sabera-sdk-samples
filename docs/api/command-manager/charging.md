---
title: charging
parent: CommandManager
grandparent: API リファレンス
nav_order: 7
---

# CommandManager.charging

```kotlin
val charging: StateFlow<Boolean?>
```

## 概要

グラスが充電中なら `true` です。状態を取得していないときと切断中は `null` です。接続後に SDK が一度状態を要求し、その後はグラスからの変化通知で更新します。

## 戻り値

`StateFlow<Boolean?>`

## 使用例

<!-- snippet: CommandManager.charging -->
```kotlin
scope.launch {
    // 接続するとSDKが状態を要求するので、購読するだけでよい。届く前は null
    commandManager.charging.collect { charging ->
        Log.d("sample", if (charging == true) "充電中" else "充電していない")
    }
}
```
<!-- /snippet -->

## 関連

- [requestSystemStatus](request-system-status.md)
