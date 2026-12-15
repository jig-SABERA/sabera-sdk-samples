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

コマンドを送る前に、グラスとの接続を確認するときに使います。未接続の間は、送信メソッドを呼んでもコマンドを送りません。

## 戻り値

`StateFlow<Boolean>`。`GlassClient.connected` と同じ接続状態を返します。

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
