---
title: sendCanvasImage
parent: CommandManager
grandparent: API リファレンス
nav_order: 34
---

# CommandManager.sendCanvasImage

```kotlin
fun sendCanvasImage(id: Int, x: Int, y: Int, width: Int, height: Int, grayscale: ByteArray)
```

## 概要

画像を送ってキャンバスを開きます。同じ ID の画像だけが置き換わります。リサイズ済みのグレースケールを左上から行優先に並べ、輝度は 0〜255 のまま渡してください。SDK が 3 ビット（0〜7）への量子化と RLE 圧縮を行います。

画像は ID ごとに8枚まで置けます。グラスのバッファは全画像で共有します。各画像の `width * height * 2` の合計に受信中の圧縮データを足して380,000バイトを超えると、画像を受け取れません。192 × 192 ピクセルでは5枚が目安です。画像はテキストの背面に描かれます。ナビの全体ルート画像とバッファを共有するため、ナビ表示中は使えません。

SDK は画像を数百バイトずつに分けて送るため、大きい画像ほど表示までに時間がかかります。受信中に別 ID のパケットが来るとグラスは受信中の画像を破棄しますが、SDK は呼び出し順に画像を送り切ります。ファームウェア 1.2.0 以上が必要です。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `id` | `Int` | 画像の識別子。0..7 の8枚まで。同じ id に送ると座標ごと差し替わる |
| `x` | `Int` | 画像の左上のx座標。x + width は 576 まで |
| `y` | `Int` | 画像の左上のy座標。y + height は 360 まで |
| `width` | `Int` | 画像の幅 |
| `height` | `Int` | 画像の高さ |
| `grayscale` | `ByteArray` | 1画素1バイトのグレースケール。長さは width * height 以上 |

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.sendCanvasImage -->
```kotlin
// grayscale は1画素1バイト・左上から行優先。3bitへの量子化とRLE圧縮はSDKが行う
commandManager.sendCanvasImage(id = 0, x = 16, y = 84, width = 192, height = 192, grayscale = left)
// 別の id なら並べて置ける。続けて呼んでもSDKが送信を直列化する
commandManager.sendCanvasImage(id = 1, x = 368, y = 84, width = 192, height = 192, grayscale = right)
// テキストは画像の手前に描かれるので、キャプションを重ねられる
commandManager.sendCanvasElements(
    listOf(
        CommandManager.CanvasElement(id = 0, x = 16, y = 300, width = 192, height = 40, text = "左"),
    ),
)
```
<!-- /snippet -->

## 関連

- [removeCanvasImage](remove-canvas-image.md)
- [sendCanvas](send-canvas.md)
- [clearCanvas](clear-canvas.md)
