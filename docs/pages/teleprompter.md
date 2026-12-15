---
title: テレプロンプター
parent: ページごとの使い方
nav_order: 1
---

# テレプロンプター

原稿をグラスに表示し、読み上げに合わせてスクロールできます。

## 開く

`enterTeleprompterPage()` で画面を開いてから原稿を送ってください。

## 原稿を出す

全文を渡すときは `sendTeleprompterContent()` を使います。200バイトを超える分は SDK が分割して送ります。`percent` を指定すると、スクロールバーの位置も送れます。

<!-- snippet: pages.teleprompter -->
```kotlin
commandManager.enterTeleprompterPage()
commandManager.sendTeleprompterStatus(
    status = CommandManager.TeleprompterStatus.READY,
    mode = CommandManager.TeleprompterMode.TELEPROMPT,
)
commandManager.sendTeleprompterContent("読み上げる原稿", percent = 0)
```
<!-- /snippet -->

`sendTeleprompterStatus()` は再生状態と表示モードをまとめて送ります。別のパケットに分けると動作が安定しないため、片方だけ変えるときも両方を渡してください。

| status | 意味 |
|---|---|
| `READY` | 再生前 |
| `STARTED` | 再生中 |
| `PAUSED` | 一時停止 |

| mode | 意味 |
|---|---|
| `TELEPROMPT` | 原稿の読み上げ |
| `TRANSCRIPT` | 文字起こし |
| `TRANSLATION` | 翻訳 |

## 読み上げに合わせて流す

文字起こしのように1行ずつ決まる内容は、`sendTeleprompterLine()` で追記できます。`percent` でスクロールバーを進め、`scrollUp = true` にすると1行上へ戻ります。

経過時間は `sendTeleprompterTime()` に `mm:ss` の5文字で渡します。短い場合は先頭を0で埋め、長い場合は余りを切り捨てます。

<!-- snippet: pages.teleprompter-play -->
```kotlin
commandManager.sendTeleprompterStatus(
    status = CommandManager.TeleprompterStatus.STARTED,
    mode = CommandManager.TeleprompterMode.TELEPROMPT,
)
lines.forEachIndexed { index, line ->
    // 全文を送り直さず、読み上げた分だけ流す
    commandManager.sendTeleprompterLine(
        text = line,
        percent = (index + 1) * 100 / lines.size,
    )
    commandManager.sendTeleprompterTime("00:%02d".format(index))
}
commandManager.clearInscriptionText()
```
<!-- /snippet -->

## 消す・やめる

`clearInscriptionText()` で表示中のテキストを消します。翻訳の画面とグラス上のバッファを共有するため、どちらの画面でも同じコマンドを使います。

画面を離れるときは `enterHomePage()` を呼びます。

## 関連 API

- `enterTeleprompterPage()`
- `sendTeleprompterContent(content: String, percent: Int)`
- `sendTeleprompterLine(text: String, percent: Int, scrollUp: Boolean)`
- `sendTeleprompterStatus(status: CommandManager.TeleprompterStatus, mode: CommandManager.TeleprompterMode)`
- `sendTeleprompterTime(time: String)`
- `clearInscriptionText()`
