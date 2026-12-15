---
title: SDK アプリから公式アプリへ接続を切り替える
nav_order: 3
---

# SDK アプリから公式アプリへ接続を切り替える {#sdkアプリから公式アプリへ接続を切り替える}

すでに公式アプリと接続している場合は、公式アプリの「設定」から「端末情報」を開き、「ペアリングを解除する」を選びます。

1. SDK アプリで SABERA グラスに接続します。
2. SDK アプリで接続中の `GlassClient` を `GlassManager.pauseConnection(glassClient)` に渡し、ペアリングモードにします。
3. 公式アプリで同じグラスに接続します。
4. 公式アプリを接続したまま、SDK アプリで `GlassManager.resumeConnection()` を呼び、ペアリングモードの解除を要求します。`true` は再開要求の受け付けを示します。

SDK の `GlassManager.connectedDevice` で同じグラスへの接続を確認でき、公式アプリでも「接続済」と表示されていれば、両方のアプリが接続中です。
