"""Build both ZIP files from the verified release APK and bilingual guides."""
from pathlib import Path
import hashlib, zipfile, sys
root = Path(__file__).resolve().parent
src = root.parent
apk = Path(sys.argv[1]).resolve()
for platform in ("Windows","Linux"):
    name = "HikPilot-0.1-" + platform
    if platform == "Windows":
        launcher = "Install.cmd"
        prep = """   Right-click the HikPilot ZIP and choose Extract All. Open the folder.
   Install Python 3.8 or newer from https://www.python.org/downloads/windows/
   Enable the Python launcher or Add Python to PATH if offered.
   Visit https://developer.android.com/tools/releases/platform-tools
   Choose Download SDK Platform-Tools for Windows. Extract that ZIP too.
   Copy the whole platform-tools folder next to Install.cmd.
   You should see platform-tools\\adb.exe inside the HikPilot folder."""
        run = "   Double-click Install.cmd in the extracted folder."
    else:
        launcher = "Install.sh"
        prep = """   Extract the HikPilot ZIP. On Mint, Ubuntu or Debian, open Terminal
   and run the following two commands, one at a time.
       sudo apt update
       sudo apt install adb python3
   On other distributions install Python 3.8+ and Android Platform Tools
   using your package manager. Make sure adb is on PATH."""
        run = """   Open the extracted folder containing Install.sh. Right-click a blank
   area and select Open in Terminal. Type the following and press Enter.
       sh Install.sh
   Run this step as your normal user."""
    text = (root/"start.txt").read_text(encoding="utf-8").replace("@OS@",platform).replace("@PREP@",prep).replace("@RUN@",run)
    if platform == "Windows":
        pl_prep = """   Kliknij ZIP prawym przyciskiem myszy. Wybierz Wyodrębnij wszystkie.
   Zainstaluj Python 3.8+ z https://www.python.org/downloads/windows/
   Włącz Python Launcher lub dodanie Pythona do PATH, jeśli dostępne.
   Otwórz https://developer.android.com/tools/releases/platform-tools
   Wybierz Download SDK Platform-Tools for Windows. Rozpakuj drugi ZIP.
   Skopiuj cały folder platform-tools obok pliku Install.cmd.
   W folderze platform-tools musi znajdować się adb.exe."""
        pl_run = "   Kliknij dwukrotnie Install.cmd w rozpakowanym folderze."
    else:
        pl_prep = """   Rozpakuj ZIP. W Mint, Ubuntu lub Debianie otwórz terminal i wykonaj
   kolejno dwa polecenia.
       sudo apt update
       sudo apt install adb python3
   W innych dystrybucjach zainstaluj Python 3.8+ i Android Platform Tools.
   Polecenie adb musi być dostępne w PATH."""
        pl_run = """   Otwórz folder z Install.sh. Kliknij prawym przyciskiem myszy puste
   miejsce i wybierz Otwórz w terminalu. Jako zwykły użytkownik wpisz
       sh Install.sh
   Naciśnij Enter."""
    pl = (root/"start-pl.txt").read_text(encoding="utf-8")
    text = "English first / Polska instrukcja poniżej\n\n" + text + "\n" + pl.replace("@OS@", platform).replace("@PREP@", pl_prep).replace("@RUN@", pl_run)
    if platform=="Windows":
        text=text.replace("\n","\r\n")
    data={p.name:p.read_bytes() for p in [src/"install.py",src/"GUIDE.md",root/"setup_tv.py",root/launcher,apk]}
    data["INSTRUKCJA.md"] = (src/"INSTRUKCJA.md").read_bytes()
    data["START-HERE.txt"]=text.encode()
    data["SHA256SUMS.txt"]="".join(hashlib.sha256(b).hexdigest()+"  "+k+"\n" for k,b in data.items()).encode()
    with zipfile.ZipFile(name+".zip","w",zipfile.ZIP_DEFLATED) as z:
        for k,b in data.items():
            z.writestr(name+"/"+k,b)
