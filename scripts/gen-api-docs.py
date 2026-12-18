#!/usr/bin/env python3
"""docs/api 配下の API リファレンス雛形を生成する。

シグネチャは SDK 1.3.1 の公開 API に合わせたもの。
SDK のバージョンを上げてメソッドが増減したら SPEC を更新して再実行する。

既存ファイルは上書きしない（人間が書いた本文を守るため）。--force で上書き。
"""

import argparse
import re
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"
API_TITLE = "API リファレンス"

def m(name, sig, params=(), returns="Unit", related=(), note=None, summary=None):
    """1メソッド分のページ定義。

    params は (名前, 型) か (名前, 型, 説明) のタプル。
    summary を書いたページは執筆中の警告を出さない。
    """
    return {
        "name": name,
        "sig": sig,
        "params": [(p + ("",))[:3] if len(p) == 2 else p for p in params],
        "returns": returns,
        "related": list(related),
        "note": note,
        "summary": summary,
    }


SPEC = [
    {
        "dir": "glasses-sdk",
        "title": "GlassesSDK",
        "nav_order": 1,
        "summary": "SDK 全体を設定するシングルトンです。Android では `Application.onCreate()` など、アプリの起動時に設定します。",
        "methods": [
            m(
                "setLogger",
                "fun setLogger(sink: (tag: String, message: String) -> Unit)",
                [("sink", "(String, String) -> Unit", "ログのタグとメッセージを順に受け取る処理。設定しない場合、ログは出力しません。")],
                summary="アプリのログ機能に SDK のログを取り込み、接続やコマンド送信を調べるときに使います。",
            ),
            m("setProd", "fun setProd(isProd: Boolean)",
              [("isProd", "Boolean", "本番用の動作では `true`（既定値）、開発用の動作では `false`")],
              summary="開発中に Bluetooth パケットの内容など詳しいログを調べるときに使います。ログの出力先は `setLogger()` で登録します。"),
            m(
                "setDevicePersistence",
                "fun setDevicePersistence(persistence: SdkDevicePersistence)",
                [("persistence", "SdkDevicePersistence", "前回接続したデバイス ID の保存先。設定しない場合はメモリに保存し、アプリが終了すると ID は失われます。")],
                summary="アプリを終了しても前回のグラスを記録しておくときに、起動時に保存先を設定します。",
            ),
            m("setRequestPairingOnConnect", "fun setRequestPairingOnConnect(enabled: Boolean)",
              [("enabled", "Boolean", "ペアリングを要求するときは true")],
              summary="Android で未ペアリングのグラスに接続するとき、SDK からペアリングを要求するかを設定する。",
              note="既定は true。false にして未ペアリングのグラスへ接続すると通信は暗号化されない。"
                   "次の接続から反映される。iOS では何もしない。"),
        ],
    },
    {
        "dir": "glass-manager",
        "title": "GlassManager",
        "nav_order": 2,
        "summary": "グラスの探索、接続、切断を管理します。`getGlassManager(context)` で取得できます。",
        "methods": [
            m(
                "getGlassManager",
                "fun getGlassManager(context: PlatformContext): GlassManager",
                [("context", "PlatformContext", "Android は Context、iOS は PlatformContext のサブクラス")],
                "GlassManager",
                summary="アプリからグラスの接続を管理するときに使います。",
            ),
            m("connectedDevice", "val connectedDevice: StateFlow<GlassClient?>", returns="StateFlow<GlassClient?>",
              summary="今つながっているグラス。つながっていなければ null。"
                      "コマンドを送るときはここから GlassClient を取る。"),
            m("lastConnectedDevice", "val lastConnectedDevice: GlassClient?", returns="GlassClient?",
              summary="前回接続したグラスに改めて接続するときに使います。接続履歴の有無は `hasLastConnectedDevice` で確認してください。",
              related=["hasLastConnectedDevice", "connect"]),
            m("hasLastConnectedDevice", "val hasLastConnectedDevice: Boolean", returns="Boolean",
              summary="起動時にデバイス選択を案内するか、前回のグラスへの接続を試すかの判断に使います。",
              related=["lastConnectedDevice"]),
            m("selectionDialogPresented", "val selectionDialogPresented: SharedFlow<Unit>", returns="SharedFlow<Unit>",
              summary="OS のデバイス選択画面が出たことをアプリで検知するときに使います。接続先が決まったかどうかは、選択を始めた API の結果や接続状態で確認してください。",
              related=["showAutomaticSelectionDialog"]),
            m(
                "externalDisplayNameChanged",
                "val externalDisplayNameChanged: SharedFlow<String>",
                returns="SharedFlow<String>",
                summary="iOS でグラスの表示名に合わせてアプリの表示を更新するときに使います。",
                related=["showRenameAccessorySheetIOS"],
            ),
            m(
                "showAutomaticSelectionDialog",
                "suspend fun showAutomaticSelectionDialog(context: PlatformContext): GlassClient?\n"
                "suspend fun showAutomaticSelectionDialog(\n"
                "    context: PlatformContext,\n"
                "    beforeConnect: suspend () -> Boolean,\n"
                "): GlassClient?",
                [("context", "PlatformContext", "Android は Activity、iOS は PlatformContext のサブクラス"),
                 ("beforeConnect", "suspend () -> Boolean", "iOS で接続を始める直前に呼ぶ処理。登録済みのグラスへの接続時も呼びます。`true` で続行、`false` で中止します。Android では呼ばれません。どちらの OS でも省略できます。")],
                "GlassClient?",
                ["connect", "createClientFromDeviceID"],
                summary="OS のデバイス選択画面を使って、接続先のグラスを選びます。\n\n"
                        "Android では `SdkActivityHost.showBleDeviceSelectionDialog` に選択を任せます。サンプルの `BleDeviceSelector` は選択後の接続と登録も引き受けます。iOS では SDK が接続を始めます。接続完了は `connectedDevice` で確認してください。",
            ),
            m("connect", "suspend fun connect(glassClient: GlassClient)",
              [("glassClient", "GlassClient", "showAutomaticSelectionDialog や lastConnectedDevice で得た相手")],
              summary="Android などで、アプリが接続先を決めてグラスへの接続を試みるときに使います。接続後のクライアントは `connectedDevice` で取得できます。",
              related=["disconnect", "showAutomaticSelectionDialog"]),
            m("disconnect", "suspend fun disconnect(glassClient: GlassClient)",
              [("glassClient", "GlassClient", "切る相手")],
              summary="指定したグラスとの接続を終了し、前回の接続先を記録から外すときに使います。",
              note="Android では、このアプリの Companion Device Manager の全登録の解除を試みます。登録を残して接続を他のアプリに譲る場合は `pauseConnection()` を使ってください。",
              related=["disconnectAndClearBond"]),
            m("pauseConnection", "suspend fun pauseConnection(glassClient: GlassClient): Boolean",
              [("glassClient", "GlassClient", "`connectedDevice` から取得した、現在接続中のクライアント")],
              "Boolean", ["resumeConnection", "isConnectionPaused"],
              summary="グラスとの接続を一時停止し、別のアプリに譲るときに使います。",
              note="前回の接続先の記録、OS の登録、ペアリング情報は保持します。ファームウェアの更新中は呼ばないでください。"),
            m("resumeConnection", "suspend fun resumeConnection(): Boolean", returns="Boolean",
              related=["pauseConnection", "isConnectionPaused", "connectedDevice"],
              summary="一時停止したグラスとの接続を再開するときに使います。接続できなければ一時停止が続き、再開を試し直せます。"),
            m("isConnectionPaused", "val isConnectionPaused: StateFlow<Boolean>", returns="StateFlow<Boolean>",
              related=["pauseConnection", "resumeConnection"],
              summary="接続を別のアプリに譲ったあとの状態を監視できます。一時停止中はアプリを再起動しても自動接続しません。再開するには `resumeConnection()` を呼んでください。"),
            m("disconnectAndClearBond", "suspend fun disconnectAndClearBond(glassClient: GlassClient)",
              [("glassClient", "GlassClient", "切る相手")],
              summary="Android でグラスとの接続を終了し、指定したグラスの Bluetooth ペアリング情報の削除を試みるときに使います。",
              note="Android での接続先の記録と Companion Device Manager の登録は `disconnect()` と同様に扱います。iOS での動作は `disconnect()` と同じです。iOS のアクセサリ登録を解除する場合は `showDisconnectSheetIOS()` を使ってください。",
              related=["disconnect"]),
            m(
                "createClientFromDeviceID",
                "fun createClientFromDeviceID(deviceId: String): GlassClient?",
                [("deviceId", "String", "`GlassClient.deviceIdentifier` で取得したデバイス ID")],
                "GlassClient?",
                ["connect"],
                summary="既知のデバイス ID からグラスを扱うときに使います。接続するには `connect()` を呼びます。",
            ),
            m("onDeviceDisappear", "fun onDeviceDisappear(address: String)",
              [("address", "String", "いなくなったデバイスのアドレス")],
              summary="OS からデバイスが見えなくなったことを SDK に知らせる。Android 専用。"
                      "Companion Device Manager のサービスから呼ばれるので、"
                      "アプリ側から呼ぶ場面はふつうない。"),
            m("registerDeviceFromIntent", "fun registerDeviceFromIntent(data: Intent)",
              [("data", "Intent", "デバイス選択画面から返ってきた Intent")],
              summary="Android のデバイス選択画面の結果を SDK に渡して、選ばれた相手を覚えさせる。"
                      "SDK の BleDeviceSelector が内部で呼ぶので、"
                      "自前で選択画面を出すとき以外は触らなくてよい。",
              related=["BleDeviceSelector.onActivityResult"]),
            m("showDisconnectSheetIOS", "suspend fun showDisconnectSheetIOS(): Boolean", returns="Boolean",
              summary="iOS で、このアプリのアクセサリ登録からグラスを取り除くときに使います。",
              note="`SaberaIOS.initialize(productImage:)` で初期化してから呼んでください。登録が複数ある場合は先頭の1件が対象です。",
              related=["disconnectAndClearBond"]),
            m("showRenameAccessorySheetIOS", "suspend fun showRenameAccessorySheetIOS(): Boolean", returns="Boolean",
              summary="iOS 専用。OS のリネームシートを出す。名前が確定されれば true。"
                      "Android では常に false。付けられた名前は externalDisplayNameChanged に流れる。",
              related=["externalDisplayNameChanged"]),
            m("isConnecting", "val isConnecting: StateFlow<Boolean>", returns="StateFlow<Boolean>",
              summary="接続を試みている間だけ待機表示を出すときなどに使います。接続済みかどうかは `connectedDevice` で確認できます。",
              related=["connectedDevice"]),
        ],
    },
    {
        "dir": "glass-client",
        "title": "GlassClient",
        "nav_order": 3,
        "summary": "1台のグラスと通信するクライアントです。接続済みのクライアントは `GlassManager.connectedDevice` から取得できます。",
        "methods": [
            m("connected", "val connected: StateFlow<Boolean>", returns="StateFlow<Boolean>",
              summary="個々のグラスの接続状態を監視できます。アプリの現在の接続先を知りたいときは `GlassManager.connectedDevice` を使います。"),
            m("deviceName", "val deviceName: String?", returns="String?",
              summary="アプリの画面にグラスの機器名を表示するときに使います。"),
            m("deviceIdentifier", "val deviceIdentifier: String", returns="String",
              summary="同じグラスを再取得するときなどに使う、OS 上の識別子です。"),
            m("isConnectionValid", "val isConnectionValid: Boolean", returns="Boolean",
              summary="名前の取得も含め、グラスの接続をその場で確認します。接続状態の変化を追うには `GlassClient.connected` を購読します。"),
            m("createCommandManager", "fun createCommandManager(): CommandManager", returns="CommandManager",
              summary="このグラスの画面を切り替えたり、コンテンツを送ったりするときに使います。"),
            m("micChannel", "val micChannel: StateFlow<Int?>\nfun setMicChannel(channel: Int?)",
              [("channel", "Int?")], returns="StateFlow<Int?>",
              note="getter と setter で型が揃っていないため、Kotlin からは読みが `val`、"
                   "書きが `setMicChannel()` に見える。"),
            m("sendCommand", "suspend fun sendCommand(command: ByteArray)", [("command", "ByteArray")],
              related=["sendCommandList"]),
            m("sendCommandList", "suspend fun sendCommandList(command: List<ByteArray>)",
              [("command", "List<ByteArray>")], related=["sendCommand"]),
            m("sendText", "suspend fun sendText(page: Byte, content: String)",
              [("page", "Byte"), ("content", "String")]),
            m("cancelPendingPackets", "suspend fun cancelPendingPackets()"),
            m("reboot", "suspend fun reboot()"),
            m("sendCommandAndAwaitWrite", "suspend fun sendCommandAndAwaitWrite(command: ByteArray): Boolean",
              [("command", "ByteArray", "送るコマンド")], returns="Boolean",
              summary="SDK のクライアントでは送信キューの順番を待ち、BLE の書き込み結果を返す。",
              related=["sendCommand"]),
            m("captureScreenshot", "suspend fun GlassClient.captureScreenshot(): ByteArray?",
              returns="ByteArray?", summary="対応する開発ファームウェアのグラスから表示画面を取得します。"),
        ],
    },
    {
        "dir": "command-manager",
        "title": "CommandManager",
        "nav_order": 4,
        "summary": "グラスの画面を切り替えたり、コンテンツを送信したり、イベントを購読したりする API です。"
                   "`GlassClient.createCommandManager()` で取得できます。",
        "methods": [
            m("connected", "val connected: StateFlow<Boolean>", returns="StateFlow<Boolean>",
              summary="コマンドを送る前に、グラスとの接続を確認するときに使います。未接続の間は、送信メソッドを呼んでもコマンドを送りません。"),
            m("gestureEvents", "val gestureEvents: SharedFlow<GestureType>", returns="SharedFlow<GestureType>",
              summary="グラスのタッチ操作が流れる。シングルタップ・ダブルタップ・長押しの3種。"
                      "どのページを開いていても届くので、アプリが背面にいる間の操作も拾える。"),
            m("imuData", "val imuData: SharedFlow<CommandManager.ImuData>",
              returns="SharedFlow<CommandManager.ImuData>",
              summary="グラスの動きをアプリで扱うため、`startImuData()` で有効にした6DoFデータを購読できます。",
              related=["startImuData", "stopImuData"]),
            m("imuDataStarted", "val imuDataStarted: StateFlow<Boolean>",
              returns="StateFlow<Boolean>",
              summary="6DoF が流れている間 true。開始・停止の応答で切り替わる。",
              related=["startImuData"]),
            m("micAudio", "val micAudio: SharedFlow<ByteArray>",
              returns="SharedFlow<ByteArray>",
              summary="グラスの音声を、アプリで録音や音声認識に使える形式で受け取ります。配信は `startMicStreaming()` で始めます。",
              related=["startMicStreaming", "stopMicStreaming", "micStreaming"]),
            m("micStreaming", "val micStreaming: StateFlow<Boolean>",
              returns="StateFlow<Boolean>",
              summary="マイクが流れている間 true。",
              related=["startMicStreaming"]),
            m("charging", "val charging: StateFlow<Boolean?>",
              returns="StateFlow<Boolean?>",
              summary="アプリの充電表示など、グラスの充電状態を監視するときに使います。",
              related=["requestSystemStatus"]),
            m("enterHomePage", "fun enterHomePage()",
              summary="グラスをホーム画面に戻す。開いていたページは閉じ、表示していた内容は破棄される。"
                      "機能を止めるときの後片付けに使う。"),
            m("enterTeleprompterPage", "fun enterTeleprompterPage()",
              summary="テレプロンプトページを開く。原稿は sendTeleprompterContent で送る。"
                      "開く前に送った原稿は表示されない。",
              related=["sendTeleprompterContent"]),
            m("sendTeleprompterContent",
              "fun sendTeleprompterContent(content: String)\n"
              "fun sendTeleprompterContent(content: String, percent: Int)",
              [("content", "String", "表示する原稿"),
               ("percent", "Int", "スクロールバーの位置（0..100）")],
              summary="テレプロンプターに原稿の全文を送ります。1パケットに収まらない原稿は SDK が分割して送ります。",
              related=["enterTeleprompterPage", "sendTeleprompterLine"]),
            m("enterTranslatePage", "fun enterTranslatePage()",
              summary="翻訳の画面を開きます。言語と訳文を送る手順は [翻訳の使い方](../../pages/translate.md)を参照してください。",
              related=["sendTranslateContent", "sendTranslateLanguage"]),
            m("sendTranslateContent", "fun sendTranslateContent(content: String)",
              [("content", "String", "表示する訳文。長い分は分割して送られる")],
              summary="翻訳画面の訳文を差し替えます。",
              related=["enterTranslatePage", "sendTranslateLanguage"]),
            m("sendTranslateLanguage", "fun sendTranslateLanguage(source: String, target: String)",
              [("source", "String", "翻訳元の言語コード。`\"ENG\"` などの3文字"),
               ("target", "String", "翻訳先の言語コード。`\"JPN\"` などの3文字")],
              summary="翻訳画面の言語ラベルを切り替えます。画面は切り替わりません。",
              related=["sendTranslateContent"]),
            m("enterAiChatPage", "fun enterAiChatPage()",
              summary="AI アシスタントの画面を開きます。\n\n"
                      "言語の設定と吹き出しの送り方は[AI アシスタントの使い方](../../pages/ai-chat.md)を参照してください。",
              related=["sendAiChatSenderText", "sendAiChatLanguage"]),
            m("sendAiChatText", "fun sendAiChatText(text: String)",
              [("text", "String", "表示する本文")],
              summary="AI アシスタントページに本文だけを送る。"
                      "どちらの吹き出しに出すかも指定できる sendAiChatSenderText の方が確実。",
              related=["enterAiChatPage", "sendAiChatSenderText"]),
            m("sendAiChatStatus", "fun sendAiChatStatus(status: CommandManager.AiChatStatus)",
              [("status", "CommandManager.AiChatStatus", "`GENERATING` か `COMPLETE`")],
              summary="AI 応答の生成状態を送る。`COMPLETE` を送るまでグラスは生成中の表示を続ける。",
              related=["sendAiChatSenderStatus"]),
            m("sendAiChatSenderText",
              "fun sendAiChatSenderText(\n"
              "    sender: CommandManager.AiChatSender,\n"
              "    text: String,\n"
              "    model: CommandManager.AiChatModel? = null,\n"
              ")",
              [("sender", "CommandManager.AiChatSender", "話し手。質問は `USER`、回答は `AI`"),
               ("text", "String", "表示する本文"),
               ("model", "CommandManager.AiChatModel?", "`AI` のときに表示する生成モデル")],
              summary="AI アシスタントの画面に吹き出しを追加します。長い本文は `sendAiChatText()` で続けて送れます。",
              related=["sendAiChatText"]),
            m("sendAiChatSenderStatus",
              "fun sendAiChatSenderStatus(\n"
              "    sender: CommandManager.AiChatSender,\n"
              "    status: CommandManager.AiChatStatus,\n"
              "    model: CommandManager.AiChatModel? = null,\n"
              ")",
              [("sender", "CommandManager.AiChatSender", "吹き出しの主体"),
               ("status", "CommandManager.AiChatStatus", "生成中か完了か"),
               ("model", "CommandManager.AiChatModel?", "`AI` のときに表示する生成モデル")],
              summary="吹き出しの主体と生成状態をまとめて送る。"
                      "回答を流し始める前に `AI` と `GENERATING` を送る。",
              related=["sendAiChatText"]),
            m("openGlassMic", "fun openGlassMic()",
              summary="グラスのマイクを開く。開いている間、音声は "
                      "`GlassClient.addAudioDataEventListener` に届く。"
                      "マイクのチャンネルは接続中のデバイスに合わせて SDK 側で決まる。",
              related=["closeGlassMic"]),
            m("closeGlassMic", "fun closeGlassMic()",
              summary="グラスのマイクを閉じる。openGlassMic と対で呼ぶ。"
                      "閉じ忘れるとグラスは録音を続けるので、画面を離れるときに必ず呼ぶ。",
              related=["openGlassMic"]),
            m("startMicStreaming", "fun startMicStreaming()",
              summary="マイクを開いて、届いた音声をデコードしながら micAudio に流す。"
                      "すでに流れているときは開き直す。生の Opus を自分で扱いたい場合は"
                      "openGlassMic と GlassClient.addAudioDataEventListener を使う。",
              related=["micAudio", "stopMicStreaming"]),
            m("stopMicStreaming", "fun stopMicStreaming()",
              summary="マイクを閉じて micAudio を止める。デコーダも解放する。",
              related=["micAudio", "startMicStreaming"]),
            m("sendMessage", "fun sendMessage(name: String, title: String, time: Long, text: String)",
              [("name", "String", "通知を出したアプリの名前"),
               ("title", "String", "送信者名など、通知の見出し"),
               ("time", "Long", "通知が届いた Unix 時刻（秒）。`System.currentTimeMillis()` を使う場合は1000で割る"),
               ("text", "String", "本文")],
              summary="スマートフォンに届いた通知をグラスに転送します。通知件数は `syncNotificationCount()` で送ります。",
              related=["syncNotificationCount"]),
            m("syncNotificationCount", "fun syncNotificationCount(count: Int)",
              [("count", "Int", "未読の件数")],
              summary="未読通知の件数をグラスに知らせる。ホームの通知バッジに反映される。"
                      "未接続だと捨てられるので connected を見てから送る。",
              related=["sendMessage", "connected"]),
            m("sendDebugPhoneName", "fun sendDebugPhoneName(phoneName: String)",
              [("phoneName", "String", "スマホ本体の Bluetooth 名")],
              summary="開発用。接続元のスマホ名をグラスに送り、グラス側のデバッグ表示で"
                      "どの端末とつながっているか分かるようにする。"),
            m("parseResponse", "fun parseResponse(value: ByteArray)",
              [("value", "ByteArray", "グラスから届いたパケット")],
              summary="グラスから届いたパケットを解析する。"
                      "requestSystemStatus や requestSettingSync の応答を自前で受けるときに使う。"
                      "ジェスチャーや6DoFのように専用の Flow があるものは、そちらを購読すればよい。",
              related=["requestSystemStatus", "requestSettingSync"]),

            # ここから下は新ファーム向けのコマンド
            m("enterEmptyScreenPage", "fun enterEmptyScreenPage()",
              summary="汎用テキスト表示ページを開く。本文は sendEmptyScreenContent で送る。",
              related=["sendEmptyScreenContent"]),
            m("enterImageDisplayPage", "fun enterImageDisplayPage()",
              summary="画像表示ページを開く。技適マークの表示に使っている画面で、"
                      "画像は sendImage で送る。",
              related=["sendImage"]),
            m("sendLayout",
              "fun sendLayout(\n"
              "    mode: CommandManager.LayoutMode,\n"
              "    texts: Map<Int, String> = emptyMap(),\n"
              ")",
              [("mode", "CommandManager.LayoutMode",
                "`FULL` / `TOP_BOTTOM` / `LEFT_RIGHT` / `QUAD`"),
               ("texts", "Map<Int, String>", "領域番号ごとの表示テキスト")],
              summary="分割レイアウトを開き、テキストを置き直します。\n\n"
                      "対応ファームウェア、領域番号、送信時の制限は[分割レイアウトの使い方](../../pages/layout.md)を参照してください。",
              related=["sendLayoutTexts", "closeLayout"]),
            m("sendLayoutTexts", "fun sendLayoutTexts(texts: Map<Int, String>)",
              [("texts", "Map<Int, String>",
                "領域番号ごとの表示テキスト。空文字でその領域を消す")],
              summary="分割レイアウトの一部を更新します。\n\n"
                      "対応ファームウェアと更新時の動作は[分割レイアウトの使い方](../../pages/layout.md)を参照してください。",
              related=["sendLayout", "closeLayout"]),
            m("closeLayout", "fun closeLayout()",
              summary="分割レイアウトを閉じてホームなどに戻す。表示していたテキストは破棄される。"
                      "リモコンの戻る操作やホームへの遷移でも閉じる。",
              related=["sendLayout"]),
            m("sendCanvas",
              "fun sendCanvas(elements: List<CommandManager.CanvasElement>)",
              [("elements", "List<CommandManager.CanvasElement>",
                "配置するテキスト要素")],
              summary="自由配置キャンバスを開き、画像とテキストを消して新しいテキストを配置します。\n\n"
                      "対応ファームウェアと座標・送信の制限は[自由配置キャンバスの使い方](../../pages/canvas.md)を参照してください。",
              related=["sendCanvasElements", "clearCanvas", "closeCanvas"]),
            m("sendCanvasElements",
              "fun sendCanvasElements(elements: List<CommandManager.CanvasElement>)",
              [("elements", "List<CommandManager.CanvasElement>",
                "配置する要素。テキストが空の要素はその id を消す")],
              summary="自由配置キャンバスの一部を更新します。\n\n"
                      "対応ファームウェアと更新時の動作は[自由配置キャンバスの使い方](../../pages/canvas.md)を参照してください。",
              related=["sendCanvas", "clearCanvas", "closeCanvas"]),
            m("sendCanvasImage",
              "fun sendCanvasImage(id: Int, x: Int, y: Int, width: Int, height: Int, grayscale: ByteArray)",
              [("id", "Int", "画像の識別子。同じ ID の画像は座標ごと差し替わる"),
               ("x", "Int", "画像の左上の x 座標"),
               ("y", "Int", "画像の左上の y 座標"),
               ("width", "Int", "画像の幅"),
               ("height", "Int", "画像の高さ"),
               ("grayscale", "ByteArray",
                "`sendImage()` と同じ形式のグレースケール。長さは `width * height` 以上")],
              summary="自由配置キャンバスに画像を置きます。\n\n"
                      "対応ファームウェアと画像の制限は[自由配置キャンバスの使い方](../../pages/canvas.md)を参照してください。",
              related=["removeCanvasImage", "sendCanvas", "clearCanvas"]),
            m("removeCanvasImage", "fun removeCanvasImage(id: Int)",
              [("id", "Int", "消す画像の識別子")],
              summary="置いた画像を消す。テキスト要素と他の id の画像は残る。",
              related=["sendCanvasImage", "clearCanvas"]),
            m("clearCanvas", "fun clearCanvas()",
              summary="キャンバスは開いたまま、全ての要素を消す。画像も一緒に消える。",
              related=["sendCanvas", "sendCanvasImage", "closeCanvas"]),
            m("closeCanvas", "fun closeCanvas()",
              summary="自由配置キャンバスを閉じてホームなどに戻す。表示していた要素は破棄される。"
                      "リモコンの戻る操作やホームへの遷移でも閉じる。",
              related=["sendCanvas"]),
            m("startCanvasAnimation",
              "fun startCanvasAnimation(x: Int, y: Int, width: Int, height: Int, intervalMs: Int)",
              [("x", "Int", "コマの左上の x 座標"),
               ("y", "Int", "コマの左上の y 座標"),
               ("width", "Int", "1コマの幅"),
               ("height", "Int", "1コマの高さ"),
               ("intervalMs", "Int", "1コマの表示時間[ms]")],
              summary="自由配置キャンバスで動画を再生する準備をします。\n\n"
                      "対応ファームウェアと再生時の制限は[自由配置キャンバスの使い方](../../pages/canvas.md)を参照してください。",
              related=["sendCanvasAnimationFrame", "stopCanvasAnimation", "sendCanvasImage"]),
            m("sendCanvasAnimationFrame",
              "fun sendCanvasAnimationFrame(width: Int, height: Int, grayscale: ByteArray)",
              [("width", "Int", "1コマの幅。startCanvasAnimation で宣言した値と揃える"),
               ("height", "Int", "1コマの高さ。startCanvasAnimation で宣言した値と揃える"),
               ("grayscale", "ByteArray",
                "`sendImage()` と同じ形式のグレースケール。長さは `width * height` 以上")],
              summary="自由配置キャンバスで再生するフレームを送ります。\n\n"
                      "対応ファームウェアと再生の流れは[自由配置キャンバスの使い方](../../pages/canvas.md)を参照してください。",
              related=["startCanvasAnimation", "stopCanvasAnimation"]),
            m("stopCanvasAnimation", "fun stopCanvasAnimation()",
              summary="流すのをやめる。リングは解放され、sendCanvasImage の画像が再び使える。",
              related=["startCanvasAnimation", "sendCanvasImage"]),
            m("enterNavigationPage", "fun enterNavigationPage()",
              summary="ナビページを開く。案内内容は sendNaviStatus と sendNavi で送る。",
              related=["sendNaviStatus", "sendNavi"]),
            m("enterGlassAngleAdjustmentPage", "fun enterGlassAngleAdjustmentPage()",
              summary="ヘッドアップ角度調整ページを開く。閾値は sendWakeupTiltThreshold で送る。",
              related=["sendWakeupTiltThreshold"]),
            m("enterImuDebugPage", "fun enterImuDebugPage()",
              summary="IMU・照度のデバッグページを開く。"),
            m("sendTeleprompterLine",
              "fun sendTeleprompterLine(text: String, percent: Int, scrollUp: Boolean = false)",
              [("text", "String", "追記する1行"),
               ("percent", "Int", "スクロールバーの位置（0..100）"),
               ("scrollUp", "Boolean", "`true` で1行上へ、`false` で1行下へスクロールさせる")],
              summary="テレプロンプトに1行だけ追記する。全文を送り直す sendTeleprompterContent と違い、"
                      "読み上げに合わせて差分だけを流すのに使う。",
              related=["sendTeleprompterContent"]),
            m("sendTeleprompterStatus",
              "fun sendTeleprompterStatus(\n"
              "    status: CommandManager.TeleprompterStatus,\n"
              "    mode: CommandManager.TeleprompterMode,\n"
              ")",
              [("status", "CommandManager.TeleprompterStatus", "`READY` / `STARTED` / `PAUSED`"),
               ("mode", "CommandManager.TeleprompterMode",
                "`TELEPROMPT` / `TRANSCRIPT` / `TRANSLATION`")],
              summary="読み上げの進行に合わせて、テレプロンプターの再生状態を表示モードとともに更新します。",
              related=["sendTeleprompterTime"]),
            m("sendTeleprompterTime", "fun sendTeleprompterTime(time: String)",
              [("time", "String", "`mm:ss` 形式の5文字。短ければ先頭を0埋め、長ければ切り捨てる")],
              summary="再生開始からの経過時間を送る。",
              related=["sendTeleprompterStatus"]),
            m("clearInscriptionText", "fun clearInscriptionText()",
              summary="テレプロンプターと翻訳は、グラス上のテキスト用バッファを共有します。この API で、表示中のテキストを消せます。",
              related=["sendTeleprompterContent", "sendTranslateContent"]),
            m("sendEmptyScreenContent", "fun sendEmptyScreenContent(content: String)",
              [("content", "String", "表示する本文")],
              summary="汎用テキスト表示ページに本文を送る。200バイトを超える分は分割して送られる。",
              related=["enterEmptyScreenPage"]),
            m("sendImage", "fun sendImage(width: Int, height: Int, grayscale: ByteArray)",
              [("width", "Int", "画像の幅（ピクセル）"),
               ("height", "Int", "画像の高さ（ピクセル）"),
               ("grayscale", "ByteArray",
                "1画素1バイトのグレースケール（輝度 0〜255）。左上から行優先に並べ、長さは `width * height` 以上です。<br>幅と高さは各1〜196ピクセルです。範囲外の寸法や、長さが足りない画素データは SDK が送信前に拒否します。")],
              summary="グラスに画像を単独で表示するときに使います。",
              related=["enterImageDisplayPage"]),
            m("sendAiChatLanguage", "fun sendAiChatLanguage(languageCode: String)",
              [("languageCode", "String", '`"JPN"` / `"ENG"` / `"CHS"` / `"CHT"` 等の3文字')],
              summary="AI アシスタントの本文に使うフォントの言語を指定します。\n\n"
                      "指定するタイミングは[AI アシスタントを開く手順](../../pages/ai-chat.md#開く)を参照してください。",
              related=["enterAiChatPage"]),
            m("clearAiChat", "fun clearAiChat()",
              summary="AI アシスタントの表示を消し、先頭に戻します。\n\n"
                      "対応するファームウェアは[AI アシスタントの消去手順](../../pages/ai-chat.md#消すやめる)を参照してください。",
              related=["clearAiChatLegacy"]),
            m("clearAiChatLegacy", "fun clearAiChatLegacy()",
              summary="古いファームウェアで AI アシスタントの表示を空にします。グラスには履歴が残ります。\n\n"
                      "使い分けは[AI アシスタントの消去手順](../../pages/ai-chat.md#消すやめる)を参照してください。",
              related=["clearAiChat"]),
            m("sendNaviStatus", "fun sendNaviStatus(status: CommandManager.NaviStatus)",
              [("status", "CommandManager.NaviStatus", "`READY` / `START` / `ARRIVED`")],
              summary="ナビ画面を待機、案内中、到着の各状態に切り替えます。\n\n"
                      "各状態での表示は[ナビを開いて送る手順](../../pages/navigation.md#開いて送る)を参照してください。",
              related=["enterNavigationPage", "sendNavi"]),
            m("sendNaviCourse", "fun sendNaviCourse(courseDegrees: Double)",
              [("courseDegrees", "Double", "進行方向[度]。0以上360未満。北を0として時計回り")],
              summary="スマートフォンの GPS 進行方向で、ナビ中のグラスのジャイロのずれを補正します。\n\n"
                      "送信のタイミングは[ナビで方位を送り続ける手順](../../pages/navigation.md#方位を送り続ける)を参照してください。",
              related=["sendNaviStatus"]),
            m("sendNaviLanguage", "fun sendNaviLanguage(languageCode: String)",
              [("languageCode", "String", '`"JPN"` / `"ENG"` 等の3文字')],
              summary="ナビ画面の表示言語を通知する。到着時刻ラベル等の切り替えに使われ、"
                      "画面遷移や表示状態には影響しない。",
              related=["enterNavigationPage"]),
            m("sendNavi",
              "fun sendNavi(\n"
              "    maneuverIcon: CommandManager.ManeuverIcon,\n"
              "    instructionText: String,\n"
              "    distanceText: String,\n"
              "    estimatedArrivalText: String,\n"
              "    timeAndDistanceText: String,\n"
              "    bitmapWidth: Int? = null,\n"
              "    bitmapHeight: Int? = null,\n"
              "    grayscale: ByteArray? = null,\n"
              ")",
              [("maneuverIcon", "CommandManager.ManeuverIcon",
                "次のポイントの進行方向アイコン。`TURN_LEFT` / `STRAIGHT` など"),
               ("instructionText", "String", "次のポイントでの指示。「○○を右折」など"),
               ("distanceText", "String", "次のポイントまでの距離。「300m」など"),
               ("estimatedArrivalText", "String", "予想到着時刻"),
               ("timeAndDistanceText", "String", "画面左下に出す残り時間と距離"),
               ("bitmapWidth", "Int?", "小型地図の幅（ピクセル）"),
               ("bitmapHeight", "Int?", "小型地図の高さ（ピクセル）"),
               ("grayscale", "ByteArray?",
                "小型地図の画素データ。形式は `sendImage()` と同じです。<br>地図を付ける場合は、幅と高さに正の値を指定してください。いずれかの寸法が未指定か255ピクセルを超える場合、または画素データが `bitmapWidth * bitmapHeight` バイト未満の場合、SDK は送信を拒否します。<br>地図を付けない場合は、両寸法と画素データを省略できます。`grayscale` が `null` なら、SDK は寸法を渡されても送信データに含めません。")],
              summary="次の曲がり角など、現在の案内を更新します。\n\n"
                      "案内を表示する条件は[ナビを開いて送る手順](../../pages/navigation.md#開いて送る)を参照してください。",
              related=["enterNavigationPage", "sendNaviStatus", "sendNaviLargeImage"]),
            m("sendNaviLargeImage",
              "fun sendNaviLargeImage(width: Int, height: Int, grayscale: ByteArray)",
              [("width", "Int", "画像の幅"),
               ("height", "Int", "画像の高さ"),
               ("grayscale", "ByteArray",
                "1画素1バイトのグレースケール。長さは `width * height` 以上")],
              summary="ナビ画面に全体ルートの地図画像を送る。sendNavi に載せる地図より"
                      "大きいサイズを扱える。",
              related=["sendNavi"]),
            m("sendAdjust",
              "fun sendAdjust(\n"
              "    status: CommandManager.AdjustStatus,\n"
              "    imageType: CommandManager.AdjustImageType,\n"
              ")",
              [("status", "CommandManager.AdjustStatus", "`SHOW` / `CLOSE`"),
               ("imageType", "CommandManager.AdjustImageType",
                "`HOME` / `NAVIGATE` / `TELEPROMPT`")],
              summary="画面位置調整用の画像の表示を制御する。"),
            m("sendWakeupTiltThreshold", "fun sendWakeupTiltThreshold(degrees: Int)",
              [("degrees", "Int", "しきい値[度]。0..65535")],
              summary="ヘッドアップでウェイクアップする傾きのしきい値を設定する。",
              related=["enterGlassAngleAdjustmentPage"]),
            m("sendSettingPageVisibility", "fun sendSettingPageVisibility(show: Boolean)",
              [("show", "Boolean", "`true` で表示、`false` で非表示")],
              summary="グラス側の設定画面の表示・非表示を通知する。"),
            m("sendSetting",
              "fun sendSetting(name: String, value: Int)\n"
              "fun sendSetting(name: String, value: Boolean)\n"
              "fun sendSetting(name: String, value: String)\n"
              "fun sendSetting(name: String, value: ByteArray)",
              [("name", "String", "設定キー。`CommandManager.SettingKey` の定数を使う"),
               ("value", "Int / Boolean / String / ByteArray", "設定値")],
              summary="グラスの設定値を書き換える。値の型ごとにグラスへ送る型が変わるため、"
                      "文字列とバイト列は別の overload になっている。",
              related=["requestSettingSync"]),
            m("requestSettingSync", "fun requestSettingSync()",
              summary="全設定値の送信をグラスに要求する。応答は parseResponse で受ける。",
              related=["sendSetting", "parseResponse"]),
            m("startImuData", "fun startImuData()",
              summary="グラスからアプリへの 6DoF データの送信を始めます。データは `imuData` で受け取れます。",
              note="切断するとグラスは送信を止めます。再接続後も受け取るには、もう一度呼んでください。[対応ファームウェア](../../pages/index.md#対応ファームウェア)を参照してください。",
              related=["imuData", "stopImuData"]),
            m("stopImuData", "fun stopImuData()",
              summary="6DoF の送信を止める。",
              related=["imuData", "startImuData"]),
            m("syncTime", "fun syncTime()",
              summary="端末の現在時刻をグラスに同期する。ホーム画面の時計に反映される。"),
            m("syncWeather", "fun syncWeather(type: CommandManager.WeatherType, value: Int)",
              [("type", "CommandManager.WeatherType", "`TEMPERATURE` か `ICON`"),
               ("value", "Int", "気温、または天気アイコンの種別")],
              summary="天気情報をグラスに同期する。気温とアイコンは別々に送る。"),
            m("requestSystemStatus", "fun requestSystemStatus()",
              summary="グラスにバッテリー残量、装着状態、充電状態の通知を要求します。接続後に SDK が一度要求します。残量は `batteryLevel`、充電状態は `charging` に反映します。装着状態は `parseResponse()` で受け取れます。",
              related=["batteryLevel", "charging", "parseResponse"]),
            m("batteryLevel", "val batteryLevel: StateFlow<Int?>",
              returns="StateFlow<Int?>",
              summary="アプリでグラスのバッテリー残量を監視できます。取り直す場合は `requestSystemStatus()` を呼んでください。",
              related=["requestSystemStatus", "charging"]),
            m("requestHomeLayout", "fun requestHomeLayout()",
              summary="グラスのホーム画面の配置を問い合わせる。応答は homeLayout に流れる。",
              note="ファームウェアの FEATURE_VERSION 1.5.0 以上が必要。編集前に応答を確認する。",
              related=["homeLayout", "sendHomeLayout"]),
            m("homeLayout", "val homeLayout: SharedFlow<PacketCommandUtils.Response.HomeLayout>",
              returns="SharedFlow<PacketCommandUtils.Response.HomeLayout>",
              summary="問い合わせや配置の変更に対して、グラスから返ったホーム画面の状態を購読する。",
              related=["requestHomeLayout", "sendHomeLayout"]),
            m("sendHomeLayout", "fun sendHomeLayout(placements: List<PacketCommandUtils.HomeLayoutKey.Placement>)",
              [("placements", "List<PacketCommandUtils.HomeLayoutKey.Placement>", "要素の位置と表示状態")],
              summary="ホーム画面の配置を更新します。配置は再接続後も残ります。",
              note="requestHomeLayout に応答があることを先に確認し、座標を 576 × 360 の範囲に収める。",
              related=["requestHomeLayout", "resetHomeLayout"]),
            m("resetHomeLayout", "fun resetHomeLayout()",
              summary="ホーム画面の配置を既定に戻し、追加したコンテンツを消す。",
              related=["clearHomeLayoutContent"]),
            m("clearHomeLayoutContent", "fun clearHomeLayoutContent()",
              summary="ホーム画面に追加した画像・テキスト・アニメーションを消す。配置は保つ。",
              related=["resetHomeLayout"]),
            m("sendHomeLayoutImage", "fun sendHomeLayoutImage(id: Int, x: Int, y: Int, width: Int, height: Int, grayscale: ByteArray)",
              [("id", "Int", "画像の ID。0〜7。同じ ID の画像を差し替える"), ("x", "Int"), ("y", "Int"), ("width", "Int"), ("height", "Int"),
               ("grayscale", "ByteArray", "1 画素 1 バイトのグレースケール画像")],
              summary="ホーム画面の要素の背面に画像を表示します。",
              note="画像は再起動や BLE の再接続で消える。",
              related=["transferHomeLayoutImage", "removeHomeLayoutImage"]),
            m("transferHomeLayoutImage",
              "suspend fun transferHomeLayoutImage(id: Int, x: Int, y: Int, width: Int, height: Int, grayscale: ByteArray): Boolean",
              [("id", "Int"), ("x", "Int"), ("y", "Int"), ("width", "Int"), ("height", "Int"), ("grayscale", "ByteArray")],
              returns="Boolean",
              summary="ホーム画面への画像転送で、すべての BLE 書き込みの完了を待つときに使います。",
              related=["sendHomeLayoutImage"]),
            m("removeHomeLayoutImage", "fun removeHomeLayoutImage(id: Int)", [("id", "Int", "消す画像の ID")],
              summary="ホーム画面から指定した画像を消す。", related=["sendHomeLayoutImage"]),
            m("sendHomeLayoutText",
              "fun sendHomeLayoutText(id: Int, font: PacketCommandUtils.HomeLayoutKey.TextFont, x: Int, y: Int, width: Int, height: Int, text: String)",
              [("id", "Int", "テキストの ID。0〜7"), ("font", "PacketCommandUtils.HomeLayoutKey.TextFont"),
               ("x", "Int"), ("y", "Int"), ("width", "Int"), ("height", "Int"),
               ("text", "String", "表示する本文。指定した矩形内で折り返す")],
              summary="ホーム画面の要素の前面に白いテキストを重ねます。",
              note="本文を含めて約 190 バイトまで。テキストは再起動や BLE の再接続で消える。",
              related=["removeHomeLayoutText"]),
            m("removeHomeLayoutText", "fun removeHomeLayoutText(id: Int)", [("id", "Int", "消すテキストの ID")],
              summary="ホーム画面から指定したテキストを消す。", related=["sendHomeLayoutText"]),
            m("startHomeLayoutAnimation", "fun startHomeLayoutAnimation(x: Int, y: Int, width: Int, height: Int, intervalMs: Int)",
              [("x", "Int"), ("y", "Int"), ("width", "Int"), ("height", "Int"), ("intervalMs", "Int", "フレームの表示時間")],
              summary="ホーム画面にアニメーションを表示する準備をします。",
              note="再生用のバッファを他の画面と共用するため、ホームを離れる前に停止する。",
              related=["sendHomeLayoutAnimationFrame", "stopHomeLayoutAnimation"]),
            m("sendHomeLayoutAnimationFrame",
              "suspend fun sendHomeLayoutAnimationFrame(width: Int, height: Int, grayscale: ByteArray, "
              "intervalMs: Int, maxBusyRetries: Int = CommandManager.DEFAULT_HOME_LAYOUT_BUSY_RETRIES): CommandManager.HomeLayoutFrameResult",
              [("width", "Int"), ("height", "Int"), ("grayscale", "ByteArray"),
               ("intervalMs", "Int", "`BUSY` を受け取ってから再送するまでの時間（ミリ秒）"),
               ("maxBusyRetries", "Int", "`BUSY` が続いた場合の再送回数の上限")],
              returns="CommandManager.HomeLayoutFrameResult",
              summary="ホーム画面で再生するアニメーションのフレームを送ります。",
              note="グラスが BUSY を返す間は指定間隔を空けて再送し、上限に達すると BUSY を返す。",
              related=["startHomeLayoutAnimation", "stopHomeLayoutAnimation"]),
            m("stopHomeLayoutAnimation", "fun stopHomeLayoutAnimation()",
              summary="ホーム画面のアニメーションを止め、再生用のバッファを解放する。",
              related=["startHomeLayoutAnimation"]),
        ],
    },
    {
        "dir": "sdk-activity-host",
        "title": "SdkActivityHost",
        "nav_order": 5,
        "summary": "Android で、`Activity` が必要な処理をアプリ側に任せるためのシングルトンです。",
        "methods": [
            m(
                "showBleDeviceSelectionDialog",
                "var showBleDeviceSelectionDialog: ((Context, (String?) -> Unit) -> Unit)?",
                returns="((Context, (String?) -> Unit) -> Unit)?",
            ),
        ],
    },
    {
        "dir": "sdk-device-persistence",
        "title": "SdkDevicePersistence",
        "nav_order": 6,
        "summary": "前回接続したデバイス ID の保存先をアプリで指定するためのインターフェースです。",
        "methods": [
            m("lastDeviceId", "var lastDeviceId: String?", returns="String?"),
        ],
    },
    {
        "dir": "ble",
        "title": "BLE (Android)",
        "nav_order": 7,
        "summary": "Android の Companion Device Manager と連携する API です。",
        "methods": [
            m(
                "BleCompanionDeviceService.connectToLastDevice",
                "fun BleCompanionDeviceService.Companion.connectToLastDevice(context: Context)",
                [("context", "Context")],
            ),
            m(
                "BleDeviceSelector.showDialog",
                "fun showDialog(scope: CoroutineScope, singleTarget: Boolean, callback: (String?) -> Unit)",
                [("scope", "CoroutineScope"), ("singleTarget", "Boolean"), ("callback", "(String?) -> Unit")],
                summary="Android の Companion Device Manager で接続先のグラスを選びます。",
                note="`BleDeviceSelector` は `Activity` のコンテキストで作ります。選択画面から戻ったら、同じインスタンスの "
                     "`BleDeviceSelector.onActivityResult()` に結果を渡してください。",
                related=["BleDeviceSelector.onActivityResult"],
            ),
            m(
                "BleDeviceSelector.onActivityResult",
                "fun onActivityResult(requestCode: Int, resultCode: Int, data: Intent?, scope: CoroutineScope): Boolean",
                [("requestCode", "Int"), ("resultCode", "Int"), ("data", "Intent?"), ("scope", "CoroutineScope")],
                "Boolean",
                ["BleDeviceSelector.showDialog"],
            ),
        ],
    },
]


