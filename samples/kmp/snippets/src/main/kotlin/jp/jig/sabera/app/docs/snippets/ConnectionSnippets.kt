package jp.jig.sabera.app.docs.snippets

import android.content.Context
import android.content.Intent
import android.util.Log
import app.jigglass.glass.GlassClient
import app.jigglass.glass.GlassManager
import app.jigglass.glass.GlassesSDK
import app.jigglass.glass.captureScreenshot
import app.jigglass.glass.getGlassManager
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.launch

/** 接続と切断に関するコード例。 */
internal object ConnectionSnippets {

    // #snippet GlassClient.captureScreenshot
    fun configureScreenCapture() {
        GlassesSDK.setProd(false)
        GlassesSDK.setSubscribeDeviceLogOnConnect(true)
    }

    suspend fun captureScreen(client: GlassClient): ByteArray? = client.captureScreenshot()
    // #endsnippet

    fun obtainManager(context: Context): GlassManager {
        // #snippet getGlassManager
        val manager = getGlassManager(context)
        // #endsnippet
        return manager
    }

    fun observeConnection(manager: GlassManager, scope: CoroutineScope) {
        // #snippet GlassManager.connectedDevice
        scope.launch {
            manager.connectedDevice.collect { client ->
                if (client != null) {
                    // 接続済み。ここで CommandManager を作る
                } else {
                    // 未接続
                }
            }
        }
        // #endsnippet
    }

    fun reconnectToLast(manager: GlassManager, scope: CoroutineScope) {
        // #snippet GlassManager.lastConnectedDevice
        val last = manager.lastConnectedDevice
        if (last != null) {
            scope.launch { manager.connect(last) }
        }
        // #endsnippet
    }

    fun observeConnecting(manager: GlassManager, scope: CoroutineScope) {
        // #snippet GlassManager.isConnecting
        scope.launch {
            manager.isConnecting.collect { connecting ->
                Log.d("sample", "connecting: $connecting")
            }
        }
        // #endsnippet
    }

    fun canReconnect(manager: GlassManager): Boolean {
        // #snippet GlassManager.hasLastConnectedDevice
        val canReconnect = manager.hasLastConnectedDevice
        // #endsnippet
        return canReconnect
    }

    fun observeDialogPresented(manager: GlassManager, scope: CoroutineScope) {
        // #snippet GlassManager.selectionDialogPresented
        scope.launch {
            manager.selectionDialogPresented.collect {
                // OS のデバイス選択ダイアログが表示された
            }
        }
        // #endsnippet
    }

    fun observeDisplayName(manager: GlassManager, scope: CoroutineScope) {
        // #snippet GlassManager.externalDisplayNameChanged
        scope.launch {
            manager.externalDisplayNameChanged.collect { name ->
                Log.d("sample", "display name: $name")
            }
        }
        // #endsnippet
    }

    suspend fun selectAndConnect(manager: GlassManager, activity: Context): GlassClient? {
        // #snippet GlassManager.showAutomaticSelectionDialog
        // 第1引数は Activity。Application Context を渡すとダイアログが出ない
        val client = manager.showAutomaticSelectionDialog(activity)
        // #endsnippet
        return client
    }

    suspend fun connect(manager: GlassManager, client: GlassClient) {
        // #snippet GlassManager.connect
        manager.connect(client)
        // #endsnippet
    }

    suspend fun disconnect(manager: GlassManager, client: GlassClient) {
        // #snippet GlassManager.disconnect
        manager.disconnect(client)
        // #endsnippet
    }

    suspend fun pauseConnection(manager: GlassManager, client: GlassClient): Boolean {
        // #snippet GlassManager.pauseConnection
        val paused = manager.pauseConnection(glassClient = client)
        // #endsnippet
        return paused
    }

    suspend fun resumeConnection(manager: GlassManager): Boolean {
        // #snippet GlassManager.resumeConnection
        val requested = manager.resumeConnection()
        // #endsnippet
        return requested
    }

    fun observePause(manager: GlassManager, scope: CoroutineScope) {
        // #snippet GlassManager.isConnectionPaused
        scope.launch {
            manager.isConnectionPaused.collect { paused ->
                Log.d("sample", "connection paused: $paused")
            }
        }
        // #endsnippet
    }

    suspend fun forget(manager: GlassManager, client: GlassClient) {
        // #snippet GlassManager.disconnectAndClearBond
        manager.disconnectAndClearBond(client)
        // #endsnippet
    }

    suspend fun connectById(manager: GlassManager, deviceId: String) {
        // #snippet GlassManager.createClientFromDeviceID
        val client = manager.createClientFromDeviceID(deviceId)
        if (client != null) {
            manager.connect(client)
        }
        // #endsnippet
    }

    fun onDeviceGone(manager: GlassManager, deviceId: String) {
        // #snippet GlassManager.onDeviceDisappear
        manager.onDeviceDisappear(deviceId)
        // #endsnippet
    }

    fun onAssociationResult(manager: GlassManager, intent: Intent) {
        // #snippet GlassManager.registerDeviceFromIntent
        manager.registerDeviceFromIntent(intent)
        // #endsnippet
    }
}
