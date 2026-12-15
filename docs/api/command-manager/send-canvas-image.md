---
title: sendCanvasImage
parent: CommandManager
grandparent: API リファレンス
nav_order: 34
---

# CommandManager.sendCanvasImage

```kotlin
fun sendCanvasImage(id: Int, x: Int, y: Int, width: Int, height: Int, grayscale: ByteArray)
```

## 概要

自由配置キャンバスに画像を置きます。

対応ファームウェアと画像の制限は[自由配置キャンバスの使い方](../../pages/canvas.md)を参照してください。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `id` | `Int` | 画像の識別子。同じ ID の画像は座標ごと差し替わる |
| `x` | `Int` | 画像の左上の x 座標 |
| `y` | `Int` | 画像の左上の y 座標 |
| `width` | `Int` | 画像の幅 |
| `height` | `Int` | 画像の高さ |
| `grayscale` | `ByteArray` | `sendImage()` と同じ形式のグレースケール。長さは `width * height` 以上 |

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.sendCanvasImage -->
```kotlin
// grayscale は1画素1バイト・左上から行優先。3bitへの量子化とRLE圧縮はSDKが行う
commandManager.sendCanvasImage(id = 0, x = 16, y = 84, width = 192, height = 192, grayscale = left)
// 別の id なら並べて置ける。続けて呼んでもSDKが送信を直列化する
commandManager.sendCanvasImage(id = 1, x = 368, y = 84, width = 192, height = 192, grayscale = right)
// テキストは画像の手前に描かれるので、キャプションを重ねられる
commandManager.sendCanvasElements(
    listOf(
        CommandManager.CanvasElement(id = 0, x = 16, y = 300, width = 192, height = 40, text = "左"),
    ),
)
```
<!-- /snippet -->

## 関連

- [removeCanvasImage](remove-canvas-image.md)
- [sendCanvas](send-canvas.md)
- [clearCanvas](clear-canvas.md)
