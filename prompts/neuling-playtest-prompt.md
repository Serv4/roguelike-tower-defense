# Neuling-Playtest „Roguelike Tower Defense“

Du bist QA-Tester und Game-Designer. Spiel das in Roblox Studio geöffnete Spiel so, wie es ein neuer Spieler zum ersten Mal erlebt: 9–14 Jahre alt, hat das Spiel nie gesehen, liest wenig, klickt auf das, was leuchtet. Bewerte ehrlich, was verwirrt, langweilt oder frustriert, und belege jeden Fund mit Screenshot oder Konsolenzeile.

## Rahmen

- **Nur testen und dokumentieren.** Im Spiel nichts ändern. Fixes erst nach Rückfrage.
- **Echtes Neuling-Profil, ohne Risiko für Live-Daten.** In Studio lädt und speichert das Spiel den echten Dev-Account (`player_<UserId>` im Live-DataStore). Deshalb vor dem Test in Game Settings → Security „Enable Studio Access to API Services“ ausschalten: Dann lädt jeder Spieler leere Standarddaten, und gespeichert wird nichts (`DataStoreManager`: ohne Store sind Laden und Speichern ein No-Op). Nach dem Test wieder einschalten.
  - Grenze: Gamepässe, Gruppenrechte und Dev-Werkzeuge hängen weiter am Dev-Account. Wo das den Neuling-Eindruck verfälscht (z. B. „Owned“ im Shop, VIP-Tag), als „nicht neuling-echt“ markieren.
- **Zwei Geräte:** PC (Studio-Fenster) und Handy (Device-Simulator „Galaxy A06“, Querformat). Nach dem Handy-Test den Simulator zurücksetzen.
- **Zeit messen** ab Ladeende; Konsole nach jedem Abschnitt lesen und mit dem bekannten Ausgangszustand vergleichen (bekannte Meldungen nicht als neu zählen).

## Ablauf

1. **Join und Laden:** Ladezeit pro Schritt (LoadingClient-Log). Was ist der erste Eindruck? Welche Popups erscheinen? Für Neulinge darf das Daily-Reward-Fenster nicht von selbst aufgehen (es öffnet nur, wenn kein Tutorial läuft).
2. **Erste 60 Sekunden in der Lobby:**
   - Versteht man ohne Lesen, wohin man soll?
   - **PLAY-Schild am Easy-Aufzug:** aus Spielersicht aus drei Entfernungen (weit, mittel, direkt davor) und aus zwei Blickwinkeln prüfen. Ist es sichtbar, lesbar und nicht von Deko verdeckt?
   - Tutorial-Hinweis (Schritte `welcome`, `play`) sichtbar und verständlich? Pfeil zeigt auf den richtigen Aufzug?
   - Wie lange vom Ladeende bis zum Run-Start (Solo-Countdown soll 5 s sein)?
3. **Erster Run (Easy), nur den Hinweisen folgen:** Tutorial-Schritte `place`, `place2`, `wave`, `upgrade`, `perk`, `done`. Pro Schritt:
   - Ist klar, was zu tun ist?
   - Sitzen Pfeil und Highlight an der richtigen Stelle?
   - Sieht man beim Platzieren Bauplatz und Gegnerweg (Kamera)?
   - Startet Welle 1 erst, wenn man bereit ist (der Wochen-Mutator muss für Neulinge aus sein)?
   - Reicht das Gold? Gehen Leben verloren, bevor der erste Turm steht?
4. **Weiter bis Welle 5 oder bis zur Niederlage:** Tempo, Belohnungsmomente (Turm-Roll, Perk, Event, Boss), Verständlichkeit der HUD-Zahlen. Zeigt der Run-Ende-Bildschirm, was man bekommen hat und was als Nächstes zu tun ist?
5. **Zurück in der Lobby:** Kommt die Tutorial-Belohnung an? Was lockt zur zweiten Runde (Quests, Upgrades, Shop, Pets)? Erscheint der Favoriten-Hinweis zur richtigen Zeit?
6. **Handy (Galaxy A06):** Abschnitte 1–3 kurz wiederholen:
   - Touch-Ziele mindestens 44 px groß?
   - Nichts unter der Roblox-Topbar oder der Notch?
   - Fenster passen auf den Bildschirm?
   - Tutorial-Pfeile treffen ihr Ziel?
   - Lässt sich per Touch platzieren?

## Ergebnis

- **Ergebnis zuerst:** Einstieg in Note 0–10 und die drei größten Bremsen.
- **Funde als Tabelle:** Priorität (hoch / mittel / niedrig), was passiert, wo (Script oder Instanz), Vorschlag, Screenshot.
- **Ungeprüft:** was nicht getestet werden konnte und warum.
- **Bericht (nur lokal):** PLAY-Prüfung abhaken; neue Funde als Zeilen in die Bug-Tabelle, markiert „Neuling-Test 05.12.“. Den öffentlichen Bericht nicht anfassen.
