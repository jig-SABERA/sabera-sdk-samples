---
title: sendCanvasAnimationFrame
parent: CommandManager
grandparent: API リファレンス
nav_order: 39
---

# CommandManager.sendCanvasAnimationFrame

```kotlin
fun sendCanvasAnimationFrame(width: Int, height: Int, grayscale: ByteArray)
```

## 概要

`startCanvasAnimation()` で再生を準備してから、フレームを1枚送ります。データは1画素1バイトのグレースケールで、左上から行優先に並べます。輝度は 0〜255 のまま渡せます。SDK が 3 ビット（0〜7）への量子化、RLE 圧縮、分割を行い、呼び出した順に1枚ずつ送り切ります。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `width` | `Int` | 1コマの幅。startCanvasAnimation で宣言した値と揃える |
| `height` | `Int` | 1コマの高さ。startCanvasAnimation で宣言した値と揃える |
| `grayscale` | `ByteArray` | 1画素1バイトのグレースケール。長さは width * height 以上 |

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.sendCanvasAnimationFrame -->
<!-- WIP -->
<!-- /snippet -->

## 関連

- [startCanvasAnimation](start-canvas-animation.md)
- [stopCanvasAnimation](stop-canvas-animation.md)
