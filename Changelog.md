<p align="center">
  <b>Deutsch</b> · <a href="https://github.com/lSi0270/Awesome-Theme-Collection/blob/main/Changelog_en.md"><b>English</b></a>
</p>

# Änderungen

## v2.0.0

Grundlegende Änderung der Render-Achitektur:

Mit diesem Release ist es gelungen, nicht nur eine **massive Beschleunigung des Dashboard-Aufbaus** zu realisieren, sondern auch die **visuelle Qualität der Darstellung** stark zu verbessern, **ohne Abstriche beim Design** machen zu müssen.

Dieses Release kommt mit einem eigenen Frontend-Patch, der es ermöglicht, ganz ohne UIX auszukommen und trotzdem das gesamte Design-Konzept zu erhalten.

Alternativ kann UIX auch weiterhin für das Theme-Design genutzt werden, wenn der Patch deaktiviert wird in den Integrationseinstellungen (nicht empfehlenswert, da es den Verlust der größten Performancegewinne und der visuellen Qualität bedeutet).

Wenn der Patch aktiv ist, kann UIX auch weiterhin dazu genutzt werden, individuelle Anpassungen bei einzelnen Karten vorzunehmen. Beides funktioniert auch zusammen.

Hier nun die Verbesserungen im Einzelnen:

**Performance – nahezu native Geschwindigkeit**
- Deutlich reduzierte Renderzeiten.
- 56,8 % weniger durchschnittliche Renderzeit gegenüber ATC v1.5 mit UIX (im normalisierten Benchmark).
- Im Benchmark durchschnittlich nur 13,42 % zusätzliche Renderzeit gegenüber HA-Native.
- Spürbar flüssigere Bedienung, insbesondere auf älteren Mobilgeräten.

**Visuelle Qualität – korrektes Design ab dem ersten Rendering**
- Kein störendes Aufblitzen.
- Keine sichtbaren nachträglichen Änderungen von Farben, Schriften und Icongrößen.
- Ruhigerer Dashboard-Aufbau und flüssigere Dashboard-Wechsel.
- Vollständiger Erhalt der bisherigen Theme-Designs.

Und besonders wichtig: Das wurde nicht durch eine Reduzierung der grafischen Effekte erreicht, sondern durch eine grundlegend neue Renderarchitektur.

**Das Design bleibt. Die Wartezeit verschwindet.**

Ursprünglich war nur eine Optimierung des UIX-Rendering geplant, was aber nicht den gewünschten Erfolg brachte. Diese Optimierungen sind aber für das UIX-Rendering enthalten, weshalb auch die Benchmarks der v2.0 im UIX-Modus besser ausfallen.

Das alles wurde mit einem eigens entwickelten Benchmark in Zahlen belegt:

<p align="center">
  <img src="https://raw.githubusercontent.com/lSi0270/Awesome-Theme-Collection/main/screenshots/ATC-v2.0-Render-Benchmark-DE.png" alt="ATC-v2.0-Render-Benchmark-DE.png" width="96%" />
</p>

*Messgrundlage: 4 Geräte, 8 Benchmark-Profile, 1.280 reguläre Einzelmessungen vor der Bereinigung; HA-Native = 100 %.*

**Nach der Erstinstallation von Version 2.0 oder dem Update von einer älteren Version auf v2.0 ist ein Neustart erforderlich. Anschließend ist ein "Browser-Refresh" und in der Companion-App ein "Frontend-Cache zurücksetzen" notwendig!**

## v1.5.0

Neue Funktionen und Bugfixes:

- **neu** als **Zusatzfunktion: Schriftarten verwalten** ist es möglich eigene Schriftarten für die Nutzung im Theme hinzuzufügen oder auch wieder zu löschen (**Unterstützte Schriftformate: WOFF2, WOFF, TTF und OTF**).
  Die hinzugefügten Schriftarten können dann in einigen Bereichen genutzt werden (Standard: Theme-Standard)

- **neu** ist der Bereich "**Schrift - Arten**" in beiden Theme-Bereichen getrennt. Hier kann die **Primärtext-Schriftart** (Namen, Beschriftungen, Statustexte usw.) und die **Überschriften-Schriftart** eingestellt werden.
  Eine andere Schriftart kann nur gewählt werden, wenn vorher über die Zusatzfunktion: "Schriftarten verwalten" eine neue Schriftart hinzugefügt wurde.

