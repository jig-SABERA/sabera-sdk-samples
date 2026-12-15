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

キャンバスで動画を再生する寸法と間隔を指定します。グラスは画像バッファをフレーム単位のリングバッファに切り替えます。`sendCanvasImage()` で配置した画像はこの時点で消えます。テキストは残ります。

バッファを再利用するため、動画の長さに上限はありません。フレームが2枚たまると再生を始めます。次のフレームが間に合わなければ、直前のフレームを表示したまま待ちます。実際のフレームレートの上限は BLE の転送速度で決まります。ナビの全体ルート画像とバッファを共有しているため、ナビ表示中は使えません。ファームウェア 1.2.0 以上が必要です。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `x` | `Int` | コマの左上のx座標。x + width は 576 まで |
| `y` | `Int` | コマの左上のy座標。y + height は 360 まで |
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
