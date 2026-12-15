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

案内に添える地図の寸法とデータ形式は [`sendNavi()` の引数](../api/command-manager/send-navi.md#引数)を参照してください。全体ルートなどの大きな地図には `sendNaviLargeImage()` を使ってください。[キャンバスの制限](canvas.md#制限)も参照してください。

## 方位を送り続ける

グラスは磁力計を持たないため、案内中は数秒おきに `sendNaviCourse()` でスマートフォンの GPS 進行方向を送ってください。グラスは受け取った値を使ってジャイロのずれを補正します。方位の指定方法は `sendNaviCourse()` の引数を参照してください。

## やめる

`enterHomePage()` で画面を閉じます。

## 関連 API

- `enterNavigationPage()`
- `sendNaviLanguage()`
- `sendNaviStatus()`
- `sendNavi()`
- `sendNaviLargeImage()`
- `sendNaviCourse()`
