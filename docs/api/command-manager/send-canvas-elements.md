---
title: sendCanvasElements
parent: CommandManager
grandparent: API リファレンス
nav_order: 33
---

# CommandManager.sendCanvasElements

```kotlin
fun sendCanvasElements(elements: List<CommandManager.CanvasElement>)
```

## 概要

自由配置キャンバスの一部を更新します。

対応ファームウェアと更新時の動作は[自由配置キャンバスの使い方](../../pages/canvas.md)を参照してください。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `elements` | `List<CommandManager.CanvasElement>` | 配置する要素。テキストが空の要素はその id を消す |

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.sendCanvasElements -->
```kotlin
// 他の要素は残したまま id 1 だけ差し替える。テキストを空にすると消える
commandManager.sendCanvasElements(
    listOf(
        CommandManager.CanvasElement(id = 1, x = 16, y = 300, width = 240, height = 40, text = "書き換え"),
    ),
)
```
<!-- /snippet -->

## 関連

- [sendCanvas](send-canvas.md)
- [clearCanvas](clear-canvas.md)
- [closeCanvas](close-canvas.md)
