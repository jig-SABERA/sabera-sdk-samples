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

Android で未ペアリングのグラスに接続するとき、SDK からペアリングを要求するかを設定する。

{: .note }
> 既定は true。false にして未ペアリングのグラスへ接続すると通信は暗号化されない。次の接続から反映される。iOS では何もしない。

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
