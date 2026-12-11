# UI theme C ("Dunkel & krass") in Roguelike Tower Defense

Target look: report/ui-vorlagen.html#c. Near-black surfaces, thin bronze window
border, saturated buttons with black border and heavy italic outlined text,
window titles as purple ribbons, illustrated icons with thick black outline.

Lever: the game already has one style kit. `ReplicatedStorage.Game.HudStyle`
(palette, plate/button build), `UITheme` (windows), `HudSkin` (path list,
baked into `StarterGui.GameUI`, re-applied at runtime by `HudSkinClient`).
Runtime-built content (hotbar, cards, rows) calls the same kit functions, so a
palette change reaches it without touching each client.

Backup before step 1: `ServerStorage.UIBackup_2026-12-06` (GameUI, HudStyle,
UITheme as they were). Undo in Studio also works (one ChangeHistory recording
per bake).

## [x] 1. Palette and surfaces
Done 2026-12-06: HudStyle/UITheme tokens, UpgradeClient COL_CARD, bake +
recolour of 128 baked old-palette values. Verified in play (lobby, Pets,
Upgrades, Play window, run HUD), no new console errors. Left: a few runtime
colours hard-coded in clients (TowerClient, PremiumShopClient, QuestsClient,
LobbyClient outline 14,16,34; LobbyHud/Growth buttons keep their cartoon
gradients).

*Goal*: C colors and flat surfaces everywhere the kit reaches.
*Files*: HudStyle (Palette, PLATE_*, RADIUS, glow band, gloss), UITheme
(Colors, PANEL_*), bake into StarterGui.GameUI (HudSkin.Apply, ApplyBasePanel
per window keeping each window's header colour).
*Acceptance*: play test lobby + run: plates near-black without glow band,
windows near-black with bronze border, buttons saturated with black border;
console shows no new errors; `[HudSkinClient] ready` without missing paths
beyond the known ones.
*Depends*: none
*Size*: S-M

## [x] 2. Button and heading type
Done 2026-12-06: HudStyle.BUTTON_FONT (Montserrat Heavy Italic) on HudStyle.Button,
titles; perk/curse chevron U+25BE -> U+25BC (TowerClientShop + baked text).
Pass 2: PLAY button (LobbyHudClient + HudSkin), ConfirmDialog/PrestigeConfirmPanel
buttons via HudSkin, Growth rail labels, Upgrade buy button.
Four-step scale done 2026-12-06 (backup `ServerStorage.UIBackup_2026-12-06_text`; LobbyClient
and InventoryClient as before in `UIBackup_2026-12-06_hud`): HudStyle.TEXT_SIZES {13,16,22,30};
TextSizeToken rounds sizes < 20 UP (no shrinking small text, see UITheme.ApplyFont) and snaps
>= 20 to the nearest step (titles 24 -> 22, PLAY 32 -> 30); CAPTION_MIN_SIZE 14 -> 16.
UITheme.FloorTextSize became SnapTextToScale (floor + snap), run by ApplyFont and by
HudSkinClient on every added text. Late setters fixed at the source: LobbyClient Endless/Mutator
toggles 16/16, InventoryClient empty hints 22 (+16 rich line), GameClient run summary 22/16
(subline 16 on purpose, rounding 18 up would match the title), LobbyHudClient chip 16/22 and open
panel caption rows 16 tall, EggShopClient odds line 13 (RBX-0272: must not be cut; 215 px text
in a 208 px row at 16). Baked GameUI: 10 sizes -> 4 (13:79 16:150 22:59 30:6); runtime 4.
Measured TextBounds against box (TextFits proved useless: true even at 60 pt in a 28 px box),
truncating labels with truncation off: PC + Galaxy A06, lobby, all windows, run HUD: no new
overflow besides the egg odds. Known, pre-existing: two dev panel buttons, the "No potions yet"
hint squeezed into a grid cell.

*Goal*: heavy italic outlined button text, Fredoka headings, four text sizes
(13/16/22/30).
*Files*: HudStyle.NumberText/Button, TEXT_SIZES, UITheme.ApplyFont.
*Acceptance*: italic face actually renders (screenshot), no text overflow in
StatMenu, Shop, Upgrade panel at 0.8 UI scale.
*Depends*: 1
*Size*: S-M

## [x] 3. Window title ribbon
Done 2026-12-06: tilted ribbon (no asset) on 16 baked windows (PlayWindow joined
in pass 2, its old plate body removed) plus the runtime Daily/Invite/Codes
windows (GrowthClient.styleWindow -> ApplyBasePanel). Refits on title change.

## Pass 2 leftovers and measurements (2026-12-06)
Old outline/background (14,16,34) replaced in TowerClient, PremiumShopClient,
QuestsClient, LobbyClient; MapPreview card bronze, radius 8. Before/after
numbers and screenshots: report/ui-vorlagen.html#vgl. Option not taken (earlier
deliberate choice): solid-button border pure black instead of outlineOf(accent).