- **neu** im Bereich **Seitenleiste** kann jetzt auch eine **eigene Schriftart** eingestellt werden (unabhängig von den Einstellungen unter "Schrift - Arten").
  Eine andere Schriftart kann nur gewählt werden, wenn vorher über die Zusatzfunktion: "Schriftarten verwalten" eine neue Schriftart hinzugefügt wurde.
  
- **neu** im Bereich **Kopfleiste** kann jetzt auch eine **eigene Schriftart** eingestellt werden (unabhängig von den Einstellungen unter "Schrift - Arten").
  Eine andere Schriftart kann nur gewählt werden, wenn vorher über die Zusatzfunktion: "Schriftarten verwalten" eine neue Schriftart hinzugefügt wurde.

- **neu** als **Zusatzfunktion: Hintergründe verwalten** ist es möglich eigene Hintergründe für die Nutzung im Theme hinzuzufügen oder auch wieder zu löschen (**Unterstützte Bildformate: JPEG, PNG, WebP, GIF, BMP und AVIF**).
  Ein manuelles Kopieren von eigenen Hintergründen ist damit nicht mehr nötig. Die Hintergründe die mit der Integration ausgeliefert werden können hier nicht gelöscht werden.

- Bugfix: manche Dialoge konnten unbeabsichtigt transparent werden.

## v1.4.1

Reines Bugfix-Release:

- die aktivierte Zusatzfunktion "HA-Entitäten-Namen" konnte erhebliche Performanceprobleme verursachen, insbesondere auf größeren Installationen durch unnötige Aktualisierungen.
  Ein besonderer Dank geht an "poolebd" für die Analyse und Melden dieses Problems auf GitHub und auch einer passenden Lösung dazu !
  
- Fehler bei der Darstellung des bubble-card-separators auf Firefox Browsern behoben
 
## v1.4.0

Einige inhaltliche Veränderungen und zusätzliche Möglichkeiten:

- die 4 Flat-Themes entfallen, da jetzt das Karten-Design über die Integrations-Einstellungen festgelegt werden kann (unter anderem auch das FLAT-Design).

- die Auswahl-Bereiche in den Theme-Bereichen entfallen ebenfalls, da jetzt die Auswahl im Hauptmenü für alle verbliebenen Themes erfolgt

- **neu** im Bereich "Karten" unter Awesome-Metal-Themes und Awesome-Leather-Themes kann jetzt das Karten-Design bestimmt werden. Neben den beiden auch vorher schon möglichen Designs (Standard und Flat) 
  sind jetzt noch **6 neue Karten-Designs** möglich: Soft 3D, Standard-Invers, Diagonal, Diagonal-Invers, Radial, Radial-Invers .. probiert die neuen Designs gern mal aus.

- **neu** als **Zusatzfunktion: Design-Modus-Steuerung** ist es jetzt per Automation möglich den Hell- oder Dunkel-Modus zu steuern vom Theme oder auch optional ein anderes Theme einzustellen per Automation (z.B. bei Sonnenaufgang in den Hell-Modus zu wechseln und bei Sonnenuntergang wieder zum Dunkel-Modus)
   Es wird eine Aktion dafür hinterlegt: Als Aktion "Awesome Theme Collection: Design-Modus und Theme einstellen" auswählen und entsprechend konfigurieren. Die Funktion kann in den Integrations-Einstellungen auch deaktiviert werden. Voreingestellt ist diese Funktion aktiviert.
 
- **neu** als **Zusatzfunktion: HA-Entitäten-Namen** ist es möglich die Namensgebung von Home Assistant wieder optional auf das Verhalten vor HA 2026.11.0 anzupassen. Die Funktion kann in den Integrations-Einstellungen auch deaktiviert werden. Voreingestellt ist diese Funktion aktiviert und nach dem alten Namensschema vor HA 2026.11.0.
  
- "Icons mit Leuchtschein" funktioniert jetzt auch mit Bubble-Cards und Mushroom-Cards wie es soll 

## v1.3.0

Weitere neue persönliche Einstellmöglichkeiten sind dazu gekommen:

