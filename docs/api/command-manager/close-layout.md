---
title: closeLayout
parent: CommandManager
grandparent: API リファレンス
nav_order: 31
---

# CommandManager.closeLayout

```kotlin
fun closeLayout()
```

## 概要

分割レイアウトを閉じてホーム画面などに戻り、表示していたテキストを消します。リモコンで戻ったり、ホーム画面へ移動したりしたときも閉じます。

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.closeLayout -->
```kotlin
commandManager.closeLayout()
```
<!-- /snippet -->

## 関連

- [sendLayout](send-layout.md)
