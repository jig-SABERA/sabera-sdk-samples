---
title: imuData
parent: CommandManager
grandparent: API リファレンス
nav_order: 3
---

# CommandManager.imuData

```kotlin
val imuData: SharedFlow<CommandManager.ImuData>
```

## 概要

グラスの動きをアプリで扱うため、`startImuData()` で有効にした6DoFデータを購読できます。

## 戻り値

`SharedFlow<CommandManager.ImuData>`。各サンプルには加速度（mg）、角速度（dps）、ピッチとヨー（度）、AR 起動からの経過時間（ms）が入ります。間隔の計算や並べ替えには経過時間を使ってください。グラスの送信キューが詰まった場合にサンプルを捨てるため、指定の周期どおりに届かないことがあります。

## 使用例

<!-- snippet: CommandManager.imuData -->
```kotlin
scope.launch {
    commandManager.imuData.collect { data ->
        // 並べ替えや間隔の計算は受信時刻ではなく timestampMs を使う
        Log.d("sample", "${data.timestampMs}ms pitch=${data.pitchDegrees}")
    }
}
commandManager.startImuData()
```
<!-- /snippet -->

## 関連

- [startImuData](start-imu-data.md)
- [stopImuData](stop-imu-data.md)
