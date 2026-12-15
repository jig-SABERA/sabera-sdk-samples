---
title: showBleDeviceSelectionDialog
parent: SdkActivityHost
grandparent: API リファレンス
nav_order: 1
---

# SdkActivityHost.showBleDeviceSelectionDialog

```kotlin
var showBleDeviceSelectionDialog: ((Context, (String?) -> Unit) -> Unit)?
```

## 概要

Android で SDK からデバイス選択画面を開くときに、アプリの `Activity` に処理を任せるためのプロパティです。アプリ側で画面を起動し、選択されたデバイス ID をコールバックに渡します。キャンセルなどで選択できなかった場合は `null` を渡してください。保持している `Activity` を破棄するときは、このプロパティを `null` に戻します。

## 戻り値

Android の `Context` と選択結果のコールバックを受け取る関数です。初期値は `null` です。

## 使用例

<!-- snippet: SdkActivityHost.showBleDeviceSelectionDialog -->
```kotlin
SdkActivityHost.showBleDeviceSelectionDialog = { _: Context, callback: (String?) -> Unit ->
    selector.showDialog(scope = scope, singleTarget = false, callback = callback)
}
```
<!-- /snippet -->
