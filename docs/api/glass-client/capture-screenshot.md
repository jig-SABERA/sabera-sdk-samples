---
title: captureScreenshot
parent: GlassClient
grandparent: API リファレンス
nav_order: 13
---

# GlassClient.captureScreenshot

```kotlin
suspend fun GlassClient.captureScreenshot(): ByteArray?
```

SABERA App SDK 1.3.1 から、グラスの表示バッファを1枚取得できます。グラスは `CONFIG_APP_SCREEN_CAPTURE=y` の開発ファームウェアで動作している必要があります。出荷ファームウェアでは画面取得が無効です。

SDK で接続する前に `GlassesSDK.setProd(false)` と `GlassesSDK.setSubscribeDeviceLogOnConnect(true)` を呼びます。接続済みの場合は設定後につなぎ直します。ログ購読中はグラスが深いスリープに入りません。画面取得中は通常ログが止まり、取得後は同じ接続でログ再開を試みます。

## 戻り値

640×480 の緑の輝度を左上から行優先で並べた307,200バイトです。各画素は符号なしの0〜255で、8段階の明るさを表します。PNG などの画像ファイルとして使う場合は、アプリで変換してください。消灯中は直前の表示が残るため、点灯中の静止画面で取得してください。

- 3回の取得で表示が安定しなければ `null` を返します。
- 1回の要求で8秒以内に画面データを受け取れなければ `GlassScreenshotTimeoutException` を投げます。出荷ファームウェアも同じエラーになります。
- 未接続、ログ購読なし、並行取得は `IllegalStateException` になります。転送中の切断や破損も失敗になります。
- Kotlin のコルーチンを取り消すと、要求済みの転送の終端か受信期限まで待ち、同じ接続でログの再開を試みてから取り消しを呼び出し元へ伝えます。

## Kotlin の使用例

`app.jigglass.glass` の `GlassClient`、`GlassesSDK`、`captureScreenshot` をインポートします。

<!-- snippet: GlassClient.captureScreenshot -->
```kotlin
fun configureScreenCapture() {
    GlassesSDK.setProd(false)
    GlassesSDK.setSubscribeDeviceLogOnConnect(true)
}

suspend fun captureScreen(client: GlassClient): ByteArray? = client.captureScreenshot()
```
<!-- /snippet -->

## Swift の使用例

```swift
import Foundation
import SaberaAppSDK

@MainActor
func configureScreenCapture() {
    GlassesSDK.shared.setProd(isProd: false)
    GlassesSDK.shared.setSubscribeDeviceLogOnConnect(enabled: true)
}

@MainActor
func captureScreen(_ client: any GlassClient) async throws -> Data? {
    try Task.checkCancellation()
    let pixels = try await GlassScreenshotKt.captureScreenshot(client)
    try Task.checkCancellation()
    guard let pixels else { return nil }
    return Data((0..<pixels.size).map { UInt8(bitPattern: pixels.get(index: $0)) })
}
```

Swift の Task を取り消しても、Kotlin 側ですでに始まった転送は完了またはタイムアウトまで続きます。
