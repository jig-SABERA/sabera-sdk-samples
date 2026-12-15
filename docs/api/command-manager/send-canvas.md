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

自由配置キャンバスを開き、画像とテキストを消して新しいテキストを配置します。

対応ファームウェアと座標・送信の制限は[自由配置キャンバスの使い方](../../pages/canvas.md)を参照してください。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `elements` | `List<CommandManager.CanvasElement>` | 配置するテキスト要素 |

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
