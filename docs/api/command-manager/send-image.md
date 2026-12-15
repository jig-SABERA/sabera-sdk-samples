---
title: sendImage
parent: CommandManager
grandparent: API リファレンス
nav_order: 49
---

# CommandManager.sendImage

```kotlin
fun sendImage(width: Int, height: Int, grayscale: ByteArray)
```

## 概要

`enterImageDisplayPage()` で画面を開いてから画像を送ります。リサイズ済みのグレースケールを1画素1バイトで、左上から行優先に並べてください。輝度は 0〜255 のまま渡せます。SDK がグラスの読み取る 3 ビットへの量子化と RLE 圧縮を行います。グラス側のバッファには上限があり、196 × 196 ピクセルを超える画像は表示されません。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `width` | `Int` | 画像の幅。196まで |
| `height` | `Int` | 画像の高さ。196まで |
| `grayscale` | `ByteArray` | 1画素1バイトのグレースケール。長さは `width * height` 以上 |

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.sendImage -->
```kotlin
commandManager.enterImageDisplayPage()
// grayscale は1画素1バイト・左上から行優先。3bitへの量子化とRLE圧縮はSDKが行う
commandManager.sendImage(width = 196, height = 196, grayscale = grayscale)
```
<!-- /snippet -->

## 関連

- [enterImageDisplayPage](enter-image-display-page.md)
