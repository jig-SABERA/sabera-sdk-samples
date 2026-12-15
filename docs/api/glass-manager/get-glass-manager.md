---
title: getGlassManager
parent: GlassManager
grandparent: API リファレンス
nav_order: 1
---

# getGlassManager

```kotlin
fun getGlassManager(context: PlatformContext): GlassManager
```

## 概要

グラスの接続を管理する `GlassManager` を取得します。Android でも iOS でも、同じアプリの実行中は呼び出すたびに同じインスタンスを返します。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `context` | `PlatformContext` | Android ではアプリまたは Activity の `Context`。iOS では `PlatformContext` のサブクラスのインスタンス |

## 戻り値

接続を管理する `GlassManager` です。

## 使用例

<!-- snippet: getGlassManager -->
```kotlin
val manager = getGlassManager(context)
```
<!-- /snippet -->
