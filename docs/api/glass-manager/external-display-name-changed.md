---
title: externalDisplayNameChanged
parent: GlassManager
grandparent: API リファレンス
nav_order: 6
---

# GlassManager.externalDisplayNameChanged

```kotlin
val externalDisplayNameChanged: SharedFlow<String>
```

## 概要

iOS でグラスの表示名に合わせてアプリの表示を更新するときに使います。

## 戻り値

`SharedFlow<String>`。iOS では変更後の表示名を通知します。Android では通知されません。

## 使用例

<!-- snippet: GlassManager.externalDisplayNameChanged -->
```kotlin
scope.launch {
    manager.externalDisplayNameChanged.collect { name ->
        Log.d("sample", "display name: $name")
    }
}
```
<!-- /snippet -->
