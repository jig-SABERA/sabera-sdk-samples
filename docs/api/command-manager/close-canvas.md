---
title: closeCanvas
parent: CommandManager
grandparent: API リファレンス
nav_order: 37
---

# CommandManager.closeCanvas

```kotlin
fun closeCanvas()
```

## 概要

自由配置キャンバスを閉じてホーム画面などに戻り、表示していた要素を消します。リモコンで戻ったり、ホーム画面へ移動したりしたときも閉じます。

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.closeCanvas -->
```kotlin
commandManager.closeCanvas()
```
<!-- /snippet -->

## 関連

- [sendCanvas](send-canvas.md)
