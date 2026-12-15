---
title: 自由配置キャンバス
parent: ページごとの使い方
nav_order: 7
---

# 自由配置キャンバス

座標を指定してテキストと画像を置く画面です。キャンバスは 576 × 360 ピクセルで、左上が原点です。画像も含め、ファームウェア 1.2.0 以上で使えます。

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

`sendCanvas()` は既存の要素をすべて消してから、渡した要素を並べます。一部だけ更新する場合は `sendCanvasElements()` を使ってください。既存の ID を指定すると座標とサイズも置き換わります。空のテキストを送ると、その ID の要素が消えます。

はみ出した矩形は端で切り取られ、キャンバスの外の要素は描かれません。テキストは矩形内で左揃えに折り返し、はみ出した分は表示しません。

## 画像を置く

`sendCanvasImage()` に渡す `grayscale` は、画像表示の画面と同じく、1画素1バイトで左上から行優先に並べます。SDK が量子化と圧縮を行います。同じ ID に送ると座標ごと置き換わり、`removeCanvasImage()` で1枚ずつ削除できます。画像はテキスト要素の背面に描くため、画像にキャプションを重ねられます。

SDK は画像を数百バイトずつに分けて送るため、大きな画像ほど表示まで時間がかかります。続けて呼んでも1枚ずつ順に送り切ります。

## 動画を流す

`startCanvasAnimation()` で寸法と再生間隔を指定し、`sendCanvasAnimationFrame()` でフレームを1枚ずつ送ります。ファームウェア 1.2.0 以上が必要です。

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

| 対象 | 上限 |
|---|---|
| テキスト要素 | id 0..7 の8個 |
| 画像 | id 0..7 の8枚 |
| テキストの合計 | 190バイト程度（分割送信できない） |
| 画像のバッファ | 置いてある画像の `width * height * 2` の合計 + 受信中の圧縮データが 380,000 バイトまで |

192 × 192 ピクセルなら5枚が目安です。テキストが1パケットに収まらない場合は `sendCanvasElements()` で1要素ずつ追加できます。

画像バッファはナビの全体ルート画像と共有するため、ナビ表示中はキャンバスに画像を表示できません。

## 消す・やめる

`clearCanvas()` はキャンバスを開いたまま、配置した画像やテキストをすべて消します。`closeCanvas()` はキャンバスを閉じてホーム画面などに戻り、表示していた要素を消します。リモコンで戻ったり、ホーム画面へ移動したりしたときも閉じます。

## 関連 API

- `sendCanvas(elements: List<CommandManager.CanvasElement>)`
- `sendCanvasElements(elements: List<CommandManager.CanvasElement>)`
- `sendCanvasImage(id: Int, x: Int, y: Int, width: Int, height: Int, grayscale: ByteArray)`
- `removeCanvasImage(id: Int)`
- `startCanvasAnimation(x: Int, y: Int, width: Int, height: Int, intervalMs: Int)`
- `sendCanvasAnimationFrame(width: Int, height: Int, grayscale: ByteArray)`
- `stopCanvasAnimation()`
- `clearCanvas()`
- `closeCanvas()`
