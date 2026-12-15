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

iOS のシステム画面でグラスのアクセサリ登録を削除します。

## 戻り値

`Boolean`。アクセサリ登録が解除された場合や、すでに登録がない場合は `true` です。キャンセル、失敗、Android では `false` を返します。

## 使用例

アプリの接続設定から OS のアクセサリ登録を削除するときに `showDisconnectSheetIOS()` を呼びます。

<!-- snippet: GlassManager.showDisconnectSheetIOS -->
<!-- /snippet -->
