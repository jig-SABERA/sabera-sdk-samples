---
title: ナビ
parent: ページごとの使い方
nav_order: 8
---

# ナビ

次の曲がり角、距離、到着時刻、地図を表示します。経路はアプリで計算し、表示する情報をグラスに送ります。

## 開いて送る

`enterNavigationPage()` で画面を開き、`sendNaviLanguage()` で言語を決めます。`sendNaviStatus()` で状態を送ってから `sendNavi()` で案内を送ります。

<!-- snippet: pages.navigation -->
```kotlin
commandManager.enterNavigationPage()
commandManager.sendNaviLanguage("JPN")
commandManager.sendNaviStatus(CommandManager.NaviStatus.START)
commandManager.sendNavi(
    maneuverIcon = CommandManager.ManeuverIcon.TURN_LEFT,
    instructionText = "交差点を左折",
    distanceText = "300m",
    estimatedArrivalText = "12:34",
    timeAndDistanceText = "10分 / 1.2km",
    bitmapWidth = 128,
    bitmapHeight = 128,
    grayscale = map,
)
// 方位のドリフト補正。案内中は数秒おきに送る
commandManager.sendNaviCourse(courseDegrees)
// 着いたら到着画面に切り替える
commandManager.sendNaviStatus(CommandManager.NaviStatus.ARRIVED)
```
<!-- /snippet -->

| status | 画面 |
|---|---|
| `READY` | 案内前の待機 |
| `START` | 案内中。`sendNavi()` の内容が出るのはこの状態のときだけ |
| `ARRIVED` | 到着 |

`sendNavi()` の地図は省略できます。地図を渡す場合は、`bitmapWidth` と `bitmapHeight` も指定します。幅、高さともに255が上限です。全体ルートなど大きな画像は `sendNaviLargeImage()` で送ります。グラスは全体ルートと [キャンバス](canvas.md) の画像に同じバッファを使います。

言語コードは `"JPN"` や `"ENG"` などの3文字です。到着時刻などのラベルが切り替わります。画面や表示状態は変わりません。

## 方位を送り続ける

グラスは磁力計を持たないため、案内中は数秒おきに `sendNaviCourse()` でスマートフォンの GPS 進行方向を送ってください。グラスは受け取った値を使ってジャイロのずれを補正します。北を0度として時計回りで、0度以上360度未満の値を指定します。

## やめる

`enterHomePage()` で画面を閉じます。

## 関連 API

- `enterNavigationPage()`
- `sendNaviLanguage(languageCode: String)`
- `sendNaviStatus(status: CommandManager.NaviStatus)`
- `sendNavi(maneuverIcon: CommandManager.ManeuverIcon, instructionText: String, distanceText: String, estimatedArrivalText: String, timeAndDistanceText: String, bitmapWidth: Int?, bitmapHeight: Int?, grayscale: ByteArray?)`
- `sendNaviLargeImage(width: Int, height: Int, grayscale: ByteArray)`
- `sendNaviCourse(courseDegrees: Double)`
