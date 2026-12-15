---
title: connected
parent: CommandManager
grandparent: API リファレンス
nav_order: 1
---

# CommandManager.connected

```kotlin
val connected: StateFlow<Boolean>
```

## 概要

グラスと接続中は `true` です。`GlassClient.connected` と同じ状態を返します。未接続の間に送信メソッドを呼んでも送信されないため、通知の転送などでは、送信前にこの状態を確認してください。

## 戻り値

`StateFlow<Boolean>`

## 使用例

<!-- snippet: CommandManager.connected -->
```kotlin
scope.launch {
    commandManager.connected.collect { connected ->
        Log.d("sample", if (connected) "つながった" else "切れた")
    }
}
```
<!-- /snippet -->