def slug(name):
    tail = name.split(".")[-1]
    return re.sub(r"(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])", "-", tail).lower()


def heading(type_title, name):
    if "." in name:
        return name
    if type_title == "GlassManager" and name == "getGlassManager":
        return name
    return f"{type_title}.{name}"


def method_page(group, meth, nav_order):
    lines = [
        "---",
        f"title: {meth['name']}",
        f"parent: {group['title']}",
        f"grandparent: {API_TITLE}",
        f"nav_order: {nav_order}",
        "---",
        "",
        f"# {heading(group['title'], meth['name'])}",
        "",
        "{: .warning }",
        "> このページは執筆中です。",
        "",
        "```kotlin",
        meth["sig"],
        "```",
        "",
        "## 概要",
        "",
        meth["summary"] or "<!-- WIP -->",
        "",
    ]
    if meth["summary"]:
        # 本文を書いたページに執筆中の警告は出さない
        lines = [x for x in lines if x not in ("{: .warning }", "> このページは執筆中です。")]
        lines = [x for i, x in enumerate(lines) if x or lines[i - 1 : i] != [""]]
    if meth["note"]:
        lines += ["{: .note }", f"> {meth['note']}", ""]
    if meth["params"]:
        lines += ["## 引数", "", "| 名前 | 型 | 説明 |", "|---|---|---|"]
        lines += [
            f"| `{n}` | `{t}` | {d or '<!-- WIP -->'} |" for n, t, d in meth["params"]
        ]
        lines += [""]
    lines += [
        "## 戻り値",
        "",
        f"`{meth['returns']}`",
        "",
        "## 使用例",
        "",
        f"<!-- snippet: {heading(group['title'], meth['name'])} -->",
        "<!-- WIP -->",
        "<!-- /snippet -->",
        "",
    ]
    if meth["related"]:
        lines += ["## 関連", ""]
        lines += [f"- [{r}]({slug(r)}.md)" for r in meth["related"]]
        lines += [""]
    return "\n".join(lines)


