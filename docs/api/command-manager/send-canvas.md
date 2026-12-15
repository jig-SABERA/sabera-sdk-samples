---
title: sendCanvas
parent: CommandManager
grandparent: API リファレンス
nav_order: 32
---

# CommandManager.sendCanvas

```kotlin
fun sendCanvas(elements: List<CommandManager.CanvasElement>)
```

## 概要

自由配置キャンバスを開き、既存の要素をすべて消してから `elements` を配置します。キャンバスは 576 × 360 ピクセルで、座標の原点は左上です。端からはみ出す矩形は切り取られ、キャンバスの外の要素は描かれません。テキストは矩形内で左揃えに折り返し、はみ出した分は表示しません。

1パケットで送るため、テキストの合計は190バイト程度に収めてください。収まらなければ `sendCanvasElements()` で1要素ずつ追加できます。ファームウェア 1.2.0 以上が必要です。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `elements` | `List<CommandManager.CanvasElement>` | 配置する要素。id は 0..7 の8個まで |

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.sendCanvas -->
```kotlin
// 今ある要素は消えて、渡した要素だけが 576×360 のキャンバスに並ぶ
commandManager.sendCanvas(
    listOf(
        CommandManager.CanvasElement(id = 0, x = 16, y = 8, width = 240, height = 40, text = "上"),
        CommandManager.CanvasElement(id = 1, x = 16, y = 300, width = 240, height = 40, text = "下"),
    ),
)
```
<!-- /snippet -->

## 関連

- [sendCanvasElements](send-canvas-elements.md)
- [clearCanvas](clear-canvas.md)
- [closeCanvas](close-canvas.md)
