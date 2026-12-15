---
title: BleDeviceSelector.showDialog
parent: BLE (Android)
grandparent: API リファレンス
nav_order: 2
---

# BleDeviceSelector.showDialog

```kotlin
fun showDialog(scope: CoroutineScope, singleTarget: Boolean, callback: (String?) -> Unit)
```

## 概要

Android の Companion Device Manager で接続先のグラスを選びます。

{: .note }
> `BleDeviceSelector` は `Activity` のコンテキストで作ります。選択画面から戻ったら、同じインスタンスの `BleDeviceSelector.onActivityResult()` に結果を渡してください。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `scope` | `CoroutineScope` | 画面を開く処理に使うコルーチンのスコープ |
| `singleTarget` | `Boolean` | 1台に絞る場合は `true`、候補から選ぶ場合は `false` |
| `callback` | `(String?) -> Unit` | 選択されたグラスの MAC アドレスを受け取る処理。キャンセルなどで選べなかった場合は `null` |

## 戻り値

`Unit`

## 使用例

<!-- snippet: BleDeviceSelector.showDialog -->
```kotlin
val selector = BleDeviceSelector(context)
selector.showDialog(scope = scope, singleTarget = false) { deviceId ->
    // 選ばれたデバイスの ID。キャンセルされた場合は null
    Log.d("sample", "selected: $deviceId")
}
```
<!-- /snippet -->

## 関連

- [BleDeviceSelector.onActivityResult](on-activity-result.md)
