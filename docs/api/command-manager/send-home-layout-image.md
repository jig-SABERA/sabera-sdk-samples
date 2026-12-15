---
title: sendHomeLayoutImage
parent: CommandManager
grandparent: API リファレンス
nav_order: 74
---

# CommandManager.sendHomeLayoutImage

```kotlin
fun sendHomeLayoutImage(id: Int, x: Int, y: Int, width: Int, height: Int, grayscale: ByteArray)
```

## 概要

ホーム画面の要素の背面に画像を表示します。同じ ID の画像は置き換わります。

{: .note }
> 画像は再起動や BLE の再接続で消えます。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `id` | `Int` | 画像の ID。0〜7 |
| `x` | `Int` | <!-- WIP --> |
| `y` | `Int` | <!-- WIP --> |
| `width` | `Int` | <!-- WIP --> |
| `height` | `Int` | <!-- WIP --> |
| `grayscale` | `ByteArray` | 1 画素 1 バイトのグレースケール画像 |

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.sendHomeLayoutImage -->
<!-- WIP -->
<!-- /snippet -->

## 関連

- [transferHomeLayoutImage](transfer-home-layout-image.md)
- [removeHomeLayoutImage](remove-home-layout-image.md)
