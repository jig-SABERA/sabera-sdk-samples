---
title: requestSystemStatus
parent: CommandManager
grandparent: API リファレンス
nav_order: 67
---

# CommandManager.requestSystemStatus

```kotlin
fun requestSystemStatus()
```

## 概要

グラスにバッテリー残量、装着状態、充電状態の通知を要求します。接続後に SDK が一度要求します。残量は `batteryLevel`、充電状態は `charging` に反映します。装着状態は `parseResponse()` で受け取れます。

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.requestSystemStatus -->
```kotlin
commandManager.requestSystemStatus()
```
<!-- /snippet -->

## 関連

- [batteryLevel](battery-level.md)
- [charging](charging.md)
- [parseResponse](parse-response.md)
