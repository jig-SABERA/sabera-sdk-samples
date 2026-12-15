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

iOS で、このアプリのアクセサリ登録からグラスを取り除くときに使います。

{: .note }
> `SaberaIOS.initialize(productImage:)` で初期化してから呼んでください。登録が複数ある場合は先頭の1件が対象です。

## 戻り値

`Boolean`。登録を解除できた場合や、すでに登録がない場合は `true` です。解除の失敗、iOS の初期化前、Android では `false` を返します。

## 使用例

アプリの接続設定から呼び出した場合は、戻り値に応じて画面を更新します。

<!-- snippet: GlassManager.showDisconnectSheetIOS -->
<!-- /snippet -->