## [~] 4. HUD layout (same in A/B/C)
Done 2026-12-06 (backup `ServerStorage.UIBackup_2026-12-06_hud`): GameClient pass 3 puts
lives | wave | enemies-left as pills at the top centre (enemies slot always reserved, so nothing
jumps per wave), perks/curses/mutator/auto start as a chip row below (44 tall on touch), strips
open under the chips, enemy health bar and banner below the block; old ClusterPlate + dividers
removed from GameUI (712 -> 707 elements). TutorialClient places its panel under the lower of
WeeklyMutatorPanel/TopContainer. Lobby weekly mutator (LobbyHudClient): one-line chip
"Weekly: name · 3d 4h", hover (mouse) or tap opens the old 294x76 panel with the effect; HudSkin
name size 14, collapsed layout baked; UILayers lobby stack still hides it under windows.
Verified: PC run + lobby, Galaxy A06 simulation (lobby; run HUD via a client-local InLobby=false),
Auto Start toggle, console clean. Not verified: tutorial arrows (needs a fresh tutorial state).
Open, user decision "später testen": left rail collapsing to one Menu button in a run.

*Goal*: status pills top centre, perk/curse/mutator chips below, left rail
collapses to one Menu button in a run, End Run small and red, right column
Start Wave / speed / pause.
*Files*: GameUI layout (TopContainer, TopRight, LeftRail, WaveRail), GameClient,
UIScaleController, TouchTargets.
*Acceptance*: PC and phone emulation (Galaxy A06): nothing overlaps, touch
targets >= 44 px, tutorial arrows still point at the right things.
*Depends*: 1
*Size*: L

## [x] 5. Lobby menu tiles
Done 2026-12-06, changed by the user: tiles stay stacked in one column (no 2x2
grid). HudStyle.IconButton is now the template-C tile (dark, tinted 0.35 with
its station colour, 2 px border in that colour, radius 10, hover restores the
accent); rail labels in BUTTON_FONT at the 13 pt floor with full tile width.
Top-right row (MoreFlyout) neutral: IconButton(entry, P.Bronze, 0). No key
badges: the game has no I/S/U/P hotkeys and S is the walk key. Daily/Invite/
Codes keep their station colours. Verified in lobby and run (2-col run rail
unchanged); phone/compact layout not re-tested (layout code untouched).

*Goal (original)*: Inventory/Shop/Upgrades/Pets as a 2-column grid of coloured tiles with
key badges; Daily/Invite/Codes right column in one style.
*Files*: LeftRail (lobby state), LobbyHudClient, GrowthClient.
*Acceptance*: lobby screenshot matches template C layout; badges still update.
*Depends*: 1
*Size*: M

