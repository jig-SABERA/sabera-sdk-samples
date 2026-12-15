---
title: sendHomeLayout
parent: CommandManager
grandparent: API リファレンス
nav_order: 71
---

# CommandManager.sendHomeLayout

```kotlin
fun sendHomeLayout(placements: List<PacketCommandUtils.HomeLayoutKey.Placement>)
```

## 概要

ホーム画面の要素の位置と表示状態を更新します。配置は再接続後も残ります。

{: .note }
> `requestHomeLayout()` への応答を確認してから、座標を 576 × 360 ピクセルの範囲内に指定してください。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `placements` | `List<PacketCommandUtils.HomeLayoutKey.Placement>` | 要素の位置と表示状態 |

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.sendHomeLayout -->
<!-- WIP -->
<!-- /snippet -->

## 関連

- [requestHomeLayout](request-home-layout.md)
- [resetHomeLayout](reset-home-layout.md)
