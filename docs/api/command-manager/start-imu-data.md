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

グラスからアプリへの 6DoF データの送信を始めます。データは `imuData` で受け取れます。

{: .note }
> 切断するとグラスは送信を止めます。再接続後も受け取るには、もう一度呼んでください。[対応ファームウェア](../../pages/index.md#対応ファームウェア)を参照してください。

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.startImuData -->
<!-- WIP -->
<!-- /snippet -->

## 関連

- [imuData](imu-data.md)
- [stopImuData](stop-imu-data.md)
