# Offene Aufgaben

Stand: 2026-12-11. Quelle der UI-Punkte: Review Template C gegen das laufende
Spiel (echter Playtest, Wellen 1-20, Lobby + Run), nicht abgeleitet.

Massstab fuer alles UI-Seitige: `templates/ui-vorlagen.html` Variante **C**.

## Erledigt, aber nicht live

- [x] **Herz-Ueberlauf in der Lebens-Pill.** Ursache: zwei Stellen rechneten mit
      14 px (Breite des Fallback-Quadrats), das echte Herz ist ein 18 px
      ImageLabel. Fix in `GameClient`: Konstante `HEART_STEP = 22`,
      `layoutTopHud` liest die Herzbreite ab, `snapHeartGap` zieht
      `first.AbsoluteSize.X` ab. Verifiziert bei 3 und 8 Leben sowie in der
      Kompaktform. Gespeichert als Team-Create-**Version 1500**.
      **Noch nicht publiziert** - Spieler sehen es erst nach dem Publish.

## UI-Pass Template C (2026-12-11, in Studio, nicht publiziert)

Backup vorher: `ServerStorage.UIBackup_2026-12-11_ui`. Status je Punkt:
**live geprueft** = im Playtest per Screenshot bestaetigt, **Code** = kompiliert,
Playtest steht noch aus.

- [x] **Graue Familie entfernt** (live geprueft). `HudStyle`: Neutral-Akzent
      wird zu Flaeche `#26263A` + Bronze-Rahmen (`surfaceOf`/`borderOf`,
      `HudStyle.BorderOf`). In `StarterGui.GameUI` gebacken (26 Elemente).
      `DetailsToggle`/Results-Toggle mit OutlineText statt TextDim,
      AutoStart-Rahmen bronze.
- [x] **Button-Radius 8 -> 6** wie CLAUDE.md (34 Solid-Buttons gebacken,
      `HudStyle.Button` Default-Corner = PLATE_CORNER).
- [x] **Tower-Fenster als Komponenten** (live geprueft). Stat-Karten
      (Icon / Grade / `57 -> 77` / gruenes Delta) statt Textblock, Legende raus,
      Upgrade in die Fusszeile neben Pick Up/Delete, rote Need-Zeile,
      RarityBadge im Portrait, Fenster mittig.
- [x] **1x/3x als Segmented Control** (live geprueft): ein Bronze-Rahmen,
      aktives Segment gold mit schwarzer Schrift, keine Luecke.
- [x] **Gold-Pill** Zahl linksbuendig neben der Muenze (live geprueft).
- [x] **WaveBar** zentriert, opake Spur, Wellenfarbe statt Rot, versteckt
      bei 0 Gegnern (live geprueft).
- [x] **Start-Wave-Label** feste Groessen 22 (bereit) / 16 (laeuft),
      kein Umbruch (live geprueft, TextFits in beiden Zustaenden).
- [ ] **RunSummary** Tiles als umbrechende Liste ohne leere Zelle, Hoehe
      passt sich an, Close-Button rund wie im Tower-Fenster (Code; live nur
      ueber End Run erreichbar, das den Run beendet).
- [x] **Daily-Fenster** einheitlich bronze, heute gold (live geprueft,
      PC + A06).
- [x] **Hotbar-Slots** Zahl/Grades/Haken in passenden Boxen, Trenner
      entfernt, leere Slots mit Bronze-Tint (live geprueft). Erster Versuch
      hat `</font>` zerschossen, Ersetzung laeuft jetzt nur zwischen Tags.
- [ ] **Icons** 27 PNGs aus Template C gerendert (`tools/render_icons.py`,
      `assets/icons/c/`). Upload erst nach Jans Ja.
- [x] **Galaxy-A06-Check** (Viewport 705x338, UIScale 0.72): Lobby + Run
      ohne Ueberlauf, keine Skriptfehler. Tower-Fenster auf dem Handy nicht
      geoeffnet bekommen (Klick auf den Testturm ohne Wirkung).
- [ ] **Touch-Ziele unter 44 px auf A06:** Daily/Codes 146x31,
      Daily-Close 21x21, Claim 201x31, MoreFlyout-Icons 33x33,
      DevPanel 33x33, ResumeBanner 187x34. Ursache: GameUI-UIScale 0.72
      verkleinert die 44-Offset-Buttons; `TouchTargets` rechnet in Offset.
      Umgesetzt (Code, Playtest offen): `HudStyle.TouchHit` (unsichtbare
      HitArea auf 44 echte px, nur Touch), genutzt fuer Claim, Daily-/Codes-
      Close und die Icon-Leiste (nur Hoehe); Growth-Rail wird auf Touch auf
      44 echte px vergroessert und neu gestapelt. Offen: DevPanel,
      ResumeBanner, Icon-Breite.
- [ ] **Lobby-HUD deckt auf A06 zu viel Welt ab** (Befund Lobby-Thread).
      Umgesetzt (Code, Playtest offen): Growth-Rail auf Handys (Viewport
      < 450 px hoch) nur noch als Icon-Kacheln; Daily oeffnet sich dort beim
      Join nicht mehr automatisch, der rote Punkt zeigt die Belohnung an.
      Danach im Test pruefen: Hinweiszeile + PLAY + XP-Balken unten.
- [ ] **DevPanel-Hammer ueberdeckt auf A06 die Lebens-Pill** (oben links).

## Hoch

