---
title: sendNavi
parent: CommandManager
grandparent: API リファレンス
nav_order: 56
---

# CommandManager.sendNavi

```kotlin
fun sendNavi(
    maneuverIcon: CommandManager.ManeuverIcon,
    instructionText: String,
    distanceText: String,
    estimatedArrivalText: String,
    timeAndDistanceText: String,
    bitmapWidth: Int? = null,
    bitmapHeight: Int? = null,
    grayscale: ByteArray? = null,
)
```

## 概要

次の曲がり角など、現在の案内を更新します。

案内を表示する条件は[ナビを開いて送る手順](../../pages/navigation.md#開いて送る)を参照してください。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `maneuverIcon` | `CommandManager.ManeuverIcon` | 次のポイントの進行方向アイコン。`TURN_LEFT` / `STRAIGHT` など |
| `instructionText` | `String` | 次のポイントでの指示。「○○を右折」など |
| `distanceText` | `String` | 次のポイントまでの距離。「300m」など |
| `estimatedArrivalText` | `String` | 予想到着時刻 |
| `timeAndDistanceText` | `String` | 画面左下に出す残り時間と距離 |
| `bitmapWidth` | `Int?` | 地図画像の幅。255まで。`grayscale` があるときは必須 |
| `bitmapHeight` | `Int?` | 地図画像の高さ。255まで。`grayscale` があるときは必須 |
| `grayscale` | `ByteArray?` | 地図画像。形式は `sendImage()` と同じ。長さは `bitmapWidth * bitmapHeight` 以上 |

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.sendNavi -->
<!-- WIP -->
<!-- /snippet -->

## 関連

- [enterNavigationPage](enter-navigation-page.md)
- [sendNaviStatus](send-navi-status.md)
- [sendNaviLargeImage](send-navi-large-image.md)
