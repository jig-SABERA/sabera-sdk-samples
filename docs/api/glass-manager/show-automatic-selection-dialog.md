---
title: showAutomaticSelectionDialog
parent: GlassManager
grandparent: API リファレンス
nav_order: 7
---

# GlassManager.showAutomaticSelectionDialog

```kotlin
suspend fun showAutomaticSelectionDialog(context: PlatformContext): GlassClient?
suspend fun showAutomaticSelectionDialog(
    context: PlatformContext,
    beforeConnect: suspend () -> Boolean,
): GlassClient?
```

## 概要

OS のデバイス選択画面を使って、接続先のグラスを選びます。

Android では `SdkActivityHost.showBleDeviceSelectionDialog` に選択を任せます。サンプルの `BleDeviceSelector` は選択後の接続と登録も引き受けます。iOS では SDK が接続を始めます。接続完了は `connectedDevice` で確認してください。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `context` | `PlatformContext` | Android は Activity。iOS は `PlatformContext` のサブクラスのインスタンス |
| `beforeConnect` | `suspend () -> Boolean` | iOS で接続を始める直前に呼ぶ処理。登録済みのグラスへの接続時も呼びます。`true` で続行、`false` で中止します。Android では呼ばれません。どちらの OS でも省略できます。 |

## 戻り値

`GlassClient?`。選択されたグラスのクライアントです。選択されなかった場合や `beforeConnect` で接続を中止した場合は `null` です。

## 使用例

<!-- snippet: GlassManager.showAutomaticSelectionDialog -->
```kotlin
// 第1引数は Activity。Application Context を渡すとダイアログが出ない
val client = manager.showAutomaticSelectionDialog(activity)
```
<!-- /snippet -->

## 関連

- [connect](connect.md)
- [createClientFromDeviceID](create-client-from-device-id.md)
