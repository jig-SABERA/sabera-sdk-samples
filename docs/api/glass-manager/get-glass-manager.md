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

アプリからグラスの接続を管理するときに使います。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `context` | `PlatformContext` | Android ではアプリまたは Activity の `Context`。iOS では `PlatformContext` のサブクラスのインスタンス |

## 戻り値

`GlassManager`。Android、iOS ともに、同じアプリの実行中は同じインスタンスを返します。

## 使用例

<!-- snippet: getGlassManager -->
```kotlin
val manager = getGlassManager(context)
```
<!-- /snippet -->
