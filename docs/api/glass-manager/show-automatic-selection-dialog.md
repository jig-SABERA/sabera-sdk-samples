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

OS のデバイス選択画面を開き、選ばれたグラスのクライアントを返します。選ばれなかった場合は `null` を返します。
Android では、`SdkActivityHost.showBleDeviceSelectionDialog` に設定した処理に選択を任せます。サンプルで使う
`BleDeviceSelector` は選択後に接続と登録まで行います。iOS では SDK が接続を始めます。接続完了は `connectedDevice` で確認できます。

1.1.2 以降では、iOS で接続を始める直前に行う処理を `beforeConnect` に指定できます。
登録済みのアクセサリに接続するときも、この処理を呼びます。`false` を返すと接続を中止し、`null` を返します。
Android では `beforeConnect` を呼びません。どちらの OS でも `context` だけで呼べます。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `context` | `PlatformContext` | Android は Activity。iOS は `PlatformContext` のサブクラスのインスタンス |
| `beforeConnect` | `suspend () -> Boolean` | iOS の接続開始前の確認。true で続行、false で中止 |

## 戻り値

`GlassClient?`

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
