---
title: sendDebugPhoneName
parent: CommandManager
grandparent: API リファレンス
nav_order: 25
---

# CommandManager.sendDebugPhoneName

```kotlin
fun sendDebugPhoneName(phoneName: String)
```

## 概要

接続元のスマートフォンの名前をグラスに送ります。グラスのデバッグ画面で接続先を確認するときに使います。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `phoneName` | `String` | スマートフォンの Bluetooth 名 |

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.sendDebugPhoneName -->
```kotlin
commandManager.sendDebugPhoneName(phoneName)
```
<!-- /snippet -->
