---
title: sendLayout
parent: CommandManager
grandparent: API リファレンス
nav_order: 29
---

# CommandManager.sendLayout

```kotlin
fun sendLayout(
    mode: CommandManager.LayoutMode,
    texts: Map<Int, String> = emptyMap(),
)
```

## 概要

分割レイアウトを開き、テキストを置き直します。

対応ファームウェア、領域番号、送信時の制限は[分割レイアウトの使い方](../../pages/layout.md)を参照してください。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `mode` | `CommandManager.LayoutMode` | `FULL` / `TOP_BOTTOM` / `LEFT_RIGHT` / `QUAD` |
| `texts` | `Map<Int, String>` | 領域番号ごとの表示テキスト |

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.sendLayout -->
```kotlin
// モードを送ると全領域がクリアされ、同じパケットのテキストが反映される
commandManager.sendLayout(
    mode = CommandManager.LayoutMode.LEFT_RIGHT,
    texts = mapOf(0 to "左", 1 to "右"),
)
```
<!-- /snippet -->

## 関連

- [sendLayoutTexts](send-layout-texts.md)
- [closeLayout](close-layout.md)
