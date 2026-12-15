---
title: 分割レイアウト
parent: ページごとの使い方
nav_order: 6
---

# 分割レイアウト

画面を等分し、領域ごとにテキストを表示します。ファームウェア 1.2.0 以上が必要です。

## 開いて送る

`sendLayout()` を送ると画面が切り替わります。分割モードを送った場合は、全領域のテキストを消してから `texts` が反映されます。

<!-- snippet: pages.layout -->
```kotlin
// 開く操作は要らない。モードを送るとその場で切り替わる
commandManager.sendLayout(
    mode = CommandManager.LayoutMode.QUAD,
    texts = mapOf(0 to "左上", 1 to "右上", 2 to "左下", 3 to "右下"),
)
// 分割はそのまま、右下だけ書き換える
commandManager.sendLayoutTexts(mapOf(3 to "書き換え"))
// 空文字でその領域を消す
commandManager.sendLayoutTexts(mapOf(3 to ""))
commandManager.closeLayout()
```
<!-- /snippet -->

分割モードに応じて、領域番号が示す位置が変わります。

| mode | 領域番号 |
|---|---|
| `FULL` | 0=全画面 |
| `TOP_BOTTOM` | 0=上、1=下 |
| `LEFT_RIGHT` | 0=左、1=右 |
| `QUAD` | 0=左上、1=右上、2=左下、3=右下 |

テキストを渡さなかった領域は空のままです。テキストは領域内で折り返し、はみ出した分は表示されません。

## 一部だけ書き換える

`sendLayoutTexts()` は分割を保ったまま、指定した領域のテキストだけを置き換えます。空の文字列を渡すとその領域の表示を消します。レイアウトが閉じているときは、全画面を1領域として開きます。

## やめる

`closeLayout()` で画面を閉じると、表示していたテキストが消えます。リモコンで戻ったり、ホーム画面へ移動したりしたときも閉じます。

## 制限

テキストは分割送信できないため、合計190バイト程度を超える分は届きません。それより多い文字を出したいときは [テレプロンプター](teleprompter.md) を使ってください。

## 関連 API

- `sendLayout(mode: CommandManager.LayoutMode, texts: Map<Int, String>)`
- `sendLayoutTexts(texts: Map<Int, String>)`
- `closeLayout()`
