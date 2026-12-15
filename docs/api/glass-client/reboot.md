---
title: reboot
parent: GlassClient
grandparent: API リファレンス
nav_order: 11
---

# GlassClient.reboot

```kotlin
suspend fun reboot()
```

## 概要

グラスの設定を保ったまま、接続中のグラスに再起動を指示します。

## 戻り値

`Unit`。グラスの再起動完了を待つ処理は含まれません。

## 使用例

<!-- snippet: GlassClient.reboot -->
```kotlin
client.reboot()
```
<!-- /snippet -->
