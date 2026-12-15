---
title: openGlassMic
parent: CommandManager
grandparent: API リファレンス
nav_order: 19
---

# CommandManager.openGlassMic

```kotlin
fun openGlassMic()
```

## 概要

グラスのマイクを開きます。開いている間、音声は `GlassClient.addAudioDataEventListener` に届きます。マイクを開くときは `GlassClient.micChannel` の設定を使います。

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.openGlassMic -->
```kotlin
commandManager.openGlassMic()
// … 録音が終わったら閉じる
commandManager.closeGlassMic()
```
<!-- /snippet -->

## 関連

- [closeGlassMic](close-glass-mic.md)
