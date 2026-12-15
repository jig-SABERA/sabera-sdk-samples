---
title: createCommandManager
parent: GlassClient
grandparent: API リファレンス
nav_order: 5
---

# GlassClient.createCommandManager

```kotlin
fun createCommandManager(): CommandManager
```

## 概要

このグラスの画面を切り替えたり、コンテンツを送ったりするための `CommandManager` を取得します。同じクライアントで繰り返し呼ぶと同じインスタンスを返します。

## 戻り値

このクライアントに対応する `CommandManager` です。

## 使用例

<!-- snippet: GlassClient.createCommandManager -->
```kotlin
val commandManager = client.createCommandManager()
```
<!-- /snippet -->
