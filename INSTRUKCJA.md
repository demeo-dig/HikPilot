# HikPilot 0.1 — instrukcja testera

[English](GUIDE.md)

Aby użyć kreatora, pobierz ZIP dla Windows lub Linuksa z GitHub Releases i otwórz START-HERE.txt. Poniżej opisano instalację ręczną. Aby zmniejszyć karty, w zakładce Device wybierz ikonę trzech kresek przy zakładkach i Switch to Small Card. Opcja Switch to Large Card przywraca duże karty.

HikPilot powstał do obsługi Hik-Connect pilotem Fire TV. Dodaje turkusowy kursor, kliknięcia i przewijanie. Podczas działania nakładki prosi system o poziomą orientację obrazu. Nie zmienia skali ani rozdzielczości Fire TV.

Wersja 0.1 działa wyłącznie z Hik-Connect o identyfikatorze Androida `com.connect.enduser`. Tak system rozpoznaje aplikację. Projekt jest niezależny od Hikvision i Amazon.

## Instalacja

1. Zainstaluj osobno Hik-Connect. Testowano na Fire TV AFTKA z Fire OS 7.7.1.3 i Hik-Connect 7.0.221.1120. Minimum to Android 8 (API 26). Inne urządzenia mogą działać inaczej.
2. Rozpakuj ZIP. Zainstaluj HikPilot.apk na Fire TV. W razie użycia komputera z Android Platform Tools włącz debugowanie ADB na własnym Fire TV w zaufanej sieci. W poniższych poleceniach zastąp ADRES_IP adresem telewizora. Zaakceptuj połączenie tylko ze swojego komputera.
3. W katalogu z plikami wykonaj polecenia. W Windows zamiast python3 można użyć py. Skrypt wymaga Pythona 3.8+ oraz adb w PATH.

```sh
adb connect ADRES_IP:5555
adb devices
python3 install.py ADRES_IP:5555
```

4. Włącz usługę HikPilot w ustawieniach dostępności, jeżeli Fire TV ją wyświetla. Usługa może otrzymywać zdarzenia zmiany okien i klawiszy, rysować nakładkę i wykonywać gesty. Wersja 0.1 nie żąda dostępu do internetu ani odczytu treści okien. Włączaj tylko zaufaną kopię. Jeśli usługi nie widać, poniższa opcja ponownie instaluje APK i dopisuje usługę do listy włączonych usług dostępności. Niektóre urządzenia mogą odmówić. Jeśli usługa nie ruszy, zgłoś model i wersję systemu.

```sh
python3 install.py ADRES_IP:5555 --enable
adb disconnect ADRES_IP:5555
```

5. Po zakończeniu wyłącz debugowanie ADB. Uruchom Hik-Connect z ekranu głównego. HikPilot działa w tle i nie ma osobnej ikony startowej. Przy instalacji samego APK bez Pythona możesz użyć `adb -s ADRES_IP:5555 install -r HikPilot.apk` i włączyć usługę ręcznie.

## Klawisze pilota

| Klawisz | Działanie |
| --- | --- |
| ↑ ↓ ← → | Krótko przesuwa kursor. Przytrzymanie przyspiesza ruch. Po 6 s puść i naciśnij ponownie. |
| ↑ lub ↓ przy krawędzi | Przewija stronę w górę lub w dół. |
| ← lub → przy krawędzi | Przewija listę w bok. Najpierw ustaw kursor na wysokości miniaturek. |
| OK / środek pierścienia | Klika w miejscu kursora. |
| ⏪ / ⏩ | Przewija stronę w górę / w dół w trybie kursora. |
| ▶⏸ Play/Pauza | Przełącza między kursorem a zwykłą nawigacją. Po wpisaniu tekstu przywraca kursor. |
| ☰ Menu | Wymusza powrót do kursora, jeśli pilot przekazuje ten klawisz. |
| Wstecz | Obsługuje go aplikacja lub system. Przy zamykaniu klawiatury pomaga przywrócić kursor. |
| Home | Wraca do menu Fire TV. Nakładka powinna zniknąć. |

Po 5,5 s bezczynności wskaźnik się ukrywa. Naciśnij strzałkę, żeby wrócił. Gdy strzałki przeskakują między przyciskami, użyj ☰ lub ▶⏸. Przy otwartej klawiaturze Amazon strzałki i OK służą do pisania.

## Co sprawdzić

Sprawdź ruch i zatrzymanie kursora, przewijanie w obu osiach, powrót po zamknięciu klawiatury i wygląd menu po Home. Zgłoś model Fire TV, wersje systemu i Hik-Connect, użyte klawisze, oczekiwany i rzeczywisty efekt. Pomiń dane logowania, adresy sieciowe, identyfikatory urządzeń i obrazy z kamer.

Automatyczny powrót z klawiatury i orientacja niektórych ekranów wymagają dalszych testów. HikPilot nie dekoduje wideo. Nie usuwa problemów z proporcjami i awariami Hik-Connect przy wielu kamerach. Zacznij od jednej kamery.

## Usunięcie

Wyłącz usługę i odinstaluj HikPilot w ustawieniach Fire TV albo po ponownym połączeniu ADB użyj `adb -s ADRES_IP:5555 uninstall local.hikpilot`. Rozłącz ADB i wyłącz debugowanie. Hik-Connect pozostaje zainstalowany.
