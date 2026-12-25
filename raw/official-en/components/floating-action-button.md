# FABs

> 来源：https://m3.material.io/components/floating-action-button ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-12-02T22:38:27.797Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/floating-action-button/overview -->

- Use a FAB for the most common or important action on a screen
- Make sure the icon in a FAB is clear and understandable
- FABs persist on the screen when content is scrolling
- Three variants: FAB, medium FAB, large FAB

![The 3 sizes of floating action buttons.](https://lh3.googleusercontent.com/wKKIgDiY12Z6fJ9lUHo20tIrI1lmaUVcWT-LMw1CmEnV90eg1azokAC2H_pmB242Tt7w4xCegs-q1CEr9T3PpTBn5lc9aO04jjTMhzEaX72K=s2048)

*FAB Medium FAB Large FAB*

> 图像说明：The 3 sizes of floating action buttons.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Android / MDC | Android Views (MDC-Android): Expressive | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/FloatingActionButton.md) |
| Android / MDC | Android Views (MDC-Android) | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/FloatingActionButton.md) |
| Flutter | Flutter | Available | [打开](https://api.flutter.dev/flutter/material/FloatingActionButton-class.html) |
| LIT_IMPLEMENTATION | Web: Expressive | Unavailable | — |
| Jetpack Compose | Jetpack Compose: Expressive | Available | [打开](https://developer.android.com/reference/kotlin/androidx/compose/material3/package-summary#FloatingActionButton(kotlin.Function0,androidx.compose.ui.Modifier,androidx.compose.ui.graphics.Shape,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.material3.FloatingActionButtonElevation,androidx.compose.foundation.interaction.MutableInteractionSource,kotlin.Function0)) |
| LIT_IMPLEMENTATION | Web | Available | [打开](https://github.com/material-components/material-web/blob/main/docs/components/fab.md) |
| Jetpack Compose | Jetpack Compose | Available | [打开](https://developer.android.com/develop/ui/compose/components/fab) |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |

## M3 Expressive update

**May 2025**

The FAB has new sizes to match the extended FAB and more color options. The small FAB is no longer recommended. [More on M3 Expressive](https://m3.material.io/blog/building-with-m3-expressive)

Variants and naming:

- Added **medium** FAB size
- **Small** FAB size is no longer recommended
- FAB and large FAB sizes are unchanged
- FAB variants are based on size, not color

Color:

- Added tone color styles:

  - Primary
  - Secondary
  - Tertiary
- Renamed existing tonal color styles to match their token names:

  - **Primary** to **Primary container**
  - **Secondary** to **Secondary container**
  - **Tertiary** to **Tertiary container**
  - The values haven't changed
- Surface color FABs are no longer recommended

![4 FABs showing the colors available after the expressive update.](https://lh3.googleusercontent.com/Kyq0kFrZiQkyIGco9EHQ5yzaPCDzbUydpq5bcHqcin1vLOhBpnqAeAW6D86dFvHrexhyJvo5jK0Brc4PwckWVOtXFqRcMhUA-h05047nERg=s1352)

*FABs have updated colors and sizes*

> 图像说明：4 FABs showing the colors available after the expressive update.

## Differences from M2

![M2 circular FAB with a plus icon.](https://lh3.googleusercontent.com/biMTAbEZ8apVSF9QNSr9S8V1F1DCCRCRckdBmlU0g9XLCrNJMwkw_cbBk_gvb6b0JbaulKKD9lAeDTQp4h3sZK5yKXP0CrSWlefMrFoTxK3T=s1004)

*M2: FABs are circles and always have a drop shadow*

> 图像说明：M2 circular FAB with a plus icon.

![M3 rounded corner square FAB with an artist’s palette icon.](https://lh3.googleusercontent.com/eSZyi5bl8kk_aCpEVo6DV_KiYuZ3i_rEVB9y7rWbFd5SSILeUBlvQ3n2ztYzvPSTe1fyMK0LKDD_axvANAOOt6VLnf4GoSbWWSKy3j9bcRI=s1004)

*M3: FABs have a boxier shape, can use dynamic color, and include a new large FAB variation*

> 图像说明：M3 rounded corner square FAB with an artist’s palette icon.

## Specs

<!-- canonical tab URL: https://m3.material.io/components/floating-action-button/specs -->

## Variants

![An icon on the container of a FAB, medium FAB, and large FAB.](https://lh3.googleusercontent.com/CdTXXgPJ5XavoUEXtTKTczb0ENYt1VwreirVIJMyIYnwI6gFCYn1S4LCQyptGlF6EzKq9xL2hzPOQKv2RdKrhf6kTIj5vkcNY2u-VuQRqghs=s2048)

*FAB Medium FAB Large FAB*

> 图像说明：An icon on the container of a FAB, medium FAB, and large FAB.

### Baseline variants

The small FAB is still available, but no longer recommended. [Jump to baseline specs](/m3/pages/fab/specs#cd336045-e97d-4a6d-ac23-f778fa695e3c)

![An icon on the container of a small FAB.](https://lh3.googleusercontent.com/LVMfvx2rKsoVM1_1Pq9CQ8o0dDyfSQtfCxYgle_57GhDKX0oDkNepZr0yvyqmoI6mL-0QfWWfFkmVJV5RwLbJVGJ4YGXZBTcT9JW2-IPRQNpVg=s2048)

*1. Small FAB*

> 图像说明：An icon on the container of a small FAB.

| Variant | M3 | M3 Expressive |
| --- | --- | --- |
| FAB | Available | Available |
| Medium FAB | -- | Available |
| Large FAB | Available | Available |
| Small FAB | Available | Not recommended. Use a larger size. |

## Configurations

In the expressive update, the **primary**, **secondary**, and **tertiary** set colors were renamed to **primary container**, **secondary container**, and **tertiary container**to match the actual color roles used. New primary, secondary, and tertiary color styles were created to match the corresponding color roles. [View details in the color styles section](/m3/pages/fab/specs#67e71ec7-b520-405a-aa06-2decfa0b92a3)

| Category | Configuration | M3 | M3 Expressive |
| --- | --- | --- | --- |
| Color | Primary container, secondary container, tertiary container | Available as primary, secondary, tertiary | Available |
| Color | Primary. secondary, tertiary | -- | Available |

## Tokens & specs

Use the table's menu to select a token set. FAB tokens are organized by size and color. [Learn more about design tokens](/m3/pages/design-tokens/overview/)

_Interactive component token table (FAB - Size - Regular, FAB - Size - Medium, FAB - Size - Large, FAB - Color - Tonal primary, FAB - Color - Tonal secondary, FAB - Color - Tonal tertiary, FAB - Color - Primary, FAB - Color - Secondary, FAB - Color - Tertiary) archived as `raw/source/dsdb/TOKEN_TABLE.41587918e51cca98.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Anatomy

![2 elements of the FAB.](https://lh3.googleusercontent.com/ANFTHcXuJZA9FSSl3I315pOU3UzwgUh_BZgfudPuvatQY4tLh2hREtb6ESAQZulQZBDe8iHcqQ548uZe2aJd2UGGv-8q2XXCBeGLdERRlXs=s2048)

*1. Container 2. Icon*

> 图像说明：2 elements of the FAB.

## Color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. In implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens)

### Color styles

FABs can use several combinations of **color** and **on-color** styles, such as **primary** and **on-primary**. The following color mappings provide the same legibility and functionality, so the color mapping you use depends on style alone.

![6 FAB color styles in light and dark themes. Each style has 2 color roles, 1 for the container and icon.](https://lh3.googleusercontent.com/ZwUAoGfKU_nKPy45dUL885gk5_UbUfDoN2lY0oreRhS7vnkY12iBhnT3a1Fm1LydwMZVkqFYkQhYjVbGHx_hHsPwlmEm2KWwSQ75kOOKSkCsEA=s2048)

*Primary container & On primary container (default) Secondary container & On secondary container Tertiary container & On tertiary container Primary & On primary Secondary & On secondary Tertiary & On tertiary*

> 图像说明：6 FAB color styles in light and dark themes. Each style has 2 color roles, 1 for the container and icon.

### Baseline color styles

Surface FAB color styles are still available, but no longer recommended.

![Baseline FAB style in all 3 sizes.](https://lh3.googleusercontent.com/Yt-382N_6b_TEqwyVAFZY_PG3zCmejVTFm6-tfbkUGpTqwgeECy2CNFH8n0bV1Spc6qU-ruc9l-Qja0_LpTeeYatxSxOi7qyzjF5tSeeXuEU=s2048)

*Surface FABs*

> 图像说明：Baseline FAB style in all 3 sizes.

## States

States are visual representations used to communicate the status of a component or interactive element.
When using a non-default color mapping for FABs, make sure the state layer color is the same as the icon color. For example, the state layer color for the **primary** color style should be md.sys.color.primary.

![4 states of a FAB shown in light and dark themes.](https://lh3.googleusercontent.com/zCVGIf6lxv-ExBpOFiRo9G2yv-hIzjqPkEG0HKniNMzlBuWcEI8tXSvAndc3RL7Q0OOG56i6xP36k1rP1E-Fz92l4TGPZlkzdbNCF67rj2M=s2048)

*Enabled Hovered (8% state layer) - elevation 4 Focused (10% state layer) Pressed (10% state layer)*

> 图像说明：4 states of a FAB shown in light and dark themes.

## Measurements

### FAB

![FAB size measurements.](https://lh3.googleusercontent.com/bY4SJyZCamFkqUakHco1-HsHBRJ55wn7zAWPhJCBlE9W4aA7wFnRywl8NSl_e7oToqU6JODtUnjeguVn7BJd5irT8DYnHQmq1lQKEvgN3g3Q=s1004)

*FAB size measurements*

> 图像说明：FAB size measurements.

![FAB padding measurements.](https://lh3.googleusercontent.com/beevX-JBo5BT5oaSR6WnfIvvspxwDFUOsGg0TBWuDEAgjCYevFNjOhNnz6om1Pbxkal9dwoBR5HwAeyyn7LB8z1N-NrDjH_F9ZcxN_lEL60=s1004)

*FAB padding measurements*

> 图像说明：FAB padding measurements.

### Medium FAB

![Medium FAB size measurements.](https://lh3.googleusercontent.com/l-yip97Leh5bLumalSFuxS1DEMG6p3xJlXkUCTioixjvr0uXlzTaKK85zQzLnZPpgD9E72Zajd1yO9VMW1FKpSUVCWXbP5XIxIz6dUiubWALJw=s1004)

*Medium FAB size measurements*

> 图像说明：Medium FAB size measurements.

![Medium FAB padding measurements.](https://lh3.googleusercontent.com/qQZXXxZh9x9LRJyZI_2tblBDG7aMd-Rx3HQVX-ssihAGa-xSIGuOA2FZNPKeHgfbI-q19SD0IIUCT-xnLHk4Q-P2KSb-KnSm95tRPJQs2rKx=s1004)

*Medium FAB padding measurements*

> 图像说明：Medium FAB padding measurements.

### Large FAB

![Large FAB size measurements.](https://lh3.googleusercontent.com/_1q2AqUdfZfCbC9aKRbQaXHO48GA5OSdH6ywXyyosvlIznXjrr0Wx-WM9xomavwT1qj6RA42qG01crP9I7GQPJ92BWnvJqijQ01UxjQKKcgS=s1004)

*Large FAB size measurements*

> 图像说明：Large FAB size measurements.

![Large FAB padding measurements.](https://lh3.googleusercontent.com/PsH6GvakYnsKOw9X05rxaShBXItlCIc3qS-LGjmdITmzFgAnhxdiyhzUEM34i8B0MGtZoBoDdXE7eA1hYAFqcWEqFyipPBdhE0TirWp_HMWxTA=s1004)

*Large FAB padding measurements*

> 图像说明：Large FAB padding measurements.

## Baseline tokens & specs

Use the table's menu to select a token set. This only includes tokens for small and surface FABs, which are both no longer recommended. It doesn't include other colors, or large or regular FABs, since those are still currently used.

_Interactive component token table ([Deprecated] FAB - Size - Small, FAB - Color - Surface) archived as `raw/source/dsdb/TOKEN_TABLE.41587918e51cca98.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/floating-action-button/guidelines -->

![3 screens with various FAB sizes.](https://lh3.googleusercontent.com/Mvwq7PEO84RGyJoUAhL1ZCVvybNH8Ff5ObtdjyUznpuP6b8DGlT4dyURbFLlDf8C5L-K4TBwR4mNCc5AynGEAS1PyiybM4FsVabOiGtOskO0=s2048)

*FABs have multiple sizes that scale with the breakpoint*

> 图像说明：3 screens with various FAB sizes.

## Usage

Use a FAB for the most important action on a screen; it appears in front of all other content.
The FAB can be aligned left, center, or right. It can be positioned above the navigation bar, or nested within it.

![A Compose FAB is positioned above a nav bar on a mobile email inbox.](https://lh3.googleusercontent.com/udDKIAA1l8_DX6U3KOkKM9Yf_KsLtBkswwYlg6WrbDF6JHC8ggQw3QOmXYO5AHJ0M8MMkmh99ag1VrKg162N6S5TKK2rOAOsjLPonCKIacj9=s1352)

*FABs can use dynamic color*

> 图像说明：A Compose FAB is positioned above a nav bar on a mobile email inbox.

There are three FAB sizes:

1. FAB
2. Medium FAB (most recommended)
3. Large FAB

Choose the FAB size based on the visual hierarchy of your layout. 
Note: The small FAB is no longer recommended.

![3 FAB sizes.](https://lh3.googleusercontent.com/Nymsfapi6O3jE47rxECRZcm7NiIrcvJzz6hQBi4vVdmeNzZi9XIYuRmX7xCZoESTjALkDkWSmjlz-hyXBXcbr0KAH8CUlRoBZ1HiVfp36aT6=s1352)

*FAB Medium FAB Large FAB*

> 图像说明：3 FAB sizes.

The FAB is the smallest size, and is best used in compact windows where other actions may be present on screen.
The medium FAB is recommended for most situations, and works best in compact and medium windows. Use it for important actions without taking up too much space. 
A large FAB is useful in any breakpoint when the layout calls for a clear and prominent primary action, but is best suited for expanded and larger breakpoints, where its size helps draw attention.

![A medium FAB over an email app UI.](https://lh3.googleusercontent.com/Z1oRDJT-BdjylRTlVzDH3Eb1oKUltU35ov2LcuKdonP871Qt2hzdNMlLoCxa8hhSHo52M1GMC7KSPFUDsAR254OHRj3YYNwx2qmXRPV50rwvPA=s656)

*Use a medium FAB in most breakpoints*

> 图像说明：A medium FAB over an email app UI.

![A large FAB over an email app UI.](https://lh3.googleusercontent.com/8sloaJsYkDLZWTzbcL4AklkYVLxljfakuPvt3y6Vcomq_6qbQhQ1lmhptcABV_9zBnWZdBgVTcbsbAJwpJvgDkxzoi1govZwLqllgBmc0aEn3Q=s656)

*Use a large FAB when the primary action needs to be prominent*

> 图像说明：A large FAB over an email app UI.

![A photo feed with no FAB.](https://lh3.googleusercontent.com/BOa62Z7vPKGQlKlJXJhe7d2A_zMw3W2BFhL6bhP1wAo47qkgkwfyqUOGIAnyGfqWVQ3lTRoL-Z_tKGtNX5wqDhalPqgry28qsTz6EQzb7WRoiA=s1004)

*FABs are not needed on every screen, such as when images represent primary actions*

> 图像说明：A photo feed with no FAB.

![A screen with 3 FABs makes it hard to tell what the primary action should be.](https://lh3.googleusercontent.com/AXGGjFZbGVBdQT0EVum1OGE6prz_c7bT_2RSox8NyuQ44vb2bKLCdlJocWklwD0tHVppiNjmZHu_pXn9UfCGcGogaGE6NuWZL0HzXY2Jlrj-=s1004)

*Don't display multiple FABs on a single screen*

> 图像说明：A screen with 3 FABs makes it hard to tell what the primary action should be.

A FAB can transform into an extended FAB on larger screens, or it can transition into a FAB menu when selected. Use a FAB menu when there are many kinds of actions relevant to the FAB.

[More on FAB menus](/m3/pages/fab-menu)

![A extended FAB saying “Share” with a less popular share icon.](https://lh3.googleusercontent.com/6gVz4SSpnVYq28cYhUlwX36JiaNZLx-0A1NhL4z0IUA-RwlUz5tsApAkIXx0RAVE780uol-6VkeZZq7jiXRPiGOzEUo_SGVtL7NG3ogNFwg=s656)

*Use the extended FAB when label text is necessary*

> 图像说明：A extended FAB saying “Share” with a less popular share icon.

![A FAB menu showing 3 actions related to sharing.](https://lh3.googleusercontent.com/YtrgWibQJDIheCADkeWKz14g7auX0_zMKtGJ8o45F48iJl9BvPomdwRJGi8bjtOnAH7gtd-8V5ki1gS2Qo-f172n73boNv3__OGeekLj-xg=s656)

*Use the FAB menu when there are many kinds of actions relevant to the FAB*

> 图像说明：A FAB menu showing 3 actions related to sharing.

## Actions

A FAB can trigger an action on the current screen, or it can perform an action that creates a new screen.
A FAB promotes an important, constructive action such as:

- Create
- Favorite
- Share
- Start a process

![FABS for 12 common actions including, create, edit, and navigate.](https://lh3.googleusercontent.com/ubx4LfI_x-ryO5K3fd8LV3XhNbAuZUa55NQbsa89kjV55w3CrtmYKMojOu-E4QwpgNbVRPow5pi2Qd1gIh3Xr5eXVsWINkSPL0l4ViizcGpb=s1352)

*Use FABs for primary, positive actions*

> 图像说明：FABS for 12 common actions including, create, edit, and navigate.

Avoid using a FAB for minor or destructive actions, such as:

- Archive or trash
- Alerts or errors
- Limited tasks like cutting text
- Controls better suited to a toolbar, like to adjust volume or font color

![FABs for 18 minor or destructive actions, such as cut, trash, and volume.](https://lh3.googleusercontent.com/2867EQIC276-xfqEd8Im_x_UR_o5R_z6Y-SH1c8YHIuKqQKi23nNv4HzdLcTeYZyOI_etdOd6HVBulxVr1rsOujgIbgkpayFE5Lojz3ef_Sm=s1352)

*Don’t use FABs for minor, overflow, unclear, or destructive actions*

> 图像说明：FABs for 18 minor or destructive actions, such as cut, trash, and volume.

## Anatomy

![2 elements of a FAB.](https://lh3.googleusercontent.com/Cm1oqXh4aE4DGz9thHD1-KRVYmOnkUHGI5C7h9dLX6x4H02xdh0aXIIdofdbifcWvif4Ld_FwmcYp3qlGhFKciCReL4B1Pl2GaaSbYd7klY=s2048)

*Container Icon*

> 图像说明：2 elements of a FAB.

### Container

The FAB is typically displayed in a square container. The container shouldn’t be covered by other elements, such as badges.
The container must have sufficient color contrast with the surface it’s placed on.

![A bright colored FAB has high contrast with the background.](https://lh3.googleusercontent.com/XUw-WSRqSEawsYLs_cQtbhDxmeWstJoGeEOVm8t-u3fuKWM2W3ZxKJHq7A-6jxy_saS0dcTZ21_RNEue_0BDN2W4pAKmMuE2R0_snf1eDIZ9=s1352)

*A FAB container color needs to stand out from its background*

> 图像说明：A bright colored FAB has high contrast with the background.

### Icon

An icon in a FAB should be clear and understandable. When hovering over a FAB on web products, FABs should display a tooltip with an accompanying icon text label. Use a filled icon instead of an outlined icon.
A FAB shouldn't contain notifications or actions found elsewhere on a screen.

![4 FABs each with a simple icon.](https://lh3.googleusercontent.com/gLzksChEG1vlJgGoyHb8z15NvrFWqwktTWAwPfy11DrmVmxbKxbt2Xffg8ib5sl8RWicyFmjxgEc935iygywmT9IbziY005Teq5Pk5BIhaQl9w=s656)

*Use clear and simple icons such as add, message, or edit*

> 图像说明：4 FABs each with a simple icon.

![4 FABs each with an ambiguous icon.](https://lh3.googleusercontent.com/PjxeDwPvz2LW-EW8lNUiAbZn6MkCO_XJxASN43HE5IN4qaqi1k33OzZNWO926woCRb9msA0LtaYeOyFzThjV33iYR8O1RMWR_rKES1y2NyH7=s656)

*Don’t use confusing or open-ended icons to symbolize less common actions*

> 图像说明：4 FABs each with an ambiguous icon.

## Adaptive design

In compact and medium breakpoints, the best place for the FAB is typically the lower right corner of a screen, since it’s easy to reach and is less likely to cover important content.
In expanded breakpoints, consider placing the FAB in the upper left corner, like in the navigation rail. This positions it as one of the first interactive elements people see when they land on the page.
Adjust the size of the FAB based on the context. Use a medium FAB for mobile layouts, and large FAB for tablets and large screens.

![Large screen layout showing FAB in upper left region of the screen, below navigation rail icon.](https://lh3.googleusercontent.com/aaUiKi3f9dwzxeJaNR-Cj3MrUpKCf6UcMKvWm_3Siog8HFeJyP8JcOWabKmefZ8w5uZUA62sHvRbko7Pt1Hn3AR1_n0sitcNWYr8zstpYMOWdg=s1352)

*For large screens, place the FAB in the upper left corner*

> 图像说明：Large screen layout showing FAB in upper left region of the screen, below navigation rail icon.

![A screen layout with several interactive elements. A single FAB is in the navigation rail.](https://lh3.googleusercontent.com/Y9dyeIBF8-G96hXEWUXnh3yRkbUvpYe5MlD4T6i1-JX-4TOjKty1M5U_wJfi4o0v2OyKec_HdMGLtIx_ZHZXUaqtobqSOJ46EDaAj3EjZGg=s1004)

*A FAB can be used within a navigation component, such as a navigation rail*

> 图像说明：A screen layout with several interactive elements. A single FAB is in the navigation rail.

![A busy screen layout with 8 cards, each with their own FAB.](https://lh3.googleusercontent.com/gKDNH2v-JauzgXc_09R6GJqRDTiqf5KpwTnai4iy0OLlz0ERsfpBpZjk6ic4khucysOkekCXqn7In8sPlmSSm1_x74lf3SazIPrzQ_CEklqK=s1004)

*Individual components, such as cards, shouldn’t have their own FAB*

> 图像说明：A busy screen layout with 8 cards, each with their own FAB.

## Behaviors

### Appearing

When a FAB animates on screen, it expands outward from a central point. The icon within it can be animated as well.
While FABs should be relevant to screen content, they aren't attached to the surface on which content appears. FABs move separately from other UI elements because of their relative importance.
**Screen transitions**FABs can morph to launch related actions. When a screen changes its layout, the FAB should disappear and reappear during the transition.
**Reappearance**The FAB should only reappear if it's relevant to the new screen. It should reappear in the same position, if possible.

[▶ 观看视频：FAB animating on screen](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmx6p42wm-GM3%20-%20Button%20FAB%20-%20Guidelines-%2019%20-%20V02.mp4?alt=media)

> 图像说明：FAB appearing from the bottom of the screen, moving to a position above the navigation bar.

### Expanding

The FAB can expand and adapt to any shape using a container transform transition pattern. This includes a surface that's part of the app structure, or a surface that spans the entire screen.
The FAB can also transition into a FAB menu. 
[More on FAB menus](/m3/pages/fab-menu)

[▶ 观看视频：FABs can expand and adapt to any shape](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fm3%2Fimages%2Fmx6pifj3-GM3%20-%20Button%20FAB%20-%20Guidelines-%2020%20-%20V02.mp4?alt=media)

> 图像说明：Compose FAB expands to container size, opening a draft email screen.

### Scrolling

FABs remain in place on scroll.
Extended FABs can collapse into a FAB on scroll and expand on reaching the bottom of the view.

[▶ 观看视频：FABs stay in place above a scrolling background](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmx6p5bok-GM3%20-%20Button%20FAB%20-%20Guidelines-%2021%20-%20V02.mp4?alt=media)

> 图像说明：Extended FAB collapsed into a FAB when scrolling on the page.

### Moving across tabs

When tabs are present, the FAB should briefly disappear, then reappear when the new content moves into place. This shows that the FAB is not connected to any particular tab.

[▶ 观看视频：The FAB should disappear and reappear when switching pages](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmx6p5ui9-GM3%20-%20Button%20FAB%20-%20Guidelines-%2022%20-%20V02.mp4?alt=media)

> 图像说明：FAB blinks away and reappears with new screen content.

Don't animate the FAB with body content.

[▶ 观看视频：Don’t keep the FAB on screen when switching pages](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmx6p6ltp-GM3%20-%20Button%20FAB%20-%20Guidelines-%2023%20-%20V02.mp4?alt=media)

> 图像说明：FAB moves horizontally when scrolling between tabs.

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/floating-action-button/accessibility -->

## Use cases

People should be able to do the following using assistive technology:

- Navigate to and activate the FAB
- Perform an action with the FAB
- Expand and minimize an extended FAB

## Interaction & style

Don't disable the FAB. If the action represented in the FAB is unavailable, the FAB shouldn't appear.

Ensure the icon has a minimum 3:1 contrast ratio with the container.

![FAB with highly contrasting bright container and dark icon.](https://lh3.googleusercontent.com/TgpYlF072V_gu6bZaeQ5KQ9EO5ID5LD2wrVUBfYGTpulGBS_IleRkDNODVkVU_1m6weapxRw10AF6ORPruyuftuVT7Llg7wqtYBwzAhKvR4=s656)

*FAB icons are above the 3:1 contrast ratio*

> 图像说明：FAB with highly contrasting bright container and dark icon.

![FAB with low-contrasting dark container and dark icon.](https://lh3.googleusercontent.com/MpRnPHo3BDjw9qPKAgKXRsHf7muhY4CSyN1BnW-P-4ADAzRuhle4OUWSePtK8xs1wHwEL9xNE3L0iPV5TdYhLyJg-g-r1tdAaeWGZu_nfG8=s656)

*Avoid using colors with a contrast below 3:1*

> 图像说明：FAB with low-contrasting dark container and dark icon.

## Focus

Ensure the FAB is prioritized in the overall focus order to create an efficient experience for people who navigate UIs with assistive tech. 
On mobile, the focus order may start with the app bar, move to the navigation bar, and then skip past any other content on the page to land on the FAB.
Consider displaying a tooltip when the FAB is focused. This is supported on web.

![A focused FAB with a tooltip saying “Compose” appearing below it.](https://lh3.googleusercontent.com/HTJYqvF-csFDfIu3fjWjm9aYBG9_y1DkLCn-XDpdxwWSR_2_16XG00_Uui6_mWpeOcYV5yUrRMTgChkWtKgW_557VAZ_zXmlltqgXCnVQOuIxg=s1352)

*Tooltips surface the FAB’s label when focused*

> 图像说明：A focused FAB with a tooltip saying “Compose” appearing below it.

## Layout & position

To make it easier for users of screen readers to reach a primary action such as a FAB on expanded breakpoints, consider placing the FAB in the upper left region. 
However, it’s critical to test placement options with users to see if the upper left region is the best position in all browser windows. For compact and medium breakpoints, the best place for the FAB is the lower right corner of a screen.

![FAB in the lower right region of a small screen.](https://lh3.googleusercontent.com/e49mYc9RtBf6giMxo_Mm9OjjKEkZOVbe7PDZ7OUsvyumIK3KbW7QeJ5hQpaLVaobFBNFXRoBHG7sUymd_SJTF82LVZPc-qoXvqh4GMugFfXH=s656)

*In compact windows, place the FAB in the bottom trailing edge*

> 图像说明：FAB in the lower right region of a small screen.

![FAB in the upper left region of a large screen.](https://lh3.googleusercontent.com/D5RVEh5cZ3H36O2C61hQw8CfPx0Pi2WB8g_pYos4Rn4tZlXOdw95NudU2sUDokvVvTOg5blhG_Wbwqmg9y8ZIOJKeYHgFxLfOBI5L5LbE6w=s656)

*In expanded windows, place the FAB in the navigation rail*

> 图像说明：FAB in the upper left region of a large screen.

To ensure accessibility for keyboard users on the web, avoid positioning the FAB in a way that completely obscures the focus indicator of an actionable element. 
It’s okay to partially cover the desired element, as long as the focus indicators are still visible.

![FAB in the lower right region doesn’t obscure the focus indicator of an actionable icon.](https://lh3.googleusercontent.com/aM-XBx3zgOl1cLuBdiMe1wMIHeA8wCQgLwDCAZXISsNftO0IB9sOz5DUrz6YBImPT-C_SKBBiyR70tRr-vqiEN3OeuBnNyKfGLneXiO4eTKt=s1312)

*The FAB can partially cover an actionable element, as long as the focus indicator is still clearly visible*

> 图像说明：FAB in the lower right region doesn’t obscure the focus indicator of an actionable icon.

![FAB in the lower right region obscures an actionable icon and its focus indicator.](https://lh3.googleusercontent.com/Vf7FgaMst2BR-qwMG-KWnf2beTua35lYbh0vmW7GQqfDRj4ROMPCJ5GTlGR8eBnQlB4qfZXh3DZi6RiRH6EjY6Rf3X5zb5r4uSDqIbZB5_Ev=s1312)

*Don’t completely obscure an actionable element and its focus indicator*

> 图像说明：FAB in the lower right region obscures an actionable icon and its focus indicator.

## Keyboard navigation

| Keys | Actions |
| --- | --- |
| Tab | Focus lands on the FAB |
| Space or Enter | Perform the default action on an item |

## Labeling elements

The accessibility label should describe the action that the button is performing, such as **Compose a new message**.

![Accessibility label and accessibility role of a FAB.](https://lh3.googleusercontent.com/yBb8CaOPr7JR-BezH1z8Dfr6iFmVw_KAzWkuV81Z5b_jDywXW5sd4IksEG58r03wz7oqnchMI05tIz961VMmp3dibayKBkKBflIRDBxyuExJTQ=s1352)

*The accessibility label of the FAB with a pencil icon describes the action of composing a new message*

> 图像说明：Accessibility label and accessibility role of a FAB.
