---
title: sendHomeLayoutAnimationFrame
parent: CommandManager
grandparent: API リファレンス
nav_order: 80
---

# CommandManager.sendHomeLayoutAnimationFrame

```kotlin
suspend fun sendHomeLayoutAnimationFrame(width: Int, height: Int, grayscale: ByteArray, intervalMs: Int, maxBusyRetries: Int = CommandManager.DEFAULT_HOME_LAYOUT_BUSY_RETRIES): CommandManager.HomeLayoutFrameResult
```

## 概要

ホーム画面で再生するアニメーションのフレームを送ります。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `width` | `Int` | <!-- WIP --> |
| `height` | `Int` | <!-- WIP --> |
| `grayscale` | `ByteArray` | <!-- WIP --> |
| `intervalMs` | `Int` | `BUSY` を受け取ってから再送するまでの時間（ミリ秒） |
| `maxBusyRetries` | `Int` | `BUSY` が続いた場合の再送回数の上限 |

## 戻り値

`CommandManager.HomeLayoutFrameResult`。グラスが `BUSY` を返した場合は指定の間隔で再送し、再送回数の上限に達した場合は `BUSY` を返します。

## 使用例

<!-- snippet: CommandManager.sendHomeLayoutAnimationFrame -->
<!-- WIP -->
<!-- /snippet -->

## 関連

- [startHomeLayoutAnimation](start-home-layout-animation.md)
- [stopHomeLayoutAnimation](stop-home-layout-animation.md)
