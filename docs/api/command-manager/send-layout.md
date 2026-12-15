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

分割レイアウトを開き、分割モードと初期テキストを送ります。分割モードを送ると全領域のテキストが消え、`texts` が反映されます。`TOP_BOTTOM` では 0 が上、1 が下です。`QUAD` では 0 が左上、1 が右上、2 が左下、3 が右下です。テキストを渡さない領域は空のままです。テキストは領域内で折り返し、はみ出した分は表示しません。1パケットで送るため、テキストの合計は190バイト程度に収めてください。ファームウェア 1.2.0 以上が必要です。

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
