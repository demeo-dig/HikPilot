"""Install HikPilot on one explicitly selected, authorized ADB device."""
import argparse
from pathlib import Path
import subprocess
import sys

SERVICE = "local.hikpilot/.Pilot"

def merged(value):
    entries = [] if value in ("", "null") else value.split(":")
    if not any(s in entries for s in (SERVICE, "local.hikpilot/local.hikpilot.Pilot")):
        entries.append(SERVICE)
    return ":".join(entries)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("serial", help="exact serial from adb devices / Dokładny identyfikator z adb devices")
    parser.add_argument("--enable", action="store_true", help="enable accessibility service / Włącz usługę dostępności")
    args = parser.parse_args()
    def adb(*cmd):
        return subprocess.check_output(["adb", "-s", args.serial, *cmd],
                                       timeout=120, text=True).strip()
    apk = Path(__file__).resolve().with_name("HikPilot.apk")
    if not apk.is_file():
        apk = apk.parent / "build" / "HikPilot.apk"
    if not apk.is_file():
        sys.exit("Missing HikPilot.apk / Brak pliku HikPilot.apk")
    if adb("get-state") != "device":
        sys.exit("Check adb devices / Sprawdź adb devices")
    print(adb("shell", "getprop", "ro.product.model"))
    if int(adb("shell", "getprop", "ro.build.version.sdk")) < 26:
        sys.exit("Android API 26+ required / Wymagany Android API 26 lub nowszy")
    if "package:com.connect.enduser" not in adb("shell", "pm", "list", "packages", "com.connect.enduser").splitlines():
        sys.exit("Missing compatible Hik-Connect (com.connect.enduser) / Brak zgodnej wersji Hik-Connect (com.connect.enduser)")
    result = adb("install", "-r", str(apk))
    print(result)
    if "Success" not in result:
        sys.exit(1)
    if not args.enable:
        print("Enable HikPilot in Accessibility settings. / Włącz HikPilot w ustawieniach dostępności.")
        return
    key = "enabled_accessibility_services"
    def read():
        return adb("shell", "settings", "get", "secure", key)
    before = read()
    after = merged(before)
    import re
    if not re.fullmatch(r"[a-zA-Z0-9_./:]+", after):
        sys.exit("Unexpected service list. Use Accessibility settings. / Nietypowa lista usług. Użyj ustawień dostępności.")
    if read() != before:
        sys.exit("Service list changed. Retry. / Lista usług uległa zmianie. Spróbuj ponownie.")
    if after != before:
        adb("shell", "settings", "put", "secure", key, after)
    if read() != after:
        sys.exit("Enable HikPilot manually in Accessibility settings. / Włącz HikPilot ręcznie w ustawieniach dostępności.")
    print("HikPilot listed. Reopen Hik-Connect and check the cursor. / HikPilot jest na liście. Otwórz ponownie Hik-Connect i sprawdź kursor.")

if __name__ == "__main__":
    try:
        main()
    except (OSError, subprocess.SubprocessError, ValueError) as exc:
        sys.exit(str(exc))