- [ ] **Emoji-Iconset ersetzen.** Statusleiste, linke Schiene, Daily-Fenster und
      Results mischen fuenf Zeichenstile (glossy Herz, flache Flagge, Line-Art
      Totenkopf, 7x dieselbe lila Krone). Template C will 24 gezeichnete Icons
      mit 2.3 px schwarzer Kontur. Die Results-Icons kommen aus dem
      Server-Payload (`RunStats.ShowSummary` sendet `"icon":"🌊"`), muessen also
      dort mit raus. *Blocker:* Icons hochladen kann nur Jan.
- [ ] **Graue Border/Surface-Familie entfernen.** Gemessen als Rahmen:
      `AutoStartChip` + `Speed2x` `#7A7A88`, `DetailsToggle` `#BDBDCB` - das sind
      die Textfarben `--txm`/`--tx2`. Als PlateBody-Fuellung `#7A7A88`:
      `RailTab`, `PickupButton`, `TargetButton`, `TargetPrevButton`,
      `TargetNextButton`. Template C hat ueberhaupt keine helle Flaeche;
      Disabled ist `#26263A`, Rahmen bronze `#5C4A2A` oder schwarz.
- [ ] **Start-Wave-Label laeuft ueber.** Die eigene Oracle loggt
      `text overflows ... StartWaveButton ('Wave # in progress')` und
      `text truncated ('Wave 10 in progress')`. Beruehrt schon bei Welle 1 beide
      Button-Kanten.
- [ ] **Tower-Fenster ist Text statt Komponenten.** `TowerUpgradePanel.Content`
      hat genau zwei mehrzeilige TextLabels (`StatsLabel`, `TowerStatsLabel`),
      inklusive einer Legende "Letter = stat quality grade" im Panel. Template C
      hat vier `.srow`-Karten mit Icon / Label / `57 -> 77` / gruenem Delta.
      Dazu: 79 px Leerraum zwischen Textende (y~270) und `UpgradeButton`
      (y=349), generisches Portrait statt des Turms aus der Welt,
      `RarityBadge` mit schwarzem statt raritaetsfarbenem Rahmen, Fenster
      rechts (x=699) statt mittig.

## Mittel

- [ ] **1x/2x als ein Segmented Control.** Aktuell zwei verschiedene Primitives:
      `Speed1x` = Button (r=8, Stroke `#000`@3, weisses GlowBand oben),
      `Speed2x` = Chip (r=6, Stroke `#7A7A88`@2), dazwischen 4 px Luecke
      (1014..1060 / 1064..1110). Template C: ein Control, ein Bronze-Rahmen,
      keine Luecke.
- [ ] **Close-Buttons vereinheitlichen.** `TowerUpgradePanel.CloseButton` r=17
      auf 31 px (Kreis) vs `RunSummary.CloseButton` r=8 auf 37 px (Rounded
      Square). Beide nutzen den Buchstaben "X" als Text statt eines Icons.
- [ ] **Statusleiste springt beim Lebensverlust.** 7 Leben -> Lebens-Pill 154 px,
      3 Leben -> 72 px; Wellen-Pill wandert x=611 -> 570, Gegner-Pill 756 -> 715.
      41 px Sprung. Der *Overflow* ist gefixt, der *Reflow* nicht - Pill auf die
      Breite fuer `HEART_LIMIT` fixieren.
- [ ] **RunSummary-Layout.** 107 px Leerraum zwischen `DetailsToggle` (Ende
      y=287) und `RestartButton` (Start y=394); 5 gleiche 117x46-Tiles in einem
      3x2-Grid -> eine leere Zelle.
- [ ] **Daily-Fenster inkonsistent.** Tag 1 hat einen weissen Rahmen, Tage 2-7
      einen lila; die Bonusreihen tragen 0-2 Items, also fluchten die Inhalte
      nicht.
- [ ] **Pills auf feste Breite gestreckt.** Gold-Pill 187 px fuer die Zahl "0";
      im Prestige-Block `👑 863` ... ~110 px Luecke ... `PRESTIGE`. Inhalt klebt
      an den Raendern.

## Niedrig

- [ ] **WaveBar nicht zentriert.** 46x4 px in der Gegner-Pill, Pill-Mitte 766 vs
      Bar-Mitte 777. Zu Wellenbeginn ein voller roter Balken unter "0 left".
- [ ] **Hotbar-Slots zu eng.** 43x40 px mit fuenf Ebenen: ViewportFrame 39x26,
      `SlotNumber` 16 px Text in 13 px Box, `PlacedMark` "✓" 11 px,
      Grades-Label 39x11 mit 13 px Rich Text. Zahl und Grades sind groesser als
      ihre Boxen, die "/"-Trenner rendern voll weiss waehrend die Buchstaben dim
      sind. Leere Slots ohne Stroke und mit hellerer Fuellung.

## Bugs (Nebenfunde, nicht UI)

- [ ] **Fire Rate Faktor 10.** `Fire Rate: 11.57 (Base: 1.16) -> 12.73` - Base
      und Current liegen um Faktor 10 auseinander, sieht nach einem
      Formatierungsfehler aus.
- [ ] **HUD kehrt nach End Run -> Confirm nicht in den Lobby-Modus zurueck.**
      Results-Button bleibt, Tuerme stehen weiter, Wellen-Pill zeigt 1/20. Die
      Lobby war nur per Teleport des Characters erreichbar.

## Was im Review gehalten hat

Fenster-Titelbaender, Bronze-Rahmen auf Leben/Welle/Gegner/Perks/Gold/Pause/
Turm-Chip, schwarze Button-Rahmen auf Start Wave / End Run / Restart, die vier
Textgroessen 13/16/22/30, Radien 6/8/10, der Gold-Toast, die rechte
Lobby-Spalte, der Mutator-Chip, die XP-Bar, das `StartWave`-GlowBand.
