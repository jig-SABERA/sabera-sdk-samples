---
title: micAudio
parent: CommandManager
grandparent: API リファレンス
nav_order: 5
---

# CommandManager.micAudio

```kotlin
val micAudio: SharedFlow<ByteArray>
```

## 概要

グラスの音声を、アプリで録音や音声認識に使える形式で受け取ります。配信は `startMicStreaming()` で始めます。

## 音声認識に渡すとき

外部の文字起こしサービスに送るときは、受け付ける形式に合わせて変換します。

| 送り先 | 必要な変換 |
|---|---|
| ファイルを受け取る文字起こし API | サンプルレートを記した44バイトの WAV ヘッダーを付けてファイルにします。サンプルレートの変換は不要です。 |
| 24kHz を要求するリアルタイム API | 16kHz から 24kHz へリサンプルしてから送る。そのまま送ると速度とピッチがずれる |

## 戻り値

`SharedFlow<ByteArray>`。PCM16（リトルエンディアン、16 kHz、モノラル）を返します。Ogg Opus と record stream の判別とデコードは SDK が行い、音量を3倍にして渡します。購読が追いつかない場合は、古いデータから捨てます。録音として残すときは受け取り側でバッファしてください。

{: .note }
> 1チャンクは640バイト（20 ms 分）です。毎秒32,000バイトに満たないときは、BLE でデータを取りこぼしていないか確認してください。

## 使用例

<!-- snippet: CommandManager.micAudio -->
```kotlin
scope.launch {
    commandManager.micAudio.collect { pcm ->
        // PCM16 リトルエンディアン、16kHz モノラル
        Log.d("sample", "${pcm.size} bytes")
    }
}
commandManager.startMicStreaming()
```
<!-- /snippet -->

## 関連

- [startMicStreaming](start-mic-streaming.md)
- [stopMicStreaming](stop-mic-streaming.md)
- [micStreaming](mic-streaming.md)
