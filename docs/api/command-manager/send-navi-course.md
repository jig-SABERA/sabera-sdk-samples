---
title: sendNaviCourse
parent: CommandManager
grandparent: API リファレンス
nav_order: 54
---

# CommandManager.sendNaviCourse

```kotlin
fun sendNaviCourse(courseDegrees: Double)
```

## 概要

スマートフォンの GPS 進行方向で、ナビ中のグラスのジャイロのずれを補正します。

送信のタイミングは[ナビで方位を送り続ける手順](../../pages/navigation.md#方位を送り続ける)を参照してください。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `courseDegrees` | `Double` | 進行方向[度]。0以上360未満。北を0として時計回り |

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.sendNaviCourse -->
<!-- WIP -->
<!-- /snippet -->

## 関連

- [sendNaviStatus](send-navi-status.md)
