---
title: stopImuData
parent: CommandManager
grandparent: API リファレンス
nav_order: 64
---

# CommandManager.stopImuData

```kotlin
fun stopImuData()
```

## 概要

6DoF のデータ送信を止めます。

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.stopImuData -->
```kotlin
commandManager.stopImuData()
```
<!-- /snippet -->

## 関連

- [imuData](imu-data.md)
- [startImuData](start-imu-data.md)
