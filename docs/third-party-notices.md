---
title: サードパーティ表記
nav_order: 8
---

# サードパーティ表記

SDK の配布物に含まれる第三者のソフトウェアと、アプリへのライセンス表記について説明します。

## Opus (libopus)

| 項目 | 内容 |
|---|---|
| バージョン | 1.5.2（SDK 1.2.1） |
| ライセンス | BSD 3-Clause |
| 配布物 | Android 版（`sabera-app-core-android` の AAR） |
| 格納先 | AAR 内の `jni/{arm64-v8a,armeabi-v7a}/libopusdecoder.so`。libopus はこの JNI ラッパーに静的に組み込まれています。 |

SDK はグラスから届く Opus 音声を libopus で PCM に変換し、`startMicStreaming()` で受け取れるようにします。
アプリでマイクを使わない場合も、AAR を組み込んだ配布物には libopus が含まれます。

### アプリ側でやること

BSD 3-Clause は、バイナリを再配布する際に、著作権表示・条件文・免責を配布物に付属する文書などに掲載することを求めます。ソースコードの公開は不要です。

SDK を組み込んだアプリを配布するときは、以下の全文をアプリのライセンス画面などに載せてください。Android の libopus は AAR 内のバイナリに組み込まれています。AboutLibraries などが Gradle の依存関係から作成する一覧には、手動で追加してください。

特許はロイヤリティフリーで許諾されています。[Opus のライセンス](https://opus-codec.org/license/)

### 全文

```
Copyright 2001-2023 Xiph.Org, Skype Limited, Octasic,
                    Jean-Marc Valin, Timothy B. Terriberry,
                    CSIRO, Gregory Maxwell, Mark Borgerding,
                    Erik de Castro Lopo, Mozilla, Amazon

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions
are met:

- Redistributions of source code must retain the above copyright
notice, this list of conditions and the following disclaimer.

- Redistributions in binary form must reproduce the above copyright
notice, this list of conditions and the following disclaimer in the
documentation and/or other materials provided with the distribution.

- Neither the name of Internet Society, IETF or IETF Trust, nor the
names of specific contributors, may be used to endorse or promote
products derived from this software without specific prior written
permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
``AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR
A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT OWNER
OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL,
EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO,
PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR
PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF
LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING
NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS
SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

Opus is subject to the royalty-free patent licenses which are
specified at:

Xiph.Org Foundation:
https://datatracker.ietf.org/ipr/1524/

Microsoft Corporation:
https://datatracker.ietf.org/ipr/1914/

Broadcom Corporation:
https://datatracker.ietf.org/ipr/1526/
```
