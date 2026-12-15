---
title: sendSetting
parent: CommandManager
grandparent: API リファレンス
nav_order: 61
---

# CommandManager.sendSetting

```kotlin
fun sendSetting(name: String, value: Int)
fun sendSetting(name: String, value: Boolean)
fun sendSetting(name: String, value: String)
fun sendSetting(name: String, value: ByteArray)
```

## 概要

グラスの設定値を書き換えます。グラスへ送る型が異なるため、文字列用とバイト列用でオーバーロードが分かれています。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `name` | `String` | 設定キー。`CommandManager.SettingKey` の定数を使う |
| `value` | `Int / Boolean / String / ByteArray` | 設定値 |

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.sendSetting -->
<!-- WIP -->
<!-- /snippet -->

## 関連

- [requestSettingSync](request-setting-sync.md)
