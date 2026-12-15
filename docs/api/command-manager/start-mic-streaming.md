---
title: startMicStreaming
parent: CommandManager
grandparent: API リファレンス
nav_order: 21
---

# CommandManager.startMicStreaming

```kotlin
fun startMicStreaming()
```

## 概要

グラスのマイクを開き、音声をデコードして `micAudio` に渡します。すでに配信している場合はマイクを開き直します。Opus をアプリで処理する場合は `openGlassMic()` と `GlassClient.addAudioDataEventListener` を使います。

止めるまでグラスのマイクは開いたままです。使い終わったら `stopMicStreaming()` を呼んでください。

{: .warning }
> iOS では製品 `SaberaIOS` をリンクし、起動時に `SaberaIOS.initialize(productImage:)` を呼んでください。音声デコーダもこの初期化で設定します。

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.startMicStreaming -->
<!-- WIP -->
<!-- /snippet -->

## 関連

- [micAudio](mic-audio.md)
- [stopMicStreaming](stop-mic-streaming.md)
