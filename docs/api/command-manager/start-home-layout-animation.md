---
title: startHomeLayoutAnimation
parent: CommandManager
grandparent: API リファレンス
nav_order: 79
---

# CommandManager.startHomeLayoutAnimation

```kotlin
fun startHomeLayoutAnimation(x: Int, y: Int, width: Int, height: Int, intervalMs: Int)
```

## 概要

ホーム画面でアニメーションを再生する位置、寸法、間隔を指定する。

{: .note }
> 再生用のバッファを他の画面と共用するため、ホームを離れる前に停止する。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `x` | `Int` | <!-- WIP --> |
| `y` | `Int` | <!-- WIP --> |
| `width` | `Int` | <!-- WIP --> |
| `height` | `Int` | <!-- WIP --> |
| `intervalMs` | `Int` | フレームの表示時間 |

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.startHomeLayoutAnimation -->
<!-- WIP -->
<!-- /snippet -->

## 関連

- [sendHomeLayoutAnimationFrame](send-home-layout-animation-frame.md)
- [stopHomeLayoutAnimation](stop-home-layout-animation.md)
