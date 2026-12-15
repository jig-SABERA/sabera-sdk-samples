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

開発中に Bluetooth パケットの内容など詳しいログを調べるときに使います。ログの出力先は `setLogger()` で登録します。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `isProd` | `Boolean` | 本番用の動作では `true`（既定値）、開発用の動作では `false` |

## 戻り値

`Unit`

## 使用例

<!-- snippet: GlassesSDK.setProd -->
```kotlin
GlassesSDK.setProd(true)
```
<!-- /snippet -->
