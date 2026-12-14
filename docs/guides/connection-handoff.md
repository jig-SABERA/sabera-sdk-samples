---
title: 公式アプリとSDKアプリの接続を切り替える
nav_order: 3
---

# 公式アプリとSDKアプリの接続を切り替える

同じスマートフォンに入れた2つのアプリで、1台のSABERAを交互に使う手順です。使い終わったアプリが接続を手放してから、次のアプリで接続します。SDK 1.2.1で追加されたペアリングモードは、SDKアプリ側の登録、Bluetoothのペアリング情報、接続履歴を残したまま接続を手放す機能です。

## 始める前に

- SDKアプリは SABERA App SDK 1.2.1 以降を使います。この手順の対応範囲は Android 12（API 31）以降と iOS 18.2 以降です。iOS は AccessorySetupKit を使います。
- 公式アプリでSABERAに接続できていることを確認します。登録はアプリごとに必要です。SDKアプリで初めて使うときや登録がなくなったときは、SDKアプリの端末選択画面で同じSABERAを選んで登録します。[SDKの接続設定](../getting-started.md)
- iOSでSABERAがすでに別のアプリに登録されている場合は、「設定」→「Bluetooth」からSABERAの詳細を開き、利用したいアプリにアクセスを許可できます。許可したら、そのアプリに戻って接続します。[Appleのアクセサリ許可の案内](https://developer.apple.com/videos/play/wwdc2024/10123/)
- ファームウェアの更新手続き中や、SABERAに更新画面が出ている間は切り替え操作をしないでください。

## 公式アプリからSDKアプリへ切り替える

1. 公式アプリで機能の使用を終え、接続を手放します。開発版と製品版では操作が異なります。[公式アプリで接続を手放す操作](#公式アプリで接続を手放す操作)
2. 公式アプリのホームで「接続済」の表示が消えたら、SDKアプリで同じSABERAに接続します。SDKアプリが以前に接続を手放している場合は、端末選択の代わりに下記の再開操作を使います。SDKアプリの `GlassManager.connectedDevice` で目的のグラスへの接続を確認できたら、SDKアプリから操作できます。

## SDKアプリから公式アプリに戻す

1. SDKアプリで機能の使用を終え、現在接続中の `GlassClient` を渡して `GlassManager.pauseConnection(glassClient)` を呼びます。引数が現在の接続先と異なると `false` が返ります。

2. SDKアプリの `GlassManager.isConnectionPaused` が `true` になり、`GlassManager.connectedDevice` が `null` になったら、公式アプリを開きます。一時停止はSDKアプリを再起動しても続きます。
3. 公式アプリのホームで「接続する」を選びます。登録を解除していた場合は「ペアリングする」から同じSABERAを登録し直します。開発版で「ペアリングモード」を使って接続を手放していた場合は、同じ画面で「ペアリングモードを終了して接続」を選びます。ホームに「接続済」と表示されたら、公式アプリで操作できます。

## 公式アプリで使い終えたらSDKアプリで再開する

1. 先に公式アプリで接続を手放し、ホームの「接続済」の表示が消えたことを確認します。公式アプリがまだ使っている間はSDKアプリの再開を待ちます。
2. SDKアプリで `GlassManager.resumeConnection()` を呼びます。戻り値の `true` は再開要求の受け付けを示します。登録を失っている場合は、アプリの端末選択から登録し直します。

3. `GlassManager.connectedDevice` を購読し、目的のグラスへの接続を確認できたら操作を再開します。接続に成功すると `GlassManager.isConnectionPaused` は `false` に戻ります。接続試行が終わっても登録が残り、一時停止が続いている場合は、公式アプリが接続を手放したことを確かめてから再度実行できます。

`connectedDevice` と `isConnectionPaused` はSDKアプリ自身の状態を表します。公式アプリの接続先は公式アプリのホームで確認してください。切り替え先で接続が表示されたら、グラスの表示を変えるなど、そのアプリの操作がグラスに届くことも確かめます。

## 公式アプリで接続を手放す操作

| アプリ | 操作 | 登録の扱い |
| --- | --- | --- |
| 開発版 | ホームのグラス画像を長押しし、「デバッグページ」→「操作」→「ペアリングモード」を選ぶ | 公式アプリの登録とペアリング情報が残る |
| 製品版 | 「設定」→「端末情報」→「ペアリングを解除する」を選び、確認画面で解除する。iOSでは続けてOSの解除画面でも確定する | 公式アプリの登録を解除する。公式アプリでまた使うときはペアリングし直す |

開発版ではホームのグラス画像をタップして「切断する」こともできます。AndroidはBluetoothのペアリング情報を残しますが、公式アプリのOS登録と接続履歴は消えます。iOSはOSのアクセサリ登録を解除する画面に進み、そこで確定すると登録が消えます。公式アプリの登録も保ちたい場合は、開発版の「ペアリングモード」を使います。登録解除は他のアプリのペアリングに影響する場合があります。SDKアプリ側も登録がなくなった場合は、再開の代わりに端末選択から登録し直してください。

## KMPのコード例

接続中のクライアントを使って接続を手放します。

<!-- snippet: GlassManager.pauseConnection -->
```kotlin
val paused = manager.pauseConnection(glassClient = client)
```
<!-- /snippet -->

公式アプリが接続を手放してから、SDKアプリで再開を要求します。

<!-- snippet: GlassManager.resumeConnection -->
```kotlin
val requested = manager.resumeConnection()
```
<!-- /snippet -->

接続できたことを購読先で確認します。

<!-- snippet: GlassManager.connectedDevice -->
```kotlin
scope.launch {
    manager.connectedDevice.collect { client ->
        if (client != null) {
            // 接続済み。ここで CommandManager を作る
        } else {
            // 未接続
        }
    }
}
```
<!-- /snippet -->

## iOS・Flutterで使う場合

- **KMP** は Android と iOS で上記の Kotlin API を使います。`GlassManager.isConnectionPaused` は `StateFlow<Boolean>` のプロパティです。
- **Swift** は `SaberaIOSBridge` の `SaberaIOS.initialize(productImage:)` で初期化し、`SaberaAppSDK` の `GlassManager.companion.shared` を使います。Swift に公開されている入口は `pauseConnection(glassClient:completionHandler:)` と `resumeConnection(completionHandler:)` です。接続状態は、iOS 版 Flutter サンプルの補助クラス `SdkFlowObserver` と同じ方法で `connectedDevice` を購読できます。
- **Flutter** サンプルの Dart API では `connectionState` を購読できます。ペアリングモードの開始・再開・一時停止状態はサンプルの Dart API に公開されていません。この手順を組み込むには既存のプラットフォームチャネルを通じて、Android または iOS のネイティブ側で SDK API を呼び出します。
