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

スマートフォンの GPS で得た進行方向をグラスに送ります。グラスは磁力計を持たないため、この値を使ってジャイロのずれを補正します。案内中は数秒おきに送ってください。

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
