# HikPilot 0.1 · Beta

[English guide](GUIDE.md) · [Polska instrukcja](INSTRUKCJA.md) · [Releases / Wydania](https://github.com/demeo-dig/HikPilot/releases/tag/v0.1)

## English

Use the Fire TV remote to control Hik-Connect. Move the turquoise pointer with the D-pad, select a camera with OK and scroll through camera thumbnails by holding Left or Right at the edge of the screen. Press Menu to bring the pointer back after typing.

### Install

1. Install Hik-Connect separately on Fire TV. Use a computer on the same trusted network.
2. Download the [Windows kit](https://github.com/demeo-dig/HikPilot/releases/download/v0.1/HikPilot-0.1-Windows.zip) or [Linux kit](https://github.com/demeo-dig/HikPilot/releases/download/v0.1/HikPilot-0.1-Linux.zip). Extract the entire ZIP and open **START-HERE.txt**. You need Python 3.8+ and Android Platform Tools (ADB).
3. Run **Install.cmd** on Windows or **sh Install.sh** on Linux. Confirm the TV address and review the accessibility permission. Disable ADB debugging afterwards. Open Hik-Connect from Home. HikPilot has no launcher icon.

[Direct APK](https://github.com/demeo-dig/HikPilot/releases/download/v0.1/HikPilot.apk) · [Manual installation, controls and removal](GUIDE.md)

### Compatibility and privacy

Only Hik-Connect with package ID `com.connect.enduser` activates the pointer. Tested on Fire TV AFTKA, Fire OS 7.7.1.3, Hik-Connect 7.0.221.1120. Requires Android API 26+. Vega OS is unsupported. The service can receive key and window events, draw an overlay and perform gestures. It requests no internet access or window content retrieval.

HikPilot requests landscape while active. It leaves resolution and DPI unchanged. Keyboard recovery and orientation can vary. Multi-camera distortion and playback crashes remain possible. Start with one camera. The installers were tested with simulated ADB. The Windows launcher still needs a native Windows test.

### Build and feedback

On Linux use JDK 17, OpenSSL, Android SDK Platform 28 and Build Tools 34.0.0. Set JAVA_HOME and ANDROID_HOME. Run `bash build.sh` and `python3 -m unittest`. The development APK in `build/HikPilot.apk` uses a separate key stored under `$XDG_DATA_HOME/hikpilot-dev` (default `~/.local/share/hikpilot-dev`). Keep it private. Use a separate test device or uninstall the other signature before switching. The release wizard checks the published APK digest.

[Report an issue](https://github.com/demeo-dig/HikPilot/issues) with device model, software versions and steps. Omit credentials, footage, network addresses and device IDs. Independent project, unaffiliated with Hikvision or Amazon.

---

## Polski

Steruj Hik-Connect pilotem Fire TV. Poruszaj turkusowym kursorem za pomocą strzałek, wybierz kamerę przyciskiem OK i przewijaj miniatury, przytrzymując strzałkę przy bocznej krawędzi. Po wpisaniu tekstu przywróć kursor przyciskiem Menu.

### Instalacja

1. Zainstaluj osobno Hik-Connect na Fire TV. Podłącz komputer do tej samej zaufanej sieci.
2. Pobierz [paczkę dla Windows](https://github.com/demeo-dig/HikPilot/releases/download/v0.1/HikPilot-0.1-Windows.zip) lub [paczkę dla Linuksa](https://github.com/demeo-dig/HikPilot/releases/download/v0.1/HikPilot-0.1-Linux.zip). Rozpakuj całe archiwum i otwórz **START-HERE.txt**. Polska instrukcja znajduje się w drugiej części. Potrzebujesz Pythona 3.8+ oraz Android Platform Tools (ADB).
3. Uruchom **Install.cmd** w Windows lub **sh Install.sh** w Linuksie. Potwierdź adres urządzenia i przeczytaj informację o uprawnieniach usługi dostępności. Po instalacji wyłącz debugowanie ADB. Otwórz Hik-Connect z ekranu głównego. HikPilot nie ma osobnej ikony.

[Sam APK](https://github.com/demeo-dig/HikPilot/releases/download/v0.1/HikPilot.apk) · [Instalacja ręczna, klawisze i usuwanie](INSTRUKCJA.md)

### Zgodność i prywatność

Kursor uruchamia się wyłącznie w Hik-Connect o identyfikatorze `com.connect.enduser`. Testowano na Fire TV AFTKA, Fire OS 7.7.1.3 i Hik-Connect 7.0.221.1120. Wymagany Android API 26 lub nowszy. Vega OS nie jest obsługiwany. Usługa może odbierać zdarzenia klawiszy i okien, wyświetlać nakładkę i wykonywać gesty. Nie żąda dostępu do internetu ani odczytu treści okien.

HikPilot prosi system o poziomą orientację. Rozdzielczość i DPI pozostają bez zmian. Powrót z klawiatury i orientacja mogą zależeć od urządzenia. Przy wielu kamerach nadal mogą występować zniekształcenia obrazu i awarie odtwarzacza. Zacznij od jednej kamery. Instalatory sprawdzono z symulowanym ADB. Plik startowy Windows wymaga testu na tym systemie.

### Kompilacja i zgłoszenia

W Linuksie przygotuj JDK 17, OpenSSL, Android SDK Platform 28 i Build Tools 34.0.0. Ustaw JAVA_HOME i ANDROID_HOME. Wykonaj `bash build.sh` oraz `python3 -m unittest`. Własny APK w `build/HikPilot.apk` ma osobny klucz w `$XDG_DATA_HOME/hikpilot-dev` (domyślnie `~/.local/share/hikpilot-dev`). Zachowaj go w tajemnicy. Przy zmianie podpisu użyj drugiego urządzenia lub odinstaluj poprzednią wersję. Kreator sprawdza sumę kontrolną opublikowanego APK.

[Zgłoś problem](https://github.com/demeo-dig/HikPilot/issues), podając model, wersje oprogramowania i sposób odtworzenia błędu. Pomiń hasła, nagrania, adresy sieciowe i identyfikatory urządzeń. Projekt jest niezależny od Hikvision i Amazon.
