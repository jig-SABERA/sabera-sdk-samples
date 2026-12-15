---
title: setRequestPairingOnConnect
parent: GlassesSDK
grandparent: API リファレンス
nav_order: 4
---

# GlassesSDK.setRequestPairingOnConnect

```kotlin
fun setRequestPairingOnConnect(enabled: Boolean)
```

## 概要

Android でまだペアリングしていないグラスに接続するとき、SDK からペアリングを要求するかを設定します。

{: .note }
> 既定は `true` です。`false` に設定して未ペアリングのグラスへ接続すると、通信は暗号化されません。設定は Android で次の接続から反映します。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `enabled` | `Boolean` | ペアリングを要求するときは true |

## 戻り値

`Unit`

## 使用例

<!-- snippet: GlassesSDK.setRequestPairingOnConnect -->
<!-- WIP -->
<!-- /snippet -->
