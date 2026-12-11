# Roguelike Tower Defense ("zero")

Projektablage fuer das Roblox-Spiel **Roguelike Tower Defense**.
Zweck dieses Repos: offene Aufgaben, Design-Vorlagen und Prompts an *einem*
Platz, damit jeder Chat denselben Stand sieht.

| Wo | Was |
|---|---|
| [TASKS.md](TASKS.md) | offene Aufgaben, nach Prioritaet |
| [CLAUDE.md](CLAUDE.md) | Kontext fuer neue Chats: IDs, Fallen, Messwerte |
| `templates/ui-vorlagen.html` | UI-Vorlagen A-J; **Variante C "Dunkel & krass"** ist die gesetzte |
| `templates/ui-audit-report.html` | UI-Audit mit Screenshots |
| `docs/` | Design-Brief, Theme-C-Plan, alte Store-Beschreibung |
| `prompts/` | wiederverwendbare Prompts (Audit, Neuling-Playtest) |
| `assets/badges/` | Badge-Grafiken |
| `.claude/plans/` | aeltere Plaene (Audit, Map-Upgrade, Zonen-Umbau, ...) |

## Was *nicht* hier liegt

- **Der Spielcode.** Der lebt in Roblox Studio / Team Create, nicht auf der
  Platte. Es gibt keinen Rojo-Sync. Studio ist die Wahrheit.
- Place-Dateien (`*.rbxl`) und `exports/` (Trailer-Rohmaterial, Thumbnails)
  sind absichtlich nicht versioniert - siehe `.gitignore`.

Die HTML-Dateien oeffnen sich im Browser direkt per Doppelklick; die Bilder
darin liegen relativ in `templates/img/`.

## Hinweis zum Umzug (Dezember 2026)

Dieses Repo ist von `git.flex-root.de` hierher umgezogen; die alte Historie
wurde nicht mitgenommen. Beim Umzug fehlten:

- **`templates/img/`** (Screenshots fuer die beiden HTML-Vorlagen). Die
  Bilder wurden nicht hochgeladen, daher zeigen die HTML-Dateien an diesen
  Stellen leere Rahmen, bis die Screenshots nachgereicht werden.
- **`.claude/plans/`** (aeltere Plaene) wurde ebenfalls nicht mitgeliefert.

Die Dateinamen in `assets/badges/` wurden beim Umzug nach dem Bildinhalt
vergeben (z. B. `Waves20.png`, `CoopRun.png`), nur `FirstSRank.png` hatte
schon einen Namen.
