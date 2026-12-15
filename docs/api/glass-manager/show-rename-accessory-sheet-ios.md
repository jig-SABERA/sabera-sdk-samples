---
title: showRenameAccessorySheetIOS
parent: GlassManager
grandparent: API リファレンス
nav_order: 18
---

# GlassManager.showRenameAccessorySheetIOS

```kotlin
suspend fun showRenameAccessorySheetIOS(): Boolean
```

## 概要

iOS 標準の画面で、登録済みのグラスの名前を変更します。変更後の名前は `externalDisplayNameChanged` で受け取れます。

## 戻り値

`Boolean`。名前を確定した場合は `true` です。キャンセル、失敗、Android では `false` を返します。

## 使用例

アプリのデバイス詳細画面からグラスの名前を変更するときに `showRenameAccessorySheetIOS()` を呼びます。

<!-- snippet: GlassManager.showRenameAccessorySheetIOS -->
<!-- /snippet -->
