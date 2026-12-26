#!/usr/bin/env bash
set -eu
umask 077
cd "$(dirname "$0")"
jarfile=${ANDROID_JAR:-${ANDROID_HOME:-}/platforms/android-28/android.jar}
tools=${BUILD_TOOLS:-${ANDROID_HOME:-}/build-tools/34.0.0}
export PATH="${JAVA_HOME:-}/bin:$tools:$PATH"
test -f "$jarfile" || { echo "Set ANDROID_HOME or ANDROID_JAR" >&2; exit 1; }
mkdir -p build
out=$(mktemp -d "$PWD/build/run.XXXXXX")
mkdir "$out/classes"
javac --release 8 -cp "$jarfile" -d "$out/classes" src/local/hikpilot/Pilot.java
d8 --min-api 26 --lib "$jarfile" --output "$out" "$out"/classes/local/hikpilot/*.class
aapt package -f -M AndroidManifest.xml -S res -I "$jarfile" -F "$out/raw.apk"
(cd "$out" && aapt add raw.apk classes.dex)
zipalign -f 4 "$out/raw.apk" "$out/aligned.apk"
keys="${XDG_DATA_HOME:-$HOME/.local/share}/hikpilot-dev"
mkdir -p "$keys"
if [ ! -f "$keys/key.p12" ]; then
    if [ ! -f "$keys/key.pass" ]; then openssl rand -hex 24 > "$keys/key.pass"; fi
    keytool -genkeypair -keystore "$keys/key.p12" -storepass:file "$keys/key.pass" -alias dev -keyalg RSA -keysize 2048 -validity 3650 -dname CN=HikPilotDev
fi
apksigner sign --ks "$keys/key.p12" --ks-pass file:"$keys/key.pass" --out "$out/HikPilot.apk" "$out/aligned.apk"
apksigner verify "$out/HikPilot.apk"
cp "$out/HikPilot.apk" build/HikPilot.apk
