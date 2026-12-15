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

アプリの充電表示など、グラスの充電状態を監視するときに使います。

## 戻り値

`StateFlow<Boolean?>`。充電中は `true`、充電していない場合は `false` です。状態が未取得の場合や、切断中は `null` です。取得後はグラスからの変化通知で更新します。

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
