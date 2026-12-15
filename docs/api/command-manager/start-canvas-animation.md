---
title: startCanvasAnimation
parent: CommandManager
grandparent: API リファレンス
nav_order: 38
---

# CommandManager.startCanvasAnimation

```kotlin
fun startCanvasAnimation(x: Int, y: Int, width: Int, height: Int, intervalMs: Int)
```

## 概要

自由配置キャンバスで動画を再生する準備をします。

対応ファームウェアと再生時の制限は[自由配置キャンバスの使い方](../../pages/canvas.md)を参照してください。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `x` | `Int` | コマの左上の x 座標 |
| `y` | `Int` | コマの左上の y 座標 |
| `width` | `Int` | 1コマの幅 |
| `height` | `Int` | 1コマの高さ |
| `intervalMs` | `Int` | 1コマの表示時間[ms] |

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.startCanvasAnimation -->
<!-- WIP -->
<!-- /snippet -->

## 関連

- [sendCanvasAnimationFrame](send-canvas-animation-frame.md)
- [stopCanvasAnimation](stop-canvas-animation.md)
- [sendCanvasImage](send-canvas-image.md)
