---
title: GlassesSDK
parent: API リファレンス
nav_order: 1
has_children: true
---

# GlassesSDK

SDK 全体を設定するシングルトンです。Android では `Application.onCreate()` など、アプリの起動時に設定します。

| メソッド | シグネチャ |
|---|---|
| [setLogger](set-logger.md) | `fun setLogger(sink: (tag: String, message: String) -> Unit)` |
| [setProd](set-prod.md) | `fun setProd(isProd: Boolean)` |
| [setDevicePersistence](set-device-persistence.md) | `fun setDevicePersistence(persistence: SdkDevicePersistence)` |
| [setRequestPairingOnConnect](set-request-pairing-on-connect.md) | `fun setRequestPairingOnConnect(enabled: Boolean)` |
