---
title: closeGlassMic
parent: CommandManager
grandparent: API リファレンス
nav_order: 20
---

# CommandManager.closeGlassMic

```kotlin
fun closeGlassMic()
```

## 概要

グラスのマイクを閉じます。`openGlassMic()` で開いたマイクは録音を続けるため、画面を離れるときにこのメソッドを呼んでください。

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.closeGlassMic -->
```kotlin
// 画面を離れるときに必ず閉じる。閉じ忘れるとグラスは録音を続ける
commandManager.closeGlassMic()
```
<!-- /snippet -->

## 関連

- [openGlassMic](open-glass-mic.md)
