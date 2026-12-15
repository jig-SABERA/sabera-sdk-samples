---
title: startImuData
parent: CommandManager
grandparent: API リファレンス
nav_order: 63
---

# CommandManager.startImuData

```kotlin
fun startImuData()
```

## 概要

6DoF のデータ送信を開始します。値は `imuData` で受け取れます。ファームウェアの `FEATURE_VERSION` 1.2.0 以上が必要です。切断するとグラスが送信を止めるため、再接続後も受け取るには、改めて呼んでください。

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.startImuData -->
<!-- WIP -->
<!-- /snippet -->

## 関連

- [imuData](imu-data.md)
- [stopImuData](stop-imu-data.md)
