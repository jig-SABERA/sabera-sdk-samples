---
title: parseResponse
parent: CommandManager
grandparent: API リファレンス
nav_order: 26
---

# CommandManager.parseResponse

```kotlin
fun parseResponse(value: ByteArray)
```

## 概要

グラスから届いたパケットを解析します。`requestSystemStatus()` や `requestSettingSync()` の応答をアプリで処理するときに使います。ジェスチャーや 6DoF のように専用の Flow がある場合は、その Flow を購読してください。

## 引数

| 名前 | 型 | 説明 |
|---|---|---|
| `value` | `ByteArray` | グラスから届いたパケット |

## 戻り値

`Unit`

## 使用例

<!-- snippet: CommandManager.parseResponse -->
<!-- WIP -->
<!-- /snippet -->

## 関連

- [requestSystemStatus](request-system-status.md)
- [requestSettingSync](request-setting-sync.md)
