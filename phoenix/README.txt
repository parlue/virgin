Virgin 0.8.7 Phoenix Beta - Paket 0.8.7-phoenix.1

Fuer Mephisto Phoenix Gen1 / Gen2, Firmware mindestens 5.02D,
aktiviertes Phoenix Pro Upgrade Pack. ARMv7 Linux, 32 Bit, Hard-Float,
statisch gelinkt. Keine Windows-, Android- oder 64-Bit-Engine verwenden.

Installation
1. Vorhandenen pcs_ext-Ordner auf dem USB-Stick zuerst sichern.
2. ZIP entpacken. Den enthaltenen Ordner pcs_ext direkt in den Stamm
   eines FAT32-USB-Sticks kopieren, nicht das ZIP oder den source-Ordner.
3. Sicher auswerfen, am Phoenix anschliessen.
4. Chess Settings -> EXTENG -> Virgin 0.8.7 waehlen.
5. Unter ENGINE DYNAMIC die Einstellungen oeffnen.
Bei einem Stick mit weiteren Engines die Listen nicht blind ersetzen.
Dieses Paket ist fuer einen eigenen Stick mit Virgin vorbereitet.

Adaptive ist Standard. Bot_Beginner (700-1000), Bot_Fortgeschritten
(1050-1400), Bot_Vereinsspieler (1450-1800), Bot_Amateur (1850-2200)
und Bot_Profi (2250-2800) enthalten die benannten Botprofile.
Beispiele: Aquro 700, Aeron 700, MASH 700, Pyron 700, Voltx 700.
Auswahl ist der neutrale Platzhalter. Einen Botnamen auswaehlen, um den
Bot zu aktivieren. Adaptive=true schaltet zum adaptiven Modus zurueck.
215 Profile in 50er-Stufen und fuenf Stilen. Die Gruppenbezeichnungen
sind Bedienhilfen; keine am Phoenix gemessenen Elo-Spielerklassen.
Threads: Standard 1, maximal 2. Hash: maximal 1024 MB.

Pruefstand / Grenzen
- Ein Nutzer bestaetigt einen kurzen erfolgreichen Spieltest am Gen1 5.02D
  mit demselben Engine-Binary, vor dem Update auf die neuen Anzeigenamen.
- Alle 215 neuen Namen und ihre Bot-Auswahl sowie Adaptive-Wechsel und
  Perft(4)=197281 wurden im Windows-Host mit Phoenix-Profil getestet.
- Neue Namenslisten am Phoenix, Gen2 und laengerer Spielbetrieb sind
  noch nicht bestaetigt. Keine Herstellerzertifizierung. Beta-Testpaket.
- Interne Eroeffnungs-/Endspieloptionen haengen vom Phoenix ab.

Quellen und Lizenz
Engine-Version: 0.8.7, eigenstaendige Paketkennung: 0.8.7-phoenix.1.
Passende C++-Quellen, Buildskript und Daten unter source/.
Build: python tools/build_phoenix_release.py --zig PFAD_ZU_ZIG --out virgin
Compiler: Zig 0.15.2. Build im source-Verzeichnis starten.
Menueformat nach einer vom Nutzer gelieferten CT800-Musterdatei angepasst;
kein CT800-Programm oder Hersteller-Handbuch wird mitverteilt.
Bot-Anzeigenamen nach BeatVirgin Bots.kt / BotCatalog.all und names.txt.
Engine-Lizenz MIT; Details in source/LICENSE und source/THIRD_PARTY.txt.
Pruefberichte: tests/. Manifest mit SHA-256 aller Paketdateien: manifest.json.
