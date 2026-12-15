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

グラスに画像を単独で表示するときに使います。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `width` | `Int` | 画像の幅（ピクセル） |
| `height` | `Int` | 画像の高さ（ピクセル） |
| `grayscale` | `ByteArray` | 1画素1バイトのグレースケール（輝度 0〜255）。左上から行優先に並べ、長さは `width * height` 以上です。<br>幅と高さは各1〜196ピクセルです。範囲外の寸法や、長さが足りない画素データは SDK が送信前に拒否します。 |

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
