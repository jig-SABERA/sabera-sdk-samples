---
title: showDisconnectSheetIOS
parent: GlassManager
grandparent: API リファレンス
nav_order: 17
---

# GlassManager.showDisconnectSheetIOS

```kotlin
suspend fun showDisconnectSheetIOS(): Boolean
```

## 概要

iOS のアクセサリ登録を削除する画面を開き、操作結果が返るまで待ちます。Android では画面を表示しません。

## 戻り値

`Boolean`。アクセサリ登録が解除された場合や、すでに登録がない場合は `true` です。キャンセル、失敗、Android では `false` を返します。

## 使用例

アプリの接続設定から OS のアクセサリ登録を削除するときに `showDisconnectSheetIOS()` を呼びます。

<!-- snippet: GlassManager.showDisconnectSheetIOS -->
<!-- /snippet -->
