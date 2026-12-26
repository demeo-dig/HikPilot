"""Interactive setup for the signed HikPilot 0.1 release."""
from pathlib import Path
import hashlib
import ipaddress
import os
import shutil
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parent
SHA = "816bc14cdd0ec22e3f4da04c5eb8911b4a80685e61da14e70904b79274bcae4e"

def yes(question):
    return input(question + " [y/t/N] ").strip().lower() in ("y", "yes", "t", "tak")

def run():
    print("HikPilot 0.1 | Fire TV setup for Hik-Connect\nInstalacja HikPilot dla Hik-Connect na Fire TV")
    local = ROOT / "platform-tools" / ("adb.exe" if os.name == "nt" else "adb")
    adb = str(local) if local.is_file() else shutil.which("adb")
    if not adb:
        sys.exit("ADB missing. Follow step 2 in START-HERE.txt.\nBrak ADB. Wykonaj krok 2 w START-HERE.txt.")
    os.environ["PATH"] = str(Path(adb).parent) + os.pathsep + os.environ.get("PATH", "")
    action = input("1 = Install or update    2 = Remove HikPilot    Enter = Quit\n1 = Instaluj lub aktualizuj    2 = Usuń HikPilot    Enter = Wyjdź\nChoose / Wybierz 1 lub 2: ").strip()
    if action not in ("1","2"):
        return
    if action == "1" and hashlib.sha256((ROOT/"HikPilot.apk").read_bytes()).hexdigest() != SHA:
        sys.exit("APK checksum mismatch. Obtain a fresh copy of this release.\nSuma kontrolna APK jest nieprawidłowa. Pobierz paczkę ponownie.")
    ip = ipaddress.IPv4Address(input("Fire TV IP address (numbers and dots only) / Adres IP Fire TV (tylko cyfry i kropki): ").strip())
    if not ip.is_private or ip.is_loopback or ip.is_reserved or ip.is_multicast or ip.is_unspecified:
        sys.exit("Use your Fire TV's private network address.\nPodaj prywatny adres sieciowy Fire TV.")
    target = str(ip) + ":5555"
    def call(*args):
        return subprocess.run([adb,*args], stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT, text=True, timeout=25).stdout.strip()
    def device(*args):
        return call("-s",target,*args)
    print("Check your TV now. Approve this computer's debugging request.\nSprawdź ekran TV i zaakceptuj połączenie z tego komputera.")
    try:
        call("connect",target)
        for _ in range(20):
            if device("get-state") == "device":
                break
            time.sleep(1)
        else:
            sys.exit("No authorized connection. Check the address, network and ADB debugging. Try again.\nBrak autoryzacji. Sprawdź adres, sieć i debugowanie ADB. Spróbuj ponownie.")
        model = device("shell","getprop","ro.product.model")
        print("Connected to / Połączono z", model, "IP", ip)
        if action == "2":
            if yes("Uninstall only HikPilot from this device?\nUsunąć tylko HikPilot z tego urządzenia?"):
                print(device("uninstall","local.hikpilot"))
            return
        if not yes("Install the signed HikPilot 0.1 APK on this device?\nZainstalować podpisany APK HikPilot 0.1 na tym urządzeniu?"):
            return
        print("Accessibility lets HikPilot receive key and window events, draw a pointer")
        print("and perform gestures. Enable this only on your own TV if you trust this build.\nUsługa dostępności odbiera zdarzenia klawiszy i okien, pokazuje kursor\ni wykonuje gesty. Włącz ją tylko na własnym TV, jeśli ufasz tej wersji.")
        enable = yes("Also enable the HikPilot accessibility service?\nWłączyć też usługę dostępności HikPilot?")
        command = [sys.executable, str(ROOT/"install.py"), target]
        if enable:
            command.append("--enable")
        if subprocess.call(command):
            sys.exit("Setup did not finish. See Troubleshooting in START-HERE.txt.\nNie ukończono instalacji. Sprawdź START-HERE.txt.")
        if enable:
            time.sleep(2)
            state = device("shell","dumpsys","activity","service","local.hikpilot/.Pilot")
            if "overlay=" in state:
                print("HikPilot service is running. Press Home and open Hik-Connect.\nUsługa działa. Naciśnij Home i otwórz Hik-Connect.")
            else:
                print("Service not confirmed. See No pointer in START-HERE.txt.\nNie potwierdzono działania usługi. Sprawdź opis braku kursora w START-HERE.txt.")
    finally:
        print("Turn ADB debugging OFF on your TV after setup.\nPo instalacji wyłącz debugowanie ADB na telewizorze.")
        call("disconnect",target)

if __name__ == "__main__":
    try:
        run()
    except (OSError, ValueError, subprocess.SubprocessError, EOFError, KeyboardInterrupt) as exc:
        sys.exit("Setup stopped. Check START-HERE.txt. Instalacja zatrzymana. Sprawdź START-HERE.txt. " + str(exc))