- Im Bereich "Abschnitte" kann ein Bild- und Farbhintergrund (Linear-Gradient) für die Abschnitte festgelegt werden. Getrennt für den Dunkel- und Hell-Modus.
   Der Schalter "Hintergrund immer aktiv" bewirkt, dass immer ein Hintergrund hinter jeden Abschnitt gelegt wird, auch wenn in den Einstellungen des Abschnitts kein Hintergrund ausgewählt ist.
   
 - Im neuen Bereich "Karten" wird jetzt der global geltende Karten-Radius eingestellt (alle HA-Karten, Bubble-Karten, Mushroom-Karten und sonstige Custom-Karten). Außerdem gibt es einen neuen Schalter "Bedienelemente mit Kartenhintergrund" der wie der Name schon sagt den Kartenhintergrund auch hinter die Bedienelemente legt (z.B. Cover-Controls, Bubble-Sub-Buttons, Mushroom-Control-Buttons)
 
- Im neuen Bereich "Seitenleiste" (Sidebar) können folgende Einstellungen gemacht werden. 
   1. Eigenen Titel im Kopf festlegen (anstatt "Home Assistant"). 
   2. Die Schriftgröße für die Einträge (nicht ausgewählt/ausgewählt getrennt).
   3. Die Textfarbe für die Einträge (nicht ausgewählt/ausgewählt getrennt) jeweils für Dunkel- und Hell-Modus.
   4. Einen Bild- und Farb-Hintergrund (Linear-Gradient) für die Seitenleiste jeweils für Dunkel- und Hell-Modus.
   
- Im neuen Bereich "Kopfleiste" (Header-Toolbar) können folgende Einstellungen gemacht werden. 
   1. Die Schriftgröße für die Einträge (nicht ausgewählt/ausgewählt getrennt).
   2. Die Textfarbe für die Einträge (nicht ausgewählt/ausgewählt getrennt) jeweils für Dunkel- und Hell-Modus.
   3. Einen Bild- und Farb-Hintergrund (Linear-Gradient) für die Kopfleiste jeweils für Dunkel- und Hell-Modus.

- die ausgewählten Seitenleiste-Hintergründe werden automatisch auch für die Benachrichtigungen-Seite benutzt

- Im Bereich Icons gibt es einen neuen Schalter "Icons mit Leuchtschein" der bewirkt, dass Icons mit Status "An" einen Leuchtschein in Zustandsfarbe bekommen z.B. eingeschaltete Lampen, Steckdosen, Schalter usw.

## v1.2.0

Die persönlichen Einstellmöglichkeiten wurden nochmal deutlich erweitert:

- es können die Standard-Schriftgrößen verändert werden (font-size-xs, font-size-s, font-size-m, font-size-l, font-size-xl, font-size-2xl, font-size-3xl, font-size-4xl, font-size-5xl),
  überall wo diese Standards verwendet werden wird die Schriftgröße angepasst. Wenn die Schriftgröße zu groß gewählt wurde für den Verwendungszweck kann es zu Darstellungsproblemen kommen.

- es können die Standard-Schriftfarben verändert werden (Primär-Text-Farbe, Sekundär-Text-Farbe, Deaktiviert-Text-Farbe, Überschriften-Text-Farbe)
   diese Standard-Farben werden z.B. bei Bezeichnungen (Primär-Text-Farbe) oder für Statusmeldungen (Sekundär-Text-Farbe) verwendet. Die Überschriftenfarbe z.B. für Abschnittsüberschriften.
   
- es kann die Icon-Größe und die Icon-Farbe (wenn aus/deaktiviert) für Dunkel- und Hell-Modus angepasst werden.
  Die Icon-Größe wird überall genutzt wo der Standard-Icon (ha-icon) genutzt wird z.B. bei Kachel-Karten, Seitenleiste, Kopfleiste, Formulare. Der einstellbare Bereich liegt zwischen 16 - 36px (Standard: 24px).
  
- die Mushroom-Karten und Bubble-Karten übernehmen jetzt auch die Schriftgrößen und Schriftart des Standards für die HA-Karten.

