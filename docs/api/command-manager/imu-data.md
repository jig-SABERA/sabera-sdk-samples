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

`startImuData()` を呼ぶと、6DoF のセンサー値を受け取れます。1サンプルには、加速度（mg）、角速度（dps）、ピッチとヨー（度）、AR 起動からの経過時間（ms）が含まれます。並べ替えや間隔の計算には、AR 起動からの経過時間を使ってください。グラスは送信キューが詰まるとサンプルを捨てるため、指定した周期どおりに届かないことがあります。

## 戻り値

`SharedFlow<CommandManager.ImuData>`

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
