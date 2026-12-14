---
title: SDKアプリから公式アプリへ接続を切り替える
nav_order: 3
---

# SDKアプリから公式アプリへ接続を切り替える

1. SDKアプリでSABERAに接続します。
2. SDKアプリで接続中の `GlassClient` を渡して `GlassManager.pauseConnection(glassClient)` を呼び、ペアリングモードにします。
3. 公式アプリで同じSABERAに接続します。

SDK 1.2.1では、SDKアプリの登録を残したまま接続を一時停止し、手順3が完了すると公式アプリだけが接続中になります。