- für die Seitenleiste wurde die Schriftgröße für die Bezeichnungen jetzt von font-size-m auf font-size-l geändert (besser lesbar), auch die Schriftgröße für die Meldungsanzahl (Badge) wurde vergrößert

- es können die Primär- und Akzentfarbe angepasst werden (jeweils für Dunkel- und Hell-Modus)

- es kann der Karten-Radius zwischen 0 - 28px (Standard: 10px) eingestellt werden. Das betrifft alle HA-Karten, Bubble-Karten, Mushroom-Karten und sonstige Custom-Karten die sich im Design anpassen lassen.
  Gleichzeitig passen sich auch die Bedienelemente (Sub-Buttons usw.) an den gewählten Radius automatisch an.

- bei der Deinstallation der Integration werden jetzt alle Dateien tatsächlich entfernt

- Die Awesome-Theme-Collection ist jetzt auch im HACS-/Marketplace-Katalog zu finden
 
## v1.1.0

- es sind jetzt andere (auch eigene) Bildhintergründe möglich (einstellbar über die Integrations-Einstellungen) getrennt für die Metall- und Leder-Themes,
  getrennt für Dashboard und Popups (HA-Dialoge, Bubble-Card-Popups) jeweils für "Hell" und "Dunkel"-Modus. 
  (eigene Bilder nach /config/www/wallpaper/ kopieren) Ich habe bereits ein paar zusätzliche Hintergründe zur Auswahl hinzugefügt (Passend mit _dark und _light gekennzeichnet).

- ausserdem sind mehrstufige Farbverläufe möglich als Hintergrund, getrennt für Dashboard und Popups (HA-Dialoge, Bubble-Card-Popups) jeweils für "Hell" und "Dunkel"-Modus. 
  Der Bildhintergrund kann zusätzlich dazu erhalten bleiben, wenn im Farbverlauf eine Alphawert kleiner 1 gesetzt ist oder ein optional auswählbarer transparenter Hintergrund gewählt wurde.

- zusätzlich kann jeweils ein ganzer Bereich an Themes deaktiviert werden (Metall- und Leder-Themes), die aber nur aus dem öffentlichen Bereich entfernt werden und jederzeit wieder reaktiviert werden können

- neu ist auch ein zusätzlicher Bereich in dem die Abschnittsabstände und Rahmenfarbe für Abschnitte in beiden Theme-Bereichen getrennt einstellbar ist

- es sind noch mehr System-Dialoge mit dem Theme-Styling versehen

## v1.0.5

- setzt einen dezenten Rand für Abschnitte wenn Hintergrund gesetzt

- state-active-color (light) korrigiert

## v1.0.4

- Auswahlmöglichkeit der Themes in den Integrations-Einstellungen

- keine Fehlermeldungen mehr im Log nach Neustart

- "Designs neu laden" wird jetzt automatisch ausgeführt nach Installation/Deinstallation

## v1.0.3

- Neuer Metallhintergrund

- Screenshots aktualisiert

## v1.0.2

- mehr Farben korrigiert, Transparenzwerte teilweise angepasst, mehr Dialoge mit Dashboard-Hintergrund

## v1.0.1

- Einige Farben korrigiert für HA-Karten, Bubble-Karten, Mushroom-Karten

## v1.0.0

- Erstes Release (8 UIX-Themes mit Light & Dark Sektion)



# Changes

## v2.0.0

Fundamental change to the rendering architecture:

With this release, we have not only achieved a **massive improvement in dashboard rendering speed** but also significantly **improved the visual quality** of the rendering without compromising the design.

This release comes with its own frontend patch, which makes it possible to run entirely without UIX while retaining the complete design concept.

Alternatively, UIX can still be used for theme styling by disabling the patch in the integration settings (not recommended, as it results in a loss of the greatest performance gains and visual quality).

When the patch is active, UIX can still be used to customize individual cards. Both can work together.

Here are the improvements in detail:

**Performance – near-native speed**
- Significantly reduced rendering times.
- 56.8% reduction in average rendering time compared to ATC v1.5 with UIX (in the normalized benchmark).
- In the benchmark, only 13.42% additional rendering time on average compared to HA-Native.
- Noticeably smoother operation, especially on older mobile devices.

