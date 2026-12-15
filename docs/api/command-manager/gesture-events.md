---
title: gestureEvents
parent: CommandManager
grandparent: API リファレンス
nav_order: 2
---

# CommandManager.gestureEvents

```kotlin
val gestureEvents: SharedFlow<GestureType>
```

## 概要

グラスのシングルタップ、ダブルタップ、長押しを通知します。グラスでどの画面を開いていても、アプリがバックグラウンドでも、操作を受け取れます。

## 戻り値

`SharedFlow<GestureType>`

## 使用例

<!-- snippet: CommandManager.gestureEvents -->
```kotlin
scope.launch {
    commandManager.gestureEvents.collect { gesture ->
        when (gesture) {
            GestureType.SINGLE_TAP -> Log.d("sample", "tap")
            GestureType.DOUBLE_TAP -> Log.d("sample", "double tap")
            GestureType.HOLD -> Log.d("sample", "hold")
        }
    }
}
```
<!-- /snippet -->
