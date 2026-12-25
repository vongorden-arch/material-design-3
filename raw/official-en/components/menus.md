# Menus

> 来源：https://m3.material.io/components/menus ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-11-23T18:36:53.462Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/menus/overview -->

- Use a **menu** to show a temporary set of actions. To show actions on screen at all times, use a **toolbar** instead
- Menus can open from many components, including icon buttons, split buttons, and text fields
- **Context menus** provide actions for a specific element, like an image or highlighted text, and usually open with a secondary click

![1 vertical menu with vibrant colors opens from a split button, and 1 vertical menu with a submenu.](https://lh3.googleusercontent.com/K1_xJpNdh2oOM4QlkgVseXYguEaiI3cADEYDjGmNUG6Qj__35oHzIBOTB49wtKWydOEhZvOfpNiUNUDQSzWojBl8KAC_shzniVrqO1F4qPZc=s2048)

*Vertical menus can include vibrant colors, gaps, dividers, and submenus to organize a list of choices*

> 图像说明：1 vertical menu with vibrant colors opens from a split button, and 1 vertical menu with a submenu.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Android / MDC | Android Views (MDC-Android): Expressive | Unavailable | — |
| Android / MDC | Android Views (MDC-Android) | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/Menu.md) |
| Jetpack Compose | Jetpack Compose: Expressive | Available | [打开](https://developer.android.com/reference/kotlin/androidx/compose/material3/package-summary#DropdownMenuGroup%28androidx.compose.material3.MenuGroupShapes,androidx.compose.ui.Modifier,androidx.compose.ui.graphics.Color,androidx.compose.ui.unit.Dp,androidx.compose.ui.unit.Dp,androidx.compose.foundation.BorderStroke,androidx.compose.foundation.layout.PaddingValues,androidx.compose.foundation.interaction.MutableInteractionSource,kotlin.Function1%29) |
| LIT_IMPLEMENTATION | Web | Available | [打开](https://github.com/material-components/material-web/blob/main/docs/components/menu.md) |
| WIZ_IMPLEMENTATION | Web: Expressive | Unavailable | — |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |
| Jetpack Compose | Jetpack Compose | Available | [打开](https://developer.android.com/develop/ui/compose/components/menu) |
| Flutter | Flutter | Available | [打开](https://api.flutter.dev/flutter/material/ThemeData/useMaterial3.html) |

## M3 Expressive update

**November 2025**

**Vertical menus** were introduced with new shapes, color styles, selection states, and refined submenu motion. Gaps can be used for a more flexible layout on Android. [More on M3 Expressive](https://m3.material.io/blog/building-with-m3-expressive)

Variants:

- Added **vertical menus**, recommended for new designs
- Baseline **menu** is still available

Color styles:

- Standard
- Vibrant

![A vertical menu using shape and vibrant color to show a selected state.](https://lh3.googleusercontent.com/zG9tndqN9XrJXRJapyYViQ3PeMdSVvlq2RzsGw67TRI2v72oxgVnsQvoA-E-dhItY9nAAthK0MezZSgJvpQ5Phg_TN3oqIwL8PoAqz2UYvNyOA=s1352)

*Vibrant colors help selected menu items stand out*

> 图像说明：A vertical menu using shape and vibrant color to show a selected state.

## Differences from M2

- **Color**: New color mappings and compatibility with dynamic color
- **Variants**: Dropdown menu and exposed dropdown menu are now both referred to as menu, since they differ only in the element which opens the menu surface

![Menu with gray color.](https://lh3.googleusercontent.com/lRkDtzZzv1cQwgvOMTY_hxx5v6LvsZjXrAo_zSvv-cqgB6vH92PvSw1XJMN925XPqGDdMB1OgVKZcud6-w4b9LZg709o_yEZGMjqyhsgs6Wz=s656)

*M2: Former menu colors don’t contrast with the background*

> 图像说明：Menu with gray color.

![Menu with purple background and outline.](https://lh3.googleusercontent.com/5vljQQ62wtRpcg90fdzcscXRGIw7GTH3niTco_vO38Tnpci8vhDx0O_HTxk7i5asfwQR3HG6TDonX3gw-qtdIU2D56wNE-5ipqPitGpWM7hvuQ=s656)

*M3: Menus feature new color mappings and dynamic color*

> 图像说明：Menu with purple background and outline.

## Specs

<!-- canonical tab URL: https://m3.material.io/components/menus/specs -->

## Variants

### Vertical menus

Use vertical menus for a more expressive look and feel, including rounded corners, standard and vibrant color styles, more selection states, and submenu motion.

![2 vertical menus use shape and color to indicate selected state.](https://lh3.googleusercontent.com/ryW1crRfja9xt_7sPlT_XlF64XPHQjHmk6HkJ91EP23gfGW2Z1TNt8V1RsaAEt4bzOOow6wEtTrB4tk32rzhd4WL2dVMKVlbh3x6ZD3oqdK7=s2048)

*Vertical menu with gap Vertical menu with divider*

> 图像说明：2 vertical menus use shape and color to indicate selected state.

### Baseline variant

In M3 Expressive, baseline menu is still available to use, but doesn’t have the latest shapes, color styles, selection states, and motion. [See baseline menu specs](/m3/pages/menus/specs#a80df2f9-8610-4ce0-b3a3-b9ee749d5c98)

![A baseline menu variant with square corners and standard colors.](https://lh3.googleusercontent.com/I8AoQRDKlS29lSyVHYVs4-2PKXVQUXC_wlPJx5IT1hWiga7bEC7DZUlNH_OEoICZN5hCf8ii45dpApcg23TY6JhadwCluvznISW6HNfGKHUc=s2048)

*A baseline menu has square corners, as compared to a vertical menu’s round corners and expressive styling*

> 图像说明：A baseline menu variant with square corners and standard colors.

| Variant | M3 | M3 Expressive |
| --- | --- | --- |
| Vertical menus | -- | Available |
| Menu ( baseline ) | Available | Available |

## Configurations

### Vertical menus layout

![2 menus: 1 standard, and 1 with a gap, creating groups.](https://lh3.googleusercontent.com/fJlPTJ2NqSiweyHvIr8M0iPk67mplnSmEnq_2SEOW1OvhT31iv4txdTlYrXWpNvmmBVVfJJzaE_lPSakS5hW51-I3oC8XuRu0l2lxGxm7zXi=s2048)

*Standard Grouped*

> 图像说明：2 menus: 1 standard, and 1 with a gap, creating groups.

| Category | Configuration | M3 | M3 Expressiv e |
| --- | --- | --- | --- |
| Color | Standard | Available | Available |
| Color | Vibrant | -- | Available |
| Layout | Standard | Available | Available |
| Layout | Grouped | -- | Available |

## Tokens & specs

Browse the component elements, attributes, tokens, and their values. [Learn about design tokens](/m3/pages/design-tokens/overview)

_Interactive component token table (Menus - Common, Menus - Color - Vibrant, Menus - Color - Standard) archived as `raw/source/dsdb/TOKEN_TABLE.385a28e5d3bb3dd0.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Anatomy

### Vertical menus

![A diagram of a vertical menu.](https://lh3.googleusercontent.com/AfTrO7v-T_4xnHi8Fa-xmOOn21wmjYQWZ9CqSCVGaG910Nd8K4lS3FqfcNgYQ0iF4FSY12e_AEjX1WNsFOOM02AuYBuTSGrwaTpCPKxUNBAQ=s2048)

*Menu item Leading icon (optional) Menu item text Trailing icon (optional) Badge (optional) Trailing text (optional) Container Supporting text (optional) Label text (optional) Gap (optional) Divider (optional)*

> 图像说明：A diagram of a vertical menu.

## Color

Color values are implemented through design tokens. For designers, this means working with color values that correspond with tokens. In implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview)

Menus have two color mappings:

- Standard: Surface-based
- Vibrant: Tertiary-based

These mappings provide options for lower or higher visual emphasis. Vibrant menus are more prominent so should be used sparingly.

![2 vertical menus: 1 with lower visual emphasis, and 1 vibrant menu with bold shades.](https://lh3.googleusercontent.com/UQTohIy6KP6b1-pM2Mvhf_SyQW6J3ibpKvf3Z5T8dI48XoYQ6DqhwG5ILCidkiXxCje50h4Tdx6VPzv1-2LVN2sSo_4JfItM9mhfrHEdHV8H=s1352)

*Standard color scheme Vibrant color scheme*

> 图像说明：2 vertical menus: 1 with lower visual emphasis, and 1 vibrant menu with bold shades.

### Standard colors

![2 vertical menus with standard color roles mapped to 11 elements.](https://lh3.googleusercontent.com/nA4wviKihXfkWje8PlNIZNpYajfpoudcjVm30OYpC8UdMEdquwj9QeSziFOs7KjJ3IR-fioXjTLMlZsyKMaUgi3Bfy70RpHTCCsGaJX5hWkc=s2048)

*Vertical menus color roles used for light and dark themes: On surface variant On surface On surface (state layer) Surface container low On surface variant On surface variant Tertiary container (selected) On tertiary container (selected) On surface variant On surface variant On tertiary container (selected)*

> 图像说明：2 vertical menus with standard color roles mapped to 11 elements.

### Vibrant colors

![2 vertical menus with vibrant color roles mapped to 11 elements.](https://lh3.googleusercontent.com/6B9lmZdfYRC5nkKI-x6hS9U37bZC1o0jRWDkYe90mc-TV-OjPicvEckz5sYKYsoyP2hRO_hR3An76jKHGR-b8qAYp_56q49AgW4kMo8Ez98=s2048)

*Vertical menus color roles used for light and dark themes: On tertiary container On tertiary container On tertiary container (state layer) Tertiary container On tertiary container On tertiary container Tertiary (selected) On tertiary (selected) On tertiary container On tertiary container On tertiary (selected)*

> 图像说明：2 vertical menus with vibrant color roles mapped to 11 elements.

## States

States are visual representations used to communicate the status of a component or an interactive element. [More on interaction states](/m3/pages/interaction-states/overview)
Shape morphing in vertical menus creates an expressive active state. As focus moves between submenus, the corner shape changes to highlight the active menu. [More on menu focus](/m3/pages/menus/guidelines#7cc1d01b-a454-48c7-8306-e60347ffd17f)

![6 vertical menu states in light and dark themes.](https://lh3.googleusercontent.com/9y63FlzafeIP9Tth6PTh9NKO6wwrYUZqCs6PTUKqIQPfYd7apIWRsvYx91maUHu43E0GoIkm7nDVC_DZA6K-15ItBpV-1KJ550QZCGSHlzo8=s2048)

*Enabled Disabled Hovered Focused Pressed Active (main menu reveals submenu)*

> 图像说明：6 vertical menu states in light and dark themes.

## Measurements

![Vertical menu marked with spacing and padding measurements.](https://lh3.googleusercontent.com/SyybBdmLyz7BXoGoAF1kjCwXx7BiZvB0e_I7bpFAIDO-W4YGSJ21CKgtu5PdH7J49aZfYEJbVPyjVFN2E9fWBLfUXDP44mP90E_Unc-g3c8=s2048)

*Vertical menu padding and size measurements*

> 图像说明：Vertical menu marked with spacing and padding measurements.

## Menu (baseline)

The baseline menu variant is available and continues to work in existing products. However, M3 expressive vertical menus are recommended for new designs.

### Baseline tokens & specs

Browse the component elements, attributes, tokens, and their values. [Learn about design tokens](/m3/pages/design-tokens/overview)

_Interactive component token table (Menu (baseline)) archived as `raw/source/dsdb/TOKEN_TABLE.385a28e5d3bb3dd0.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

### Anatomy

![Diagram of 6 elements of a baseline menu.](https://lh3.googleusercontent.com/j5d1I8gfzjOWuHT_-hl99nkZRsYTe7HewZawtXqtHSrfZhzBSF92oFrF4O2icV5C3AUdsRZTxRIgSGBhA37l-s5SWozyvwe70RLG6OwzZUSoQw=s2048)

*List item List item leading icon List item trailing icon Container List item trailing text Divider*

> 图像说明：Diagram of 6 elements of a baseline menu.

### Color

![9 color roles of a baseline menu in light and dark themes.](https://lh3.googleusercontent.com/1vrmeDpf2FtiP2c9fRq9p_aeqONtRV3zqmzYfkoIOaJesocpZ19K_ZUuMj99rTWJxwAW_r9WSMEHiVvKYKjwvUcpYtdJ5Vz60I5nTjnhGSR5=s2048)

*Baseline menu color roles used for light and dark themes: On surface variant On surface On surface - opacity: 0.08 Surface container On surface variant On surface variant On surface variant Surface container highest Outline variant*

> 图像说明：9 color roles of a baseline menu in light and dark themes.

### States

#### Default menu items

![Diagram numbering the 5 default states of a baseline menu.](https://lh3.googleusercontent.com/9WZ8E98mBPsfeJqGE1w6ExWLXo1jACCCgppiykccySkhqcZCqFfrTs87Gp_XAlUNSqxRdv04cO62X2W3LQamj64dSRw2mEkG86v7cJaYZAI=s2048)

*Enabled Disabled Hovered Focused Pressed*

> 图像说明：Diagram numbering the 5 default states of a baseline menu.

#### Selected menu items

![5 states of a selected baseline menu item.](https://lh3.googleusercontent.com/Eg2mSAl6lckNeGZn60i3N6b7ltjvGCbssGUhr-LWmLpa2HDbKhgxvA72PVKqTsT0ho7uQZWaK_buL-Y81PKV7_GpS90CXSbLfCU9JqkRq-Y=s2048)

*Enabled Disabled Hovered Focused Pressed*

> 图像说明：5 states of a selected baseline menu item.

[State specs are in the token module above](/m3/pages/menus/specs#c811d2fa-469a-4e4e-9d9f-0f535c5c9b4c)

### Measurements

![Diagram of a baseline menu’s padding, text alignment, height, and width.](https://lh3.googleusercontent.com/MRcY8zpznxkaZVmDq-MvnNSUQnLDJ3uftXolOX1MZ7ZczEmBCp4nro5uy3WDlxm8De9S3E9m7yoHTUtCD1IJmm-KOI975AQnrXOePAhR8TWM=s2048)

*Baseline menu padding and size measurements*

> 图像说明：Diagram of a baseline menu’s padding, text alignment, height, and width.

| Attribute | Value |
| --- | --- |
| Container width | 112dp min, 280dp max |
| Corner radius | 4dp |
| Vertical label text alignment | Center-aligned |
| Horizontal label text alignment | Start-aligned |
| Left/right padding | 12dp |
| Left/right padding with-icon | 12dp |
| List item height | 48dp |
| Padding between elements within a list item | 12dp |
| Divider top/bottom padding | 8dp |
| Divider height | 1dp |
| Divider width | Dynamic |
| Leading/trailing icon size | 24dp |

### Configurations

A baseline menu appears when a person interacts with a button, action, or other control.

A few examples:

1. Button
2. Text field
3. Icon button
4. Selected text

![Examples of 4 baseline menu inputs.](https://lh3.googleusercontent.com/qaQR6Vom4qUYAtiLZOaGC34kpj4PCzx3--sowDis88NJ1VOQiwhipAIlwryE8_cYmOrso8ZXJ8O56o-PeU4ZC0SvopP5Ej5WB23rBIQmn9kL=s1004)

> 图像说明：Examples of 4 baseline menu inputs.

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/menus/guidelines -->

[▶ 观看视频：A menu in the vibrant color style is more expressive, and one with standard colors is more utilitarian](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmhlk1jwz-GM3_Menus_Guidelines%2001_IA_v01.mp4?alt=media)

> 图像说明：2 vertical menus, 1 with vibrant colors, 1 with standard colors and grouped items.

## Usage

Use a menu to show a temporary set of actions. To show actions on screen at all times, use a toolbar instead.

A menu takes up less space than a set of radio buttons or chips.

### Color options

Menus have two color mappings:

- Standard: Surface-based, lower visual emphasis
- Vibrant: Tertiary-based, higher visual emphasis

Vibrant menus are more prominent, and should be used sparingly.

![Menu shows item “Line spacing” opening a submenu. In the second menu, “Custom 1.2” is selected with vibrant color.](https://lh3.googleusercontent.com/MfCxNMg5F-PVblTlXd6HMYiZd-Lw5KIY6xwvm7F0Pn_sCm-wiLtOMX8xTxOztwb_4xY__6nSEFl-E1txwgI6GJ2awsvnRaTuMiK0t15jyUQ=s1352)

*On web, menus can open submenus*

> 图像说明：Menu shows item “Line spacing” opening a submenu. In the second menu, “Custom 1.2” is selected with vibrant color.

### Opening menus

Menus temporarily appear in front of all other permanent UI elements.

A menu should open when a person:

- Selects an element, such as an icon, button, or text field
- Performs a specific action to trigger the menu, like right-click or press-and-hold

Use menus in situations that need extra actions, like:

- Overflow menus
- Text field dropdown menus
- Select menus
- Context menus

![A grouped menu with Undo, Redo, Cut, Copy, and Paste options appear over highlighted text in an ebook.](https://lh3.googleusercontent.com/mTUiMUYAtd1-3mAH6Yyh5gtq50hwaqaR3AD7wn3TjXiSYx9YS8z0UKsJ5uv5bk7UfwNKgzGTRhr_F7eGFgxSfrPfPhu8LLH95bsigyG6HOk4_w=s1352)

*Menus appear in front of all other UI elements*

> 图像说明：A grouped menu with Undo, Redo, Cut, Copy, and Paste options appear over highlighted text in an ebook.

### Menu groups

Vertical menu items can be grouped by adding a divider or small gap. Use groups to bundle similar actions together.

[Gaps and dividers guidelines](/m3/pages/menus/guidelines#d75ac70c-9122-4b4c-bd60-b856bc66c9bc)

![2 vertical menus: a standard menu with no gap and a grouped menu with 1 gap.](https://lh3.googleusercontent.com/6e3Jr7pvYamV89OCHR395lTYFRLLVJsUseXpeuESUaJGC8qKEa1geMsIaYbWGi2O0l2OjBKn5rznan6ZXFBXTCAtf6e3IrBCNPyif9t2Hv5G=s1352)

*Menu items can be grouped to be more scannable: Standard vertical menu Grouped vertical menu*

> 图像说明：2 vertical menus: a standard menu with no gap and a grouped menu with 1 gap.

### Context menus

Context menus provide a list of additional actions a person can take on an item. A secondary click, like a right-click on a mouse or a two-finger tap on a trackpad, opens a context menu.

![A context menu pops up from a newspaper link. The menu items are: Open in new window, Save link as, Copy address, and Inspect.](https://lh3.googleusercontent.com/ba5NHgYkfONglHdKCQv0Y1VlpPcctZU5qBmzj2Mxip0ydAmz1aJj_5qOLUgbZgsKleTIiiQW0hOESJlu-FtaJk1dqMIKvze7mbSmh28xoiM=s2048)

*A context menu appears when right clicking with a mouse or trackpad. It can reveal key actions related to the associated content.*

> 图像说明：A context menu pops up from a newspaper link. The menu items are: Open in new window, Save link as, Copy address, and Inspect.

## Anatomy

![Diagram outlining 11 elements of a menu’s anatomy.](https://lh3.googleusercontent.com/23G6to4Ij-HsQF2iAQsFg737t4f1InY3ANqqt-NYDrCj4ajmDFHSL7o3BTM7CHvUGdR8bTgcGg-OWPY5sp5qepK-LfRRWNZg8b1gwuq3gjU=s2048)

*Menu item Leading icon (optional) Menu item text Trailing icon (optional) Badge (optional) Trailing text (optional) Container Supporting text (optional) Label text (optional) Gap (optional) Divider (optional)*

> 图像说明：Diagram outlining 11 elements of a menu’s anatomy.

### Menu items

Menu items can include label text, leading icons, trailing icons, and keyboard commands.

When a menu item can only be used under specific conditions, it should appear disabled rather than be removed.

![Menu shows 1 item that’s disabled, “Redo”. The text color of the disabled item is lighter than the active items.](https://lh3.googleusercontent.com/cgxFRrfDZsUeFe2Q5S-XkKJhX9rY6uAjsuOeyEXG2A35AHZCpXhhrWIfwgYX8PQsagBnwfLc7GS-vjjOpkHSBzV7ccKFhEu_OLTemiynpK11IQ=s1352)

*The Redo action is disabled when that action isn’t available*

> 图像说明：Menu shows 1 item that’s disabled, “Redo”. The text color of the disabled item is lighter than the active items.

### Gaps & dividers (optional)

Gaps and dividers can be used to separate and group menu items.

**Gaps**

Use a gap to visually divide menu items into distinct groups. Gaps are more expressive than dividers and make the relationship between items clear.

- Avoid changing the size of the gap
- Limit the number of gaps in a menu to one or two
- Don’t use gaps in scrollable menus

![2 vertical menus with 5 items. A gap separates items into a group of 3 and group of 2.](https://lh3.googleusercontent.com/nziJZIcye1oWsr-CrUorKQfgSBAvZMJQWCIaL-tKUJQA2oDY0EbExVpZu3EAaZSC8iljeK6nDpywWbMkK3mSwPrPm7r6JAVwtzHODDztJ9LdXw=s1352)

*Gaps separate menu items using expressive shapes*

> 图像说明：2 vertical menus with 5 items. A gap separates items into a group of 3 and group of 2.

> Note: star Note: Gaps are not currently available on web

**Dividers**

Dividers create a more subtle separation between items. Use a divider for:

- Scrollable menus
- Text fields with a dropdown menu, where a grouped treatment isn’t appropriate

On web, use a divider to separate menu items.

![A menu on a web interface with items separated by a divider line.](https://lh3.googleusercontent.com/cguRYPI0KSnDbH8G-NsW_ChXLpqPsALNJLlbJiTLKfq99BgdHykJsf40GtSSBeubhxXoiDV74Gjhy3LlmJV8QlE3ZYHAteUNjkNheqp0V2h-=s1352)

*Dividers separate menu items in baseline menus and on web*

> 图像说明：A menu on a web interface with items separated by a divider line.

## Flexibility & slots

Menus have custom slots that support more flexible item layouts.

When creating a complicated menu, think of the menu item as a container with a swappable slot.

Slots work best with simple content such as:

- Images
- Progress indicators
- Color swatches

![A menu showing an undefined slot that could be used for a different element, such as an image.](https://lh3.googleusercontent.com/3IFkb_rG2GFuqUm71jIP158wieoDR3u8Davhifx_PAVTYMsvQJdyDZoqatNs64XsU3UPlDajUw_VYgJnjjwOQ33aEU4CT18maGr-pbejZ5ah=s1352)

*Slots can appear anywhere in a menu*

> 图像说明：A menu showing an undefined slot that could be used for a different element, such as an image.

**Slot accessibility**
Use caution when adding slots to menus:

- Make sure the menu remains accessible
- Elements must follow the rules and interaction patterns of the menu component
- Keep the same menu item padding
- Targets should be 48x48dp or larger

Don't add buttons, switches, or other direct actions into the menu item. Nested elements should only perform one action. Adding multiple actions can break keyboard navigation and screen reader functionality.

[More on required accessibility guidelines](/m3/pages/menus/accessibility/)

![1 diagram and 1 menu showing icons in each item’s leading slot.](https://lh3.googleusercontent.com/C2DgKNSWifDKisTeKr4comptOHomSjLSyhr0We7Kt18QufHte6fOZWyF9hLRV9J51fveEecfDaMhrRBNGBeCKUyBv8rcCoMlo9Qs47vuCVkg=s1352)

*Reserve the use of slots for use cases that maintain the menu’s accessibility and functionality*

> 图像说明：1 diagram and 1 menu showing icons in each item’s leading slot.

## Placement

A menu is positioned relative to the window edge. It typically appears below, next to, or in front of the element that generates it.

If a menu is in a position to be cut off, it should automatically reposition to appear to the left, right, or above the element that generates it.

![6 abstract shapes showing how a menu can extend from the edge of the screen.](https://lh3.googleusercontent.com/8IBMl1Myvz6YUJKtZ3N6RK-dSst-J0DfwQ23GjxRFGIjke_L87acBVDHzT53uX9Oe6l8gH7um7UT6kWcmt3UVwVNskmXKksv1UkjL_747f2O=s1352)

*Menus can appear around or in front of the element that opened them*

> 图像说明：6 abstract shapes showing how a menu can extend from the edge of the screen.

### Submenus

Submenus should open next to the parent menu item without overlapping it.

Submenus are best used on large screens where there's space. [See adaptive guidance](/m3/pages/menus/guidelines#e588ae16-7a76-4bf9-8532-8d931a13ca35) for alternatives on mobile.

![A submenu opens to the right of its parent menu item, and doesn’t cover it. A selected submenu item includes a checkmark and vibrant highlight.](https://lh3.googleusercontent.com/wBAjnITuO4nIlN8RvSpAVHkbc3gANFKKc3jwtPCcyNpCPLyXL_jAdKBAyRqNCswYoJ_94m1q2mFsddMLqHU0lkgkoHnpI_80X_MCKVU77bWgDA=s1352)

*Position submenus to the side of the parent item*

> 图像说明：A submenu opens to the right of its parent menu item, and doesn’t cover it. A selected submenu item includes a checkmark and vibrant highlight.

> Note: star Note: Submenus are not currently available on Jetpack Compose

## Adaptive design

### Compact breakpoints

Consider adapting menus into bottom sheets on small screens. They have more space to display additional items and longer labels.

![A bottom sheet shows longer labels and improved readability on a compact window.](https://lh3.googleusercontent.com/uSo3Xn1ed_tXo8SfHbJR6X1xrQ3wQLwV9rKYpW3iVoAkRJGtvaBH4lTEq5oMLPbMO5B9og65bjCTUvQ3BYtryalMlqrBaX3aD_X7PLNzQAc=s1352)

*A bottom sheet can replace a menu on smaller screens*

> 图像说明：A bottom sheet shows longer labels and improved readability on a compact window.

### Other breakpoints

On medium and expanded windows, menus are most effective as they appear in context with the content. On larger screens, menus can also display more items, and can use submenus to organize complex sets of options.

![A menu with vibrant color on a mid-size screen, with the same elements as a bottom sheet.](https://lh3.googleusercontent.com/QTh44fi9zbYFn3UmILOkmY5NdNB3dDK1zJpOpwcwearu93TDSkDCTiKLXvXf9WyLAOGqqxyd_QO5pwoB81AvCCDyArAdYRyBtUaAniV62DA=s1352)

*On large screens, a menu is often more appropriate than a bottom sheet*

> 图像说明：A menu with vibrant color on a mid-size screen, with the same elements as a bottom sheet.

## Behavior

### Appearing

A menu can appear when a person interacts with an element on the page, like a button, text field, filter chip, or highlighted text.

A menu’s position on screen affects where and how it appears. If opened at the top of the screen, it expands downwards to avoid being cropped.

[▶ 观看视频：Menus at different positions on a screen open in different directions, adapting to the available space](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmhln3y77-GM3_Menus_Guidelines%2018_IA_v02.mp4?alt=media)

> 图像说明：A menu activated at the top of the screen expands downwards, then a menu opened at the bottom of the screen expands upward.

[▶ 观看视频：A menu can open from a split button](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmhln8qym-GM3_Menus_Guidelines%2019_IA_v01.mp4?alt=media)

> 图像说明：A menu expands downward from the top of the screen, appearing below a split button.

[▶ 观看视频：A menu can appear in context, like next to highlighted text or a selected image](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmhlna20p-GM3_Menus_Guidelines%2020_IA_v02.mp4?alt=media)

> 图像说明：A menu expands both above and below a line of selected text, separated by a gap.

[▶ 观看视频：A menu can open from a text field](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmhlnd4tn-GM3_Menus_Guidelines%2021_IA_v01.mp4?alt=media)

> 图像说明：Selecting the “Phone type” text field reveals a menu with multiple options: Business, Mobile (selected), and Home.

[▶ 观看视频：A menu can open from a filter chip](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmhlnelhq-GM3_Menus_Guidelines%2022_IA_v02.mp4?alt=media)

> 图像说明：A filter chip for “Cycling” in a map UI reveals more menus items: Running, Walking, and Hiking.

**Motion**

Menus use an enter and exit transition. This animation creates a relationship between the menu and the element that generates it.

When a menu expands, the trigger element becomes pressed. When an item is selected, a ripple appears on touch.

[▶ 观看视频：A menu expands when opened, and has a ripple when an item is selected](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmhlnmpgd-GM3_Menus_Guidelines%2024_IA_v02.mp4?alt=media)

> 图像说明：An animation for entering a new contact’s address. The state selection menu expands and the state California is selected.

In dense products, such as on desktop, menus can open instantly to reduce motion.

[▶ 观看视频：Desktop menus can open instantly](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmhlnu8z2-GM3_Menus_Guidelines%2023_IA_v01.mp4?alt=media)

> 图像说明：A menu for changing a font type opens instantly on a desktop UI.

### Searching and filtering

A menu can be paired with a text field to help people choose the right option. This pattern is also known as a combo box or autocomplete.
As text is entered, the list highlights the nearest matching value, or filters to the items matching the input.
[More on this pattern at the W3C](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/)

[▶ 观看视频：As a person types in the text field, the menu options filter to match the input](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fm3%2Fimages%2Fmufvcs9i-Baseline%20%20-%20ComboBox%20-%20Guidelines%2013%20-%20IA%20-V01%20(1).mp4?alt=media)

> 图像说明：An animation showing a text field being typed into. As text is added, the list of menu items below filters down to show only matching options.

### Scrolling

Menus can scroll when all menu items can’t display at once. In this state, menus show a persistent scrollbar.

Don’t use gaps if a menu scrolls; this is currently unsupported.

[▶ 观看视频：When content is scrollable, menus display scrollbars](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmhloe6n0-GM3_Menus_Guidelines%2027_IA_v01.mp4?alt=media)

> 图像说明：A font menu on a document shows a scrollbar to access font options not currently visible.

### Selecting

When a menu is opened, the corresponding button or icon button should remain the same visually, with the addition of a pressed state.

This should happen even when opening from a keyboard shortcut.

![The overflow icon remains the same, even after the menu is opened.](https://lh3.googleusercontent.com/XI_IAbVMrejgYZ3BemuwSEzGOPzNCUZx3xnGukG4VW4stKou3DH1kYLLWRKditQahImXXb5Xb_vkVd_xflS_bfERhk6D817JJ9RcfcY4toTT=s1352)

*Tapping the icon triggers a menu. Choosing a menu option doesn’t change the icon generating the menu.*

> 图像说明：The overflow icon remains the same, even after the menu is opened.

### Single- and multi-select menus

Menus can allow either single-select or multi-select actions:

- **Single-select** menus can have one item selected at a time. When a new item is selected, the previously selected item is automatically unselected.
- **Multi-select** menus can have many selected items. They stay open until the person dismisses the menu.

[More on selection accessibility requirements](/m3/pages/menus/accessibility#149778c9-eb42-4a56-8a0b-9932181ac2cd)

![1 menu for dietary options shows a single selection, Vegan. Another menu shows Vegan and Nut-free selections at the same time.](https://lh3.googleusercontent.com/7mGi8o_TLv_8CNCDdpBjJT9r_vso1HpSU4wMy72jmo_YIHnZ29X-itpIIk7NDhfCv5YQ38_aTz1EMsu51TzMGsc0Sq0SK2n5o_HTE8PpvwI=s1352)

*Menus can be single- or multi-select*

> 图像说明：1 menu for dietary options shows a single selection, Vegan. Another menu shows Vegan and Nut-free selections at the same time.

## Focus

When a menu has multiple submenus, focus follows the current hovered or focused submenu.

**Shape morphing**

As a person moves from one submenu to the next, the corners of the focused submenu become more rounded, while the unfocused submenu becomes less rounded. This adds a dynamic quality to menu interactions.

[▶ 观看视频：On a custom menu, the corner shape changes to indicate focus as the cursor moves across submenus](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmhloky2g-GM3_Menus_Guidelines%2031_IA_v01.mp4?alt=media)

> 图像说明：On a submenu next to a main menu, a selected item’s corner shape expands for added emphasis.

## Density

On web only, density levels control the spacing between elements. Increasing density decreases the top and bottom padding. [More on layout density](/m3/pages/understanding-layout/density)

![4 menus becoming increasingly dense and compressed.](https://lh3.googleusercontent.com/-qddm0_R7jqzy1ag4Q0IDWjHuW56RsRAYNQSbrwab-lIT4FbB_jm3k91mRUZlUbUGotwmmIvwACL8fPgCo2Wb9jatePNhnpLrTu6lef_RE2k=s2048)

*Density of menus from 0 to -3*

> 图像说明：4 menus becoming increasingly dense and compressed.

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/menus/accessibility -->

## Use cases

People should be able to do the following using assistive technology:

- Navigate to, open, and close a menu
- Navigate between and select menu items

## Interaction & style

Menu items need certain cues to clearly show when they're selected:

- By default, menu items change shape and color when selected
- The default color contrast is 3:1 between selected and unselected menu items
- It's recommended to include another visual cue, like a checkmark

![A state dropdown menu with the selected item Alaska highlighted in a vibrant color, with a checkmark icon.](https://lh3.googleusercontent.com/sQHnduUnTdZmXVul2Np64bpBWRigAhD_49ObKd4Ks5y6nO0DHiY9tADgizMA9vOTkfNS_w-InRysGae7hxIwcyap_iuISouSE2W03bRdQWM=s1352)

*Use multiple visual cues like color, shape, and icons to show that an item is selected*

> 图像说明：A state dropdown menu with the selected item Alaska highlighted in a vibrant color, with a checkmark icon.

## Flexibility & slots

Use caution when adding slots to menus:

- Make sure the menu remains accessible
- Elements must follow the rules and interaction patterns of the menu component
- Keep the same menu item padding
- Targets should be 48x48dp or larger

Don't add buttons, switches, or other direct actions into the menu item. Nested elements should only perform one action. Adding multiple actions can break keyboard navigation and screen reader functionality.

[More on slots in menus](/m3/pages/menus/guidelines#8a1684bb-99a5-4a73-91a0-068d0b406127)

![1 diagram and 1 menu showing icons in each item’s leading slot.](https://lh3.googleusercontent.com/DF5Do3gI7P5jXXSMBRndIz2CUWSfGT8R-EGVrP1JV9C7_ubPVC6RH82mkSr03GgeLn71PAAuR212Z6RwADh47RfyIzQMUCFGt5GQosZmd0kMCg=s1352)

*Reserve the use of slots for use cases that maintain the menu’s accessibility and functionality*

> 图像说明：1 diagram and 1 menu showing icons in each item’s leading slot.

## Focus

**Initial focus**

When a menu opens, focus should be placed on the first menu item. This allows people using a keyboard or other assistive technologies to begin navigating the menu immediately.

**Exiting a menu**

People expect to exit a menu by:

- Selecting an option
- Tapping **Escape** or outside of the menu
- Using the system back button

Where focus is placed after closing the menu depends on the app.

![4 common keyboard navigation methods for menus on Android and web.](https://lh3.googleusercontent.com/aQ5x-hX503sjIQ6kiM---FLsFn6DEDmlxySxWbh6Q3SO2R0g5mEYgvdFz68gMFLNJtxKMt5OvssOjjnxJ-puzf4lWMIt7c2sRCFbJLre0gGFVw=s1352)

*Keyboard navigation on Android and web: Tab to select a menu item Space or Enter to open a menu Space or Enter to select a menu item Escape to close a menu*

> 图像说明：4 common keyboard navigation methods for menus on Android and web.

## Keyboard navigation

| Keys | Actions |
| --- | --- |
| Tab | Focus lands on menu |
| Space or Enter | For closed menus: Opens menu or submenu For open menus: Selects a menu item |
| Up and Down arrows | For closed menus: Opens menu For open menus: Moves focus to the next item |
| Left and Right arrows | Opens or closes a submenu |
| Letters | Focus moves to the next menu item starting with letter |
| Escape | Closes menu |

## Interactability

Disabled menu items can receive focus but aren't selectable.

Dividers and gaps can't receive focus.

![A disabled menu item “Share” is in focus.](https://lh3.googleusercontent.com/zFWDsJ20BD_lyiIj5O4Bg1acpMuGjiUbSCI1F2JAOMWKbpMrN6lB23HHJu1yki-DPHhjhJyxUkmDMfR4fA2JUIgu2mZRUT0FCTNBoAMILQfgiA=s656)

*Disabled menu items can receive focus*

> 图像说明：A disabled menu item “Share” is in focus.

![A divider with focus.](https://lh3.googleusercontent.com/61KXVWQF4tZC1txPSPZPTwuBgJjR-vOWWvwgb0fszp6EAGJK2SpMF16YOaJF_QugucYdNnLhDOMvHhJ_mF4UYW8KZWh_b7q9YXQTjeuxxiGi=s656)

*A divider or gap can’t receive focus*

> 图像说明：A divider with focus.

On web, submenus have a **magic triangle** behavior for more intuitive mouse navigation.

This keeps the submenu open when the mouse moves within a triangular area between the triggering item and the submenu.

[More on submenus](/m3/pages/menus/guidelines#5b3a92ec-a694-4ea7-87ad-0fbf87344cab)

[▶ 观看视频：The magic triangle keeps a submenu open when the pointer travels outside the triggering item](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmhkkuch7-GM3_Menus_Accesibility%2006_IA_v02.mp4?alt=media)

> 图像说明：A menu opens a submenu, and the pointer moves in a triangular area to the submenu item “Custom font family” without closing the menu.

## Labeling elements

Accessibility labels are used with assistive technology devices like screen readers.

The accessibility label should be the same as the menu item text.

The role is [dependent on platform](/m3/pages/menus/accessibility#9c562e2c-da3a-4212-a2e3-ac91ba450b65).

![A “Preview” menu item has an accessibility label of ”preview”.](https://lh3.googleusercontent.com/SCmn0eyaToNj9POICghQ1Ph-orE6H0lcIip81WK_V3GYl8wML5VwHhvja2KSSn0Gv_di-1_uV7kyjK83z_hQlsCmdJjkhP1Yc5Hjcl6ik2g=s1352)

*The menu item’s accessibility label aligns with the UI text*

> 图像说明：A “Preview” menu item has an accessibility label of ”preview”.

| Element | A11y label | Role (Web) | Role (Android Views) | Role (Jetpack Compose) |
| --- | --- | --- | --- | --- |
| Menu item text | Preview | Menu item | Generic actionable element | Generic actionable element |

For menu items with text and an icon, the icon’s accessibility label should be marked as **decorative** to avoid redundant verbalizations.

![A menu item icon of an eye next to the word “preview” has a note of “Decorative.”](https://lh3.googleusercontent.com/lf56SOWn6IPNJYyqnQNKPoX_XKNXWT2a3u4cO-AkRw_3g1G-Pbx8PmlQEQ7tnoZe0R_-4T02ZnVrJ4fsrWVRxp7c_sgkvyRfKrysfDOCUOGB=s1352)

*For menu items with text and an icon, the icon’s accessibility label is decorative*

> 图像说明：A menu item icon of an eye next to the word “preview” has a note of “Decorative.”
