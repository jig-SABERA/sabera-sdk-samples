---
title: ページごとの使い方
nav_order: 4
has_children: true
---

# ページごとの使い方

グラスは画面（ページ）ごとに使えるコマンドが決まっています。以下の手順は、アプリがグラスに接続し、`CommandManager` を取得した後に使えます。接続手順は [Getting Started](../getting-started.md) を参照してください。

```kotlin
val commandManager = client.createCommandManager()
```

## ページ一覧

| ページ | 開き方 | 主に送るもの |
|---|---|---|
| [テレプロンプター](teleprompter.md) | `enterTeleprompterPage()` | 原稿・再生状態・経過時間 |
| [翻訳](translate.md) | `enterTranslatePage()` | 言語ペア・訳文 |
| [AI アシスタント](ai-chat.md) | `enterAiChatPage()` | 吹き出しの本文・生成状態 |
| [汎用テキスト表示](text.md) | `enterEmptyScreenPage()` | 本文 |
| [画像表示](image.md) | `enterImageDisplayPage()` | 画像 |
| [分割レイアウト](layout.md) | `sendLayout()` | 分割と領域ごとのテキスト |
| [自由配置キャンバス](canvas.md) | `sendCanvas()` | 座標指定のテキストと画像 |
| [ナビ](navigation.md) | `enterNavigationPage()` | 案内情報・進行方向・地図画像 |
| [調整・デバッグ](adjust.md) | `enterGlassAngleAdjustmentPage()` など | 傾きのしきい値・調整画像 |

## 対応ファームウェア

公開ファームウェアでは、IMU データの送信、分割レイアウト、自由配置キャンバス（テキスト・静止画像・動画）に `FEATURE_VERSION` 1.2.0 以上が必要です。これらの機能を先行提供していた検証版の 2.x 系列は、正式版への統合に伴い廃止されました。

要件を満たさないグラスでは、コマンドが画面や状態に反映されません。

## 共通の約束

通常は画面を開いてからコンテンツを送ってください。分割レイアウトとキャンバスは、コンテンツを送ると画面も切り替わります。

送信メソッドは SDK のキューにコマンドを追加して戻ります。グラスが受け取ったかどうかは、この呼び出しでは分かりません。未接続で呼ぶとコマンドを送信しないため、送る前に `CommandManager.connected` を確認してください。

表示を終えるときは `enterHomePage()` を呼びます。開いていた画面が閉じ、表示内容も消えます。

<!-- snippet: pages.home -->
```kotlin
// 開いていたページを閉じて表示内容を捨てる
commandManager.enterHomePage()
```
<!-- /snippet -->

分割レイアウトとキャンバスのテキストは1パケットで送ります。上限は各ページの「制限」を参照してください。
