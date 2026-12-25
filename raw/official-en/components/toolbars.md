# Toolbars

> 来源：https://m3.material.io/components/toolbars ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-07-28T08:14:38.340Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/toolbars/overview -->

- Two expressive variants: **docked toolbar** and **floating toolbar**
- Use the vibrant color style for greater emphasis
- Can display a wide variety of control types, like buttons, icon buttons, and text fields
- Can be paired with FABs to emphasize certain actions
- Don’t show at the same time as a navigation bar

![2 variants of toolbars.](https://lh3.googleusercontent.com/VkFiB4CzbcDGeISigYXn_zdLs8FDSztakrEJGojYS1k6n8RqTtl4P9G0TguHjXvjSxW8wDH8Q2vDHvbmcUfPoVSizKSZF-jMpImK0hLqzYk=s2048)

*Configurations of floating toolbars*

> 图像说明：2 variants of toolbars.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Jetpack Compose | Jetpack Compose - Bottom app bar | Available | [打开](https://developer.android.com/develop/ui/compose/components/app-bars#bottom) |
| LIT_IMPLEMENTATION | Web | Unavailable | — |
| Android / MDC | Android Views (MDC-Android): Expressive - Docked toolbar | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/DockedToolbar.md) |
| Jetpack Compose | Jetpack Compose: Expressive - Floating toolbar | Available | [打开](https://developer.android.com/reference/kotlin/androidx/compose/material3/HorizontalFloatingToolbar.composable) |
| Android / MDC | Android Views (MDC-Android) - Bottom app bar | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/BottomAppBar.md) |
| Flutter | Flutter - Bottom app bar | Available | [打开](https://api.flutter.dev/flutter/material/BottomAppBar-class.html) |
| Android / MDC | Android Views (MDC-Android): Expressive - Floating toolbar | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/FloatingToolbar.md) |
| Jetpack Compose | Jetpack Compose: Expressive - Docked toolbar | Available | [打开](https://developer.android.com/reference/kotlin/androidx/compose/material3/FlexibleBottomAppBar.composable) |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |

## M3 Expressive update

The **bottom app bar** is no longer recommended and should be replaced with the **docked toolbar**, which functions similarly, but is shorter and has more flexibility. The **floating toolbar** was created for more versatility, greater amounts of actions, and more variety in where it's placed. [More on GM3 Expressive](https://m3.material.io/blog/building-with-m3-expressive)

Variants and naming:

- Added **docked toolbar**to replace **bottom app bar**

  - Size: Shorter height
  - Color: Standard or vibrant
  - Flexibility: More layout and element options
- Added **floating toolbar** with the following configurations:

  - Layout: Horizontal or vertical
  - Color: Standard or vibrant
  - Flexibility: Can hold many elements and components. Can be paired with FAB.
- **Bottom app bar**is still available, but not recommended

![2 examples of toolbar variants.](https://lh3.googleusercontent.com/z-8TQhAMonkaULVl0NHZRuUYZGVDJoRl22HAnrAEcrvLKzcC8QX2grC3HHb3mGbE9wdrtT_PJbVOJDNlXEBysQpINuaQpBCGxv084G1Ay1biMA=s1352)

*Floating, vibrant color scheme and paired with FAB Docked with embedded primary action instead of FAB*

> 图像说明：2 examples of toolbar variants.

## Differences from M2

- Color: New color mappings and compatibility with dynamic color
- Elevation: No shadow
- Layout: Container height is taller and the FAB is now contained within the app bar container

![M2 bottom app bar.](https://lh3.googleusercontent.com/B_iQZTlWsQRrXKwvugKvySX_DXG43cCB8I3lh87IqFwdsSmOmBjjlCmZbVxXBPPHCp3l_yUprR8UCuyk-iao8_MdMvQ6TxX4q80Ayu0_56Sz=s1004)

*M2: Bottom app bar had higher elevation of 8dp and didn't contain the FAB*

> 图像说明：M2 bottom app bar.

![M3 bottom app bar.](https://lh3.googleusercontent.com/ZhH9R-MZyKtpb_DZO_JfbhEFT8M-JBTQ--4N4QXp1D_jDZmSU_O1vejCVb2EYbEJJRNoH9uwBxlWn9ziUs3qgKW5OpvVN0CUeaoKTt8N-y7vjA=s1004)

*M3: Bottom app bar has new colors, a taller container, no elevation or shadow, and contains the FAB*

> 图像说明：M3 bottom app bar.

## Specs

<!-- canonical tab URL: https://m3.material.io/components/toolbars/specs -->

## Variants

![2 variants of toolbars.](https://lh3.googleusercontent.com/j7SkkZwP6mNfPUFrpFyRIcGSsfI3_5Kv8VI0whqh3B1cGJq3v0lx_xaG3wOnjjjRl6GIEV4EZATztyOcGm6n3BbHH6QXE4KMPnSmk1EmvGpm=s2048)

*Docked toolbar Floating toolbar*

> 图像说明：2 variants of toolbars.

### Baseline variant

The baseline bottom app bar is no longer recommended. It should be replaced with the docked toolbar, which is very similar and more flexible.

![Baseline bottom app bar, which looks like the docked toolbar, but is not recommended.](https://lh3.googleusercontent.com/tIdFhkPyYLLkFb4gUvrKPLzfIPcmAx4al6ORcGUGmS8oukJMF7ZzittOV7r-Nxwq0V63i9VTRfaVICziXGg4J8hd5TKaoZaDr28KS-7jQkI=s2048)

*Bottom app bar (not recommended)*

> 图像说明：Baseline bottom app bar, which looks like the docked toolbar, but is not recommended.

| Variant | M3 | M3 Expressive |
| --- | --- | --- |
| Docked toolbar | -- | Available |
| Floating toolbar | -- | Available |
| Bottom app bar | Available | Not recommended. Use docked toolbar . |

> Note: star Note: Implementation differs per platform. On Jetpack Compose, the floating toolbar is a separate component from the docked toolbar and bottom app bar.

## Configurations

![Color configuration of toolbars.](https://lh3.googleusercontent.com/o4tXTZsCpct2GOpIk9NZcIqwhbbw1CLCMMGKI8rjcbmGoiECpJUHMaKtCGRJ_bL-ngPgBlo5zJAj0wdfLm7PRdk93iZI0BvB08Ull7JZB7SqoQ=s2048)

*Standard and vibrant toolbars Vertical floating toolbar Floating toolbar with FAB*

> 图像说明：Color configuration of toolbars.

| Category | Configuration | M3 | M3 Expressive |
| --- | --- | --- | --- |
| Color | Standard (default) | Available as bottom app bar | Available |
| Color | Vibrant | -- | Available |
| Floating toolbar layout | Horizontal (default) | -- | Available |
| Floating toolbar layout | Vertical | -- | Available |
| Other elements | With FAB | Available as bottom app bar | Available* |

> Note: star Note: *Implementation differs per platform. On Jetpack Compose, floating toolbar with FAB is fully supported . On other platforms, each component needs to be added separately.

## Tokens & specs

Browse the component elements, attributes, tokens, and their values. [Jump to baseline bottom app bar specs](/m3/pages/toolbars/specs#ad142675-3e3b-43b8-ba53-12c1f0b7138d)

_Interactive component token table (Toolbar - Color - Standard, Toolbar - Color - Vibrant, Toolbar - Docked, Toolbar - Floating, Toolbar - Floating - FAB) archived as `raw/source/dsdb/TOKEN_TABLE.2956a7939bf0879c.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Anatomy

![2 elements of a toolbar.](https://lh3.googleusercontent.com/q5KTYC5SjXAnSvSVvP72h2InKksCupfh4xqfQsa8eqO3ImcNxSiNEvyVzwrM54a_bgMyYUG2oOrljsquGFjeuEhoQ-lfYIhLhcYRjTURpOs0mQ=s2048)

*Container Placed components*

> 图像说明：2 elements of a toolbar.

### Flexibility & slots

When configuring a toolbar, think of it as a container with several slots.

Each slot can be a different element. The most common elements are icon buttons, buttons, and text fields.

![A toolbar with 5 slots, conceptual spaces for UI elements, next to each other.](https://lh3.googleusercontent.com/U8tAffspM1NK0nWpYaxRxJHvPJOXWBX8GEuuEMeW6b-RjRo7OKtlMaYohHO-8Rn9QzwodfT_aJgLSocPQnHQDqhiMpfonWKsTd8XBUj-kKs=s1352)

*A toolbar is essentially a container with configurable slots*

> 图像说明：A toolbar with 5 slots, conceptual spaces for UI elements, next to each other.

## Color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview)

### Standard

![4 color roles in the standard color scheme of the floating toolbar in light and dark scheme.](https://lh3.googleusercontent.com/vnb-hvZkhHov6Q_xpnqsRpE-v1-ahJAuOOAS49Uw7K1JgYNot331UJ_viioRQnCmG5c_kqdBCgTXYkFkIfdYmd2lUUnIiqJes4VaQa_i30dvYg=s2048)

*Standard color schemes and icon button types: Surface container Filled button (Primary, On primary) Toggle tonal button (Secondary container, On secondary container) Standard button (Primary)*

> 图像说明：4 color roles in the standard color scheme of the floating toolbar in light and dark scheme.

### Vibrant

![4 color roles in the vibrant color scheme of the floating toolbar in light and dark scheme.](https://lh3.googleusercontent.com/MSHjbfagavP64_aZ8he_iw3phiUh6IkZDUjRhPkoMvHcSGsAh-0j3khoUTMDeaPdCVcRwhCp9XyMVOQuvKVvIDxcYcqgTe1tZ5YBzAxchYzx=s2048)

*Vibrant color scheme and icon button types: Primary container Filled button (Primary, On primary) Toggle tonal button: (Surface container, On surface) Standard button (On primary container)*

> 图像说明：4 color roles in the vibrant color scheme of the floating toolbar in light and dark scheme.

## Measurements

By default all toolbars are 64dp high, center-aligned, have equal padding between items, and have a minimum outside padding of 16dp.

### Docked toolbar

![Default internal padding of a docked toolbar.](https://lh3.googleusercontent.com/Eovie9hEPA5n7suVT8sw4C5TaWOwLmXIl0J3WBMBVOcBFDGyGqhwTTePHEyqXbPNsWb4kH1PH0QZ0llhRfnV9iozSM-bZFjevV4HNZio2qCD=s2048)

*Default margins and padding Margins and padding with leading, middle, and trailing content*

> 图像说明：Default internal padding of a docked toolbar.

![2 docked toolbars with different margins and alignment.](https://lh3.googleusercontent.com/Vsgw_yvIWA9pxAKEs4qmxtfhofUIoJnSXq6bO3_6v_OmMq4BZhQnS5FaT70GZEHJOzMm7DPuYd-ZUVsVtbJ1WuLqVCQ9khS6P6J8EMzlyOo=s2048)

*Alignment and padding can be configured to create unique layouts: Left and right alignment Center-aligned, 8dp padding between items*

> 图像说明：2 docked toolbars with different margins and alignment.

### Floating toolbar

![Diagram noting margin around edge of floating toolbar.](https://lh3.googleusercontent.com/BmOWzjQZ3a-oyRtJT94Nez52vT0DHXNgDWueCiIVnteA35K89UKvwAP_gs8fdqn450QEN9oEnw_yWK0oIKbqEZ9xhqope0Jt4C0lM83X4pc3ng=s2048)

*Default padding of floating toolbar*

> 图像说明：Diagram noting margin around edge of floating toolbar.

![Diagram noting layout measurements.](https://lh3.googleusercontent.com/OStcy-GlT-NRB63inDLnhvNm3czBqigQcIhixAV3N7fMvikSrBtiJtNJc_r0m8yP6nyxDkzhLQnsxBdp_FG6qDARNyB0S52U-CDXNkkG89E=s2048)

*Floating toolbar size and padding measurements*

> 图像说明：Diagram noting layout measurements.

![Diagram noting layout margins.](https://lh3.googleusercontent.com/l1zIH0wA5J3kRRwuwvmIpG4gmlFXXYK88L4lF0q5vQ0_ThjPiPwpPJk0mOT8zbMyO20rMum-TPkHfY651sPtrWzVPiiVl7MXQxtWq3IthryT=s2048)

*Floating toolbar margins*

> 图像说明：Diagram noting layout margins.

---

## Bottom app bar (baseline)

![Diagram of bottom app bar indicating the container.](https://lh3.googleusercontent.com/XW6h1Afu7o0EPJEU5KC5OEODx1r67sQMqU9pUmqzyOAPy1b_y8-pMDrw-GqoWeSbEXhBR7cA_qDpTDdG8qwlAYoSH0Vc9jh5lviGtvZ76pekyw=s2048)

*Container*

> 图像说明：Diagram of bottom app bar indicating the container.

### Tokens & specs

Bottom app bar tokens are in one token set.

_Interactive component token table (Bottom app bar (baseline), Toolbar - Docked, Toolbar - Floating, Toolbar - Color - Standard, Toolbar - Color - Vibrant, Toolbar - Floating - FAB) archived as `raw/source/dsdb/TOKEN_TABLE.2956a7939bf0879c.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

### Color

Color values are implemented through design tokens. For designers, this means working with color values that correspond with tokens. In implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview)

![Diagram of bottom app bar indicating its color mappings.](https://lh3.googleusercontent.com/RDMrnLfQpoptezvVbHosgCQV_qq-MEVY3hKWH4U1fo8wYZLg0Zv4Z1jqiQT1FxojqUYoCEZ8lekjZ3SYJe3-vuO50wNCzsNx7lBpp6iWgqN0rQ=s2048)

*Bottom app bar color role used for light and dark themes: Surface container*

> 图像说明：Diagram of bottom app bar indicating its color mappings.

### Measurements

![Diagram showing layout values and paddings for bottom app bar.](https://lh3.googleusercontent.com/42HaRTtyV44uEgw2rZzgGwWNqlOy1g0mCiaUjMy7iuiG2lAJ4ACu5xe9PEJgOfE2PFIJ_8TjIRqrk75Wc2YmtrtcrYklJzE3nSV8HbBbW7Y=s2048)

*Bottom app bar padding and size measurements*

> 图像说明：Diagram showing layout values and paddings for bottom app bar.

### Common layouts

![Side by side view of bottom app bars in different configurations.](https://lh3.googleusercontent.com/JvPTixMCyejczwwssuEezKtZO-2y_RmCjTIrMEpHFu5HOAApXlYpEt-Pq3GV4Bd1LJQlgRd4O3PPpK7YpOkaQMUvEo3Sg2E1I8iLh56BNKvC=s2048)

*Icon buttons and FAB Icon buttons and no FAB*

> 图像说明：Side by side view of bottom app bars in different configurations.

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/toolbars/guidelines -->

![5 toolbars of various colors, elements, and actions.](https://lh3.googleusercontent.com/T5FnQg-aZYXETAP1idAV883jpf3dlDdGE1V9PieU_EY2Vvt1hHVGDyYcxze4MjBennugZT0pdBd4MZEV18LOMwinq2zZCkPgaa5gvJy8ZRWFMg=s2048)

*Toolbars can be used for a wide variety of use cases*

> 图像说明：5 toolbars of various colors, elements, and actions.

## Usage

Use a toolbar to provide actions related to the current page.

Toolbars can contain many actions and can scale to show more actions in larger windows.

![Vibrant toolbar at bottom of mobile screen.](https://lh3.googleusercontent.com/WkZNfmK2ID_Sg7a3aIpUapGSpRuqZy9R5-uLvaW5Xxa8-dVi1qqkKdK2aRrpbKh3a-WHak1n1f4OWQlDVPQMHzNnW25nTaIyGXhiANWej51C=s1352)

*A toolbar provides actions related to the current page*

> 图像说明：Vibrant toolbar at bottom of mobile screen.

There are two variants of toolbars:

- **Docked toolbar** 
  Spans the full width of the window. It’s best used for global actions that remain the same across multiple pages.

- **Floating toolbar** 
  Floats above the body content. It’s best used for contextual actions relevant to the body content or the specific page.

The baseline **bottom app bar**is no longer recommended, but is still supported.

![Docked toolbar example.](https://lh3.googleusercontent.com/lxoOlMzgfQPG5scYi5TeVGougQEdoCKtCYvi0-X_X-WIXC4GifseUSS9nyezdsbeRUzvyxtmDeQsYT8Op6SJZwHU-LOHNOZCVw7XQNbEqAW3=s1004)

*Docked toolbar shows global controls*

> 图像说明：Docked toolbar example.

![Floating toolbar example.](https://lh3.googleusercontent.com/1g8r5EzaowpMbUhQmWnj8BVEnFFkv9MYMBPCej7LDJPRebS55eHHjd89EIcpfQZ5qykUeeytx-RbVL5pgifCHaxHHfqAoe9Bi0V64uiBRW8c=s1004)

*Floating toolbar show controls relevant to the current page*

> 图像说明：Floating toolbar example.

When actions don’t fit in a toolbar, add a menu.

![Toolbar showing local navigation.](https://lh3.googleusercontent.com/tM8MxjBGtlbxdgXNeRhGox77eKeACX3a-0kNuEVANU-C-VPvW1BKbrRt6nraOnyGKZKKUY3T2ecWJpMgDlQRWJlboUoxLpij7MVcmx1midJb=s1352)

*Toolbar actions can open a menu*

> 图像说明：Toolbar showing local navigation.

There are two color configurations:

- **Standard** 
  A low-emphasis color scheme best used for focusing attention on the body content.

- **Vibrant** 
  A high-emphasis color scheme that draws attention to the controls. It can also indicate a temporary change in the page behavior, such as entering edit mode.

Consider using alternative color roles to create greater or lesser emphasis depending on the needs of the app. Experiment with different color roles to achieve different effects.

![Toolbar with low-emphasis controls.](https://lh3.googleusercontent.com/IpZ5f99pQu8lw_caGdhxssKvU9Ua0OjEa_vlzmJcbbnhehGEmJtpHqk4Z7V1JXOW63DlmH5bpq_-0WEQah5pxiEJDawI9tmHu4ArZ0x7woqt1Q=s1004)

*Use the standard color scheme to draw focus to content outside the toolbar*

> 图像说明：Toolbar with low-emphasis controls.

![Toolbar with high-emphasis controls.](https://lh3.googleusercontent.com/j2-Q7iL0IEg-Os3rrS311jk_VIhge4wrSPxvyk_mhdDq63Fhj7M67Cur2YrZOh1XZ5eSYgtgxPVplHN1TR6nLQo27r6mLEz1FukdM254exBX=s1004)

*Use the vibrant color scheme to emphasize controls or actions*

> 图像说明：Toolbar with high-emphasis controls.

### Toolbars & navigation bars

The toolbar and navigation bar are both placed at the bottom of the window, so should **not** be shown at the same time. Show the navigation bar on primary pages, and toolbars on subsequent pages with actions.

![A navigation bar shown on the main email Inbox page, and a toolbar shown when reading the email.](https://lh3.googleusercontent.com/VjgaT_lJbDLBHECYfuBQLqoNAiW2SE_2OdeT6cUgaB6oGqEBsxKedLQ8O4aGbDRPr_Vi5njUiug8sn7rxOR5hicGOv9abcWQ75BSUUMRDTJR=s2048)

*Navigation bar on a primary page Toolbar on a secondary page with contextual actions*

> 图像说明：A navigation bar shown on the main email Inbox page, and a toolbar shown when reading the email.

Floating toolbars can be used as tabs between related subsequent pages in the product hierarchy.

This helps group similar pages together, and shows that the selection affects the body content underneath.

![Floating toolbar with secondary navigation labels.](https://lh3.googleusercontent.com/vDXDFXTqxNOyHwsgM9SQ2gz_Z7AQmePcXKY5o0z4X5lxAcoiAqcJXI_E1qFf4OnYnCw5KGI007VZhFsH-UuuUeSWx4OaoUTNwO-5iHbbZjzb=s1352)

*Keep navigation distinct, and use a toolbar to display local navigation on a specific page*

> 图像说明：Floating toolbar with secondary navigation labels.

Consider the existing app hierarchy when using a toolbar for local navigation. 
Avoid redundant or confusing navigation combinations in the same view.

![Floating toolbar with secondary navigation labels displaying above a bottom navigation bar.](https://lh3.googleusercontent.com/rpc2RUo7btc7CbNg8V_7Kj4TOqJXSxSENrURRBCLAe_vHaB3B00SO_OXyt7XN0HIzxXF6MF5DEu9mFcHPa_Uf3LGyDssOIcGBlmA01rGBMZHXg=s1352)

*Don’t show a navigation bar and a toolbar with navigation controls at the same time*

> 图像说明：Floating toolbar with secondary navigation labels displaying above a bottom navigation bar.

## Anatomy

![Diagram of toolbar layouts.](https://lh3.googleusercontent.com/KyzP3gUnDzu27ndradWDXuzvXC-eX025OZgwXHrUYweGzwmBbOHDu8Dy2a0u1D5wLiVdkzw1R1SpH0AFxH_8JSlZIjtyFxb31pmSyra1DL9s=s2048)

*Container Elements*

> 图像说明：Diagram of toolbar layouts.

### Container

The docked toolbar’s container spans the full width of the window. 
Avoid applying rounded corners to the container. This can imply the container expands or changes upon interaction.

![Docked toolbar with square corners.](https://lh3.googleusercontent.com/ybnMs14PHp7FZggo8sIw79fM0AzjlhsviHgNzLPOYkVmvKjZiQNmT_IUX9Yp5tsVqDmQo5sfY2jYMcVz7BbyUTjrkpmfiCg4QEmAM6dGHVxR=s656)

*Use straight corners for docked toolbars*

> 图像说明：Docked toolbar with square corners.

![Docked toolbar with rounded corners.](https://lh3.googleusercontent.com/nimqMyB0dxgOhnaq0XC-yYN93L2HAe3g8WJQPfOBtiE_doGYYhhEBEDHb7HX7OJ__0AkIsGJh13thxM6h-hB_Rs_4VhHBCs4cpiwiPblz7Q=s656)

*Avoid modifying the container shape*

> 图像说明：Docked toolbar with rounded corners.

As long as there's a minimum of 16dp padding on the leading and trailing edge, arrange controls inside however you see fit. The 32dp padding between items is just the default. 
All elements need a minimum 48x48dp target area to be accessible.
Be cautious of including too many controls as it can be overwhelming.

![Docked toolbar with too many controls.](https://lh3.googleusercontent.com/YD38THkUX7Eb6Z5QbEcoZcmx4_nW-m5q-BZNCiiv-rZ-f86tZOch8Pj7Nee86FAouQgtYaok0JbIsfpqjBd4QKH1JRcQp8iZh8Cr8gl5xXX0aA=s1352)

*Don’t overwhelm people with too many controls*

> 图像说明：Docked toolbar with too many controls.

The floating toolbar’s container should be fully visible on screen. If more actions are needed, use an overflow menu.

![Floating toolbar with overflow menu icon.](https://lh3.googleusercontent.com/bixYvOXs4Zpp_ukoeu3OqLOYE7gCe8_fwTsQiYszIDuJQADAz0J5LB_jOc2Yd4N-mcLXedUyM1vDO5sbrvcm5swX_f9rq3HOOJ5ytOK6xYC9=s1004)

*Choose the most essential actions to show on screen by default*

> 图像说明：Floating toolbar with overflow menu icon.

![Floating toolbar that expands off edge of screen.](https://lh3.googleusercontent.com/k-d0FKFeaSEra0F5lxGMxKBp-Bl45yIvy9vkmRXWZBuV00CSl4pwegrPxJE7DfQyjnTxLY5BUb74YAi5Wfrv5tO4KiVhxubQf4ZXyu0iB0mr=s1004)

*Floating toolbars shouldn’t exceed the edge of the window or pane*

> 图像说明：Floating toolbar that expands off edge of screen.

#### Elevation

Floating toolbars have elevation by default. 
If the content beneath the toolbar is visually distinct, elevation can be removed.

![Vibrant floating toolbar that's easy to see in front of a neutral text background.](https://lh3.googleusercontent.com/imuqEVFKzYpvwaExtKPyfe6ijpfbOQvaXEi96cH41Kk7_Pr7WM21PrK2_zpdhrT5WGu_qxJ5qJlg3BQmcxw9yBbujmsPj69GWvpnAiUN-xqs=s1352)

*The elevation on floating toolbars can be removed if on a visually distinct background*

> 图像说明：Vibrant floating toolbar that's easy to see in front of a neutral text background.

### Flexibility & slots

When configuring a toolbar, think of it as a container with several slots.
These slots can be populated by buttons, icon buttons, images, text fields, or any kind of custom component.
Icon buttons provide an even hierarchy of controls. Mixing in a filled icon button can help add emphasis to a single action.

![5 toolbars with slots, and various combinations of buttons, icon buttons, filled icon buttons, and text fields.](https://lh3.googleusercontent.com/7GXFSaUM_Mq0_CUcDkLxSw-Dl-7pySkCYlwWHj3t7S02gaXSNOzmXYOqJlsfQgr2M0O66VDoImi8GktbiIPhU8s-OmMWFynPZBzmFKFamUKJ=s1352)

*Toolbars are made of slots that can contain many kinds of actions*

> 图像说明：5 toolbars with slots, and various combinations of buttons, icon buttons, filled icon buttons, and text fields.

Visually emphasizing a single action more than others is an effective way to create hierarchy and guide people to controls they use most often. Avoid emphasizing more than one action at a time.
Some common ways to add emphasis to toolbar actions include:

- Use different icon button color styles, such as filled, tonal, and standard
- Customize the color roles of a single action, such as a primary or secondary palette
- Use wide and narrow icon buttons
- Pair the toolbar with a FAB

![2 floating toolbars, 1 with a filled action button and 1 paired with a FAB.](https://lh3.googleusercontent.com/RNQZHJPsB_aWnol4jZnG1IbO6I-S5KO3R2sV0t_6ra1C9-i0j4fs9M7WXHY3cApzH3EyMUZEHa3HiHhvDcbSK4vFH9SLgcZVw2Khhtm_1I5P=s1352)

*Two different ways to create a high emphasis action in toolbars*

> 图像说明：2 floating toolbars, 1 with a filled action button and 1 paired with a FAB.

![Floating toolbar with primary action and FAB.](https://lh3.googleusercontent.com/n-J1betHQeNA0hY-j-pGhQKqbFLj-LXkepRgjDQQLPKmpq67-ieG5n8PjgExTBgiow4zLnwNHdALLG-5SpHZtqnQWYBuXGCYMgY3AUn9Jdk=s1004)

*Don’t emphasize multiple buttons with bold, primary colors, such as a button and FAB together. Emphasize one action at a time.*

> 图像说明：Floating toolbar with primary action and FAB.

![Floating toolbar with different control designs.](https://lh3.googleusercontent.com/hhf5EUCAsMnkEZPPT76WtEGTcv39PU5eEt6qDNnr6I1YQ0PaMOc-tT2NssbpUPeMxS8qIhDfqoMOqfzO6Vtv7Ivur0XcddNeTE0TEPuFIkVUcw=s1004)

*Avoid mixing too many different controls in the same toolbar. A consistent control design keeps things clear.*

> 图像说明：Floating toolbar with different control designs.

Avoid using square icon buttons in floating toolbars. Their square shape conflicts with the fully-rounded shape of the floating toolbar container.

Square buttons can be used in the docked toolbar.

![A floating toolbar, which is rounded, with squared icon buttons inside.](https://lh3.googleusercontent.com/V2QDS8MoLkjeLm9iFHO_xxeNTCcHFkQg7ONJmJ3vuiJSJw14QwdBPXX70bjK7_auTPrCKra9YUJJJj0TX40GyWQDB-juwNpUpwu-XcklUDxu-A=s1352)

*Don’t use square filled icon buttons in floating toolbars*

> 图像说明：A floating toolbar, which is rounded, with squared icon buttons inside.

### Floating toolbar with FAB

A FAB can be placed next to a floating toolbar to present one high-priority action alongside a unified set of toolbar actions.

Use a FAB for the highest-priority action in the view, or to complement the controls.

![3 toolbars paired with FABs.](https://lh3.googleusercontent.com/wWOlcW7SY4RRpoat9i4bdvRAeCS7ylQlgYeLD7w__uqT6x1NH-b3RSDzBQ3h-w9gzInT74ZWslXofH_dYzCyVx6YUY7QZf36im2jXzdA6QCd1w=s1352)

*Floating toolbars can be paired with FABs*

> 图像说明：3 toolbars paired with FABs.

## Position & orientation

Only place docked toolbars at the bottom of the window.

If using other bottom-aligned elements, such as a navigation bar, don't use a docked toolbar.

![Docked toolbar on mobile.](https://lh3.googleusercontent.com/FTk8HT2NjKo52Bi3vkYHJJPmpdtqGuEUcjt5nTAfvLP6i76qqs-bIv9gN9crjhGyDmIOj_TfB-ExQCN9pdCa6dGTh0PmQAhjVA5lClF6eXwU=s1352)

*Docked toolbars are always at the bottom of the window*

> 图像说明：Docked toolbar on mobile.

Floating toolbars can be horizontal or vertical. 
Horizontal toolbars should have a minimum 16dp margin from the edge of the window.

![Floating toolbar on mobile.](https://lh3.googleusercontent.com/MQ_oeKlf61ZSrDXACTQ3sUACVx29ZE4mc21A8BjFA6vUg7Cp0S2wGNzXTyT09yYUnZeGJdhxvCcXvxzFIMTPSZ-tMVz7nrzUO282MOVUaMQ=s1352)

*Horizontal floating toolbars should be at least 16dp from the edge of the window*

> 图像说明：Floating toolbar on mobile.

In larger breakpoints, floating toolbars can be vertical and placed on either side of the screen.

Vertical toolbars should have a minimum 24dp margin.

![Vertical floating toolbar with 24dp margin.](https://lh3.googleusercontent.com/vWUjRMET2nQbDFPlcHkZAAEBmVQvJSelDFy_dAvnVAmNR2YJxR0zuWcoamk4ut5vRBQqwrsevAODihsx17_YXgxlIJ1CC_ZNu4iIAlmTE88=s1352)

*Maintain at least a 24dp margin for vertical toolbars*

> 图像说明：Vertical floating toolbar with 24dp margin.

To keep vertical toolbars compact, don’t use wide icon buttons.

Use narrow or default icon buttons instead.

![Toolbar showing local navigation.](https://lh3.googleusercontent.com/rpoyCA6L2tyDeI0Quo7lkz4Vdx92LdhSSrw8YB8iaLF7XzvCuBUY2YZH7V2pIZTg8XW-GkFGB2YR_iCqa1IrqMP3IV4WsIgAsCDtdjRKXscX=s1352)

*Using wide buttons with vertical toolbars can unnecessarily widen toolbar containers and hide other UI elements*

> 图像说明：Toolbar showing local navigation.

Vertical toolbars should be positioned opposite the navigation rail to balance out the screen and keep actions easy to access.

When showing a navigation rail and vertical floating toolbar at once, use the centered configuration of the navigation rail.

![Large screen UI showing both a navigation rail and vertical floating toolbar.](https://lh3.googleusercontent.com/Iw4HPykHkNWdpvAVSW_fugsMYz-9odH7LMMLU5HoYR-pWebmc_5REKYja5EKH377KORVB72cGUDkTVqCCOWxFYy3Jg9Jcb4Q1Rk513ktYFc=s1352)

*When a nav rail is visible, the floating toolbar should be vertical on the opposite edge of the window*

> 图像说明：Large screen UI showing both a navigation rail and vertical floating toolbar.

## Adaptive design

Adaptive design allows an interface to respond or change based on context, such as the user, device, and usage. [More on adaptive design](/m3/pages/layout-overview/adaptive-design)

### Resizing

#### Docked

The docked toolbar should always span 100% of the screen width.

In compact breakpoints, elements in the toolbar should be evenly spaced.

In medium breakpoints and larger, adjust the padding between controls to create a comfortable layout. This can be achieved by:

- Centering all elements
- Customizing to center a key action, and aligning other elements to the edges

![Docked toolbar with evenly spaced elements.](https://lh3.googleusercontent.com/uVZt-WGo4JKBzE0TnViAgdWzrokWidbPMDCwS_0RxeLEsGrky2arrvWh4yGfWLLcmC4aKD2vQTX1wXx0aGd5a_pLfuXlnICuyZcHnxBeHVG5=s1353)

*Docked toolbar items should be evenly spaced in compact windows*

> 图像说明：Docked toolbar with evenly spaced elements.

![Docked toolbar with centered elements.](https://lh3.googleusercontent.com/NNRJGwICgXZ90mKVOlRGzpkFt6d2bruUcYhfmEf1pEUhqtIdb_loh8oI3R9yeWN2yna3NT3kzw6J0_PzIiLKcNvDsZWJuDGYoPXRixkOMeZ22w=s2048)

*In medium breakpoints and larger, create a spacious layout by centering all elements*

> 图像说明：Docked toolbar with centered elements.

![Docked toolbar with central action and some elements pushed to the edge.](https://lh3.googleusercontent.com/k2ykKpOSncbcN1lCTonSd9nn_wcNKMUGnzloZ-qzXcOJo2eI0ikhUV7fHHqJ6UHf02tUjvGihLsH1O3dyTBeSGWLWyyttdsLYlm2aDyCSwAN=s2048)

*Align controls to the edge of the screen to make them easier to reach on tablets, and to better highlight a primary action in the middle*

> 图像说明：Docked toolbar with central action and some elements pushed to the edge.

On web and large screens, the docked toolbar can be rounded. Dividers can be used to organize large amounts of items. Only shrink the height and use extra small buttons if vertical space is limited.

![Docked toolbar with 15 actions for text editing on large screens, organized with dividers.](https://lh3.googleusercontent.com/pJbeC_DVl_uYpFkbEjuNb9jOszAHAIRugqMUiwc6KMeO2MPZGkWvdLt5HWgM_Tjs8tHGFW5LM6pZ_ptrENzSEXaskC34JD5xbSdmupPF9eT7=s2048)

*On web and other large screens, docked toolbars can be rounded and placed in different parts of the page*

> 图像说明：Docked toolbar with 15 actions for text editing on large screens, organized with dividers.

#### Floating

The container should only be as big as needed to hold the items inside before reaching the 16dp margin.

If there’s not enough space for all items, put them in an overflow menu in the trailing slot. As the breakpoint expands, more actions can be revealed.

The floating toolbar width can also be capped to keep it smaller and hide more elements.

![Floating toolbar in compact window with excess padding.](https://lh3.googleusercontent.com/EPiqt6KtkNxgRWpf5eIMzxizjfw4PO_u9-K3QiNqOi1wkJ-2qvil8g8jTaEnQoCrsvWk_KI0VwIWAijK9LqZ1TsBbju9KwuvVCwipKxtBwmy=s1353)

*Don’t add extra space to a toolbar beyond its necessary items*

> 图像说明：Floating toolbar in compact window with excess padding.

![Floating toolbar in expanded window class.](https://lh3.googleusercontent.com/8baSyc0xPRmMvi0-xzeKtN2jYsdKsIy4_RjYKR1xsqsS7WSI5fm0DM--caj3bBh5EzjxZ-cfTU-SSQO-3FqQt6koMP2TvO3lQvHrY_upmUhG=s2049)

*At larger screen sizes, the container can display more controls before hitting the 16dp margin*

> 图像说明：Floating toolbar in expanded window class.

Vertical toolbars aren’t recommended for compact windows.
They take up a significant area of the screen and may feel visually overwhelming, especially on screens with complex layouts.

Only use them when the screen is simple or when the toolbar has a few controls.

![Vertical toolbar in a compact window.](https://lh3.googleusercontent.com/ui_bv56FDi0CBS1X9STokjwmgdrw-ZcTXsfgtfHRowdSRl19hbz2-u-wDlmrXfG5SA_mfQLV-SrfbZpFC2whoZOEH9TgOr-Gm06ne0Has-OTZw=s1352)

*Vertical toolbars can cover important content in compact windows*

> 图像说明：Vertical toolbar in a compact window.

### Presentation

In larger breakpoints, floating toolbars can be aligned to opposite edges of the screen so they're easy to reach and group similar actions. For example, consider placing the undo and redo actions in one toolbar, and editing controls like highlight, erase, and select in another. Stylistic differences can help emphasize each toolbar’s purpose and clarify hierarchy.

![2 toolbars, each with distinct stylistic treatment and actions.](https://lh3.googleusercontent.com/jb3zs6XpaVCiRo0OIx68MKeWaW_GLdJftQF5DP-CPXUEPRCIE9eVsztuBumqHqfDrGHAq__IqmG7ZC_GiHKflvus_0uwXxA1F_j9AseFmtSu=s2048)

*Multiple toolbars with different stylistic treatments can create hierarchy and distinguish different kinds of actions*

> 图像说明：2 toolbars, each with distinct stylistic treatment and actions.

Don’t use multiple toolbars in compact windows. There typically isn’t enough room on screen. 
Instead, use one toolbar for all actions.

![Multiple toolbars in a compact window.](https://lh3.googleusercontent.com/_Clu1kW-rJWJnnrS9LbGYeeaut7Or1fL1YL7t-MYwsyO3yMp-8LE7cpRfooOrn2BK6egCYAYMDJPChFvqd03PodV6kw24YV6eXtwEq-TS23Sug=s1352)

*Avoid using multiple toolbars in smaller windows*

> 图像说明：Multiple toolbars in a compact window.

Actions at the trailing edge of the toolbar can collapse into an overflow menu at smaller breakpoints, and become visible again at larger sizes.

[▶ 观看视频：Actions at the trailing edge collapse into an overflow menu](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fma1lvic4-GM3_Adaptive_ToolBar_Guidelines_37_IA_V01.mp4?alt=media)

> 图像说明：App bar resizing to wider view.

### Right-to-left languages

In right-to-left (RTL) languages, mirror individual items that need it, like icons and text direction. If the order of actions is important, flip the order of the actions as well.

![Next button is on trailing edge for a LTR language.](https://lh3.googleusercontent.com/Edtnnse97DEwTUQkA8D7kpJ27mnZfXJ6fXrVJPMdrilnLbprQLXFQMI7E5fMlX71bb3Fl85MbE9BlMcwJk9MC9UjINLFaBpAfggBhKQE9aMV=s1004)

*In LTR languages, the Next button is intentionally placed on the trailing (right) edge*

> 图像说明：Next button is on trailing edge for a LTR language.

![Next button is now on the trailing edge, at left, for RTL language.](https://lh3.googleusercontent.com/SIafxfrOn25yYTjvNYrusAnP23n0ApbJ-1yCI9iASV1NJhMAdcJIMQrNzMHdZt6_HEacEBqF4O9L212wPeKo2xS-imKcf5lZIeLQgXyitiA=s1002)

*In RTL languages, reverse the order so Next remains on the trailing edge when flipped, now on the left. Text is not translated to illustrate mirroring.*

> 图像说明：Next button is now on the trailing edge, at left, for RTL language.

## Behavior

### Scrolling

Docked toolbars can either remain on the screen during scroll, or animate offscreen.

[▶ 观看视频：Docked toolbars can animate offscreen](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm6kw6oe9-Toolbar%20GUidelines%2031a%20-%20RENDER%202x.mp4?alt=media)

> 图像说明：Docked toolbar animating off screen.

Floating toolbars can remain on the screen, animate offscreen, or collapse into a single, high-emphasis action on scroll.

[▶ 观看视频：Floating toolbars can animate off screen](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm6kwfvv5-Toolbar%20Guidelines%2032a%20-%20RENDER.mp4?alt=media)

> 图像说明：Floating toolbar animating off screen.

On Jetpack Compose, the floating toolbar can collapse to a FAB or key action on scroll.

[▶ 观看视频：Floating toolbars can be customized to do other actions on scroll, like collapse into a single action](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm6kwpm0p-Toolbar%20Guidelines%2033a-%20RENDER%202x.mp4?alt=media)

> 图像说明：Floating toolbar with several actions animating on scroll to hide all actions except the center one.

Don't collapse actions and scroll at the same time.

[▶ 观看视频：Toolbars shouldn't both collapse and transition off page](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm9ipmok3-GM3_Expressive_Toolbar_Guidelines_42_IA_v05.mp4?alt=media)

> 图像说明：A toolbar collapsing to one action, and moving off screen when the page is scrolled.

## XR

<!-- canonical tab URL: https://m3.material.io/components/toolbars/xr -->

> Note: star Note: This is a rapidly changing space. Guidelines are primarily intended for designers at this time. Find what’s implemented in code in the design kit .

Extended reality (XR) interfaces have special design requirements, like showing apps in 3D space. Material has an XR-specific toolbar with custom specs and guidance. Read [XR developer documentation](https://developer.android.com/design/ui/xr/guides/foundations) for more details.

## Variants

There is one toolbar orbiter. It closely aligns with the floating toolbar. It can be configured to be horizontal or vertical.

![Horizontal and vertical toolbar orbiters.](https://lh3.googleusercontent.com/NPkjrCVlcMYcFjhskyX68C6Ajzx22mjakvKDZAVUHBJw8EP_xCeJMvYK864Ddwt9X84QyVHllfVaEdPwFYAmtqjrhAQI_fh7tgy9m0nu5U30lg=s2048)

*Horizontal floating toolbar Vertical floating toolbar*

> 图像说明：Horizontal and vertical toolbar orbiters.

## Anatomy

![2 elements of a toolbar orbiter: container and placed components.](https://lh3.googleusercontent.com/x86RozsiCz4_T4cUwrQkf3UJneRZFflJsRYhfLXCzxOVE5zBfBtXAYmBQ9ri8SlRvOTv-XyBPFsGN5SYSiq_YuEOZYq0ahBdmGs4PssOnO-6=s1024)

*Container Placed components*

> 图像说明：2 elements of a toolbar orbiter: container and placed components.

## Color & elevation

XR uses color to communicate the elevation of UI elements and orbiters. With [spatial elevation](https://developer.android.com/design/ui/xr/guides/spatial-ui#spatial-elevation), the toolbar displays above the spatial panel on the Z-axis. Elevated toolbars can use any of these color options:

![4 versions of toolbar elevation color strategy.](https://lh3.googleusercontent.com/OILSCxFAWoe1XfIXg31uAZc78UpNfv62wl-DJVb4TAdCizAikgblMpziUQPW1muEROAz91Ae36E5OpoddORkfhpjpFN272ft671jgrL9wSkgaw=s2048)

*Surface container Surface container high Surface container highest Tertiary container*

> 图像说明：4 versions of toolbar elevation color strategy.

## Measurements

![Diagram with measurements for toolbar orbiters.](https://lh3.googleusercontent.com/syZmjQHwtPXmvN0xfW_CSo3XrQw2K1PuwEfevjaOJfRXJSt3F1jWtQ6tDNyTxyByiw1I8LHGeYrGJc2zE43QZsIAAckSsTMhOPawWVVLDrE=s2048)

*Measurements for toolbar orbiters*

> 图像说明：Diagram with measurements for toolbar orbiters.

![Diagram with 12dp padding for toolbar orbiters.](https://lh3.googleusercontent.com/sgQJWHiCNlNhFSu2kBf-ju1LPD-IIM0Qr0X7z2-IpqNJ1yhhZ6QWyEjcNEsMDv8aBSvxBrShLl-F1NjGmhSTmy-Iq7zXkarK1tBElHgpOMU=s2048)

*Padding for toolbar orbiters*

> 图像说明：Diagram with 12dp padding for toolbar orbiters.

## Usage

A toolbar can appear in an orbiter for a more immersive experience. Currently, this spatial capability is only available in full space. In home space, use a regular toolbar on the same plane as the body content to mimic a 2D experience.

[▶ 观看视频：A toolbar’s behavior and placement changes from a 2D to a 3D experience](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmf2kzdta-toolbars-xr-06.mp4?alt=media)

> 图像说明：Animation showing a toolbar changing from 2D to 3D.

## Behavior

### Local context (recommended)

When placed in local context, the toolbar orbiter is centered at the bottom of the spatial panel it controls.

It repositions in response to layout or content changes.

[▶ 观看视频：In most cases, toolbars should be placed in local context. The orbiter is centered and anchored to the bottom of the panel it controls.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmf2kzsyd-toolbars-xr-07.mp4?alt=media)

> 图像说明：A toolbar orbiter placed in local context.

### Global context

When placed in global context, the toolbar orbiter is centered at the bottom of the app.

It stays anchored to the app during layout or content changes.

[▶ 观看视频：In global context, toolbar orbiters are centered and anchored to the bottom of the app. This use case is less common, as toolbars usually contain actions that control a specific panel.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmf2l0gt9-toolbars-xr-08.mp4?alt=media)

> 图像说明：A toolbar orbiter placed in global context.

### Expand & collapse

Toolbar orbiters with more than five items can expand and collapse to reveal or hide additional content.

When a toolbar orbiter expands, it stays within the bounds of the adjacent spatial panel.

Alternatively, more complex toolbars can be split into multiple toolbars.

[▶ 观看视频：Toolbar orbiters can expand to reveal additional content, but should stay within the bounds of the adjacent spatial panel](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmf2l10hs-toolbars-xr-09.mp4?alt=media)

> 图像说明：A spatial panel with a Google document has a toolbar orbiter that expands from 5 to 10 items.

### Additional toolbars

In some cases, full space apps can have more than one toolbar orbiter, placed in either global or local context.

[▶ 观看视频：Limit the use of multiple toolbars to rare cases when additional spatialization improves usability](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmf2l1cvh-toolbars-xr-10.mp4?alt=media)

> 图像说明：An app switches between 1 and 2 toolbar orbiters.

## Placement

### Offset & inset positioning

In full space, a toolbar orbiter can be positioned adjacent to or overlap a spatial panel.

![Toolbar orbiter with offset positioning.](https://lh3.googleusercontent.com/nk8bQ0oscS371TLF36f4LmjMi3GlMLibTvqPzqIzGtA0mwzSEvx1d4RMjt6k0BACKlDtYpjoTUPEM-Tg2gP1eOmKx6_Yebht1ZmikLxCN75H=s1004)

*The recommended toolbar orbiter position from the spatial panel is: Offset by 20dp or Inset by 12dp*

> 图像说明：Toolbar orbiter with offset positioning.

![Toolbar orbiter with inset positioning above 12dp that obstructs content on the spatial panel.](https://lh3.googleusercontent.com/_rrtCVf_F7pQwZ28qEa1MlXvyp-JNcsNtFmVTJCpbBGX_JBHkgYJFBIep2dLx0TVOFQ6p3PA9m03w_6J-Jyn30agGKjVLK4KCxA6aryLx_pK=s1004)

*To prevent content obstruction, don’t overlap the toolbar orbiter and spatial panel above a 12dp inset threshold*

> 图像说明：Toolbar orbiter with inset positioning above 12dp that obstructs content on the spatial panel.

### Horizontal alignment

![A horizontal toolbar orbiter placed within the bounds of its spatial panel.](https://lh3.googleusercontent.com/0w4M7VxYpMIS4lOMwonpsVpXekGYswzvUbpPim1ufgtSZdfxmU4K4IJ7vwhbjOqboHUICMAHuZzXl6n9-Z3sXf32SZIpE-H3LPvloCNgHGN_=s1004)

*Always align the toolbar orbiter within the horizontal bounds of nearby spatial panels*

> 图像说明：A horizontal toolbar orbiter placed within the bounds of its spatial panel.

![A horizontal toolbar orbiter that extends beyond the width of its spatial panel.](https://lh3.googleusercontent.com/vXy76t6q8a7J0jqeSeQ91NIAuBtA5HF9wT4o6Q5vegnJSTj06PrCo7lKjmnpFyVkTghP1zbp6MSHrhVDTQG3pEe0eLUPsfqwewJlXSVU4D--uA=s1004)

*The toolbar orbiter shouldn’t exceed the width of adjacent spatial panels*

> 图像说明：A horizontal toolbar orbiter that extends beyond the width of its spatial panel.

### Vertical alignment

![A vertical toolbar orbiter placed within the bounds of its spatial panel.](https://lh3.googleusercontent.com/Y6c-aq3OcdVHNM89QP4M8UXbEj_s3vw8OxeYaUgoMqGRlTZq3ZAcvtSgSXsrOU0dyN0YEM6IwvXA8qhoRUMpxjlMsWDlLBetEbo8uzFK64ii=s1004)

*Always align the toolbar orbiter within the vertical bounds of nearby spatial panels*

> 图像说明：A vertical toolbar orbiter placed within the bounds of its spatial panel.

![A vertical toolbar orbiter that extends beyond the height of its spatial panel.](https://lh3.googleusercontent.com/xDZWC3Rq_awSxAHIcRrfDuA8WgBtKAx8q5isdf-Bc9n5nuf0V8TrTdkeniXH0uYtBXxAyYPo9L6yDdZIbqu-Z_TV06tleOeVoTQ24ycfuTNu=s1004)

*The toolbar orbiter shouldn’t exceed the height of adjacent spatial panels*

> 图像说明：A vertical toolbar orbiter that extends beyond the height of its spatial panel.

### Spatial panel alignment

By default, toolbar orbiters are center-aligned to the spatial panel. Their placement can be adjusted to accommodate specific user needs, such as improved ergonomics or [right-to-left (RTL) languages](/m3/pages/understanding-layout/bidirectionality-rtl).

![Toolbar orbiter alignment options in relation to spatial panels.](https://lh3.googleusercontent.com/6D-wlPHdo04haNrfeMqPmyScY6fWEaB43Y0jJQUPS3XBvebNCLWlOINaYqTy8En2ZHMLkZw9TD-NNf2IfjLHNblt3i7eaNZvnAaXI4bXqskg=s0)

*Depending on the configuration (horizontal or vertical) of the toolbar orbiter, it can align to the center, left, right, top, or bottom of a spatial panel*

> 图像说明：Toolbar orbiter alignment options in relation to spatial panels.

Avoid placing a vertical toolbar orbiter between spatial panels. 
This negatively affects the interface structure and can make it difficult to find.

![A vertical toolbar orbiter is placed between 2 spatial panels.](https://lh3.googleusercontent.com/LfHsQLmeqmFFWLulfDzaCTS72V0xdbkOcbpRv0tIUoYWWXSg7WgsqgetyQhh1hxH_ESia0R5tanFkjLb6DPqob_iOxN34qAGDmnzbyKWV-5F8A=s2704)

*Don't place a vertical toolbar orbiter between spatial panels*

> 图像说明：A vertical toolbar orbiter is placed between 2 spatial panels.

## Accessibility considerations

[XR accessibility](https://developer.android.com/design/ui/xr/guides/get-started#make-app) guidelines are still evolving. XR toolbars should follow applicable Material [toolbar accessibility standards](/m3/pages/toolbars/accessibility).

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/toolbars/accessibility -->

## Use cases

People should be able to the following with assistive technology:

- Navigate and activate any actions in the toolbar
- Select a destination from a menu
- Activate a back button
- Maintain access to toolbar controls when the content is scrolled or collapsed

## Interaction & style

The toolbar has no interactions by default. All interactions are with the elements placed inside.

**Touch**

- When tapping on an icon button in the toolbar, a touch ripple appears, indicating interaction feedback.

[▶ 观看视频：Touch: Tap](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fma798ukw-GM3_Toolbar_Accessibility_1_IA_v02.mp4?alt=media)

> 图像说明：An animation of the user tapping on an action item and the ripple effect being shown.

**Cursor**

- When hovered, the hover state provides a visual cue to the user that the element is interactive.
- When clicked (in both active and inactive states), a ripple appears, showing the user feedback.

[▶ 观看视频：Cursor: Hover, Click](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fma7996zt-GM3_Toolbar_Accessibility_2_IA_v02.mp4?alt=media)

> 图像说明：A mouse hovering over a button in the top app bar, then clicking.

### Initial focus

Focus lands on the first interactive element.

Use **Tab** to navigate through all other actions.

![Navigating the top app bar using arrow or tab on a keyboard.](https://lh3.googleusercontent.com/Y7H3zesMX5X6djQS7v_e_Qjp4iEb0Z5lxCSzLAoq5J0YGqmskZrUHP69j_CFZWnqq_t1MI303TQtijR7TU45jzxvhhNyku7QKJXjRkonL9SAHw=s656)

*Use Tab to navigate through interactive elements*

> 图像说明：Navigating the top app bar using arrow or tab on a keyboard.

![Activating actions in the top app bar using space or enter on a keyboard.](https://lh3.googleusercontent.com/5mE-hDtf_bh3m-t5XDRXdcryU2scQ_WvTBeHlUxcHDVZE3aVpwSQcoiIjOCWyD6BKWWzdKvn0s6ZNbdLeuFoFYnrySFVltkJ09LEg7wD1yw=s656)

*Use Space or Enter to activate actions*

> 图像说明：Activating actions in the top app bar using space or enter on a keyboard.

## Keyboard navigation

| Keys | Actions |
| --- | --- |
| Tab or Arrows | Navigate between interactive elements |
| Space or Enter | Activate the focused element |

### Labeling elements

On web, the toolbar container should have the **toolbar** role.

On mobile, it can be a generic container.

All actions inside the toolbar should follow their respective accessibility guidelines.

![A toolbar on web, with a “toolbar” role label.](https://lh3.googleusercontent.com/cRRKeqGeJMPoE-tR_Wd1TObCI0vgliHWuBFTTBPsMvwdtOlVQJQwkjhRfXPIorWher2v7ryOsnG51F4CTeBAQ48yIzKwUKoxzAYVlDxGcN3d=s1352)

*On web, use the toolbar role*

> 图像说明：A toolbar on web, with a “toolbar” role label.
