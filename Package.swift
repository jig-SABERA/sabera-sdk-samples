// swift-tools-version:5.9
import PackageDescription

// BEGIN KMMBRIDGE VARIABLES BLOCK (do not edit)
let remoteKotlinUrl = "https://sdk.sabera.glass/maven/jp/jig/sabera/app/sdk/sabera-app-core-kmmbridge/1.3.0/sabera-app-core-kmmbridge-1.3.0.zip"
let remoteKotlinChecksum = "2726f0665358bb5311ded70e918be6cafc758b34622714371170d2b5b7fda755"
let packageName = "SaberaAppSDK"
// END KMMBRIDGE BLOCK

let remoteBridgeUrl = "https://sdk.sabera.glass/maven/jp/jig/sabera/app/sdk/sabera-app-bridge/1.3.0/sabera-app-bridge-1.3.0.zip"
let remoteBridgeChecksum = "962fcbfb454fa15af590d04bc76a5a1d7a18c230c19c787b949e91f158e8e996"
let remoteOpusUrl = "https://sdk.sabera.glass/maven/jp/jig/sabera/app/sdk/sabera-app-opus/1.3.0/sabera-app-opus-1.3.0.zip"
let remoteOpusChecksum = "c8d349d31943f87d1a2212bc0a83327260ff46bea21b3cf15882566b07799d75"
let bridgeTargetName = "SaberaIOSBridge"
let opusTargetName = "OggOpus"

let package = Package(
    name: packageName,
    platforms: [
        .iOS(.v13)
    ],
    products: [
        .library(
            name: packageName,
            targets: [packageName]
        ),
        .library(
            name: "SaberaIOS",
            targets: [bridgeTargetName, packageName, opusTargetName]
        ),
    ],
    targets: [
        .binaryTarget(
            name: packageName,
            url: remoteKotlinUrl,
            checksum: remoteKotlinChecksum
        )
        ,
        .binaryTarget(
            name: bridgeTargetName,
            url: remoteBridgeUrl,
            checksum: remoteBridgeChecksum
        ),
        .binaryTarget(
            name: opusTargetName,
            url: remoteOpusUrl,
            checksum: remoteOpusChecksum
        ),
    ]
)
