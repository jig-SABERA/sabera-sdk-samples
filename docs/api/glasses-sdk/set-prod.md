---
title: setProd
parent: GlassesSDK
grandparent: API リファレンス
nav_order: 2
---

# GlassesSDK.setProd

```kotlin
fun setProd(isProd: Boolean)
```

## 概要

SDK に本番用の設定で動作するかを指定します。既定は本番用です。開発中にパケットの内容など詳しいログが必要なときは `false` を指定します。ログの出力先は `setLogger()` で登録します。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `isProd` | `Boolean` | 本番用の動作では `true`、開発用の動作では `false` |

## 戻り値

`Unit`

## 使用例

<!-- snippet: GlassesSDK.setProd -->
```kotlin
GlassesSDK.setProd(true)
```
<!-- /snippet -->
