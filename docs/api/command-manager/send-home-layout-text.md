---
title: sendHomeLayoutText
parent: CommandManager
grandparent: API リファレンス
nav_order: 77
---

# CommandManager.sendHomeLayoutText

```kotlin
fun sendHomeLayoutText(id: Int, font: PacketCommandUtils.HomeLayoutKey.TextFont, x: Int, y: Int, width: Int, height: Int, text: String)
```

## 概要

ホーム画面の要素の前面に白文字を置く。テキストは指定した矩形内で折り返す。

{: .note }
> 本文を含めて約 190 バイトまで。テキストは再起動や BLE の再接続で消える。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `id` | `Int` | テキストの ID。0〜7 |
| `font` | `PacketCommandUtils.HomeLayoutKey.TextFont` | <!-- WIP --> |
| `x` | `Int` | <!-- WIP --> |
| `y` | `Int` | <!-- WIP --> |
| `width` | `Int` | <!-- WIP --> |
| `height` | `Int` | <!-- WIP --> |
| `text` | `String` | <!-- WIP --> |

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.sendHomeLayoutText -->
<!-- WIP -->
<!-- /snippet -->

## 関連

- [removeHomeLayoutText](remove-home-layout-text.md)
