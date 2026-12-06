# Source of truth for UI strings. Run: python tools/strings.py  (writes src/DXMirror.App/Localization/*.xaml)
import os, html, json, re, sys
S = {
"Nav.Version": ("Version", "Version"),
"Nav.Dashboard": ("Übersicht", "Dashboard"),
"Nav.Settings": ("Einstellungen", "Settings"),
"Nav.Diagnostics": ("Diagnose", "Diagnostics"),
"Action.Start": ("Receiver starten", "Start receiver"),
"Action.Stop": ("Receiver stoppen", "Stop receiver"),
"Action.Disconnect": ("Verbindung trennen", "Disconnect"),
"Action.Fullscreen": ("Vollbild", "Full screen"),
"Action.Mute": ("Stummschalten", "Mute"),
"Action.Refresh": ("Aktualisieren", "Refresh"),
"Action.Save": ("Speichern", "Save"),
"Action.Revert": ("Verwerfen", "Discard"),
"Action.Defaults": ("Standardwerte", "Defaults"),
"Action.ExportReport": ("Diagnosebericht exportieren", "Export diagnostic report"),
"Action.Firewall": ("Firewall-Regeln einrichten…", "Set up firewall rules…"),
"Action.OpenLogs": ("Log-Ordner öffnen", "Open log folder"),
"Action.ClearCache": ("Cache leeren", "Clear cache"),
"Action.ClearView": ("Anzeige leeren", "Clear view"),
"Live.Fps": ("FPS", "FPS"),
"Live.Resolution": ("Auflösung", "Resolution"),
"Live.Audio": ("Audio", "Audio"),
"Live.Quality": ("Qualität", "Quality"),
"Live.Volume": ("Lautstärke", "Volume"),
"Card.Receiver": ("Empfänger", "Receiver"),
"Card.Connection": ("Verbindung", "Connection"),
"Card.Stream": ("Übertragung", "Stream"),
"Card.Resources": ("Ressourcen", "Resources"),
"Card.NetworkDiag": ("Netzwerkdiagnose", "Network diagnostics"),
"Card.Adapters": ("Netzwerkadapter", "Network adapters"),
"Card.Log": ("Protokoll", "Log"),
"Field.DeviceName": ("Gerätename", "Device name"),
"Field.Service": ("AirPlay-Dienst", "AirPlay service"),
"Field.Network": ("Netzwerk", "Network"),
"Field.Adapter": ("Netzwerkadapter", "Network adapter"),
"Field.Client": ("Gerät", "Device"),
"Field.State": ("Status", "Status"),
"Field.Duration": ("Dauer", "Duration"),
"Field.Mode": ("Modus", "Mode"),
"Field.Codec": ("Codec", "Codec"),
"Field.Bitrate": ("Datenrate", "Bitrate"),
"Field.Audio": ("Audio", "Audio"),
"Field.Heartbeats": ("Verpasste Heartbeats", "Missed heartbeats"),
"Field.Language": ("Sprache", "Language"),
"Field.Theme": ("Erscheinungsbild", "Appearance"),
"Field.Timeout": ("Verbindungs-Timeout (Sekunden, 0 = nie)", "Connection timeout (seconds, 0 = never)"),
"Field.MaxResolution": ("Maximale Auflösung", "Maximum resolution"),
"Field.MaxFps": ("Maximale Bildrate", "Maximum frame rate"),
"Field.Renderer": ("Video-Renderer", "Video renderer"),
"Field.Scaling": ("Bildskalierung", "Scaling"),
"Field.AudioDevice": ("Audioausgabegerät", "Audio output device"),
"Field.AudioLatency": ("Audiopuffer / Latenz (ms)", "Audio buffer / latency (ms)"),
"Field.AvOffset": ("Ton-Verzögerung (ms, auch negativ)", "Audio delay (ms, may be negative)"),
"Field.LogLevel": ("Log-Level", "Log level"),
"Field.CustomReceiver": ("Eigene uxplay.exe (nur für Experten)", "Custom uxplay.exe (experts only)"),
"Field.DataFolder": ("Datenordner", "Data folder"),
"Field.Firewall": ("Firewall", "Firewall"),
"Field.NetProfile": ("Netzwerkprofil", "Network profile"),
"Tab.General": ("Allgemein", "General"),
"Tab.Connection": ("Verbindung", "Connection"),
"Tab.Video": ("Video", "Video"),
"Tab.Audio": ("Audio", "Audio"),
"Tab.Advanced": ("Erweitert", "Advanced"),
"Hint.DeviceName": ("So erscheint der PC auf dem iPhone unter „Bildschirmsynchronisierung“.", "This is how the PC appears on the iPhone under “Screen Mirroring”."),
"Hint.Adapter": ("Bei mehreren Netzwerken (WLAN, LAN, VPN, virtuelle Adapter) wird DXMirror über diesen Adapter angekündigt. iPhone und PC müssen im selben Netzwerk sein.", "With several networks (Wi-Fi, Ethernet, VPN, virtual adapters) DXMirror is announced on this adapter. iPhone and PC must be on the same network."),
"Hint.Quality": ("Das iPhone passt Datenrate und Bildrate selbst an das Netzwerk an. DXMirror legt nur die Obergrenzen fest. Bei statischem Bildschirm sendet iOS kaum neue Bilder – das ist normal.", "The iPhone adapts bitrate and frame rate to the network itself; DXMirror only sets the upper limits. On a static screen iOS sends few new frames – that is normal."),
"Hint.AudioOnly": ("Nur Audio: DXMirror erscheint weiterhin als AirPlay-Lautsprecher (z. B. in der Musik-App), öffnet aber kein Videobild. AirPlay-Audio funktioniert auch im normalen Modus.", "Audio only: DXMirror still appears as an AirPlay speaker (e.g. in the Music app) but never opens a video picture. AirPlay audio also works in normal mode."),
"Hint.AudioDevice": ("Gilt für Spiegelung und AirPlay-Audio. Standard folgt dem Windows-Standardgerät.", "Used for mirroring and AirPlay audio. Default follows the Windows default device."),
"Hint.AudioLatency": ("Wird dem iPhone mitgeteilt. Größere Werte schützen vor Aussetzern in schwachem WLAN. Standard: 100 ms.", "Reported to the iPhone. Larger values prevent dropouts on weak Wi-Fi. Default: 100 ms."),
"Hint.AvOffset": ("Feinabstimmung der Lippensynchronität. Positiv = Ton später.", "Lip-sync fine tuning. Positive = audio later."),
"Hint.VolumeOnDashboard": ("Lautstärke und Stummschaltung findest du direkt in der Übersicht.", "Volume and mute are on the dashboard."),
"Hint.Debug": ("Schreibt ausführliche Protokolle (größere Log-Dateien). Authentifizierungsdaten werden nie protokolliert.", "Writes detailed logs (larger log files). Authentication data is never logged."),
"Hint.CustomReceiver": ("Leer lassen, um den mitgelieferten Receiver zu verwenden.", "Leave empty to use the bundled receiver."),
"Hint.NetworkDiag": ("Wird DXMirror nicht gefunden: Netzwerkprofil muss „Privat“ sein, Firewall-Regeln müssen vorhanden sein, Gast-WLANs mit Client-Isolation blockieren AirPlay.", "If DXMirror is not found: the network profile must be “Private”, firewall rules must exist, guest Wi-Fi with client isolation blocks AirPlay."),
"Opt.StartWithWindows": ("Automatisch mit Windows starten", "Start with Windows"),
"Opt.StartReceiverOnLaunch": ("Receiver beim Programmstart aktivieren", "Activate receiver when DXMirror starts"),
"Opt.MinimizeToTray": ("Beim Minimieren in den Infobereich (aus der Taskleiste ausblenden)", "Minimize to system tray (hide from taskbar)"),
"Opt.CloseToTray": ("Beim Schließen im Hintergrund weiterlaufen", "Keep running in the background when closed"),
"Opt.Notifications": ("Benachrichtigungen anzeigen", "Show notifications"),
"Opt.NotifyOnConnect": ("Bei neuer Verbindung benachrichtigen", "Notify on new connection"),
"Opt.AutoReconnect": ("Receiver nach Fehlern automatisch neu starten", "Restart receiver automatically after errors"),
"Opt.NewClientTakesOver": ("Neues iPhone übernimmt bestehende Verbindung", "A new iPhone takes over the current session"),
"Opt.HardwareAcceleration": ("Hardwarebeschleunigung (GPU-Decodierung)", "Hardware acceleration (GPU decoding)"),
"Opt.H265": ("HEVC / H.265 erlauben (für 4K)", "Allow HEVC / H.265 (for 4K)"),
"Opt.EmbedVideo": ("Video im DXMirror-Fenster anzeigen", "Show video inside the DXMirror window"),
"Opt.FullscreenOnConnect": ("Bei Verbindung automatisch Vollbild", "Full screen automatically on connect"),
"Opt.AudioOnly": ("Nur-Audio-Empfänger (kein Video)", "Audio-only receiver (no video)"),
"Opt.AvSync": ("Audio-/Video-Synchronisierung", "Audio/video synchronisation"),
"Opt.LowLatency": ("WASAPI-Modus mit niedriger Latenz", "Low-latency WASAPI mode"),
"Opt.Debug": ("Debug-Modus", "Debug mode"),
"Opt.System": ("Wie Windows", "Use Windows setting"),
"Opt.LangAuto": ("Automatisch (Windows-Anzeigesprache)", "Automatic (Windows display language)"),
"Opt.Light": ("Hell", "Light"),
"Opt.Dark": ("Dunkel", "Dark"),
"Opt.ScaleFit": ("Seitenverhältnis beibehalten", "Keep aspect ratio"),
"Opt.ScaleStretch": ("Fenster ausfüllen (strecken)", "Fill window (stretch)"),
"Opt.LogInfo": ("Normal", "Normal"),
"Opt.LogDebug": ("Ausführlich (Debug)", "Verbose (debug)"),
"Opt.AutoAdapter": ("Automatisch wählen (empfohlen)", "Choose automatically (recommended)"),
"Opt.DefaultAudio": ("Windows-Standardgerät", "Windows default device"),
"Tray.Open": ("DXMirror öffnen", "Open DXMirror"),
"Tray.Start": ("Receiver starten", "Start receiver"),
"Tray.Stop": ("Receiver stoppen", "Stop receiver"),
"Tray.Disconnect": ("Verbindung trennen", "Disconnect"),
"Tray.Settings": ("Einstellungen", "Settings"),
"Tray.Exit": ("Beenden", "Exit"),
"Status.ServiceRunning": ("Läuft", "Running"),
"Status.ServiceStopped": ("Gestoppt", "Stopped"),
"Status.Inactive": ("Inaktiv", "Inactive"),
"Status.InactiveDetail": ("Der AirPlay-Empfänger ist ausgeschaltet.", "The AirPlay receiver is switched off."),
"Status.Starting": ("Startet…", "Starting…"),
"Status.Ready": ("Bereit", "Ready"),
"Status.ReadyDetail": ("Wartet auf ein iPhone", "Waiting for an iPhone"),
"Status.Connecting": ("Verbindet…", "Connecting…"),
"Status.Streaming": ("Verbunden", "Connected"),
"Status.Stopping": ("Wird beendet…", "Stopping…"),
"Status.Faulted": ("Fehler", "Error"),
"State.Stopped": ("Gestoppt", "Stopped"),
"State.Starting": ("Startet", "Starting"),
"State.Ready": ("Keine Verbindung", "Not connected"),
"State.Connecting": ("Verbindungsaufbau", "Connecting"),
"State.Streaming": ("Überträgt", "Streaming"),
"State.Stopping": ("Wird beendet", "Stopping"),
"State.Faulted": ("Fehler", "Error"),
"Video.Landscape": ("Querformat", "landscape"),
"Video.Portrait": ("Hochformat", "portrait"),
"Audio.Active": ("Aktiv · {0}", "Active · {0}"),
"Audio.Inactive": ("Kein Audio", "No audio"),
"Kind.None": ("–", "–"),
"Kind.ScreenMirroring": ("Bildschirmsynchronisierung", "Screen mirroring"),
"Kind.AudioOnly": ("AirPlay-Audio", "AirPlay audio"),
"Quality.Good": ("Gut", "Good"),
"Quality.Poor": ("Instabil", "Unstable"),
"Quality.Static": ("Gut (Bild unverändert)", "Good (screen unchanged)"),
"Network.None": ("Kein geeigneter Adapter", "No suitable adapter"),
"Network.Offline": ("Nicht verbunden", "Not connected"),
"Network.Kind.Ethernet": ("LAN", "Ethernet"),
"Network.Kind.WiFi": ("WLAN", "Wi-Fi"),
"Network.Kind.Virtual": ("Virtueller Adapter", "Virtual adapter"),
"Network.Kind.Vpn": ("VPN", "VPN"),
"Network.Kind.Other": ("Netzwerk", "Network"),
"Network.HintNone": ("Kein Netzwerk gefunden. Verbinde den PC mit demselben WLAN/LAN wie das iPhone.", "No network found. Connect the PC to the same Wi-Fi/LAN as the iPhone."),
"Network.HintVirtual": ("Achtung: Der gewählte Adapter ist ein VPN oder virtueller Adapter. Wähle in den Einstellungen dein WLAN oder LAN.", "Note: the selected adapter is a VPN or virtual adapter. Choose your Wi-Fi or Ethernet adapter in the settings."),
"Idle.Ready": ("DXMirror ist bereit. Öffne auf deinem iPhone das Kontrollzentrum und wähle Bildschirmsynchronisierung aus.", "DXMirror is ready. Open Control Center on your iPhone and choose Screen Mirroring."),
"Idle.Connecting": ("iPhone verbindet sich…", "iPhone is connecting…"),
"Idle.AudioOnly": ("AirPlay-Audio wird wiedergegeben.", "Playing AirPlay audio."),
"Idle.VideoExternal": ("Die Bildschirmsynchronisierung läuft in einem eigenen Fenster.", "Screen mirroring is shown in a separate window."),
"Idle.Starting": ("Der AirPlay-Empfänger wird gestartet…", "Starting the AirPlay receiver…"),
"Idle.Faulted": ("Der Empfänger konnte nicht gestartet werden. Details findest du unter Diagnose.", "The receiver could not be started. See Diagnostics for details."),
"Idle.Stopped": ("Der Empfänger ist ausgeschaltet. Klicke auf „Receiver starten“.", "The receiver is switched off. Click “Start receiver”."),
"Notify.Connected": ("Verbunden mit {0}.", "Connected to {0}."),
"Notify.UnknownDevice": ("Ein Gerät", "A device"),
"Notify.Faulted": ("Der AirPlay-Empfänger wurde wegen eines Fehlers beendet.", "The AirPlay receiver stopped because of an error."),
"Error.connection_lost": ("Verbindung zum iPhone verloren – bereit für neue Verbindung.", "Lost connection to the iPhone – ready for a new connection."),
"Error.receiver_missing": ("Receiver-Komponente fehlt. Bitte DXMirror neu installieren.", "Receiver component is missing. Please reinstall DXMirror."),
"Error.receiver_start_failed": ("Receiver konnte nicht gestartet werden.", "The receiver could not be started."),
"Error.mdns_port_blocked": ("mDNS (UDP 5353) ist blockiert. Firewall-Regeln einrichten (Diagnose).", "mDNS (UDP 5353) is blocked. Set up the firewall rules (Diagnostics)."),
"Error.port_in_use": ("AirPlay-Ports sind belegt – läuft bereits ein anderer AirPlay-Empfänger?", "AirPlay ports are in use – is another AirPlay receiver running?"),
"Error.gstreamer_plugin_missing": ("Eine Audio-/Video-Komponente fehlt. Bitte DXMirror neu installieren.", "An audio/video component is missing. Please reinstall DXMirror."),
"Error.invalid_option": ("Eine Einstellung wird vom Receiver nicht akzeptiert. Bitte die Einstellungen prüfen oder auf Standardwerte zurücksetzen.", "The receiver rejected a setting. Please check the settings or reset them to defaults."),
"Error.receiver_crashed": ("Der Empfänger wurde unerwartet beendet.", "The receiver stopped unexpectedly."),
"Diag.AppUsage": ("DXMirror: CPU {0} % · RAM {1}", "DXMirror: CPU {0} % · RAM {1}"),
"Diag.ReceiverUsage": ("Receiver: CPU {0} % · RAM {1}", "Receiver: CPU {0} % · RAM {1}"),
"Diag.ReceiverNotRunning": ("Receiver: läuft nicht", "Receiver: not running"),
"Diag.Network": ("Netzwerk (Empfang): {0}", "Network (receive): {0}"),
"Diag.Stream": ("Stream: {0} FPS · {1} · verpasste Heartbeats {2}", "Stream: {0} FPS · {1} · missed heartbeats {2}"),
"Diag.Gpu": ("GPU-Auslastung / verworfene Frames / Audiopuffer: nicht verfügbar (UxPlay liefert diese Werte nicht)", "GPU load / dropped frames / audio buffer: not available (not reported by UxPlay)"),
"Diag.LogDropped": ("Verworfene Log-Einträge: {0}", "Dropped log entries: {0}"),
"Diag.Checking": ("wird geprüft…", "checking…"),
"Diag.Unknown": ("unbekannt", "unknown"),
"Firewall.Unknown": ("unbekannt", "unknown"),
"Firewall.RulesPresent": ("Regeln vorhanden (nur private Netzwerke)", "Rules present (private networks only)"),
"Firewall.RulesMissing": ("Keine DXMirror-Regeln gefunden", "No DXMirror rules found"),
"Firewall.Explain": ("DXMirror legt zwei eingehende Firewall-Regeln an, die ausschließlich dem mitgelieferten Receiver (uxplay.exe) und nur in privaten Netzwerken erlauben, AirPlay- und mDNS-Verbindungen anzunehmen.\n\nWindows fragt dafür einmalig nach Administratorrechten. Fortfahren?", "DXMirror will create two inbound firewall rules that allow only the bundled receiver (uxplay.exe), and only on private networks, to accept AirPlay and mDNS connections.\n\nWindows will ask once for administrator rights. Continue?"),
"Settings.Saved": ("Gespeichert.", "Saved."),
"Settings.DefaultsLoaded": ("Standardwerte geladen – zum Übernehmen speichern.", "Defaults loaded – save to apply."),
"Action.RecordStart": ("Aufnahme starten", "Start recording"),
"Action.RecordStop": ("Aufnahme beenden", "Stop recording"),
"Action.Browse": ("Durchsuchen…", "Browse…"),
"Action.OpenFolder": ("Ordner öffnen", "Open folder"),
"Rec.Recording": ("● Aufnahme {0}", "● Recording {0}"),
"Rec.Waiting": ("Aufnahme wartet auf ein Schlüsselbild – kurz das iPhone drehen hilft", "Recording waits for a key frame – briefly rotating the iPhone helps"),
"Rec.Armed": ("Aufnahme startet, sobald ein iPhone überträgt", "Recording starts as soon as an iPhone streams"),
"Rec.Starting": ("Aufnahme wird gestartet…", "Starting recording…"),
"Rec.Saved": ("Aufnahme gespeichert: {0}", "Recording saved: {0}"),
"Rec.NothingSaved": ("Aufnahme beendet – es wurde keine Datei erstellt (Details unter Diagnose)", "Recording stopped – no file was created (see Diagnostics)"),
"Rec.Failed": ("Aufnahme konnte nicht gestartet werden (Details unter Diagnose)", "Recording could not be started (see Diagnostics)"),
"Rec.FolderError": ("Der Aufnahmeordner kann nicht verwendet werden:\n{0}\n\n{1}", "The recording folder cannot be used:\n{0}\n\n{1}"),
"Field.RecordingFolder": ("Speicherort für Aufnahmen", "Recording folder"),
"Hint.RecordingFolder": ("Aufnahmen werden als MP4 (Bild und Ton) gespeichert. Standard: Videos\\DXMirror. Beim Drehen des iPhones beginnt eine neue Datei.", "Recordings are saved as MP4 (video and audio). Default: Videos\\DXMirror. Rotating the iPhone starts a new file."),
"Action.DownloadBonjour": ("Bonjour herunterladen", "Download Bonjour"),
"Warn.FirewallMissing": ("Die Windows-Firewall-Regeln für DXMirror fehlen – das iPhone kann sich dann nicht verbinden. Einmal „Firewall einrichten“ klicken und die Windows-Abfrage bestätigen.", "The Windows Firewall rules for DXMirror are missing – the iPhone cannot connect. Click \"Set up firewall\" once and confirm the Windows prompt."),
"Action.FirewallShort": ("Firewall einrichten", "Set up firewall"),
"Warn.BonjourMissing": ("Bonjour ist nicht installiert. Ohne Bonjour findet das iPhone diesen PC nicht. Installiere Bonjour (kostenlos von Apple) und starte DXMirror neu.", "Bonjour is not installed. Without Bonjour the iPhone cannot find this PC. Install Bonjour (free from Apple) and restart DXMirror."),
"Warn.BonjourStopped": ("Der Bonjour-Dienst läuft nicht. Starte den Dienst „Bonjour-Dienst“ (services.msc) oder den PC neu.", "The Bonjour service is not running. Start the \"Bonjour Service\" (services.msc) or restart the PC."),
"Warn.Blocked": ("Die Erkennung wird blockiert von: {0}. Beende dieses Programm (auch im Infobereich), dann erscheint DXMirror wieder im iPhone-Menü.", "Discovery is blocked by: {0}. Quit this program (also in the system tray), then DXMirror will show up in the iPhone menu again."),
"Warn.BonjourNotOnAdapter": ("Bonjour lauscht nicht im Netzwerk {0}. Starte den Bonjour-Dienst oder den PC neu.", "Bonjour is not listening on network {0}. Restart the Bonjour service or the PC."),
"Warn.OtherReceivers": ("Ein anderes AirPlay-Programm läuft bereits: {0}. Das kann die Verbindung stören.", "Another AirPlay program is already running: {0}. This can interfere with the connection."),
"Hint.RecordButton": ("Bildschirm und Ton des iPhones als MP4 aufnehmen", "Record the iPhone screen and audio as MP4"),
}
here = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(here, "..", "src", "DXMirror.App", "Localization")
check = sys.argv[1:] == ["--check"]
if sys.argv[1:] and not check:
    raise SystemExit("Usage: python tools/strings.py [--check]")

