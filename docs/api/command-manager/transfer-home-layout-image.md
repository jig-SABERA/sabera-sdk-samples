---
title: transferHomeLayoutImage
parent: CommandManager
grandparent: API リファレンス
nav_order: 75
---

# CommandManager.transferHomeLayoutImage

```kotlin
suspend fun transferHomeLayoutImage(id: Int, x: Int, y: Int, width: Int, height: Int, grayscale: ByteArray): Boolean
```

## 概要

ホーム画面への画像転送で、すべての BLE 書き込みの完了を待つときに使います。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `id` | `Int` | <!-- WIP --> |
| `x` | `Int` | <!-- WIP --> |
| `y` | `Int` | <!-- WIP --> |
| `width` | `Int` | <!-- WIP --> |
| `height` | `Int` | <!-- WIP --> |
| `grayscale` | `ByteArray` | <!-- WIP --> |

## 戻り値

`Boolean`。画像の全チャンクを書き込めた場合は `true` です。

## 使用例

<!-- snippet: CommandManager.transferHomeLayoutImage -->
<!-- WIP -->
<!-- /snippet -->

## 関連

- [sendHomeLayoutImage](send-home-layout-image.md)