## Template comparison pass (2026-12-06, afternoon)
Backup `ServerStorage.UIBackup_2026-12-06_cmp` (HudStyle, HudSkin, UITheme, LobbyHudClient,
GrowthClient, LobbyGuideClient, TowerClientShop, GameClient, UIScaleController, TowerClient,
UpgradeClient, GameUI; LocalScripts cloned disabled). Two bakes, one ChangeHistory recording each.
- HudStyle.outlineOf returns pure black (the earlier deliberate "near black + 20 % accent" is
  reverted on the template's terms); new HudStyle.CLOSE_CORNER = 17 for round window close X
  (HudSkin close pass, LobbyHudClient, GrowthClient.styleWindow).
- Bronze strokes on lobby currency pills, XP bar, status pills, gold, DPS, towers, Auto Start,
  Perks chip, Pause (HudSkin, LobbyHudClient, TowerClientShop, GameClient COLOR_PAUSE_IDLE);
  curses stay red. XP fill P.Good. LobbyGuideClient hint grey, "Walk into a teleporter or press PLAY".
- Hotbar: TowerBar plate removed, empty slots bronze (TowerClient), selected stays gold.
- Roll buttons: dark secondary (black stroke), grey when gold is short (refreshRollPrices);
  ShopPanel plate removed (no longer an ApplyBasePanel window).
- Right column: Start Wave on top, Pause/End Run row docked at the bottom (GameClient
  layoutTopHud reads the `WaveDockBottom` attribute that UIScaleController sets on compact touch);
  disabled Start Wave P.BaseLight. UpgradeClient: selected game speed gold (COL_SELECTED).
Verified PC + Galaxy A06 (lobby, run HUD via local InLobby=false, Upgrades), console clean.
Kept on purpose: station colours (Daily/Invite/Codes, tiles, window ribbons, active tabs),
two chips over the hotbar, game speed in Upgrades instead of the HUD.
Report: report/ui-vorlagen.html#vgl, section "Abgleich mit Vorlage C".

## Station colours to template C (2026-12-06, evening, user decision)
Backup `ServerStorage.UIBackup_2026-12-06_station` (UITheme, HudSkin, GrowthClient,
InventoryClient, UpgradeClient, PremiumShopClient, GameUI). One bake ("UI theme C: purple
ribbons, gold tabs"): ApplyBasePanel re-run on the 16 ribboned windows, HudSkin.Apply.
- UITheme: RIBBON_FROM/TO (210,60,255 -> 122,43,255); ribbon body white, gradient carries the
  colour; `accent` now only tints the fallback gradient of layout/AutomaticSize panels.
  PanelTone attribute removed (writer, both readers, baked values cleared).
- Tabs gold: InventoryClient TAB_ON, HudSkin inventory tab bake, UpgradeClient (COL_SELECTED),
  PremiumShopClient selectTab.
- GrowthClient: Daily rail button P.Gold (DAILY_BUTTON_COLOR), Invite and Codes dark secondary
  (railButton `secondary`), PlayWindow Btn_InviteFriends secondary. DAILY_COLOR/CODES_COLOR stay
  for the world stations and the code box stroke.
Verified PC (lobby, Daily, Inventory, Upgrades, Shop) and Galaxy A06 (lobby + Daily), console clean.
Not clicked: PLAY window (countdown), confirm dialogs; their ribbons checked by property.
Seen in passing: InventoryWindow and PremiumShopWindow carry saved drag positions (UserPlaced)
at the right edge, partly off-screen; not caused by this pass.
REGRESSION (found in the step-by-step comparison): TowerClientUpgradePanel line ~415 sets
upRibbon.BackgroundColor3 = rarity colour; with the purple gradient that multiplies
(Legendary -> red 197,42,40..114,30,40, Common -> purple).
FIXED 2026-12-06 (user: "Lila plus Badge"), backup `ServerStorage.UIBackup_2026-12-06_badge`:
the ribbon override and the unused `upRibbon` local are gone; a RarityBadge TextLabel (13 pt,
2 px border in the rarity colour, fill = Mix(22,22,30 -> rarity, 0.28), radius Small) is built once
in a do-block (chunk at the 200-local limit) as a panel child at the right end of the first stats
line, outside Content's UIListLayout, and updated in refreshUpgradePanel. Verified: compiles,
badge built at start, all four rarities fit without covering "Level: 10 / 10". Not verified
with a real placed tower (needs a real run). Console during both test starts showed
"Infinite yield possible on PlayerGui:WaitForChild("GameUI")" from 13 client scripts (slow
character spawn, step 1 took 4-6 s); not seen in the earlier runs today, not from the changed
module (it runs only after GameUI exists).

## Step-by-step comparison (2026-12-06, evening)
28 points in report/ui-vorlagen.html#vgl ("Vorlage C Schritt für Schritt"). Open beyond the
regression: grade colour scale differs (StatConfig.Tiers vs template S/A/B/C/D/E/F), status pills
label-first and heart is a red square frame, chips without icons and curses text white, no gold
toast after a wave, Roll text "(20 Gold)" instead of dice + coin price, two chips over the hotbar,
no type emblem in slots, no speed/pause icon in the right column, tower window narrow without
portrait/level bar/stat preview/"need gold", Pick Up + Delete instead of Sell, icon set.

## [ ] 6. Icon set
*Goal*: replace the 81 emojis with one illustrated icon set (thick black
outline), ids in IconAssets.
*Files*: icon PNGs (from the template SVGs), IconAssets, HudSkin, clients that
set emoji text.
*Acceptance*: no emoji left in fixed labels; icons readable at 24 px.
Uploading images to Roblox creates assets: ask before uploading.
*Depends*: 1
*Size*: L