**Visual quality – correct design from the very first render**
- No distracting flashes.
- No visible subsequent changes to colors, fonts or icon sizes.
- Smoother dashboard rendering and transitions between dashboards.
- Full preservation of the existing theme designs.

Most importantly, we achieved this not by reducing graphical effects, but through a fundamentally new rendering architecture.

**The design stays. The wait disappears.**

Originally, the plan was simply to optimize UIX rendering, but that did not yield the desired results. However, these optimizations are included for UIX rendering, which is why the v2.0 benchmarks perform better in UIX mode.

All of this is backed up by measurements from a specially developed benchmark:

<p align="center">
  <img src="https://raw.githubusercontent.com/lSi0270/Awesome-Theme-Collection/main/screenshots/ATC-v2.0-Render-Benchmark-EN.png" alt="ATC-v2.0-Render-Benchmark-EN.png" width="96%" />
</p>

*Benchmark basis: 4 devices, 8 benchmark profiles, 1,280 regular individual measurements before trimming; HA-Native = 100%.*

## v1.5.0

New features and bug fixes:

- **New** as an **additional feature: Manage fonts**, you can now add or remove custom fonts for use in the theme (**Supported font formats: WOFF2, WOFF, TTF, and OTF**).
The added fonts can then be used in certain areas (default: theme default)

- **New**: The "**Font families**" section is now separated in both theme areas. Here, you can set the **primary text font** (names, labels, status texts, etc.) and the **heading font**.
You can only select a different font if you have previously added a new font using the additional feature: "Manage fonts."

- **New**: In the **Sidebar** section, you can now also set a **custom font** (independent of the settings under "Font families").
You can only select a different font if you have first added a new font using the additional feature: "Manage fonts."

- **New**: In the **Header** section, you can now set a **custom font** (independent of the settings under "Font families").
You can only select a different font if you have first added a new font using the additional feature: "Manage fonts."

- **New** as an **additional feature: Manage backgrounds**, you can add or delete custom backgrounds for use in the theme (**Supported image formats: JPEG, PNG, WebP, GIF, BMP, and AVIF**).
This eliminates the need to manually copy your own backgrounds. The backgrounds included with the integration cannot be deleted here.

- Bug fix: Some dialogs could unintentionally become transparent.

## v1.4.1

Pure bug fix release:

- The enabled "HA Entity Names" feature could cause significant performance issues, particularly on larger installations, due to unnecessary refreshes.
Special thanks to “poolebd” for analyzing and reporting this issue on GitHub, as well as for providing a suitable solution!

- Fixed an issue with the display of the bubble-card separator in Firefox browsers

## v1.4.0

Some content changes and additional features:

- The 4 flat themes have been removed, as the card design can now be set via the integration settings (including the FLAT design).

- The selection options in the theme sections have also been removed, as the selection for all remaining themes is now made in the main menu

- **New** In the "Cards" section under Awesome Metal Themes and Awesome Leather Themes, you can now choose the card design. In addition to the two designs that were already available (Standard and Flat),
there are now **6 new card designs**: Soft 3D, Standard Inverse, Diagonal, Diagonal Inverse, Radial, Radial Inverse... feel free to try out the new designs.

- **New** as an **additional feature: Design Mode Control**, it is now possible to use automation to switch between light and dark mode for a theme (which isn’t possible with the theme’s built-in features) or, optionally, to set a different theme via automation (e.g., switching to light mode at sunrise and back to dark mode at sunset).
An action is provided for this: Select the action “Awesome Theme Collection: Set Design Mode and Theme” and configure it accordingly. The feature can also be disabled in the integration settings. This feature is enabled by default

- **New** as an **additional feature: HA Entity Names**, it is now possible to optionally revert Home Assistant’s naming conventions to the behavior prior to HA 2026.11.0. This feature can also be disabled in the integration settings. This feature is enabled by default

- "Icons with a glow" now works as intended with Bubble Cards and Mushroom Cards

## v1.3.0

Further new customisation options have been added:

- In the ‘Sections’ section, you can set an image or color background (linear gradient) for the sections. Separately for dark and light mode.
The ‘Background always active’ toggle ensures that a background is always applied behind each section, even if no background is selected in the section’s settings.

