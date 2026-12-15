---
title: selectionDialogPresented
parent: GlassManager
grandparent: API リファレンス
nav_order: 5
---

# GlassManager.selectionDialogPresented

```kotlin
val selectionDialogPresented: SharedFlow<Unit>
```

## 概要

OS のデバイス選択画面が出たことをアプリで検知するときに使います。接続先が決まったかどうかは、選択を始めた API の結果や接続状態で確認してください。

## 戻り値

画面が表示されたときに `Unit` を流す `SharedFlow<Unit>` です。

## 使用例

<!-- snippet: GlassManager.selectionDialogPresented -->
```kotlin
scope.launch {
    manager.selectionDialogPresented.collect {
        // OS のデバイス選択ダイアログが表示された
    }
}
```
<!-- /snippet -->