def table_sig(sig):
    """複数行のシグネチャを表のセルに収める。

    Markdown の表は改行でセルが切れる。宣言そのものの折り返しは1行に畳み、
    オーバーロードのように宣言が複数あるものは `<br>` で分ける。
    """
    decls = []
    for line in sig.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if decls and not stripped.startswith(("fun ", "val ", "var ")):
            decls[-1] += " " + stripped
        else:
            decls.append(stripped)
    flat = [d.replace("( ", "(").replace(", )", ")").replace(" )", ")") for d in decls]
    return "<br>".join(f"`{d}`" for d in flat)


def type_index(group):
    lines = [
        "---",
        f"title: {group['title']}",
        f"parent: {API_TITLE}",
        f"nav_order: {group['nav_order']}",
        "has_children: true",
        "---",
        "",
        f"# {group['title']}",
        "",
        group["summary"],
        "",
        "| メソッド | シグネチャ |",
        "|---|---|",
    ]
    lines += [f"| [{x['name']}]({slug(x['name'])}.md) | {table_sig(x['sig'])} |"
              for x in group["methods"]]
    lines += [""]
    return "\n".join(lines)


def api_index():
    lines = [
        "---",
        f"title: {API_TITLE}",
        "nav_order: 4",
        "has_children: true",
        "---",
        "",
        f"# {API_TITLE}",
        "",
        "SABERA App SDK が Android と iOS 向けに公開している Kotlin API です。"
        "[更新履歴](../api-history.md)で SDK の変更点を確認できます。",
        "",
        "| 型 | 説明 |",
        "|---|---|",
    ]
    lines += [f"| [{g['title']}]({g['dir']}/) | {g['summary']} |" for g in SPEC]
    lines += [""]
    return "\n".join(lines)


