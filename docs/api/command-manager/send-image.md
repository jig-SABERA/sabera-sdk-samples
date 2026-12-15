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
| `grayscale` | `ByteArray` | 1画素1バイトのグレースケール（輝度 0〜255）。左上から行優先に並べ、長さは `width * height` 以上 |

画像の幅、高さは各196ピクセルまでです。超えた画像はグラスに表示されません。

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
