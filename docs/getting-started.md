---
title: Getting Started
nav_order: 2
---

# Getting Started

SABERA App SDK を使って、SABERA グラスと通信するアプリを作ります。SDK はネイティブ API を提供します。

## SDK の取得設定

Android 向けの SDK は [sdk.sabera.glass/maven](https://sdk.sabera.glass/maven) から認証なしで取得できます。配布先が変わった時期は [API 更新履歴](api-history.md#112)を参照してください。
`settings.gradle.kts` の `dependencyResolutionManagement.repositories` に次を追加してください。

```kotlin
maven("https://sdk.sabera.glass/maven")
```

アプリの `build.gradle.kts` に依存関係を追加してください。Android は `compileSdk` 37 以上が必要です。
SDK 1.3.1 の Android 成果物は Kotlin メタデータ 2.5.0 を含みます。Kotlin 2.3.10 では読み込めず、Android サンプルは Kotlin 2.4.20 でビルドを確認しています。

```kotlin
implementation("jp.jig.sabera.app.sdk:sabera-app-core:1.3.1")
```

SDK 利用規約の Gradle プラグインを使う場合は、`pluginManagement.repositories` にも同じ Maven リポジトリを追加してください。
iOS では Xcode の「Add Package Dependencies」に `https://github.com/jig-SABERA/sabera-sdk-samples` を入力し、
バージョン `1.3.1` と製品 `SaberaIOS` を選んでください。XCFramework も認証なしで取得できます。

KMP の iOS ターゲットで使う場合は Kotlin 2.5.0 に更新してください。

## 全体の流れ

以下は Android の手順です。iOS でも同じ順に API を呼びます。マニフェストを設定して権限を要求する手順は Android 向けです。

```mermaid
flowchart TD
    subgraph init["初期化"]
        B["Activity.onCreate()"] --> C["getGlassManager(context)"]
    end

    subgraph connect["接続"]
        D["connectedDevice を購読"] --> E["showAutomaticSelectionDialog(activity)"]
        E --> F["client.createCommandManager()"]
    end

    subgraph use["利用・終了"]
        G["CommandManager でコマンドの送受信"] --> H["manager.disconnect(client)"]
    end

    C --> D
    F --> G
```

## 1. マニフェストと権限

`AndroidManifest.xml` に、必要な権限と SDK に含まれるサービスを記載してください。

```xml
<uses-permission android:name="android.permission.BLUETOOTH_SCAN" />
<uses-permission android:name="android.permission.BLUETOOTH_CONNECT" />
<uses-permission android:name="android.permission.REQUEST_OBSERVE_COMPANION_DEVICE_PRESENCE" />

<service
    android:name="app.jigglass.ble.BleCompanionDeviceService"
    android:exported="true"
    android:permission="android.permission.BIND_COMPANION_DEVICE_SERVICE">
    <intent-filter>
        <action android:name="android.companion.CompanionDeviceService" />
    </intent-filter>
</service>
```

## 2. 接続してホーム画面を出す

`MainActivity.kt` に、SABERA グラスに接続してホーム画面を表示する処理を書きます。

```kotlin
class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        // Bluetoothスキャンと接続の許可
        requestPermissions(
            arrayOf(Manifest.permission.BLUETOOTH_SCAN, Manifest.permission.BLUETOOTH_CONNECT),
            1001,
        )

        // デバイス選択ダイアログは SDK 側が持っている。表示に Activity が必要。
        SdkActivityHost.showBleDeviceSelectionDialog = { scope, callback ->
            BleDeviceSelector(this).showDialog(scope, singleTarget = false, callback)
        }

        // 前回接続したデバイスに自動で接続する。
        BleCompanionDeviceService.connectToLastDevice(this)

        val manager = getGlassManager(this)

        // 接続・切断の通知を受け取る
        lifecycleScope.launch {
            manager.connectedDevice.collect { client ->
                if (client == null) return@collect

                // 接続したSABERAにBluetoothコマンドを送信する。
                val commandManager = client.createCommandManager()

                // ホーム画面を開く
                commandManager.enterHomePage()
            }
        }

        // 接続するSABERAを選択するダイアログを出す。前回接続したデバイスがあれば自動で接続する。
        lifecycleScope.launch {
            manager.showAutomaticSelectionDialog(this@MainActivity)
        }
    }

    override fun onDestroy() {
        // 破棄した Activity を SDK が掴んだままにしない
        SdkActivityHost.showBleDeviceSelectionDialog = null
        super.onDestroy()
    }
}
```

- [`SdkActivityHost.showBleDeviceSelectionDialog`](api/sdk-activity-host/show-ble-device-selection-dialog.md) はプロセスに1つです。`onDestroy()` で `null` に戻してください。
- 上のコード例では、[`showAutomaticSelectionDialog()`](api/glass-manager/show-automatic-selection-dialog.md) に設定した選択処理が接続まで行います。
- [`createCommandManager()`](api/glass-client/create-command-manager.md) で取得したマネージャーに渡したコマンドは、SDK のキューに入り、順番に送信されます。
- [`enterHomePage()`](api/command-manager/enter-home-page.md) は表示をホーム画面に切り替えます。コンテンツは対応する画面を開いてから送ってください。

## 次のステップ

| やりたいこと           | 参照先                                                            |
| ---------------------- | ----------------------------------------------------------------- |
| SDK アプリから公式アプリへ接続を切り替える | [SDK アプリから公式アプリへ接続を切り替える](guides/connection-handoff.md) |
| 既存のページを開く     | [ページごとの使い方](pages/)                                      |
| 画像を表示する         | [画像表示](pages/image.md)                                      |
| グラスに表示された画面を取得する | [captureScreenshot](api/glass-client/capture-screenshot.md) |
| UIを自由に配置する     | [自由配置キャンバス](pages/canvas.md)                           |
| ジェスチャーを受け取る | [gestureEvents](api/command-manager/gesture-events.md)          |
| マイクを使う           | [startMicStreaming](api/command-manager/start-mic-streaming.md) |
| IMUを使う              | [startImuData](api/command-manager/start-imu-data.md)           |
