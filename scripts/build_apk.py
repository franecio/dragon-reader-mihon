# -*- coding: utf-8 -*-
"""Monta o APK do fork Mihon sem Gradle: aapt2 + javac + d8 + apksigner."""
import glob
import os
import shutil
import subprocess
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
DIST = REPO / "dist"
DIST.mkdir(parents=True, exist_ok=True)
PROJECT = REPO / "app"
# as ferramentas do SDK nao abrem caminhos com acentos; monta em ASCII e copia o APK de volta
STAGE = Path(os.environ.get("TEMP", r"C:\Users\pc   gamer\AppData\Local\Temp")) / "opencode" / "mihon_apk_build"
WORK_PROJECT = STAGE / "project"
BUILD = STAGE / "build"
SDK = Path(os.environ.get("ANDROID_SDK_ROOT", r"C:\Users\pc   gamer\AppData\Local\Android\Sdk"))
BT = SDK / "build-tools" / "34.0.0"
ANDROID_JAR = SDK / "platforms" / "android-34" / "android.jar"
FINAL = DIST / "DragonReader-Mihon.apk"
WORK_FINAL = STAGE / "DragonReader-Mihon.apk"

AAPT2 = BT / "aapt2.exe"
D8 = BT / "d8.bat"
ZIPALIGN = BT / "zipalign.exe"
APKSIGNER = BT / "apksigner.bat"
KEYTOOL = Path(os.environ.get("JAVA_HOME", r"C:\Program Files\Java\jdk-21")) / "bin" / "keytool.exe"
if not KEYTOOL.exists():
    KEYTOOL = "keytool"


def run(cmd, **kwargs):
    print(">>", " ".join(str(c) for c in cmd), flush=True)
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, **kwargs)
    if r.stdout.strip():
        print(r.stdout.strip()[-1800:])
    if r.returncode != 0:
        print(r.stderr.strip()[-2500:])
        raise SystemExit(f"falhou: {cmd[0]} ({r.returncode})")
    return r


if not AAPT2.exists():
    raise SystemExit(f"Android build-tools ausentes em {BT}")

if WORK_PROJECT.exists():
    shutil.rmtree(WORK_PROJECT)
shutil.copytree(PROJECT, WORK_PROJECT)

if BUILD.exists():
    shutil.rmtree(BUILD)
for folder in ["gen", "classes", "dex"]:
    (BUILD / folder).mkdir(parents=True, exist_ok=True)

run([AAPT2, "compile", "--dir", WORK_PROJECT / "res", "-o", BUILD / "res.zip"])
run([AAPT2, "link", "-o", BUILD / "base.apk", "-I", ANDROID_JAR,
     "--manifest", WORK_PROJECT / "AndroidManifest.xml", "-R", BUILD / "res.zip",
     "--java", BUILD / "gen", "--auto-add-overlay", "--min-sdk-version", "24",
     "--target-sdk-version", "34", "--version-code", "1", "--version-name", "1.0"])

sources = glob.glob(str(BUILD / "gen" / "**" / "*.java"), recursive=True)
sources += glob.glob(str(WORK_PROJECT / "src" / "**" / "*.java"), recursive=True)
run(["javac", "-source", "8", "-target", "8", "-encoding", "UTF-8",
     "-classpath", ANDROID_JAR, "-d", BUILD / "classes"] + sources)

classes = glob.glob(str(BUILD / "classes" / "**" / "*.class"), recursive=True)
run([D8, "--lib", ANDROID_JAR, "--min-api", "24", "--output", BUILD / "dex"] + classes)

unsigned = BUILD / "unsigned.apk"
with zipfile.ZipFile(BUILD / "base.apk", "r") as zin, \
        zipfile.ZipFile(unsigned, "w", zipfile.ZIP_DEFLATED) as zout:
    for info in zin.infolist():
        if info.filename != "classes.dex":
            zout.writestr(info, zin.read(info.filename))
    zout.write(BUILD / "dex" / "classes.dex", "classes.dex")

aligned = BUILD / "aligned.apk"
run([ZIPALIGN, "-f", "-p", "4", unsigned, aligned])

keystore = REPO / "debug.jks"
if not keystore.exists():
    run([KEYTOOL, "-genkeypair", "-keystore", keystore, "-storepass", "android",
         "-keypass", "android", "-alias", "androiddebugkey",
         "-dname", "CN=Dragon Reader Mihon, OU=Fork, O=Dragon, L=BR, ST=BR, C=BR",
         "-validity", "10000", "-keyalg", "RSA", "-keysize", "2048", "-noprompt"])

run([APKSIGNER, "sign", "--ks", keystore, "--ks-pass", "pass:android",
     "--key-pass", "pass:android", "--v1-signing-enabled", "true",
     "--v2-signing-enabled", "true", "--out", WORK_FINAL, aligned])
run([APKSIGNER, "verify", "--print-certs", WORK_FINAL])
shutil.copyfile(WORK_FINAL, FINAL)
print("APK:", FINAL, FINAL.stat().st_size, "bytes")
