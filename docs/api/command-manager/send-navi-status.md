---
title: sendNaviStatus
parent: CommandManager
grandparent: API リファレンス
nav_order: 53
---

# CommandManager.sendNaviStatus

```kotlin
fun sendNaviStatus(status: CommandManager.NaviStatus)
```

## 概要

ナビの状態を送ります。`sendNavi()` で送った案内は `START` のときだけ表示します。`READY` で案内前の待機画面、`ARRIVED` で到着画面に切り替わります。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `status` | `CommandManager.NaviStatus` | `READY` / `START` / `ARRIVED` |

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.sendNaviStatus -->
<!-- WIP -->
<!-- /snippet -->

## 関連

- [enterNavigationPage](enter-navigation-page.md)
- [sendNavi](send-navi.md)
