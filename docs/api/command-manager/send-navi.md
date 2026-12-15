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
| `bitmapWidth` | `Int?` | 小型地図の幅（ピクセル） |
| `bitmapHeight` | `Int?` | 小型地図の高さ（ピクセル） |
| `grayscale` | `ByteArray?` | 小型地図の画素データ。形式は `sendImage()` と同じです。<br>地図を付ける場合は、幅と高さに正の値を指定してください。いずれかの寸法が未指定か255ピクセルを超える場合、または画素データが `bitmapWidth * bitmapHeight` バイト未満の場合、SDK は送信を拒否します。<br>地図を付けない場合は、両寸法と画素データを省略できます。`grayscale` が `null` なら、SDK は寸法を渡されても送信データに含めません。 |

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.sendNavi -->
```kotlin
commandManager.sendNavi(
    maneuverIcon = CommandManager.ManeuverIcon.TURN_RIGHT,
    instructionText = "次の交差点を右折",
    distanceText = "200m",
    estimatedArrivalText = "12:34",
    timeAndDistanceText = "10分 / 1.2km",
)
```
<!-- /snippet -->

## 関連

- [enterNavigationPage](enter-navigation-page.md)
- [sendNaviStatus](send-navi-status.md)
- [sendNaviLargeImage](send-navi-large-image.md)
