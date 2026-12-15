---
title: sendText
parent: GlassClient
grandparent: API リファレンス
nav_order: 9
---

# GlassClient.sendText

```kotlin
suspend fun sendText(page: Byte, content: String)
```

## 概要

指定したコマンドの形式に合わせて文字列をパケットに分割し、グラスに送ります。表示する画面への切り替えは、対応する `CommandManager` の API で先に行ってください。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `page` | `Byte` | 文字列を送る Bluetooth コマンドの ID |
| `content` | `String` | グラスに送る文字列 |

## 戻り値

`Unit`

## 使用例

テレプロンプターに原稿を表示する場合など、画面に対応する API があるときは `sendTeleprompterContent()` のような `CommandManager` のメソッドを使うと、コマンド ID を指定せずに送れます。

<!-- snippet: GlassClient.sendText -->
<!-- /snippet -->
