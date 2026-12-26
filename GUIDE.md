# HikPilot 0.1 · Tester guide

[Polski](INSTRUKCJA.md)

For the guided installer, use the Windows or Linux ZIP from GitHub Releases and open START-HERE.txt. The steps below cover manual setup. For smaller cards, open Device, select the three-line icon beside the tabs and choose Switch to Small Card. Switch to Large Card reverses it. The pointer uses the screen bounds. DPI and resolution stay unchanged.

Use a Fire TV remote as a pointer in Hik-Connect. This build only activates for Android package `com.connect.enduser`. Independent of Hikvision and Amazon. Tested on Fire TV AFTKA, Fire OS 7.7.1.3, Hik-Connect 7.0.221.1120. Android API 26+ required.

## Setup

Install Hik-Connect separately. Extract the ZIP. Install HikPilot.apk and enable HikPilot under Accessibility if listed. There is no launcher icon. The service can receive key and window-change events, draw an overlay and perform gestures. It requests neither internet access nor window content retrieval. Only enable a trusted build.

For computer setup, install Android Platform Tools and Python 3.8+ with adb on PATH. Enable ADB debugging on your own Fire TV on a trusted network. Replace TV_IP with its address and approve only your computer. Run in the extracted directory. On Windows, py can replace python3.

```sh
adb connect TV_IP:5555
adb devices
python3 install.py TV_IP:5555
```

If the service is missing from settings, the optional command below reinstalls the APK and adds HikPilot to the enabled accessibility services list. Some devices may reject this. To install without Python use `adb -s TV_IP:5555 install -r HikPilot.apk` and enable the service manually.

```sh
python3 install.py TV_IP:5555 --enable
adb disconnect TV_IP:5555
```

Disconnect and disable ADB debugging after setup. Reopen Hik-Connect from Home.

## Remote controls

| Key | Action |
| --- | --- |
| D-pad | Move the pointer. Hold to accelerate. Release and press again after 6 seconds. |
| Up / Down at the edge | Scroll vertically. |
| Left / Right at the edge | Scroll horizontally at the height of the thumbnails. |
| OK / Select | Tap at the pointer. |
| Rewind / Fast-forward | Scroll up / down in pointer mode. |
| Play/Pause | Toggle pointer and regular navigation. Restore pointer after typing. |
| Menu ☰ | Force pointer mode if delivered by the remote. |
| Back | Passed to the system or app. May restore pointer when leaving the keyboard. |
| Home | Return to Fire TV. The overlay should close. |

The pointer hides after 5.5 seconds. Press an arrow to show it. During Amazon keyboard input use the D-pad and OK normally. If focus jumps between buttons afterwards, press Menu or Play/Pause.

## Tests and removal

Check movement, release, edge scrolling, keyboard return and landscape orientation after Home. Keyboard recovery and orientation may vary. Start with one camera. HikPilot does not decode video or fix multi-camera crashes or distorted streams. Report model, OS and app versions, steps, expected and actual results. Omit credentials, addresses, device IDs and footage.

Disable the service and uninstall HikPilot in Fire TV settings or reconnect and run `adb -s TV_IP:5555 uninstall local.hikpilot`. Disconnect and disable debugging again. Hik-Connect stays installed.
