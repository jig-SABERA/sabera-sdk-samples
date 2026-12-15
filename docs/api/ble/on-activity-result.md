---
title: BleDeviceSelector.onActivityResult
parent: BLE (Android)
grandparent: API リファレンス
nav_order: 3
---

# BleDeviceSelector.onActivityResult

```kotlin
fun onActivityResult(requestCode: Int, resultCode: Int, data: Intent?, scope: CoroutineScope): Boolean
```

## 概要

`BleDeviceSelector.showDialog()` が開いたデバイス選択画面の結果を処理します。選択されたグラスへの接続と登録の処理を進め、`showDialog()` に渡したコールバックにデバイス ID を返します。選択がキャンセルされた場合や結果からデバイスを取得できない場合は `null` を渡します。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `requestCode` | `Int` | `Activity.onActivityResult()` が受け取ったリクエストコード |
| `resultCode` | `Int` | 画面の結果コード |
| `data` | `Intent?` | 選択結果の `Intent`。結果がなければ `null` |
| `scope` | `CoroutineScope` | 結果を処理するコルーチンのスコープ |

## 戻り値

`Boolean`。デバイス選択用のリクエストコードを処理対象として受け付けた場合は `true`、それ以外は `false` です。選択や接続の成否は、コールバックと接続状態で確認します。

## 使用例

<!-- snippet: BleDeviceSelector.onActivityResult -->
```kotlin
if (selector.onActivityResult(requestCode, resultCode, data, scope)) {
    // SDK が処理した。Activity 側の処理は不要
    return true
}
```
<!-- /snippet -->

## 関連

- [BleDeviceSelector.showDialog](show-dialog.md)
