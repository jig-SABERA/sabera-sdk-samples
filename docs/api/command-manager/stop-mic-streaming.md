---
title: stopMicStreaming
parent: CommandManager
grandparent: API リファレンス
nav_order: 22
---

# CommandManager.stopMicStreaming

```kotlin
fun stopMicStreaming()
```

## 概要

マイクを閉じて `micAudio` の配信を止め、デコーダを解放します。

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.stopMicStreaming -->
```kotlin
commandManager.stopMicStreaming()
```
<!-- /snippet -->

## 関連

- [micAudio](mic-audio.md)
- [startMicStreaming](start-mic-streaming.md)
