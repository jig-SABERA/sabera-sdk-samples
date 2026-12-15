---
title: API リファレンス
nav_order: 4
has_children: true
---

# API リファレンス

SABERA App SDK が Android と iOS 向けに公開している Kotlin API です。[更新履歴](../api-history.md)で SDK の変更点を確認できます。

| 型 | 説明 |
|---|---|
| [GlassesSDK](glasses-sdk/) | SDK 全体の初期設定 |
| [GlassManager](glass-manager/) | デバイスの探索・接続・切断 |
| [GlassClient](glass-client/) | 1台のグラスとの通信 |
| [CommandManager](command-manager/) | グラスの画面遷移・コンテンツ送信・イベント購読 |
| [SdkActivityHost](sdk-activity-host/) | `Activity` が必要な処理の登録（Android） |
| [SdkDevicePersistence](sdk-device-persistence/) | 前回接続したデバイス ID の保存先 |
| [BLE (Android)](ble/) | Companion Device Manager との連携（Android） |
