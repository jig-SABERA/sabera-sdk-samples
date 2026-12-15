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

ホーム画面にアニメーションのフレームを送り、グラスでの受け取り結果を返します。

{: .note }
> グラスが `BUSY` を返す間は、指定した間隔を空けて再送します。上限に達すると `BUSY` を返します。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `width` | `Int` | <!-- WIP --> |
| `height` | `Int` | <!-- WIP --> |
| `grayscale` | `ByteArray` | <!-- WIP --> |
| `intervalMs` | `Int` | <!-- WIP --> |
| `maxBusyRetries` | `Int` | <!-- WIP --> |

## 戻り値

`CommandManager.HomeLayoutFrameResult`

## 使用例

<!-- snippet: CommandManager.sendHomeLayoutAnimationFrame -->
<!-- WIP -->
<!-- /snippet -->

## 関連

- [startHomeLayoutAnimation](start-home-layout-animation.md)
- [stopHomeLayoutAnimation](stop-home-layout-animation.md)
