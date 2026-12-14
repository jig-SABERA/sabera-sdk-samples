---
title: isConnectionPaused
parent: GlassManager
grandparent: API リファレンス
nav_order: 12
---

# GlassManager.isConnectionPaused

```kotlin
val isConnectionPaused: StateFlow<Boolean>
```

## 概要

接続を他のアプリに譲り、このアプリで再開を待っている間は true。アプリを再起動しても一時停止中は自動でつながらない。再開には `resumeConnection` を呼ぶ。

## 戻り値

`StateFlow<Boolean>`

## 使用例

<!-- snippet: GlassManager.isConnectionPaused -->
```kotlin
scope.launch {
    manager.isConnectionPaused.collect { paused ->
        Log.d("sample", "connection paused: $paused")
    }
}
```
<!-- /snippet -->

## 関連

- [pauseConnection](pause-connection.md)
- [resumeConnection](resume-connection.md)
