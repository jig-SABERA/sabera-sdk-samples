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

接続を別のアプリに譲ったあとの状態を監視できます。一時停止中はアプリを再起動しても自動接続しません。再開するには `resumeConnection()` を呼んでください。

## 戻り値

`StateFlow<Boolean>`。このアプリで接続の再開を待っている間は `true` です。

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
