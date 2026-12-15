---
title: isConnectionValid
parent: GlassClient
grandparent: API リファレンス
nav_order: 4
---

# GlassClient.isConnectionValid

```kotlin
val isConnectionValid: Boolean
```

## 概要

名前の取得も含め、グラスの接続をその場で確認します。接続状態の変化を追うには `GlassClient.connected` を購読します。

## 戻り値

`Boolean`。`GlassClient.connected` の現在値が `true` で、`deviceName` に値がある場合に `true` です。

## 使用例

接続先の名前を画面に表示する前に、`client.isConnectionValid` を確認します。

<!-- snippet: GlassClient.isConnectionValid -->
<!-- /snippet -->