languages = "en de bg cs da el es et fi fr ga hr hu it lt lv mt nl pl pt ro sk sl sv".split()
translations = {"de": {k: v[0] for k, v in S.items()}, "en": {k: v[1] for k, v in S.items()}}
for lang in languages:
    if lang not in translations:
        with open(os.path.join(here, f"strings.{lang}.json"), encoding="utf-8") as f:
            translations[lang] = json.load(f)
if not check:
    os.makedirs(out, exist_ok=True)
for lang, strings in translations.items():
    if strings.keys() != S.keys():
        missing, extra = S.keys() - strings.keys(), strings.keys() - S.keys()
        raise ValueError(f"{lang}: missing keys {sorted(missing)}, unexpected keys {sorted(extra)}")
    for key, value in strings.items():
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{lang}: empty or invalid value for {key}")
        if sorted(re.findall(r"\{\d+(?:[^}]*)\}", value)) != sorted(re.findall(r"\{\d+(?:[^}]*)\}", S[key][1])):
            raise ValueError(f"{lang}: format placeholders do not match for {key}")
        english = S[key][1]
        if value.count("\n") != english.count("\n"):
            raise ValueError(f"{lang}: line breaks do not match for {key}")
        for literal in ("DXMirror", "uxplay.exe", "AirPlay", "mDNS", "5353", r"Videos\DXMirror"):
            if lang not in ("en", "de") and literal in english and literal not in value:
                raise ValueError(f"{lang}: missing {literal} in {key}")
    lines = ['<!-- generated by tools/strings.py – edit there -->',
             '<ResourceDictionary xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"',
             '                    xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml"',
             '                    xmlns:sys="clr-namespace:System;assembly=mscorlib">']
    for k in sorted(S):
        v = strings[k]
        if v.startswith("{"):
            raise ValueError(f"{lang}: XAML markup extension at start of {k}")
        v = html.escape(v, quote=False).replace("\n", "&#10;")
        lines.append(f'    <sys:String x:Key="S.{k}" xml:space="preserve">{v}</sys:String>')
    lines.append('</ResourceDictionary>')
    expected = "\n".join(lines) + "\n"
    path = os.path.join(out, f"Strings.{lang}.xaml")
    if check:
        with open(path, encoding="utf-8") as f:
            if f.read() != expected:
                raise ValueError(f"{path} is stale; run python tools/strings.py")
    else:
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(expected)
print(len(translations), "languages,", len(S), "strings each")
