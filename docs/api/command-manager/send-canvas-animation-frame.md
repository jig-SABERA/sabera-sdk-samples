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

自由配置キャンバスで再生するフレームを送ります。

対応ファームウェアと再生の流れは[自由配置キャンバスの使い方](../../pages/canvas.md)を参照してください。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `width` | `Int` | 1コマの幅。startCanvasAnimation で宣言した値と揃える |
| `height` | `Int` | 1コマの高さ。startCanvasAnimation で宣言した値と揃える |
| `grayscale` | `ByteArray` | `sendImage()` と同じ形式のグレースケール。長さは `width * height` 以上 |

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.sendCanvasAnimationFrame -->
<!-- WIP -->
<!-- /snippet -->

## 関連

- [startCanvasAnimation](start-canvas-animation.md)
- [stopCanvasAnimation](stop-canvas-animation.md)
