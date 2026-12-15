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

画像は送る前にアプリで縮小し、グレースケールに変換してください。寸法の上限と画素の並べ方は `sendImage()` の引数を参照してください。グラス向けの量子化と RLE 圧縮は SDK が行います。

## 使い分け

| したいこと | 使うもの |
|---|---|
| 1枚を全画面で出す | このページ |
| 複数枚を座標指定で並べる | [自由配置キャンバス](canvas.md) の `sendCanvasImage()` |
| 地図を出す | [ナビ](navigation.md) の `sendNavi()` / `sendNaviLargeImage()` |

## 関連 API

- `enterImageDisplayPage()`
- `sendImage()`
