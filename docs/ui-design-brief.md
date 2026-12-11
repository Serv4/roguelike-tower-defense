# UI-Design-Brief: Roguelike Tower Defense

Stand 05.12.2026. Vergleich mit den aktuellen Top-Tower-Defense-Spielen auf Roblox, dazu Messwerte unserer `StarterGui.GameUI`.

## Ergebnis

- **Die Top-Spiele haben je ein durchgezogenes System:** ein Panel-Rezept für alle Fenster, ein Icon-Stil und feste Bedeutungsfarben. Grün heißt Start, Kauf oder Plus, Rot heißt Verkaufen, Gefahr oder zu teuer, dazu eine Seltenheitsskala. Alles andere ist neutral.
- **Unsere UI hat alle Zutaten, aber ohne System:**
  - Fast jedes Element ist rund, umrandet und mit Verlauf versehen.
  - 63 Hintergrundfarben stehen ohne feste Bedeutung nebeneinander.
  - Emojis ersetzen Icons.
  - Genau das liest sich als KI-Template.
- **Empfehlung:** Richtung A, „dunkel-funktional“ wie TDS und Anime Crusaders X.
  - Sie passt zum Roguelike-Thema und zur dunklen Lobby.
  - Sie liegt am nächsten am Ist-Zustand, weil die Basis schon Dunkelblau ist.
  - Die Alternative B, „hell-cartoon“ wie TTD, wirkt jünger, braucht aber neue Flächenfarben und einen Cartoon-Icon-Satz.

## Methode und Material

Auswahl nach Live-Spielerzahl (rblxdb, 05.12.2026):

| Platz | Spiel | Spieler |
|---|---|---|
| 1 | Anime Crusaders X | 103.254 |
| 2 | Anime Adventures | 71.813 |
| 3 | Toilet Tower Defense | 57.865 |
| 4 | Tower Defense Simulator | 19.211 |

Ausgewertet habe ich nur Gameplay-Videos aus den letzten sieben Tagen, als Standbilder in 1080p:

