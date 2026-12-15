---
title: 画像表示
parent: ページごとの使い方
nav_order: 5
---

# 画像表示

1枚の画像を全画面に表示します。技適マークの表示にも使っています。

## 開いて送る

`enterImageDisplayPage()` で画面を開き、`sendImage()` で画像を送ります。

<!-- snippet: pages.image-display -->
```kotlin
commandManager.enterImageDisplayPage()
// 196x196 を超えるとファームが弾いて何も出ない
commandManager.sendImage(width = 196, height = 196, grayscale = grayscale)
```
<!-- /snippet -->

リサイズ済みのグレースケールを、1画素1バイトで左上から行優先に並べます。輝度は 0〜255 のまま渡せます。SDK がグラスの読み取る 3 ビットへの量子化と RLE 圧縮を行います。

196 × 196 ピクセルを超える画像はグラスに表示されません。送る前にアプリで縮小してください。

## 使い分け

| したいこと | 使うもの |
|---|---|
| 1枚を全画面で出す | このページ |
| 複数枚を座標指定で並べる | [自由配置キャンバス](canvas.md) の `sendCanvasImage()` |
| 地図を出す | [ナビ](navigation.md) の `sendNavi()` / `sendNaviLargeImage()` |

## 関連 API

- `enterImageDisplayPage()`
- `sendImage(width: Int, height: Int, grayscale: ByteArray)`
