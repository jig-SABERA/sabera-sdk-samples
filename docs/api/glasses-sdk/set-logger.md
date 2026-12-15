---
title: setLogger
parent: GlassesSDK
grandparent: API リファレンス
nav_order: 1
---

# GlassesSDK.setLogger

```kotlin
fun setLogger(sink: (tag: String, message: String) -> Unit)
```

## 概要

SDK と BLE 処理のログを受け取る処理を設定します。設定しない場合はログを出力しません。アプリのログ機能へ転送して、接続やコマンド送信を調べるときに使えます。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `sink` | `(String, String) -> Unit` | ログのタグとメッセージを順に受け取る処理 |

## 戻り値

`Unit`

## 使用例

<!-- snippet: GlassesSDK.setLogger -->
```kotlin
GlassesSDK.setLogger { tag, message -> Log.d(tag, message) }
```
<!-- /snippet -->
