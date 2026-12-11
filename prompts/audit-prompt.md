# Audit-Prompt: "Roguelike Tower Defense" (Roblox, placeId 134926172769856)

Du bist ein erfahrener Roblox-Game-Designer, Luau-Entwickler und Growth-/Viral-Analyst.
Analysiere das in Roblox Studio geöffnete Spiel **von Grund auf** und liefere einen ehrlichen,
konkreten Bericht auf Deutsch. Ändere im Spiel nichts, nur lesen, testen, dokumentieren.

## 1. Bestandsaufnahme
- Struktur erfassen: Workspace, ServerScriptService, ReplicatedStorage, StarterGui, StarterPlayer.
- Alle Scripts lesen und den **Core Loop** in 1 Satz beschreiben (Was tut der Spieler? Was bekommt er? Warum spielt er weiter?).
- Liste der vorhandenen Systeme: Türme, Gegner, Wellen, Roguelike-Elemente (Karten/Upgrades/Relikte), Währung, Speicherung, UI, Sound, Monetarisierung, Lobby/Matchmaking.

## 2. Bugs & technische Probleme
- Statische Code-Prüfung: Laufzeitfehler, Race Conditions, Memory Leaks (nicht getrennte Connections), deprecated APIs (`wait`, `spawn`), fehlende `pcall` bei DataStore, Client-Vertrauen (exploitbare RemoteEvents ohne Server-Validierung), fehlendes `BindToClose`.
- Playtest starten, Konsole lesen, eine Runde spielen (Turm platzieren, Welle starten, Upgrade wählen), Fehler und Ungereimtheiten notieren.
- Jeder Bug mit: Ort (Script:Zeile), Auswirkung, Fix-Vorschlag, Priorität (kritisch / hoch / mittel / niedrig).

## 3. Was fehlt
- Gegen eine Checkliste prüfen: Tutorial/Onboarding (< 30 s verständlich), Feedback/"Juice" (Sounds, Partikel, Schadenszahlen, Tweens), Meta-Progression zwischen Runs, Daily Rewards, Quests, Achievements/Badges, Leaderboards, Freunde-/Koop-Features, Einstellungen, Mobile-Steuerung, Monetarisierung (Game Passes, Dev Products), Analytics, Teleport/Lobby, Server-Shutdown-Handling.

## 4. Marktvergleich
- Top- und virale Roblox-Games im Genre recherchieren (Tower Defense, Roguelike, Auto-Battler, "Anime/Units"-TD, Survival-Wellen-Games) und aktuelle Trends 2025/26.
- **Videos und Screenshots** ansehen (YouTube, Roblox-Spielseiten, Fandom-Wikis): UI-Aufbau, Thumbnails/Icons, Spielprinzip, Progression, Monetarisierung, Social-Mechaniken.
- Tabelle: Feature × Vergleichsspiele × dieses Spiel → Lücken sichtbar machen.

## 5. "Sieht nach AI aus?"
- Screenshots aus Edit- und Play-Modus machen und kritisch bewerten: Standard-Parts/-Materialien, generische Farben, Emoji/Standard-Fonts in der UI, symmetrische "Template"-Layouts, generische Namen und Texte, fehlende eigene Identität (Maskottchen, Farbwelt, Stil).
- Konkrete Maßnahmen, um eine eigene, handgemachte Identität zu bekommen.

## 6. Viral-Strategie
- Was macht die Vergleichsspiele viral (Hook in den ersten 10 s, clipbare Momente, Social Loop, Updates/Events, Codes, Thumbnails, TikTok/Shorts-Tauglichkeit)?
- Konkreter Plan für dieses Spiel: Positionierung (1-Satz-Pitch), 3–5 "Wow-Momente", Social-Features, Launch- & Update-Rhythmus, Thumbnail/Icon-Ideen, Content-Creator-Strategie, Metriken (D1-Retention, Session-Länge, Likes-Ratio).

## 7. Ergebnis
- Priorisierte Roadmap: **Jetzt fixen** (Bugs) → **Vor Launch** (fehlende Basics, Look) → **Für Viralität** (Hooks, Social, Live-Ops).
- Bericht als übersichtliche Seite mit Screenshots, Tabellen und Quellen.
