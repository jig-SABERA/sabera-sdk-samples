---
title: 更新履歴
nav_order: 6
---

# 更新履歴

Android と iOS 向けの SDK の更新内容を記録しています。

## 1.3.1

- Android と iOS で、対応する開発ファームウェアのグラスから表示画面を取得できます。接続前にログ購読を有効にします。[画面取得の利用条件](api/glass-client/capture-screenshot.md)

## 1.3.0

- グラスのホーム画面の配置を読み込んでいる間も、状態やジェスチャーの通知を受け取れるようになりました。
- 以前の接続のサービス再検出が現在の接続のマイクを止める問題と、iOS が登録済みの別のアクセサリをグラスとして扱う問題を修正しました。
- Apple に配布する `PacketCommandUtils.GlassDiagSnapshot` に `lastDisconnectRssi` と `lastDisconnectChannelCount` を追加しました。従来の6引数の初期化とコピーも使えます。KMP の iOS ターゲットは Kotlin 2.5.0 でビルドしてください。
- Kotlin で `snapshot::copy` の引数の数が文脈から決まらない場合は、6引数または8引数の関数型を明示してください。

## 1.2.1

- Android と iOS で、グラスの接続を別のアプリに譲り、元のアプリで再開できます。`GlassManager.pauseConnection` は端末登録とペアリング情報を残します。一時停止中はアプリを再起動しても自動ではつながりません。一時停止中は `GlassManager.resumeConnection` で再開し、接続できたかどうかを `GlassManager.connectedDevice` で確認してください。ファームウェアの更新中は一時停止を使わないでください。
- iOS で、以前の接続から遅れて届いた切断通知や、切断した接続に残っていた書き込みが、新しい接続を妨げる問題を修正しました。

Android では各アプリでグラスを登録します。iOS では、別のアプリが登録済みのグラスを初めて使うとき、Bluetooth 設定でそのアプリへのアクセスを許可します。表示やマイクを使い終えてから、次のアプリに接続を譲ってください。

既存の接続 API の呼び方はそのまま使えます。Android は Maven の依存を、iOS は Swift Package のバージョンを更新してください。Swift ブリッジを個別に組み込む場合は、Kotlin、Opus、Swift ブリッジを同じバージョンにそろえてください。

## 1.2.0

- グラスのホーム画面の配置を読み書きし、画像・テキスト・アニメーションを表示できます。ファームウェアの `FEATURE_VERSION` 1.5.0 以上が必要です。
- Android でペアリング要求を省く設定を追加しました。既定では従来どおり要求します。要求を省いて未ペアリングのグラスにつなぐと、通信は暗号化されません。
- BLE 接続とキャンセル後の後片付けを改善し、通知を有効にできなかった理由を接続イベントに追加しました。iOS で近くにグラスが多いと選択一覧に出ない問題と、グラスの名前の同期を修正しました。
- iPhone の操作状態への応答、グラスに通知を出すアプリの指定、グラスのケース収納状態と OTA 情報の取得、録音中表示の切り替えに対応しました。
- Android の Opus をソースから組み込み、16 KiB ページの端末に対応しました。

`CommandManager` を独自実装している場合は、ホーム画面用のメソッドと `homeLayout` を実装してください。Swift で `GlassClient` に準拠する独自の型には、`sendCommandAndAwaitWrite` の実装も必要です。

## 1.1.5

- SDK の依存ライブラリとビルド環境を更新しました。公開 API は 1.1.4 と同じです。

## 1.1.4

- ダブルタップの重複通知を抑えました。直前のダブルタップから400ミリ秒未満に届いた通知を除き、1回の操作が二重に扱われる問題を修正しました。
- Android と iOS で、切断により RSSI の読み取り応答が途切れると、その後も読み取れなくなる問題を修正しました。
- 値が欠けたリモコン・ジェスチャー通知を受け取ったときに、範囲外のデータを読み取る問題を修正しました。
- Android で、グラスの検索中にアプリを離れると一部の端末でクラッシュする問題と、選択ダイアログの表示前に失敗すると待機が終わらない問題を修正しました。

## 1.1.3

Android と iOS の成果物を同じバージョンで公開しました。公開 API は 1.1.2 と同じです。
iOS では Swift Package のバージョンを `1.1.3` に上げてください。
設定例は [Getting Started](getting-started.md) を参照してください。

## 1.1.2

配布先を [sdk.sabera.glass/maven](https://sdk.sabera.glass/maven) に変更しました。
Android の成果物は認証なしで取得できます。iOS の成果物は新しい配布先では 1.1.3 から公開しています。
Android では Maven リポジトリの URL と依存関係のバージョンを変更してください。
設定例は [Getting Started](getting-started.md) を参照してください。

| API | 補足 |
|---|---|
| [isConnecting](api/glass-manager/is-connecting.md) | 接続試行中かどうかを `StateFlow<Boolean>` で購読できる |
| [showAutomaticSelectionDialog](api/glass-manager/show-automatic-selection-dialog.md) | iOS の接続開始前に確認処理を挟む `beforeConnect` 引数付きの呼び出しを追加。従来の引数1つの呼び出しも使える |

- iOS のアクセサリ選択中にアプリが前面に戻ったときも、接続前の確認を行うように修正しました。
- iOS で再接続した直後に、古い接続監視の終了通知によって接続試行中の表示が消える問題を修正しました。
