---
title: SDKアプリから公式アプリへ接続を切り替える
nav_order: 3
---

# SDKアプリから公式アプリへ接続を切り替える

公式アプリと接続済みの場合は、設定>端末情報>ペアリングを解除するから、一度接続を解除します。

1. SDKアプリでSABERAに接続します。
2. SDKアプリで接続中の `GlassClient` を渡して `GlassManager.pauseConnection(glassClient)` を呼び、ペアリングモードにします。
3. 公式アプリで同じSABERAに接続します。
4. 公式アプリを接続したまま、SDKアプリで `GlassManager.resumeConnection()` を呼び、ペアリングモードの解除を要求します。`true` は再開要求の受け付けを示します。

SDKの `GlassManager.connectedDevice` で同じSABERAへの接続を確認でき、公式アプリでも「接続済」と表示されていれば、両方のアプリが接続中です。
