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

ナビ画面を待機、案内中、到着の各状態に切り替えます。

各状態での表示は[ナビを開いて送る手順](../../pages/navigation.md#開いて送る)を参照してください。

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
