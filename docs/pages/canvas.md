---
title: 自由配置キャンバス
parent: ページごとの使い方
nav_order: 7
---

# 自由配置キャンバス

座標を指定してテキストや画像を組み合わせる画面です。使えるファームウェアは [対応条件](index.md#対応ファームウェア)を参照してください。

## 開いて送る

`sendCanvas()` か `sendCanvasImage()` を送ると、画面が切り替わります。

<!-- snippet: pages.canvas -->
```kotlin
commandManager.sendCanvas(
    listOf(
        CommandManager.CanvasElement(id = 0, x = 16, y = 8, width = 240, height = 40, text = "見出し"),
    ),
)
// 画像はテキストの背面に置かれる
commandManager.sendCanvasImage(id = 0, x = 16, y = 84, width = 192, height = 192, grayscale = photo)
// 他の要素を残して id 1 だけ足す
commandManager.sendCanvasElements(
    listOf(
        CommandManager.CanvasElement(id = 1, x = 16, y = 300, width = 240, height = 40, text = "キャプション"),
    ),
)
commandManager.closeCanvas()
```
<!-- /snippet -->

表示を作り直すには `sendCanvas()`、テキストの一部だけを更新する場合は `sendCanvasElements()` を使ってください。既存の ID を指定すると座標とサイズも置き換わります。空のテキストで要素を消すこともできます。キャンバスを閉じている場合は、`sendCanvasElements()` でも開きます。

## 画像を置く

`sendCanvasImage()` に `sendImage()` と同じ形式のグレースケール画像を渡します。SDK が量子化と圧縮を行います。削除には `removeCanvasImage()` を使ってください。画像はテキスト要素の背面に描くため、キャプションを重ねられます。

SDK は画像を数百バイトずつに分けて送るため、大きな画像ほど表示まで時間がかかります。続けて呼んでも1枚ずつ順に送り切ります。

## 動画を流す

`startCanvasAnimation()` で寸法と再生間隔を指定し、`sendCanvasAnimationFrame()` でフレームを送ります。SDK はフレームを呼び出し順に1枚ずつ転送します。

```kotlin
// 128x96 をキャンバス中央に、1コマ100msで流すと宣言する
commandManager.startCanvasAnimation(x = 224, y = 132, width = 128, height = 96, intervalMs = 100)
frames.forEach { frame ->
    // grayscale は1画素1バイト・左上から行優先。量子化と圧縮、分割はSDKが行う
    commandManager.sendCanvasAnimationFrame(width = 128, height = 96, grayscale = frame)
}
commandManager.stopCanvasAnimation()
```

グラスは画像バッファをフレーム単位に分け、リングバッファとして再利用します。動画の長さに上限はありません。フレームが2枚たまると再生を始めます。次のフレームが間に合わなければ、直前のフレームを表示したまま待ちます。

画像と動画は同じバッファを使います。動画を始めると配置済みの画像が消え、再生中に `sendCanvasImage()` を送ると再生が止まります。テキストは動画に重ねて表示できます。

実際のフレームレートの上限は BLE の転送速度で決まります。128 × 96 ピクセル、`intervalMs = 100` 程度から始め、グラスで表示を確かめて調整してください。フレームが大きいほど転送回数が増えるため、再生間隔を縮める前に寸法を小さくしてください。

## 制限

次の項目は Bluetooth コマンド仕様で確認できます。

| 確認すること | 参照先 |
|---|---|
| キャンバスの寸法・座標の原点・ID の範囲 | [キャンバス](../bluetooth-commands/tx-1b.md) |
| テキストの長さ・折り返し | [テキスト要素](../bluetooth-commands/tx-1b.md#テキスト要素type-02) |
| 静止画像の寸法・バッファの容量 | [画像](../bluetooth-commands/tx-1b.md#画像type-03) |
| 動画の寸法・再生間隔 | [アニメーション開始](../bluetooth-commands/tx-1b.md#アニメーション開始type-04) |

複数のテキスト要素が1パケットに収まらない場合は `sendCanvasElements()` で1要素ずつ追加できます。静止画像は 192 × 192 ピクセルなら5枚が目安です。

画像バッファをナビの全体ルート画像と共有するため、ナビ表示中はキャンバスの静止画像も動画も表示できません。

## 消す・やめる

`clearCanvas()` はキャンバスを開いたまま、配置した画像やテキストをすべて消します。`closeCanvas()` はキャンバスを閉じてホーム画面などに戻り、表示していた要素を消します。リモコンで戻ったり、ホーム画面へ移動したりしたときも閉じます。

## 関連 API

- `sendCanvas()`
- `sendCanvasElements()`
- `sendCanvasImage()`
- `removeCanvasImage()`
- `startCanvasAnimation()`
- `sendCanvasAnimationFrame()`
- `stopCanvasAnimation()`
- `clearCanvas()`
- `closeCanvas()`
