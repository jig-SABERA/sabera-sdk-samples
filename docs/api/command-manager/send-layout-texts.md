---
title: sendLayoutTexts
parent: CommandManager
grandparent: API リファレンス
nav_order: 30
---

# CommandManager.sendLayoutTexts

```kotlin
fun sendLayoutTexts(texts: Map<Int, String>)
```

## 概要

分割レイアウトの一部を更新します。

対応ファームウェアと更新時の動作は[分割レイアウトの使い方](../../pages/layout.md)を参照してください。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `texts` | `Map<Int, String>` | 領域番号ごとの表示テキスト。空文字でその領域を消す |

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.sendLayoutTexts -->
```kotlin
// 分割は変えず、右側だけ差し替える
commandManager.sendLayoutTexts(mapOf(1 to "書き換え"))
```
<!-- /snippet -->

## 関連

- [sendLayout](send-layout.md)
- [closeLayout](close-layout.md)
