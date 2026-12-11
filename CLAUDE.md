# Projektkontext: Roguelike Tower Defense

Diese Datei ist der Einstieg fuer jeden neuen Chat. Offene Aufgaben stehen in
[TASKS.md](TASKS.md), die UI-Vorlagen in `templates/`.

## Wo der Code liegt

**In Roblox Studio / Team Create, nicht auf der Platte.** Kein Rojo, kein
Sync - dieses Repo enthaelt Aufgaben, Vorlagen und Doku, keinen Spielcode.
Aenderungen gehen ueber die Roblox-Studio-MCP-Tools (`script_read`,
`script_grep`, `multi_edit`, `execute_luau`).

- Place: "Roguelike Tower Defense", placeId `134926172769856`,
  universeId `10452899132`, Team Create.
- `studio_id` wechselt pro Studio-Start - immer erst `list_roblox_studios`.
- **Speichern ist nicht Publizieren.** `save_place` schreibt die
  Team-Create-Version; Spieler sehen die Aenderung erst nach einem Publish.

### Wichtige Pfade im DataModel

| Pfad | Was |
|---|---|
| `StarterPlayer.StarterPlayerScripts.GameClient` | das HUD, ~2180 Zeilen |
| `ReplicatedStorage.Game.HudStyle` | Design-Kit: Plate, Button, SetAccent, Tint, NumberText, PriceTag, PillIcon, Punch, CountUp, RADIUS, Palette |
| `ReplicatedStorage.Game.HudSkin` | pfadbasierte Appearance |
| `ReplicatedStorage.Game.UITheme`, `IconAssets`, `NumberFormat` | Tokens, Icons, Zahlenformat |

Die sichtbare Flaeche jedes gestylten Elements liegt in einem `PlateBody`-Kind
auf `ZIndex - 1`; viele tragen zusaetzlich ein `GlowBand` mit `UIGradient`.

## Gemessene Fallen

Alles hier ist gemessen, nicht hergeleitet. Wer es ignoriert, trifft daneben.

- **Maus-Koordinaten.** `user_mouse_input` x/y == `Mouse.X/Y` ==
  GUI-`AbsolutePosition` == Viewport-Y **minus 58 px** (GuiInset in Studio, 36
  im Live-Client). Screenshot-Positionen treffen sonst zu tief. Weltobjekte:
  `WorldToViewportPoint(...).Y - 58`.
- **`UIScale` auf `GameUI` ist 0.930** (Viewport 1310 px breit). Offsets in
  Scripts sind LOKALE px, `AbsoluteSize` = lokal x 0.93.
- **`mouseButtonClick` braucht ein `moveTo` im selben `actions`-Array.** Die
  Position aus einem *vorherigen* Call zaehlt nicht.
- **Command-Bar-`require` hat einen eigenen Modul-Cache.** Ein LocalScript ohne
  Run compile-pruefen: Source in ein ModuleScript wickeln
  (`"return function()\n" .. src.Source .. "\nend\n"`), nach `ServerStorage`
  parenten, `pcall(require)`, zerstoeren.
- **Im Playtest laeuft ein Bot** (TestBotMonitor, `TBDATA`-Zeilen in der
  Konsole), der Leben, Tempo und Wellen veraendert. Messungen deshalb nicht
  einmalig abrufen, sondern den Zustand ueber das echte RemoteEvent halten
  (`task.spawn`-Loop) und bis zur Bedingung pollen. Der Bot loggt auch selbst
  Overlaps, Textueberlauf und Truncation - diese Zeilen sind eine brauchbare
  zweite Quelle.
- **`HudStyle.Punch`** tweent die Skalierung; ein Dump mitten im Tween liefert
  unmoegliche Zahlen. In einem ruhigen Frame messen.
- **`UIStroke` kann direktes Kind des Elements sein.** `FindFirstChildOfClass`
  nur auf den Kindern uebersieht es - `GetDescendants()` nutzen.
- **`Lighting.Technology`** ist per `execute_luau` weder les- noch schreibbar;
  der Capability-Fehler bricht das ganze Script ab.
- **DataStore-Schreiben** geht nur aus dem Server-Kontext, nicht aus Edit.

## Arbeitsweise fuer UI-Aufgaben

1. Massstab ist `templates/ui-vorlagen.html` Variante **C "Dunkel & krass"**.
   Tokens dort im `.t-c`-CSS-Block, nicht aus dem Gedaechtnis.
2. **Im echten Playtest pruefen - erst Lobby, dann in einem laufenden Run**, per
   echter Klicks. Nicht in der Lobby Werte abfragen und daraus schliessen.
3. Nach dem Eingriff gegen den Ausgangszustand vergleichen, nicht nur gegen die
   Erwartung.

## Template-C-Tokens (Kurzfassung)

`--surf rgba(8,8,12,.86)` `--surf2 #16161E` `--surf3 #26263A`
`--bd #5C4A2A` (bronze) `--tx #fff` `--tx2 #BDBDCB` `--txm #7A7A88`
`--pos #3FD43F` `--neg #F03A3A` `--gold #FFC21A` `--acc #C03CFF`
Radien 6 / 5 / 10, Button-Rahmen 3 px `#000`, Icon-Kontur 2.3 px `#000`,
Textgroessen 13 / 16 / 22 / 30.

Raritaet: Common `#B4B4B4`, Rare `#468CF0`, Epic `#AA50E6`, Legendary `#F0B428`.
Grade: S `#F0B428`, A `#C77DFF`, B `#5AA0FF`, C `#C8C8C8`, D `#9A9AA6`,
E `#F08A46`, F `#FF5A5A`.

## Tracker

Issues/Board liegen auf `git.flex-root.de` - Zugang nur per Browser-Login, kein
`glab`, kein Token.
