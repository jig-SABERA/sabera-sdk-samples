---
title: 調整・デバッグ
parent: ページごとの使い方
nav_order: 9
---

# 調整・デバッグ

グラスのかけ心地を調整したり、動作を確かめたりするための画面です。

## ヘッドアップ角度調整

`enterGlassAngleAdjustmentPage()` で画面を開きます。顔を上げたときに画面を点灯する角度は、`sendWakeupTiltThreshold()` に度数で渡します。

<!-- snippet: pages.angle-adjustment -->
```kotlin
commandManager.enterGlassAngleAdjustmentPage()
commandManager.sendWakeupTiltThreshold(degrees = 20)
```
<!-- /snippet -->

## 画面位置調整

`sendAdjust()` は表示位置の目安になる画像を、開いている画面の上に重ねます。

<!-- snippet: pages.adjust -->
```kotlin
commandManager.sendAdjust(
    status = CommandManager.AdjustStatus.SHOW,
    imageType = CommandManager.AdjustImageType.HOME,
)
commandManager.sendAdjust(
    status = CommandManager.AdjustStatus.CLOSE,
    imageType = CommandManager.AdjustImageType.HOME,
)
```
<!-- /snippet -->

| imageType | 用途 |
|---|---|
| `HOME` | ホーム画面向けの位置合わせ |
| `NAVIGATE` | ナビ画面向け |
| `TELEPROMPT` | テレプロンプター向け |

## IMU・照度のデバッグ

`enterImuDebugPage()` でセンサーの生の値を表示できます。アプリで値を扱うときは `imuData` を購読してください。

## 関連 API

- `enterGlassAngleAdjustmentPage()`
- `sendWakeupTiltThreshold(degrees: Int)`
- `sendAdjust(status: CommandManager.AdjustStatus, imageType: CommandManager.AdjustImageType)`
- `enterImuDebugPage()`