def link_index():
    """`_plugins/api_autolink.rb` が読む、名前 → ページの対応表。

    同じ名前が複数の型にある場合（`connected` など）はどちらを指すか決められないため、
    裸の名前では引けなくし、`GlassClient.connected` の形だけを残す。
    """
    entries = {}
    ambiguous = set()
    for group in SPEC:
        for meth in group["methods"]:
            url = f"/api/{group['dir']}/{slug(meth['name'])}.html"
            qualified = heading(group["title"], meth["name"])
            bare = meth["name"].split(".")[-1]
            for key in {qualified, meth["name"], bare}:
                if key in entries and entries[key] != url:
                    ambiguous.add(key)
                entries[key] = url
    for group in SPEC:
        entries[group["title"]] = f"/api/{group['dir']}/"

    lines = ["# scripts/gen-api-docs.py が生成する。直接編集しない。"]
    for key in sorted(entries.keys() - ambiguous):
        lines += [f'"{key}": "{entries[key]}"']
    return "\n".join(lines) + "\n"


def sync_nav_order(path, body):
    want = re.search(r"^nav_order: (\d+)$", body, re.M)
    current = path.read_text(encoding="utf-8")
    if want is None or re.search(r"^nav_order: \d+$", current, re.M) is None:
        return
    updated = re.sub(r"^nav_order: \d+$", want.group(0), current, count=1, flags=re.M)
    if updated != current:
        path.write_text(updated, encoding="utf-8")


def write(path, body, force, stats):
    if path.exists() and not force:
        # メソッドが増えると後ろのページの並び順がずれるので、nav_order だけは追従させる
        sync_nav_order(path, body)
        stats["skipped"] += 1
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body, encoding="utf-8")
    stats["written"] += 1


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--force", action="store_true", help="既存ファイルを上書きする")
    args = parser.parse_args()

    stats = {"written": 0, "skipped": 0}
    write(DOCS / "api" / "index.md", api_index(), args.force, stats)
    for group in SPEC:
        base = DOCS / "api" / group["dir"]
        # 型のindexは表だけの生成物なので常に作り直す
        write(base / "index.md", type_index(group), True, stats)
        for i, meth in enumerate(group["methods"], start=1):
            write(base / f"{slug(meth['name'])}.md", method_page(group, meth, i), args.force, stats)

    # 対応表は SPEC から機械的に決まるので、常に作り直す
    index_path = DOCS / "_data" / "api_links.yml"
    index_path.parent.mkdir(parents=True, exist_ok=True)
    index_path.write_text(link_index(), encoding="utf-8")

    print(f"written={stats['written']} skipped={stats['skipped']}")


if __name__ == "__main__":
    main()