| Spiel | Video | Datum |
|---|---|---|
| Anime Crusaders X | [Going From A NOOB To 0.001% CRUSADER](https://www.youtube.com/watch?v=CQBRJlDU7Tc) | 05.12.2026 |
| Toilet Tower Defense | [NUR Einheiten aus dem POSTAMT](https://www.youtube.com/watch?v=LOZKCGDgiW0) | 04.12.2026 |
| Tower Defense Simulator | [Hunter Rework Gameplay (Stream)](https://www.youtube.com/watch?v=gT4HdOIpXWA) | 04.12.2026 |

Verworfen habe ich die TDS-Screenshots von thenerdstash.com, weil sie vom Juni 2024 stammen und eine alte UI zeigen.

## Die drei Spiele im Detail

### Anime Crusaders X (Platz 1): dunkel und hochwertig, illustriert

- **Lobby:**
  - Links ein Raster aus 2×4 quadratischen Icon-Kacheln (Units, Items, Events, Play, Areas, Summon, Trade, Quests), darüber ein breiter „Store“-Knopf.
  - Rechts eine Spalte mit Battlepass, Guilds, Profile und Wiki.
  - Unten Mitte die Währungen, darunter die Unit-Hotbar und ein XP-Balken („Level 38 [307/359]“).
- **Match:**
  - Oben Mitte drei kleine dunkle Pillen mit Icon, Zahl und Wort: „3 health“, „1/15 wave“, „1 enemies“, darunter „1 to spawn“.
  - Rechts der Stage-Titel, ein Modus-Chip und drei Aktionsknöpfe (Unit Manager, Stage Info, Macro).
  - Das Lobby-Menü schrumpft auf fünf kleine Icons unten links.
- **Panels:**
  - Fast schwarz und leicht transparent, Radius etwa 6–8 px, 1 px Rand in der Bedeutungsfarbe.
  - Keine Verläufe auf Flächen.
  - Der Fenstertitel sitzt als schräges Band, das über den Panelrand hinausragt. Das runde X sitzt oben rechts auf der Ecke.
- **Buttons:** satte Vollfarbe, dicker schwarzer Rand, fette kursive Schrift mit dunkler Kontur. Die Farbe folgt der Funktion: Start grün, Change Map lila, Change Mode und Bestätigen gelb.
- **Icons:** ein einziger handgezeichneter Stil mit dicker schwarzer Kontur, die Beschriftung steht unter dem Icon.
- **Badges:**
  - Ein Tastenkürzel-Badge sitzt oben links am Knopf (schwarzer Kreis mit „F“, „H“ oder „C“).
  - Ein rotes „!“ markiert Neues.
- **Farbe = Bedeutung:**
  - Die Notenfarben (A grün, B gelb, S türkis/gold) gelten für Text, Rahmen und Badge gleichermaßen.
  - Die Seltenheitsfarben gelten für die Unit-Karten.
  - Ausgewählte Zeilen bekommen einen kräftigeren Rand in ihrer Farbe.
- **Juice:**
  - Seltene Rolls zeigt ein Vollbild-Reveal mit Strahlen, Funkeln, großem Icon, Name und „0.2% Roll Chance“.
  - Im Transfer-Fenster zeigen animierte Pfeile die Richtung.

### Toilet Tower Defense (Platz 3): eine Grundfarbe, Cartoon

- **Ein Panel-Rezept:**
  - Himmelblaue Flächen mit schwarzer Kontur und weißer, runder, fetter Schrift.
  - Darin dunkelblaue Chips.
  - Grün steht für Start, Upgrade und Plus-Werte, Rot für Verkaufen. Alles andere ist blau.
- **Lobby:**
  - Am Aufzug erscheint ein Popup in Abstandsnähe mit dem Map-Namen, „Starting In 17“, einem großen grünen „Start“ und „Players 1/5“.
  - Schilder in der Welt mit riesiger Schrift weisen den Weg.
- **Menü:** links runde Icon-Knöpfe (Units, Shop, Trading), darunter breite Pillen (Clans, Traits).
- **Hotbar:**
  - Runde Slots mit 3D-Render der Einheit, Nummer 1–5 und grünem Preis darunter.
  - Bei den Währungen ragt das große Icon über eine helle Pille.
- **Match:**
  - „Wave 50“ steht als freier Text ohne Kasten, daneben „Skip“ und der Schalter „Auto Skip“.
  - Die Boss-Leiste zeigt Porträt, Namen und HP-Zahlen.
  - Rechts unten sitzen die Tempo-Knöpfe 1.5x und 2x.
- **Upgrade-Fenster:**
  - Eine Werte-Tabelle: der aktuelle Wert weiß, das Upgrade-Plus grün („+20500“).
  - Darunter „Upgrade $10,000“ in Grün, die Zielwahl „Target: First“ mit Pfeilen und ein rotes „Sell“.

### Tower Defense Simulator (Platz 4, aktuelle UI): gedämpft und funktional

- **Panels:** anthrazit und leicht transparent, kleiner Radius, dünner Rand. Die Schrift ist eine klare Sans ohne Kontur.
- **Lobby-Menü:**
  - Breite Knöpfe in entsättigten Tönen: Store dunkelrot, Items schiefergrau, Party grün, Quests braun.
  - Der Rand ist jeweils heller im gleichen Farbton.
  - Die Icons sind 3D-Renders im Roblox-Blockstil und passen so zur Spielwelt.
- **Lobby unten:** ein großes grünes „PLAY“, fünf Loadout-Slots mit Rahmen und Nummer in Seltenheitsfarbe und ein Level-Balken.
- **Turm-Fenster** (für uns das wichtigste Vorbild):
  - Links das Porträt vor einem farbigen Glow und die Zielwahl „◀ First Enemy ▶“.
  - Darunter Level, Kosten und „Total Damage“.
  - Eine Werte-Spalte mit Icon und Zahl, darunter ein DPS-Kasten.
  - Rechts die nächste Stufe: Bild mit Tastenkürzel „E“, Name und Preis.
  - Der Preis ist **rot, wenn das Geld nicht reicht**.
  - Darunter ein Fortschrittsbalken in vier Segmenten.
  - Die Änderungen stehen als „110 → 200“ und „2.75 → 2.25“ da, neue Fähigkeiten mit Icon („Hidden Detection“).
  - Unten ein rotes „Sell: $2,355“, daneben ein X zum Schließen. Ein „?“ öffnet die Hilfe.
- **Match:**
  - Oben Mitte Einheitenzahl, Wellenbalken und Timer.
  - Belohnungen erscheinen als kurze Einblendungen mitten oben („Wave Reward $65“, „Wave Clear Bonus $44“).

## Was alle drei gemeinsam machen

1. **Ein Panel-Rezept für alle Fenster.** Gleiche Fläche, gleicher Radius, gleicher Rand. Hierarchie entsteht über Größe und Farbe, nicht über Effekte.
2. **Farbe heißt immer dasselbe.** Grün für Start, Kauf und Plus, Rot für Verkaufen, Gefahr und zu teuer. Eine Seltenheits- bzw. Notenskala gilt überall. Alles andere bleibt neutral.
3. **Eigene Icons in einem Stil, nie Emojis.** Icon plus Zahl ersetzt Text („3 health“ statt „Leben: 3“).
4. **Schlankes Match-HUD:**
   - Status klein oben Mitte, die Hotbar mit Preisen unten Mitte, Aktionen rechts.
   - Das Lobby-Menü schrumpft im Match.
5. **Upgrades als Vergleich:** „alt → neu“ oder ein grünes „+Delta“, der Preis direkt am Knopf.
6. **Weg ins Spiel über die Welt:** Schild, Aufzug, Popup in Abstandsnähe mit großem grünem Start.
7. **Belohnungen als Moment:** Vollbild-Reveal in Seltenheitsfarbe, kurze Einblendungen für Gold.
8. **Höchstens zwei Schriften**, eine laute für Titel und Zahlen, eine ruhige für Fließtext.
9. **Tastenkürzel-Badges** auf PC-Knöpfen.

Das deckt sich mit Roblox' eigenen UI-Leitlinien:

- Prioritäten setzen.
- Eine Farbe pro Wert.
- Roter Preis, wenn das Geld nicht reicht.
- Rotes X zum Schließen, Grau für deaktiviert, Schloss für gesperrt.
- Wenige Farben, nie Farbe allein als Signal.
- Lesbarkeit vor Optik.
- Einfache Icons, die sich vom 3D-Stil abheben.

## Unsere UI in Zahlen

Gemessen am 05.12. in Studio (Edit) über alle 1.802 Nachfahren von `StarterGui.GameUI`:

| Messwert | Wir | Top-Spiele |
|---|---|---|
| GuiObjects | 736 | – |
| UICorner | 521 (71 % der Elemente) | ein bis zwei Radien, nicht jedes Element |
| Eckradien | 9 verschiedene (3, 4, 6, 8, 10, 12, 14 px, halbrund, rund) | 1–2 |
| UIStroke | 278, in 42 Varianten | ein Rand-Rezept |
| UIGradient | 203: 114 weiß→weiß (ohne sichtbare Wirkung, falls kein Script sie ändert), 67 weiß→grau (Glanz-Look) | Verlauf, wenn überhaupt, nur auf Primärknöpfen oder Seltenheitskarten |
| Hintergrundfarben | 63 | etwa 8–12 |
| Textfarben | 34 | 3–4 Graustufen und Bedeutungsfarben |
| Textgrößen | 11 (13–32 px) | 4–5 Stufen |
| Schriften | Fredoka One und Builder Sans in drei Stärken | passt schon |
| Bild-Assets | 29 | Icons überall |
| Emojis | 81: 13 in festen Labels, 68 in Scripts | 0 |

- **Emojis in Scripts:** MetaUpgradeConfig 28, TowerClientShop 10, ModifierConfig 9, PerkConfig 8, PotionConfig 5, InventoryClient 2, StatMenuClient 2, LobbyHudClient 1, GameClient 1 (dazu 2 in QATestSuite).
- **Akzentfarben ohne feste Rolle:**
  - Lila `A24BFF` 39×, Pink `FF3EA5` 19×, Neongrün `3DFF7A` 17×.
  - Dazu ein zweites Grün `46CE6E`, drei Orangetöne (`FFBE28`, `FFA41C`, `FF8C28`), zwei Rottöne (`EB4654`, `C83C3C`) und zwei weitere Lilatöne (`6E50FF`, `6146E0`).
  - Außerdem Türkis `2FE0FF` und `28C4DC` sowie Blau `3C96FF`.
- **Gleichzeitig sichtbar in der Lobby:**
  - LeftRail mit 50 Elementen, GrowthRail, MoreFlyout.
  - WeeklyMutatorPanel, LobbyCurrencyBar, LobbyXPBar und PlayButton.

## Warum es nach KI aussieht

1. **Alles bekommt dieselbe Behandlung.** Rund, Rand und Verlauf auf fast jedem Element ergeben keine Hierarchie, nichts tritt hervor.
2. **Farben pro Element statt pro Bedeutung.** Neon-Lila, -Pink und -Grün auf Dunkelblau ist die typische Generator-Palette. Dass Grün einmal „Start Wave“ und einmal Deko ist, liest das Auge als Zufall.
3. **Emojis als Icons.**
   - Sie stammen aus der Systemschrift und sehen auf Windows, Android und iOS jeweils anders aus.
   - Untereinander passen sie stilistisch nicht zusammen.
   - Sie passen auch nicht zu Fredoka.
4. **Glanzverläufe weiß→grau** auf 67 Flächen: der klassische Template-Look.
5. **Keine eigene Bildsprache.** Kein Maskottchen, keine illustrierten Icons, keine Turm-Porträts. Die Top-Spiele leben von Figuren in Karten und Slots.
6. **Zu viel gleichzeitig.** Zwei Leisten, ein Flyout und vier Info-Boxen konkurrieren in der Lobby, statt dass ein großes PLAY führt.

## Spezifikation für Richtung A: dunkel-funktional

### Farb-Tokens

Möglichst vorhandene Werte verwenden.

| Token | Wert | Verwendung |
|---|---|---|
| `surface` | `0E1022`, Transparenz 0.1 | Fenster |
| `surfaceRaised` | `1A203E` | Zeilen, Karten |
| `surfaceSelected` | `28325C` | Hover, Auswahl |
| `border` | `344076` | 1 px Rand |
| `textPrimary` | `FFFFFF` | Titel, Zahlen |
| `textSecondary` | `ACB8D4` | Beschriftung |
| `textMuted` | `7886A6` | Hinweise, deaktiviert |
| `positive` | `46CE6E` (Knopf), `3DFF7A` (Plus-Werte) | Start, Kaufen, Upgrade, „+x“ |
| `danger` | `EB4654` | Verkaufen, End Run, zu teuer, Leben verloren |
| `gold` | `FFBE28` | Gold, Premium |
| `accent` | `A24BFF` | Marke, Auswahl, sekundäre Hauptaktion |

Seltenheits- und Notenskala, nur dafür: gewöhnlich `9AA3B5`, selten `3C96FF`, episch `A24BFF`, legendär `FFBE28`, mythisch `FF3EA5`. Die Werte-Noten S/E/D bekommen dieselbe Skala.

Wegfallen: `FFA41C`, `FF8C28`, `6E50FF`, `6146E0`, `2FE0FF`, `28C4DC`, `C83C3C` und die übrigen Einzelwerte, also von 63 auf etwa 12 Farben.

### Formen

- **Radien:** 8 px für Fenster und Knöpfe, 4 px für Chips und Badges, rund nur für Icon-Kreise und Badges.
- **Ränder:**
  - Fenster 1 px in `border`, Knöpfe 2 px in einer dunkleren Stufe der Füllfarbe.
  - Reine Textlabels ohne Rand.
  - Textkontur nur auf HUD-Zahlen über der 3D-Welt.
- **Verläufe:** nur auf Primärknöpfen (leichtes Oberlicht) und Seltenheitskarten. Die 67 Glanzverläufe auf Flächen fallen weg.

### Schrift

- Fredoka One für Titel, Knöpfe und HUD-Zahlen.
- Builder Sans Medium für Fließtext, Bold für Beschriftungen.
- Vier Größen: 13, 16, 22, 30 px (vor `UIScaleController`).

### Icons

- Ein Satz von etwa 24 Icons in einem Stil: flach, 2–3 Farben, 2 px dunkle Kontur, Licht von oben links, 128×128 PNG.
- Er ersetzt alle 81 Emojis.
- **Reihenfolge:**
  1. Währungen: Gold, Prestige, Essence.
  2. Werte: Schaden, Reichweite, Tempo, Krit.
  3. Menü: Inventory, Shop, Upgrades, Stats, Pets, Quests, Daily, Settings.
  4. Perk- und Modifier-Kategorien.
- Daily Rewards bekommen eigene Icons pro Tag statt siebenmal dieselbe Krone; Tag 7 wird groß dargestellt.

### Knöpfe

- **Vier Typen:**
  - Primär grün, für Start, Kaufen und Upgrade.
  - Sekundär in `surfaceRaised` mit Rand.
  - Gefahr rot, für Verkaufen und End Run.
  - Premium gold.
- Auf Touch mindestens 44 px hoch, siehe Neuling-Test.
- Tastenkürzel-Badges oben links nur bei Tastatur.
- Jedes Fenster bekommt dasselbe rote, runde X oben rechts.

### HUD-Zonen im Match

| Zone | Inhalt | Heute |
|---|---|---|
| oben Mitte | drei Status-Pillen: Leben, Welle x/y, Gegner, jeweils Icon und Zahl | lila Wave/Lives-Box (`WaveRail`, `TopContainer`) |
| unten Mitte | `TowerBar`: Preis unter jedem Slot, grün wenn bezahlbar, rot wenn nicht; Seltenheitsrahmen | Slots mit S/E/D-Buchstaben |
| rechts | „Start Wave“ (primär), Tempo, „End Run“ klein als Gefahr-Knopf | großer grüner und großer magenta Knopf |
| links | ein einziger „Menü“-Knopf; `LeftRail` und `GrowthRail` im Match eingeklappt bzw. ausgeblendet | beide Leisten offen, am Handy über der Gold-Anzeige |
| Mitte oben | kurze Einblendungen für Gold und Belohnungen | fehlt |

## Änderungen nach Priorität

Aufwand: S unter 1 h, M 1–3 h, L über 3 h.

| # | Änderung | Objekte | Aufwand | Nutzen |
|---|---|---|---|---|
| 1 | Farb-Tokens als Modul anlegen und alle Flächen, Ränder und Texte darauf umstellen (63 → ~12 Farben) | neues `UITheme`-Modul, alle Frames in `GameUI` | M | hoch |
| 2 | Glanzverläufe auf Flächen entfernen; prüfen, ob die 114 weiß→weiß-Verläufe per Script animiert werden, sonst löschen | 203 `UIGradient` | S | hoch |
| 3 | Radien vereinheitlichen (9 → 3) | 521 `UICorner` | S | mittel |
| 4 | Match-HUD umbauen: Status-Pillen oben, End Run klein, linke Leiste einklappen, `GrowthRail` aus | `WaveRail`, `TopContainer`, `LeftRail`, `GrowthRail`, `PrestigeButton` | M | hoch |
| 5 | Turm-Fenster nach TDS-Muster: „alt → neu“, grüne Deltas, roter Preis bei zu wenig Gold, „Sell $x“ rot, Zielwahl | `TowerUpgradePanel` | M | hoch |
| 6 | Hotbar: Preis unter dem Slot, Seltenheitsrahmen; S/E/D farbig und mit Tooltip | `TowerBar` | S–M | mittel |
| 7 | Eigener Icon-Satz (24 Icons) statt Emojis | Configs und Clients oben, 13 Labels | L | sehr hoch |
| 8 | Reveal für legendäre Türme und Perks, Belohnungs-Einblendung | Turm-Roll, `TutorialManager.finish`, `RunSummary` | M | mittel |
| 9 | Touch-Ziele mindestens 44 px | `UIScaleController`, Hotbar, Topbar-Icons | S–M | hoch (Handy) |

Punkt 1–3 ändern nur Werte, nicht die Bedienung, und wirken sofort auf den ganzen Eindruck. Punkt 7 ist der größte Einzelhebel, braucht aber Bildmaterial, das gezeichnet oder erzeugt und dann hochgeladen werden muss.

## Offen und ungeprüft

- Anime Adventures (Platz 2) und Garden TD habe ich nicht ausgewertet. Dass Anime Adventures im Stil nah an Anime Crusaders X liegt, ist eine Annahme.
- Alle drei Videos zeigen den PC. Die Handy-Layouts der Top-Spiele habe ich nicht geprüft.
- Ob Scripts die 114 weiß→weiß-Verläufe zur Laufzeit ändern, etwa für Glanz-Animationen, habe ich nicht geprüft.
- UI, die erst zur Laufzeit per Script entsteht, ist in den Zahlen nicht enthalten, außer den Emojis im Script-Quelltext.

## Quellen

- [rblxdb: Tower-Defense-Spiele nach Live-Spielerzahl](https://rblxdb.com/games/genre/tower-defense), abgerufen 05.12.2026
- [YouTube: Anime Crusaders X](https://www.youtube.com/watch?v=CQBRJlDU7Tc), 05.12.2026
- [YouTube: Toilet Tower Defense](https://www.youtube.com/watch?v=LOZKCGDgiW0), 04.12.2026
- [YouTube: Tower Defense Simulator](https://www.youtube.com/watch?v=gT4HdOIpXWA), 04.12.2026
- [Roblox Creator Docs: UI/UX Design](https://create.roblox.com/docs/production/game-design/ui-ux-design)
- [Roblox Creator Docs: Choose an art style](https://create.roblox.com/docs/tutorials/curriculums/user-interface-design/choose-an-art-style)
- [Roblox Creator Docs: Adaptive design](https://create.roblox.com/docs/production/publishing/adaptive-design)
- [Roblox DevForum: UI-Leitfaden](https://devforum.roblox.com/t/3074034)