- In the new ‘Cards’ section, you can now set the global card radius (for all HA cards, bubble cards, mushroom cards and other custom cards). There is also a new toggle, ‘Controls with card background’, which, as the name suggests, places the card background behind the controls as well (e.g. cover controls, bubble sub-buttons, mushroom control buttons).

- The following settings can be configured in the new ‘Sidebar’ section.
1. Set your own title in the header (instead of ‘Home Assistant’).
2. Set the font size for the entries (separately for unselected and selected items).
3. The text color for the entries (separately for unselected and selected items) for both dark and light modes.
4. An image or color background (linear gradient) for the sidebar for both dark and light modes.

- The following settings can be configured in the new ‘Header’ section (Header Toolbar).
1. The font size for the items (separately for unselected and selected items).
2. The text color for the items (separately for unselected and selected items), for both dark and light modes.
3. An image and color background (linear gradient) for the header, separately for dark and light modes.

- the selected sidebar backgrounds are automatically used on the notifications page as well

- In the ‘Icons’ section, there is a new toggle ‘Icons with glow’, which causes icons with the ‘On’ status to display a glow in their status color, e.g. switched-on lamps, sockets, switches, etc.

## v1.2.0

The range of personalisation options has been significantly expanded once again:

- the default font sizes can be changed (font-size-xs, font-size-s, font-size-m, font-size-l, font-size-xl, font-size-2xl, font-size-3xl, font-size-4xl, font-size-5xl),
  and the font size will be adjusted wherever these defaults are used. If the font size selected is too large for the intended purpose, this may lead to display issues.

- The standard font colors can be changed (primary-text-color, secondary-text-color, disabled-text-color, heading-text-color)
  These default colors are used, for example, for labels (primary text color) or status messages (secondary text color). The heading color is used, for example, for section headings.

- The icon size and icon color (if disabled) can be adjusted for dark and light modes.
  The icon size is used wherever the standard icon (ha-icon) is displayed, e.g. on tile cards, in the sidebar, header bar and forms. The adjustable range is between 16 and 36px (default: 24px).

- Mushroom cards and bubble cards now also adopt the font sizes and font style of the standard HA cards.

- For the sidebar, the font size for the labels has now been changed from `font-size-m` to `font-size-l` (for better readability), and the font size for the message count (badge) has also been increased.

- The primary and accent colors can be customised (for dark and light mode respectively)

- The card radius can be set between 0 and 28px (default: 10px). This applies to all ha cards, bubble cards, mushroom cards and other custom cards whose design can be customised.
  At the same time, the controls (sub-buttons, etc.) automatically adjust to the selected radius.

- When the integration is uninstalled, all files are now actually removed

- The Awesome Theme Collection can now also be found in the HACS-/Marketplace catalogue

## v1.1.0

- Different image backgrounds (including your own) are now available (configurable via the integration settings), separately for the metal and leather themes,
  separately for the dashboard and pop-ups (HA dialogues, bubble card pop-ups), for both ‘Light’ and ‘Dark’ modes. 
  (copy your own images to /config/www/wallpaper/) I’ve already added a few extra backgrounds to the selection (labelled _dark and _light as appropriate).

- Multi-level color gradients are also available as backgrounds, separately for the dashboard and pop-ups (HA dialogs, bubble card pop-ups), for both ‘Light’ and ‘Dark’ modes. 
  The image background can also be retained if an alpha value of less than 1 is set in the color gradient or if an optional transparent background has been selected.

- In addition, an entire set of themes can be deactivated (Metal and Leather themes); however, these are only removed from the public area and can be reactivated at any time

- Another new feature is an additional section where the spacing between sections and the border color for sections can be set separately in both theme areas

- Even more system dialog boxes now feature theme styling

## v1.0.5

- adds a subtle border to sections when a background is set

- state-active-color (light) corrected

## v1.0.4

- Theme selection in the integration settings

- no more error messages in the log after a restart

- "reload designs" is now carried out automatically after installation/uninstallation

## v1.0.3

- new metal background

- screenshots updated

## v1.0.2

- more colors fixes, transparency values partially adjusted, more dialog boxes with a dashboard background

## v1.0.1

- some color fixes for HA-Cards, Bubble-Cards, Mushroom-Cards

## v1.0.0

- first release (8 UIX-Themes with Light & Dark Section)
