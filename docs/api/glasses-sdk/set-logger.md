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

アプリのログ機能に SDK のログを取り込み、接続やコマンド送信を調べるときに使います。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `sink` | `(String, String) -> Unit` | ログのタグとメッセージを順に受け取る処理。設定しない場合、ログは出力しません。 |

## 戻り値

`Unit`

## 使用例

<!-- snippet: GlassesSDK.setLogger -->
```kotlin
GlassesSDK.setLogger { tag, message -> Log.d(tag, message) }
```
<!-- /snippet -->
