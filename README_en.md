<p align="center">
  <b>English</b> · <a href="https://github.com/lSi0270/Awesome-Theme-Collection/blob/main/README.md"><b>Deutsch</b></a>
</p>

# Awesome Theme Collection

This is a collection of 4 themes featuring 8 different card designs and matching backgrounds for Home Assistant. The themes style (almost) all standard HA cards, custom cards, bubble cards and mushroom cards with a consistent look.

In addition, all pages (settings, profiles, etc.), dialogue boxes, bubble card pop-ups, sections, the sidebar and the header toolbar will be given an image background.

Starting with version 2.0, a dedicated front-end patch is included that allows rendering to take place entirely without UIX. This results in **a massive improvement in rendering speed and visual quality**.

The themes use the same color scheme but differ in terms of card styling—with or without shadows—and the choice of background.

In addition, you can make many further adjustments in the integration settings to customize the themes even more to your personal taste.

[Installation](#installation-instructions) · [Settings](#settings) · [Changes](#changes)

## Included Themes

- Awesome-Metal-Shadows-UIX

<p align="center">
  <img src="https://raw.githubusercontent.com/lSi0270/Awesome-Theme-Collection/main/screenshots/Awesome-Metal-Shadows-UIX_dark.jpg" alt="Awesome-Metal-Shadows-UIX_dark" width="45%" />
  <img src="https://raw.githubusercontent.com/lSi0270/Awesome-Theme-Collection/main/screenshots/Awesome-Metal-Shadows-UIX_light.jpg" alt="Awesome-Metal-Shadows-UIX_light" width="45%" />
</p>

- Awesome-Metal-UIX

<p align="center">
  <img src="https://raw.githubusercontent.com/lSi0270/Awesome-Theme-Collection/main/screenshots/Awesome-Metal-UIX_dark.jpg" alt="Awesome-Metal-UIX_dark" width="45%" />
  <img src="https://raw.githubusercontent.com/lSi0270/Awesome-Theme-Collection/main/screenshots/Awesome-Metal-UIX_light.jpg" alt="Awesome-Metal-UIX_light" width="45%" />
</p>

- Awesome-Leather-Shadows-UIX

<p align="center">
  <img src="https://raw.githubusercontent.com/lSi0270/Awesome-Theme-Collection/main/screenshots/Awesome-Leather-Shadows-UIX_dark.jpg" alt="Awesome-Leather-Shadows-UIX_dark" width="45%" />
  <img src="https://raw.githubusercontent.com/lSi0270/Awesome-Theme-Collection/main/screenshots/Awesome-Leather-Shadows-UIX_light.jpg" alt="Awesome-Leather-Shadows-UIX_light" width="45%" />
</p>

- Awesome-Leather-UIX

<p align="center">
  <img src="https://raw.githubusercontent.com/lSi0270/Awesome-Theme-Collection/main/screenshots/Awesome-Leather-UIX_dark.jpg" alt="Awesome-Leather-UIX_dark" width="45%" />
  <img src="https://raw.githubusercontent.com/lSi0270/Awesome-Theme-Collection/main/screenshots/Awesome-Leather-UIX_light.jpg" alt="Awesome-Leather-UIX_light" width="45%" />
</p>

## Included Card Designs

- Standard, Standard Inverse

<p align="center">
  <img src="https://raw.githubusercontent.com/lSi0270/Awesome-Theme-Collection/main/screenshots/Design_Standard_dark.jpg" alt="Design_Standard_dark" width="24%" />
  <img src="https://raw.githubusercontent.com/lSi0270/Awesome-Theme-Collection/main/screenshots/Design_Standard_light.jpg" alt="Design_Standard_light" width="24%" />
  <img src="https://raw.githubusercontent.com/lSi0270/Awesome-Theme-Collection/main/screenshots/Design_Standard_Invers_dark.jpg" alt="Design_Standard_Invers_dark" width="24%" />
  <img src="https://raw.githubusercontent.com/lSi0270/Awesome-Theme-Collection/main/screenshots/Design_Standard_Invers_light.jpg" alt="Design_Standard_Invers_light" width="24%" />
</p>

- Flat, Soft3D

<p align="center">
  <img src="https://raw.githubusercontent.com/lSi0270/Awesome-Theme-Collection/main/screenshots/Design_Flat_dark.jpg" alt="Design_Flat_dark" width="24%" />
  <img src="https://raw.githubusercontent.com/lSi0270/Awesome-Theme-Collection/main/screenshots/Design_Flat_light.jpg" alt="Design_Flat_light" width="24%" />
  <img src="https://raw.githubusercontent.com/lSi0270/Awesome-Theme-Collection/main/screenshots/Design_Soft3D_dark.jpg" alt="Design_Soft3D_dark" width="24%" />
  <img src="https://raw.githubusercontent.com/lSi0270/Awesome-Theme-Collection/main/screenshots/Design_Soft3D_light.jpg" alt="Design_Soft3D_light" width="24%" />
</p>

- Diagonal, Diagonal Inverse

<p align="center">
  <img src="https://raw.githubusercontent.com/lSi0270/Awesome-Theme-Collection/main/screenshots/Design_Diagonal_dark.jpg" alt="Design_Diagonal_dark" width="24%" />
  <img src="https://raw.githubusercontent.com/lSi0270/Awesome-Theme-Collection/main/screenshots/Design_Diagonal_light.jpg" alt="Design_Diagonal_light" width="24%" />
  <img src="https://raw.githubusercontent.com/lSi0270/Awesome-Theme-Collection/main/screenshots/Design_Diagonal_Invers_dark.jpg" alt="Design_Diagonal_Invers_dark" width="24%" />
  <img src="https://raw.githubusercontent.com/lSi0270/Awesome-Theme-Collection/main/screenshots/Design_Diagonal_Invers_light.jpg" alt="Design_Diagonal_Invers_light" width="24%" />
</p>

- Radial, Radial Inverse

<p align="center">
  <img src="https://raw.githubusercontent.com/lSi0270/Awesome-Theme-Collection/main/screenshots/Design_Radial_dark.jpg" alt="Design_Radial_dark" width="24%" />
  <img src="https://raw.githubusercontent.com/lSi0270/Awesome-Theme-Collection/main/screenshots/Design_Radial_light.jpg" alt="Design_Radial_light" width="24%" />
  <img src="https://raw.githubusercontent.com/lSi0270/Awesome-Theme-Collection/main/screenshots/Design_Radial_Invers_dark.jpg" alt="Design_Radial_Invers_dark" width="24%" />
  <img src="https://raw.githubusercontent.com/lSi0270/Awesome-Theme-Collection/main/screenshots/Design_Radial_Invers_light.jpg" alt="Design_Radial_Invers_light" width="24%" />
</p>


To use them, the themes must be loaded when Home Assistant starts (see [installation instructions](#installation-instructions)).

Since version 2.0, UIX is no longer required to achieve the intended look. The integrated ATC frontend patch handles styling by default. Alternatively, UIX can still be used for theme rendering. The existing theme names ending in `-UIX` remain unchanged. The themes are aimed at anyone who doesn’t want to style everything manually but still wants an attractive, consistent look.

Special thanks go to Piranha1605 for his HATG (https://github.com/Piranha1605/ha-theme-generator) and Lint-Free-Technology for the UIX extension (https://github.com/Lint-Free-Technology/uix).
Without them, this collection of themes would never become reality.

[🏠 Home](#awesome-theme-collection)

## Installation instructions

Please follow the steps below carefully to ensure everything works smoothly!

**Requirement:** Home Assistant 2025.8.0 or later (according to HACS metadata).

### 1. Home Assistant configuration

- The integration is deliberately designed **not** to modify your `configuration.yaml`. You must therefore add the following entry manually. If the entry already exists, please skip to step 2.
To ensure Home Assistant can use the installed themes, add the following to your `configuration.yaml`:

    frontend:
      themes: !include_dir_merge_named themes

- After changing `configuration.yaml`, restart Home Assistant.

### 2. Install the UIX extension (optional)

As of v2.0, UIX is no longer required to achieve the intended styling. If you want to use the ATC frontend patch and do not need UIX for custom styling, skip this step.

- If the UIX extension is already installed and the UIX settings have been configured under ‘Experimental settings’, please skip to step 3.

- Search for `uix` in the Marketplace and install the UIX extension (`https://github.com/Lint-Free-Technology/uix`).

- Open Integration and then click on the ‘cog’ (Configure).

- Select `Experimental settings` and tick `Always patch ha-card` and `Style frame panels loaded as iframe` (required for the alternative UIX theme rendering mode).

### 3. Installing the Awesome Theme Collection

<p>
  <a href="https://my.home-assistant.io/redirect/hacs_repository/?owner=lSi0270&amp;repository=awesome-theme-collection&amp;category=integration"><img src="https://my.home-assistant.io/badges/hacs_repository.svg" alt="Open repository in Home Assistant" height="32"></a>
</p>
or

1. Search for **Awesome Theme Collection** in the Marketplace.
2. Download and install the integration (‘Reload themes’ will run automatically after installation).
3. Various [settings](#settings) can be configured in the integration settings.
4. Go to **Profile** (User) and, under “Design”, select the desired design and the desired “Design mode”

The integration automatically creates the necessary directories for the themes (`/config/themes/`) and for the wallpapers (`/config/www/wallpaper/`).

**After installing version 2.0 for the first time or upgrading from an earlier version to v2.0, a restart is required. Afterward, you must refresh your browser and "reset the frontend cache" in the Companion app!**

### 4. Have fun

I certainly hope that some of you will enjoy it as much as I do.

[🏠 Home](#awesome-theme-collection)


## Settings

Various changes can be made in the integration settings. There are five submenus.

- Selection
- Rendering
- Awesome Metal Themes
- Awesome Leather Themes
- Additional Features

Selecting an option opens the corresponding dialog box.

## Selection

- Here you can select the themes you want to make available. This means that if you deactivate individual themes, they will no longer be selectable on the profile settings page (they will be removed from the public area).

- Themes are re-enabled after activation; this means they are not completely deleted when deactivated and remain available at any time in the integration settings (as long as the integration is not uninstalled).

- If both themes from a theme category are deactivated, the corresponding menu item is also deactivated (Awesome Metal Themes or Awesome Leather Themes).

## Rendering

**"Enable ATC Frontend Patch" is selected by default**. This ensures that the new frontend patch is used for rendering. If there are any changes to the HA frontend architecture, adjustments to the patch may be necessary. In that case, UIX rendering is available as an alternative, provided UIX is installed and configured as described in step 2.

The frontend patch implements all necessary design adjustments before the dashboard cards are first displayed. This not only **significantly speeds up the rendering process** but also **prevents visual artifacts** that result from retroactively adjusting the design.
Its use is therefore strongly recommended.

**Home Assistant must be restarted after changes to the rendering method!**

On frontend startup and reconnection, ATC checks whether the rendering mode or loaded patch version differs from the current one. If necessary, a notification prompts you to reload the frontend.

## Awesome Metal Themes

All settings relating to the metal themes are configured here and are independent of the other sections.

### Backgrounds

- Here you can set the **image and color backgrounds for the dashboard and pop-up backgrounds (dialogs, bubble card pop-ups)** (or a combination of both).

- All images stored in `/config/www/wallpaper/` are available. You can add or delete your own backgrounds using the **Additional Feature: Manage backgrounds**.
A few backgrounds to choose from are already included (labeled _dark and _light as appropriate). Manual copying or deleting is no longer necessary.

- The section is divided into **“Dashboard” and “Pop-ups”**, each with an image and color selection for **“Dark” and “Light”-Mode**.

- For example, “Dashboard Image – Dark” and “Dashboard Color – Dark” combine the dashboard image background and dashboard color background for the “Dark” design mode. These two settings are always combined.
The same applies to the other fields in exactly the same way.

- Under ‘Image selection’, you can also choose ‘Transparent’ (if you do not want a background image). Alternatively, you can set the alpha value to 1 in the rgba values (the color will then be 100% opaque).

**Only change the color value and linear gradient if you know what you’re doing, as I cannot guarantee that all incorrect entries will be caught.**

**If you are using a linear gradient generator, please copy only the gradient itself. That is, without ‘background: ’ at the start and without ‘;’ at the end, as otherwise the value will be rejected as invalid.**

- Only **one linear gradient is permitted**, although **more intermediate values are possible**, as well as a different angle for the gradient and percentage positions.
This already allows for quite a few wild combinations of image and color backgrounds.

- When choosing the background image and background color, please ensure that readability is maintained (therefore, only select images and colors that are suitable for the area).

- The changes are applied by clicking **‘OK’**. If an incorrect value is entered, a "red error message" appears in the dialog box and the value is reset to its default value.

If **‘Reset to default backgrounds’** is enabled, **clicking ‘OK’ will restore the default settings for image backgrounds.**

If **"Reset to default colors"** is enabled, **clicking "OK" will restore the default settings for the color values.**

*All settings here apply only to the backgrounds and colors of the metal themes.*

### Sections

- Here you can set the section spacing for **horizontal and vertical spacing between sections** . Values between 0–50px are possible. However, I would not recommend setting the values to 0, as the sections will then be right up against one another.

- You can also specify a border color.
**However, the border color is only active if a background has been set for the relevant section.**

- You can set an **image and color background for sections**. All images from the ‘wallpaper’ directory are available. If you do not wish to use an image background, either select ‘Transparent’ as the image or set the opacity in the linear gradient to 1.
  A linear gradient (including one with multiple intermediate values) can be set as the color background.
  Both background fields are available for both dark and light mode.

- If the **'Background always active' switch** is set to 'On', an image or colored background will always be applied behind each section, even if no background has been set in the section settings.

Changes are applied by clicking **“OK”**. If an incorrect value is entered, a "red error message" appears in the dialog box and the value is reset to its default value.

If **“Reset to default”** is enabled, **clicking “OK” will restore the default settings in this section.**

### Cards

- First, you can select the card design here (default: Standard—corresponds to the previous design for non-flat themes). There are a total of **8 different designs available** (Standard, Flat, Soft 3D, Standard Inverse, Diagonal, Diagonal Inverse, Radial, Radial Inverse).
Since the card design can now be set here, all 4 Flat Design themes are no longer needed (the Flat Design corresponds to the previous Flat themes).

- Additionally, you can set the **card radius for all cards**. This applies to all HA cards, Bubble cards, Mushroom cards, and other custom cards. This ensures a consistent card design. Bubble cards typically have a significantly larger radius (28px).
If desired, you can adjust all other cards to match this setting.

- **Control buttons with card background** ensures that the controls (Cover Control buttons, Bubble Sub-Control buttons, Mushroom Control buttons) also adopt the card style.

If **"Reset to Default"** is enabled, **clicking "OK" will restore the default settings in this section.**

### Sidebar

The following settings are available for the sidebar.

- Set a **custom title** at the top of the sidebar (default: Home Assistant). A maximum of 20 characters is permitted.

- **Item font size** for not selected items (default: 18px) and Selected item font size (default: 20px). Adjustable from 14px to 24px.

- **Font-family** for the sidebar entries can be set here (default: theme default). The font-family can only be changed if a new font has been added using the **"Manage fonts" feature**.

- **Item text color** for not selected items in dark mode and Selected item text color for the selected item in dark mode.

- Item text color for not selected items in light mode and Selected item text color for the selected item in light mode.

- **Image and color background in dark mode** (the same conditions apply as for the other fields for selecting the image and color background)

- **Image and color background in light mode** (the same conditions apply as for the other fields for selecting the image and color background)

- the selected backgrounds are automatically used on the notifications page as well

If **"Reset to default"** is enabled, **clicking "OK" will restore the default settings in this section.**

### Header Toolbar

The following settings are available for the header toolbar.

- **Item font size** for not selected items (default: 18px) and Selected item font size (default: 18px). Adjustable from 14px to 24px.

- **Font-family** for the header toolbar entries can be set here (default: theme default). The font-family can only be changed if a new font has been added using the **"Manage fonts" feature**.

- **Item text color** for not selected items in dark mode and Selected item text color for the selected item in dark mode.

- Item text color for not selected items in light mode and Selected item text color for the selected item in light mode.

- **Image and color background in dark mode** (the same conditions apply as for the other fields for selecting the image and color background)

- **Image and color background in light mode** (the same conditions apply as for the other fields for selecting the image and color background)

If **"Reset to default"** is enabled, **clicking "OK" will restore the default settings in this section.**

### Icons

- Here you can set the **icon size and icon color** (if disabled). This applies, for example, to entity icons, sidebar icons, header bar icons and form icons.

- The size can be selected between 16 and 36px (default: 24px). For button cards, only the minimum size is adjusted to the set icon size, as button cards dynamically adjust the icon size depending on the card’s size.

- The **"Icons with a glow"** toggle causes all icons with the "On" status to have a glow in the status color, e.g. switched-on lamps, sockets, switches, etc.

- The icon color only applies to icons in the off or disabled state and can be set separately for dark and light modes.

If **"Reset to default"** is enabled, **clicking "OK" will restore the default settings in this section.**

### Font families

Here you can set the **font** for the **primary text** (names, labels, status texts, etc.) and the **headings** (default: theme default). The font can only be changed if a new font has been added using the **"Manage fonts"** feature.

If **"Reset to Default"** is enabled, **clicking "OK" will restore the default settings in this section.**

### Font sizes

- You can set the **global font sizes** here. Wherever these standard font sizes are used, the font size you have set will be applied.
Values between 8 and 46px are permitted (**selecting sizes that are too large may cause display issues**)

The standards and their intended uses are:
- font-size-xs (small status indicators, brief notes, compact labels), font-size-s (secondary text, subtitles, timestamps, small captions),
- font-size-m (normal text, standard labels, entity names), font-size-l (emphasised text, important status information, card headings)
- font-size-xl (larger headings, section titles), font-size-2xl (main headings, prominent values)
- font-size-3xl (large headings, important measured values), font-size-4xl (very large key figures, temperature or energy consumption)
- font-size-5xl (particularly prominent numbers, e.g. on a wall-mounted display)

If **"Reset to default"** is enabled, **clicking "OK" will restore the default settings in this section.**

### Font colors

- Here you can set the **global font colors**. Wherever these default colors are used, the color you have set will be applied.
This section is divided into colors for dark mode and light mode. **Only change the colors so that they remain legible.**

- You can set the primary-text-color (e.g. labels), secondary-text-color (e.g. status messages), disabled-text-color and heading-text-color (e.g. section headings)
This section is divided into two groups: the four customisable colors for dark mode and the four customisable colors for light mode.

If **‘Reset to default’** is enabled, **clicking ‘OK’ will restore the default settings in this section.**

### Primary colors

- Here, you can adjust the primary and accent colors (for dark and light modes). The primary color is used, for example, for the borders and backgrounds of certain control elements. The accent color is used, for example, for certain buttons or active elements.


*All settings here apply only to all sections of the Metal themes.*


## Awesome Leather Themes

All settings are the same as in the Awesome Metal Themes section. See [**Awesome Metal Themes**](#awesome-metal-themes)

*All settings here apply only to all leather themes.*


## Additional Features

The following additional features are included. Design Mode Control and HA Entity Names were introduced in v1.4.0, and font and background management in v1.5.0.

### Design Mode Control

- This feature allows you to use automations to switch the theme’s design mode and/or to change the theme itself. This option can be disabled using a toggle.

- An action called "Awesome Theme Collection: Set Design Mode and Theme" is provided for this purpose, which can be used in your own automations (e.g., to control light and dark modes based on sunrise and sunset).

- This feature is enabled by default

### HA entity names

- With this feature, Home Assistant’s naming convention can optionally be reverted to the behavior prior to HA 2026.11.0. “Opt-out” means that only the entity name is displayed, rather than the compound name that HA introduced starting with version 2026.11.0.

- However, this feature can also be disabled via a toggle if “Enable HA Entity Names” is turned off.

- The feature was implemented using the same principle as the HA No-Device prefix (https://github.com/tcrgit/ha-no-device-prefix).

- This feature is enabled by default

### Manage fonts

Here, you can add new **fonts for use in the theme** or remove them. At the very top of the dialog box is a drop-down list of fonts that have already been added (If no font has been added yet, the field is hidden).

To add a new font, set "Action" to "Add" and click "OK." A selection dialog will then open where you can select the desired font via drag-and-drop or through a file dialog (**Supported font formats: WOFF2, WOFF, TTF, and OTF**).

Clicking “OK” adds the font, and the selection dialog reopens (unfortunately, only one font can be added at a time). If you do not want to add any more fonts, close the dialog by clicking the “Close” icon.

To delete a font, select the font in the selection field, change the action to “Delete,” and confirm by clicking “OK.” A confirmation dialog will then appear asking if you really want to delete the font. You can click “OK” or “Cancel.”

### Manage backgrounds

Here, you can add new **backgrounds for use in the theme** or delete them. At the very top of the dialog box is a selection field containing backgrounds that have already been added (If no background has been added yet, the field is hidden). Backgrounds that have already been added manually are also displayed in this selection.

To add a new background, set "Action" to "Add" and click "OK." A selection dialog will then open where you can select the desired background via drag-and-drop or through a file dialog (**Supported image formats: JPEG, PNG, WebP, GIF, BMP, and AVIF**).

Clicking “OK” adds the background, and the selection dialog reopens (unfortunately, only one background can be added at a time). If you do not want to add any more backgrounds, close the dialog by clicking the “Close” icon.

To delete a background, select it in the selection field, change the action to “Delete,” and confirm by clicking “OK.” A confirmation dialog will then appear asking if you really want to delete the background. You can click “OK” or “Cancel.”

The backgrounds included with the integration cannot be deleted here.

[🏠 Home](#awesome-theme-collection)


## Support

- If you like my work, please give my repository a ⭐ on GitHub.
- If you find a problem or have a suggestion for improvement, please open an issue in the GitHub repository.


## Changes

### v2.0.0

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

And most importantly: This was not achieved by reducing the graphical effects, but through a fundamentally new rendering architecture.

**The design stays. The wait disappears.**

Originally, the plan was simply to optimize UIX rendering, but that did not yield the desired results. However, these optimizations are included for UIX rendering, which is why the v2.0 benchmarks perform better in UIX mode.

All of this is backed up by measurements from a specially developed benchmark:

<p align="center">
  <img src="https://raw.githubusercontent.com/lSi0270/Awesome-Theme-Collection/main/screenshots/ATC-v2.0-Render-Benchmark-EN.png" alt="ATC-v2.0-Render-Benchmark-EN.png" width="96%" />
</p>

*Benchmark basis: 4 devices, 8 benchmark profiles, 1,280 regular individual measurements before trimming; HA-Native = 100%.*

**After installing version 2.0 for the first time or upgrading from an earlier version to v2.0, a restart is required. Afterward, you must refresh your browser and “reset the frontend cache” in the Companion app!**

### v1.5.0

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

### v1.4.1

Pure bug fix release:

- The enabled "HA Entity Names" feature could cause significant performance issues, particularly on larger installations, due to unnecessary refreshes.
Special thanks to “poolebd” for analyzing and reporting this issue on GitHub, as well as for providing a suitable solution!

- Fixed an issue with the display of the bubble-card separator in Firefox browsers

### v1.4.0

Some content changes and additional features:

- The 4 flat themes have been removed, as the card design can now be set via the integration settings (including the FLAT design).

- The selection options in the theme sections have also been removed, as the selection for all remaining themes is now made in the main menu

- **New** In the "Cards" section under Awesome Metal Themes and Awesome Leather Themes, you can now choose the card design. In addition to the two designs that were already available (Standard and Flat),
there are now **6 new card designs**: Soft 3D, Standard Inverse, Diagonal, Diagonal Inverse, Radial, Radial Inverse... feel free to try out the new designs.

- **New** as an **additional feature: Design Mode Control**, it is now possible to use automation to switch between light and dark mode for a theme (which isn’t possible with the theme’s built-in features) or, optionally, to set a different theme via automation (e.g., switching to light mode at sunrise and back to dark mode at sunset).
An action is provided for this: Select the action “Awesome Theme Collection: Set Design Mode and Theme” and configure it accordingly. The feature can also be disabled in the integration settings. This feature is enabled by default

- **New** as an **additional feature: HA Entity Names**, it is now possible to optionally revert Home Assistant’s naming conventions to the behavior prior to HA 2026.11.0. This feature can also be disabled in the integration settings. This feature is enabled by default

- "Icons with a glow" now works as intended with Bubble Cards and Mushroom Cards

### v1.3.0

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

### v1.2.0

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

### v1.1.0

- Different image backgrounds (including your own) are now available (configurable via the integration settings), separately for the metal and leather themes,
  separately for the dashboard and pop-ups (HA dialogues, bubble card pop-ups), for both ‘Light’ and ‘Dark’ modes. 
  (copy your own images to /config/www/wallpaper/) I’ve already added a few extra backgrounds to the selection (labelled _dark and _light as appropriate).

- Multi-level color gradients are also available as backgrounds, separately for the dashboard and pop-ups (HA dialogs, bubble card pop-ups), for both ‘Light’ and ‘Dark’ modes. 
  The image background can also be retained if an alpha value of less than 1 is set in the color gradient or if an optional transparent background has been selected.

- In addition, an entire set of themes can be deactivated (Metal and Leather themes); however, these are only removed from the public area and can be reactivated at any time

- Another new feature is an additional section where the spacing between sections and the border color for sections can be set separately in both theme areas

- Even more system dialog boxes now feature theme styling

### v1.0.5

- adds a subtle border to sections when a background is set

- state-active-color (light) corrected

### v1.0.4

- Theme selection in the integration settings

- no more error messages in the log after a restart

- "reload designs" is now carried out automatically after installation/uninstallation

### v1.0.3

- new metal background

- screenshots updated

### v1.0.2

- more colors fixes, transparency values partially adjusted, more dialog boxes with a dashboard background

### v1.0.1

- some color fixes for HA-Cards, Bubble-Cards, Mushroom-Cards

### v1.0.0

- first release (8 UIX-Themes with Light & Dark Section)

[🏠 Home](#awesome-theme-collection)
