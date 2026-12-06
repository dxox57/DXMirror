# DXMirror – AirPlay Receiver for Windows

[English](#english) · [Deutsch](#deutsch)

## English

DXMirror turns a Windows PC into an AirPlay receiver on your local network. Mirror an iPhone screen with audio or play AirPlay audio from apps such as Music. No iPhone app, cloud service or account is required.

> **Status: 0.3.1** – built and tested on Windows 11 with iPhone 16 Pro and iPhone 15 Pro Max (mirroring, audio and recording). See [TESTING.md](TESTING.md) for other devices and Windows versions.

### Features

| Area | Support |
|---|---|
| Screen mirroring | [UxPlay](https://github.com/FDH2/UxPlay) 1.74, H.264 and optional H.265 |
| Mirroring audio | AAC-ELD, approximately 0.5 seconds of delay; optional timestamp synchronisation |
| Audio without video | ALAC/AAC through the same receiver, with an optional audio-only mode |
| Device discovery | Apple Bonjour; DXMirror warns and links to the download when missing |
| Recording | MP4 video and AAC audio, with a selectable folder |
| Video | GStreamer with Direct3D 11 hardware decoding and software fallback; Direct3D 11/12 display and full screen |
| Audio output | WASAPI, selectable output device and per-app volume/mute |
| Interface | Light/dark theme, English, German and French, automatic Windows display language, system tray and autostart |
| Security and diagnostics | Local operation, firewall rules for private networks, no telemetry, redacted logs and diagnostic ZIP |

### Requirements

- 64-bit Windows 10 version 1809 or later, or Windows 11.
- Direct3D 11 graphics for hardware decoding; software decoding is available as a fallback.
- PC and iPhone on the same Wi-Fi or LAN with the **Private** network profile. Guest networks with client isolation prevent discovery.
- An iPhone with AirPlay screen mirroring. Verified devices and versions are listed in [TESTING.md](TESTING.md).

### Installation

1. Download `DXMirror-Setup-<version>-x64.exe` from [Releases](https://github.com/dxox57/DXMirror/releases), or build it as described in [BUILD.md](BUILD.md). Installation is per user under `%LOCALAPPDATA%\Programs\DXMirror` and does not require administrator rights.
2. Keep the **Create Windows Firewall rules** task selected and confirm the Windows prompt for `netsh`. Rules apply only to the bundled receiver on private networks. DXMirror can offer this again later if declined.
3. Start DXMirror. The installer includes .NET and GStreamer.

### Usage

1. Start DXMirror; the receiver starts automatically unless disabled in settings.
2. On the iPhone, open **Control Centre → Screen Mirroring** and select **DXMirror – <PC name>**.
3. Use **F11** for full screen and **Esc** to leave it. Disconnect ends the session; stopping the receiver makes it unavailable.
4. For audio only, select DXMirror from the AirPlay menu in Music or Control Centre.

Closing the window keeps DXMirror in the system tray by default. Exit from the tray menu.

### If the iPhone cannot find DXMirror

- Set up firewall rules from **Diagnostics** and check that the network profile is **Private**.
- Put both devices on the same network. Avoid guest networks, an iPhone VPN and access point/client isolation.
- If multiple network adapters are present, select the Wi-Fi or Ethernet adapter under **Settings → Connection**.
- Stop other AirPlay receivers that may occupy the ports. If DXMirror reports a discovery conflict, close the named program.

### Licence

DXMirror is licensed under the **GNU GPL v3** ([LICENSE](LICENSE)) and includes UxPlay. Licences for bundled components are installed under `receiver\licenses`; DXMirror's UxPlay changes are in `third_party/uxplay/dxmirror-uxplay.patch`.

Apple requires a FairPlay key exchange for screen mirroring. UxPlay includes a reimplementation (playfair), which DXMirror uses unchanged for connection setup. It does not decrypt DRM-protected video. Whether this use is permitted for your purpose and jurisdiction is for you to determine; this is not legal advice.

AirPlay, iPhone and iOS are trademarks of Apple Inc. DXMirror is not an Apple product and is neither endorsed nor certified by Apple.

## Deutsch

DXMirror macht einen Windows-PC zu einem AirPlay-Empfänger im lokalen Netzwerk:
iPhone-Bildschirmsynchronisierung mit gleichzeitigem Ton sowie reines AirPlay-Audio (z. B. aus der Musik-App).
Auf dem iPhone ist keine zusätzliche App nötig, es gibt keine Cloud und kein Konto.

> **Status: 0.3.1** – gebaut und getestet unter Windows 11 mit iPhone 16 Pro und iPhone 15 Pro Max
> (Spiegelung, Ton, Aufnahme). Weitere Geräte und Windows-Versionen siehe [TESTING.md](TESTING.md).

### Funktionen

| Bereich | Umsetzung |
|---|---|
| Bildschirmsynchronisierung | über [UxPlay](https://github.com/FDH2/UxPlay) 1.74 (AirPlay-2-Mirroring, H.264, optional H.265) |
| Ton beim Spiegeln | AAC-ELD, geringe Verzögerung (ca. 0,5 s); Zeitstempel-Sync optional in den Einstellungen |
| AirPlay-Audio ohne Bild | ALAC/AAC über denselben Empfänger, optional reiner Audio-Modus |
| Erkennung durch das iPhone | Apple Bonjour (muss installiert sein; DXMirror warnt und verlinkt den Download) |
| Aufnahme | MP4 mit Bild und Ton (AAC), Knopf in der Übersicht, Ordner wählbar |
| Video-Decodierung | GStreamer `decodebin` → Direct3D-11-Hardwaredecoder, Software-Fallback `avdec_h264` |
| Darstellung | Direct3D 11/12 direkt in das DXMirror-Fenster, Vollbild (F11 / Esc) |
| Audio-Ausgabe | WASAPI, wählbares Ausgabegerät, Lautstärke/Stumm nur für DXMirror |
| Bedienung | Windows-11-Stil, Hell/Dunkel, Deutsch/Englisch/Französisch mit automatischer Windows-Sprachauswahl, Infobereich (Tray), Autostart |
| Sicherheit | nur lokal, Firewall-Regeln nur für private Netzwerke, keine Telemetrie |
| Diagnose | Protokolle mit Schwärzung von Schlüsseln/Passwörtern, Ressourcenanzeige, Diagnose-ZIP |

### Systemanforderungen

- Windows 10 (1809 oder neuer) oder Windows 11, 64 Bit
- Grafikkarte mit Direct3D 11 (für Hardware-Decodierung; sonst Software-Decodierung)
- PC und iPhone im selben WLAN/LAN, Netzwerkprofil **Privat**, kein Gast-WLAN mit Client-Isolation
- iPhone mit iOS, das AirPlay-Bildschirmsynchronisierung anbietet (welche Versionen tatsächlich
  funktionieren, wird in [TESTING.md](TESTING.md) nach echten Tests eingetragen)

### Installation

1. `DXMirror-Setup-<Version>-x64.exe` ausführen (Ergebnis von `build\build.cmd`, siehe [BUILD.md](BUILD.md)).
   DXMirror wird **nur für den aktuellen Benutzer** installiert (`%LOCALAPPDATA%\Programs\DXMirror`), dafür
   sind keine Administratorrechte nötig.
2. Im Setup die Aufgabe **„Windows-Firewall-Regeln anlegen“** aktiviert lassen und die eine Windows-Abfrage
   bestätigen (sie gilt `netsh`, einem Windows-Programm). Die Regeln gelten nur für den mitgelieferten
   Receiver und nur in privaten Netzwerken. Wird die Abfrage abgelehnt, bietet DXMirror es später erneut an.
3. DXMirror starten. Eine .NET- oder GStreamer-Installation ist nicht nötig, alles ist enthalten.

### Bedienung

1. DXMirror starten – der Empfänger startet automatisch (abschaltbar).
2. Auf dem iPhone: **Kontrollzentrum → Bildschirmsynchronisierung → „DXMirror – <PC-Name>“**.
3. Bild und Ton erscheinen in der Übersicht. **F11** oder „Vollbild“ für Vollbild, **Esc** zurück.
4. „Verbindung trennen“ beendet die Sitzung, „Receiver stoppen“ schaltet DXMirror unsichtbar.

Musik ohne Bild: In der Musik-App (oder im Kontrollzentrum beim Audio-Player) das AirPlay-Symbol wählen
und DXMirror als Lautsprecher auswählen.

Schließen des Fensters lässt DXMirror standardmäßig im Infobereich weiterlaufen; beenden über das
Tray-Menü → „Beenden“.

### Wenn das iPhone DXMirror nicht findet

- **Diagnose → Firewall-Regeln einrichten** (UAC-Abfrage) und Netzwerkprofil prüfen (muss „Private“ sein).
- iPhone und PC im selben Netz? Kein Gast-WLAN, kein VPN auf dem iPhone, kein „AP/Client Isolation“.
- Mehrere Netzwerkadapter (VPN, Hyper-V, VirtualBox): unter **Einstellungen → Verbindung** den
  WLAN- oder LAN-Adapter fest auswählen.
- Läuft ein anderer AirPlay-Empfänger (z. B. LetsView, AirServer)? Dann sind die Ports belegt.
- Zeigt die Übersicht eine gelbe Warnung („Die Erkennung wird blockiert von: …“), das genannte Programm
  beenden (z. B. TeamViewer belegt den Erkennungs-Port 5353).

### Lizenz

DXMirror steht unter der **GNU GPL v3** ([LICENSE](LICENSE)), weil es UxPlay (GPL-3.0) als Receiver-Kern
verwendet und mitliefert. Die Lizenztexte aller mitgelieferten Komponenten liegen im Installationsordner
unter `receiver\licenses`. Die DXMirror-Änderungen an UxPlay stehen in
`third_party/uxplay/dxmirror-uxplay.patch`.

**Hinweis zu FairPlay:** Apple verlangt für die Bildschirmsynchronisierung einen FairPlay-Schlüsselaustausch.
UxPlay enthält dafür eine nachgebaute Implementierung („playfair“), die es seit Jahren in vielen
Open-Source-Receivern gibt. DXMirror nutzt sie unverändert und nur für den Verbindungsaufbau der
Bildschirmsynchronisierung; DRM-geschützte Video-Inhalte (z. B. aus Streaming-Apps, die AirPlay mit
FairPlay-Video schützen) werden nicht entschlüsselt. Ob diese Nutzung in deinem Land und für deinen
Zweck (privat/kommerziell) zulässig ist, musst du selbst prüfen – das ist keine Rechtsberatung.

„AirPlay“, „iPhone“ und „iOS“ sind Marken von Apple Inc. DXMirror ist kein Apple-Produkt und wird von
Apple weder unterstützt noch zertifiziert.
