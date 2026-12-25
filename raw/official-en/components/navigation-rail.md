# Navigation rail

> 来源：https://m3.material.io/components/navigation-rail ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-07-24T07:30:32.348Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/navigation-rail/overview -->

- Use navigation rails in medium, expanded, large, or extra-large window sizes
- Can contain 3-7 destinations plus an optional FAB
- Always put the rail in the same place, even on different screens of an app

[▶ 观看视频：Collapsed and expanded navigation rails can transition between each other on any device, including: 1. Large or medium window size classes like tablets 2. Compact window size classes like phones in portrait orientation](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmbs2h57x-GM3_Expressive_Nav-Rail_Overview_01_IA_v02.mp4?alt=media)

> 图像说明：Navigation rail with 4 destinations, 1 active, and FAB.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Android / MDC | Android Views (MDC-Android): Expressive | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/NavigationRail.md) |
| Android / MDC | Android Views (MDC-Android) | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/NavigationRail.md) |
| Jetpack Compose | Jetpack Compose | Available | [打开](https://developer.android.com/develop/ui/compose/components/navigation-rail) |
| LIT_IMPLEMENTATION | Web | Unavailable | — |
| LIT_IMPLEMENTATION | Web: Expressive | Unavailable | — |
| Jetpack Compose | Jetpack Compose: Expressive | Available | [打开](https://developer.android.com/reference/kotlin/androidx/compose/material3/package-summary#NavigationRail(androidx.compose.ui.Modifier,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,kotlin.Function1,androidx.compose.foundation.layout.WindowInsets,kotlin.Function1)) |
| Flutter | Flutter | Available | [打开](https://api.flutter.dev/flutter/material/NavigationRail-class.html) |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |

## M3 Expressive update

**May 2025**

A **collapsed** and **expanded** navigation rail have been introduced to replace the baseline nav rail. The expanded nav rail is meant to replace the navigation drawer. [More on M3 Expressive](https://m3.material.io/blog/building-with-m3-expressive)

Variants and naming:

- The baseline **navigation rail** is no longer recommended
- Added two wider navigation rails:

  - **Collapsed:** replaces baseline nav rail
  - **Expanded**: replaces navigation drawer

Configurations:

- Expanded rail modality:

  - Non-modal
  - Modal
- Expanded behavior:

  - Transition to collapsed navigation rail
  - Hide when collapsed
- Color:

  - Active label on vertical items changed from **on surface variant** to **secondary**

![A collapsed and expanded navigation rail.](https://lh3.googleusercontent.com/Or00Tgn3qDTcuEb8qC6i8bo8rWxzsui5dfVsjyjBCUkPPlpeG1nr2Ia90rIP4jBcRnMcfVNxmGnH3jggIoeJYCAltuB6QnpuWBBTK70Tke9n=s1352)

*The collapsed and expanded navigation rails match visually and can transition into each other*

> 图像说明：A collapsed and expanded navigation rail.

## Differences from M2

- Behavior: Predictive back interaction
- Color: New color mappings and compatibility with dynamic color
- States: The active destination can be indicated with a pill shape in a contrasting color

![M2 navigation rail with 1 colored and filled icon showing the active state and 3 inactive icons.](https://lh3.googleusercontent.com/YO56d1YooBhzPB12Ebp2M1OMpQB1FHyxB4iO8D5NJ8O0Pd8ktMvuKCph_UEFdsSZat14Ep9njBv0KBikgw_oK690PX2ZR7N5crtRyObeNvWYYQ=s1004)

*M2: The navigation rail uses icon color, weight, and fill to communicate which destination is active*

> 图像说明：M2 navigation rail with 1 colored and filled icon showing the active state and 3 inactive icons.

![M3 navigation rail with 1 icon surrounded by a pill shape in contrasting color to show the active state.](https://lh3.googleusercontent.com/zj-vzfVx1ZsSwJD2JlLr1t-bcN4767bEJhaspBNrkrA4gVfC5Es51_rgNwAFRX1nupZWvGBWoPgh5eglNySAPdPgqdqL485BAlagW4T0FR8r=s1004)

*M3: The navigation rail uses a pill-shaped active indicator to communicate which destination is active*

> 图像说明：M3 navigation rail with 1 icon surrounded by a pill shape in contrasting color to show the active state.

## Specs

<!-- canonical tab URL: https://m3.material.io/components/navigation-rail/specs -->

## Variants

![2 variants of navigation rails.](https://lh3.googleusercontent.com/iQ9mPuq7sZfsnSF_EfYMxQdypYp9K_fDEGHm0-4zuKdHXU48Kf7zItSC0hxmu3QW_ugdX67kQeQlrkgs7GzF6Kpo1FFERw1SFlVd6DCQC5gm=s2048)

*Collapsed navigation rail Expanded navigation rail*

> 图像说明：2 variants of navigation rails.

### Baseline variants

The baseline navigation rail is no longer recommended, and should be replaced by the collapsed navigation rail. [View baseline tokens](/m3/pages/navigation-rail/specs#d4d97764-20ec-496f-a6f3-0d423940ec5a)

![Baseline navigation rail.](https://lh3.googleusercontent.com/_GDghBF084KxFoboNpBiBukL7eC9btnn0Mb6Jk_768f3C75CzUZ_lS1sJyKteHLGeR2sa__sSE-baRgcdfAxgBR3jxoUV13DucOJj2FXrDM=s2048)

*The baseline navigation rail is no longer recommended*

> 图像说明：Baseline navigation rail.

| Variant | M3 | M3 Expressive |
| --- | --- | --- |
| Collapsed navigation rail | -- | Available |
| Expanded navigation rail | -- | Available |
| Navigation rail (baseline) | Available | Not recommended. Use collapsed navigation rail . |

## Configurations

![Standard and modal layouts of navigation rail.](https://lh3.googleusercontent.com/Q6opw4o2Z-4QOi0ydyk2R1MLywKayfVfAMWjKN6nvzz6OZzoJOGsl_BvoY_XaQp0dSV2iH4gwgEJ0tYqAXEKQKJy1Gko4-M5s1umRBx2MaHD=s2048)

*Expanded layout: standard Expanded layout: modal*

> 图像说明：Standard and modal layouts of navigation rail.

| Category | Configuration | M3 | M3 Expressive |
| --- | --- | --- | --- |
| Expanded layout | Standard (default) | Available as navigation drawer | Available |
| Expanded layout | Modal | Available as navigation drawer | Available |
| Expanded behavior | Hide when collapsed | -- | Available |

## Tokens & specs

Browse the component elements, attributes, tokens, and their values. [Learn about design tokens](/m3/pages/design-tokens/overview/)

_Interactive component token table (Nav rail - Common, Nav rail - Collapsed, Nav rail - Expanded, Nav rail item - Common, Nav rail item - Vertical, Nav rail item - Horizontal) archived as `raw/source/dsdb/TOKEN_TABLE.5b55bd7cc1ea6e29.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Anatomy

![9 elements of collapsed and expanded navigation rails.](https://lh3.googleusercontent.com/zju3SaKNZtIg8oswdNqjqbU2pgzAazbfcyzRL_wo1UneMQSp9D6yIVFbPDeEtmh09MwYuYYHofz5j6DGbwBVO9cBdpqUxwJehXqI242Tz80bUg=s2048)

*Collapsed and expanded navigation rail elements: Container Menu (optional) FAB or Extended FAB (optional) Icon Active indicator Label text Large badge (optional) Large badge label (optional) Small badge (optional)*

> 图像说明：9 elements of collapsed and expanded navigation rails.

## Color

Color values are implemented through design tokens. For designers, this means working with color values that correspond with tokens; in implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview)

![Color roles of 9 elements of collapsed and expanded navigation rails in light and dark color schemes.](https://lh3.googleusercontent.com/d3PlE8MkpZrvAvwFNjnOiUQXi8R7ep0qmhurwSRvAq_yf3Eb44NIbzr78sGxD1gNgCLxhWdlVv_Mti8eRMPEi3Nn0WQRUnjZNO_XRFQt6Yan=s2048)

*Navigation rail color roles used for light and dark schemes: Surface container (optional) On secondary container Secondary container Secondary (vertical), On secondary container (horizontal) On surface variant On surface variant Error On error Error*

> 图像说明：Color roles of 9 elements of collapsed and expanded navigation rails in light and dark color schemes.

## States

States are visual representations used to communicate the status of a component or an interactive element.
The navigation item’s target area always spans the full width of the nav rail, even if the item container hugs its contents.

![4 states of collapsed navigation rails.](https://lh3.googleusercontent.com/1IxCo2XIMga54ROSNhrWET0gIRcndin6fwUN_DdJMu2VZ4PFpdW1-c-vio2nIOXxmj3p_tGkbBc1N0KGdzg6iuqMCS1_ZsgFG1FfzS6Fppk=s2048)

> 图像说明：4 states of collapsed navigation rails.

![4 states of expanded navigation rails.](https://lh3.googleusercontent.com/uvOYTNSaWtfWdqdoR0tVR9eCjmd4f-AEfdMVEacZJc0VwURGK8_8FeAvzOY4Kr3sV9YzZfIF-gguMC8haBwaeJB7tgykjwBvSFhlQtuC4AzahA=s2048)

*Enabled Hovered Focused Pressed*

> 图像说明：4 states of expanded navigation rails.

## Measurements

![Padding and measurements for expanded and collapsed navigation rails.](https://lh3.googleusercontent.com/RTqY8bTqiMpwcsU_pJkWy9rMeFIjRoSs3m15t8w64kdPnvtTTTE6_Dklo68o5dm4vNj_CA14xM6FrVZkyBtYlf4hcPjBAMOTQ3rvBDY60BrmGw=s2048)

*Navigation rail padding and size measurements*

> 图像说明：Padding and measurements for expanded and collapsed navigation rails.

## Common layouts

![4 common layouts of collapsed navigation rail.](https://lh3.googleusercontent.com/Q7TK1on1e6Srj9rXvfTaKHDKgYKSh07xaPRGq0zatThZiQkiwf-UMR1-H60g1esYikZSHRedr3h-lkPoU4ICPljobiH8pOBRjSINWIs7ANcD=s2048)

> 图像说明：4 common layouts of collapsed navigation rail.

![4 common layouts of expanded navigation rail.](https://lh3.googleusercontent.com/z_uzDW3EjZiO_WRnWUJem6qKFygJFreR0EX_C_F4b4gyUdaq1KV9KFpJqgJpBWstqQ1O-CdNp0N6b7mAK8Xp6CkIKHupoRyeHFQkqfLEpnI=s2048)

*Three navigation items Three navigation items with a menu Three navigation items with a FAB Three navigation items with a menu and FAB*

> 图像说明：4 common layouts of expanded navigation rail.

---

## Baseline navigation rail

![8 elements of baseline navigation rail.](https://lh3.googleusercontent.com/ADBFvMHXuRRv0_6Z-N3tRHlMrh88FQQszAdMrNhAM-p2IdU_v8QQRA0cezT6n2vPpVmhQ7R8saOYcTsI1okUonFMqT8GzmCfjymxB9hHPv8=s2048)

*Container Menu icon (optional) Icon Active indicator Label text Large badge label (optional) Large badge (optional) Badge (optional)*

> 图像说明：8 elements of baseline navigation rail.

### Tokens & specs

_Interactive component token table (Navigation rail (baseline), Nav rail item - Horizontal, Nav rail item - Common, Nav rail - Common, Nav rail - Collapsed, Nav rail - Expanded, Nav rail item - Vertical) archived as `raw/source/dsdb/TOKEN_TABLE.5b55bd7cc1ea6e29.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

### Color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview)

![8 color roles of baseline navigation rail.](https://lh3.googleusercontent.com/bYdm_ngSm_bDBlh7cCiignDkbte5hHytBrpjYGp_9BfBLH1hF2zPxV-Oqdm6nn8fSHRROojsHBUwN5etdowcM8IHoq2XH1Qy7rRFtshsl5ca=s2048)

*Navigation rail color roles used for light and dark themes: On secondary container Secondary container On surface On surface variant On surface variant Error On error Error*

> 图像说明：8 color roles of baseline navigation rail.

### States

States are visual representations used to communicate the status of a component or interactive element.

![8 states of baseline navigation rail.](https://lh3.googleusercontent.com/q4Ce0kmHkUU63AUNns9xbrnQx2UlJBT9dfmW-RzlP1iM5biz8sOwR4G7BU8pEmGTbMSy2nnmyYzPFBNwQdyM6b8tJ20dhgkmDEF86WcUpVE=s2048)

*Navigation rail states: Enabled (on active destination) Hovered (on active destination) Focused (on active destination) Pressed (on active destination) Enabled (on inactive destination) Hovered (on inactive destination) Focused (on inactive destination) Pressed (on inactive destination)*

> 图像说明：8 states of baseline navigation rail.

### Measurements

![Baseline nav rail size measurements.](https://lh3.googleusercontent.com/PsBusqTr-OE5bCxYRV_i7_t-UpABd6wh-bbKu-mzMDv5-O3eoKvh-B144jLbqI5sf4B63G0hAv5k0m_hf7qTNA6ktxvfRVdk0cILpP3kghqk=s1004)

*Navigation rail size measurements*

> 图像说明：Baseline nav rail size measurements.

![Baseline nav rail padding and margin measurements.](https://lh3.googleusercontent.com/HCDSa0-MhFtUTT-jj2x4OG8rghWPku3boxc3_KKZzParDgXb2n-nNyXxh-eq8DyOgLXlqmxFHoc2sShKRMWf8m2DKVLHdtpCfsY9_7GGTFA=s1004)

*Navigation rail padding and margin measurements*

> 图像说明：Baseline nav rail padding and margin measurements.

### Configurations

Common arrangements of elements within a navigation rail.

![5 configurations of the baseline navigation rail.](https://lh3.googleusercontent.com/0ArxFOIUj1oF4bmcdt98kcylfvstmfHlWXRI2sVpFC5UG246qn6yr4185ERKim5I5IYDjTqDnWX_fMqGE_nrXr_7dJj5H7sCznQWP5SfkX4h=s2274)

*With a menu With a FAB With menu and FAB, without labels All destinations with text labels With menu, FAB, and label text for all destinations*

> 图像说明：5 configurations of the baseline navigation rail.

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/navigation-rail/guidelines -->

![Colorful, purple navigation rail shown collapsed and expanded.](https://lh3.googleusercontent.com/GxIDRDJ3WXvinNQ4YnsTIwrHRxkkbFMhePUfnvemGUKMkUoSnNHx4asW1OY12fiBEbVIkG1k2gzkjx6td8RHOUJ5HTQR-wIjjhsADi0YS74bRw=s2048)

*Use the menu icon to transition between collapsed and expanded navigation rails*

> 图像说明：Colorful, purple navigation rail shown collapsed and expanded.

## Usage

The navigation rail can display navigation items, a menu, and a floating action button (FAB) in a vertical orientation.

There are two variants of navigation rails, **collapsed** and **expanded**, which can easily transform into each other when the menu button is selected.

### Collapsed

The **collapsed** nav rail runs along the leading edge of the window, and should contain 3–7 navigation items. It should not be hidden.

It can be used in medium to extra large breakpoints, such as tablets and desktop. In  medium windows with few destinations, consider using a navigation bar instead. Compact windows should always use a navigation bar.

![Collapsed navigation rail with “timer” icon on FAB.](https://lh3.googleusercontent.com/2h46aO3pI3H6sk6nAElUSXgQFeS-w8ASJc8WcVkSbZ4bM8FJoTDWdNodAqWyROvWADumQNodvIQiUGDoBjq162uNRm52qDDoSVxUvoCDeNDx=s1352)

*A navigation rail should be the only visible navigation element*

> 图像说明：Collapsed navigation rail with “timer” icon on FAB.

### Expanded

The **expanded** navigation rail can be standard or modal, and should always open from a menu icon. An expanded rail can reveal secondary destinations not visible when collapsed.
The **standard** configuration is placed beside body content. It’s best for larger windows with lots of available space.
The **modal** configuration overlaps the body content, and should be opened from a menu icon. Use the modal configuration for:

- Information dense layouts where space is limited
- Products with many navigation items

![Expanded navigation rail shown expanded by default and expanded over screen content.](https://lh3.googleusercontent.com/rIu9sbUFck_JyT_njeEg4lHlAjh3AAk9ywqBJjvIscUzlfjrCpdRFeo0xbbHaPXPRLHhT6r4b3REQFiy8bfYq6NL4HWe3SweS2Jh8Wh-w_x9=s1352)

*A navigation rail can be expanded by default on larger screen sizes, or can be expanded over content on smaller screen sizes*

> 图像说明：Expanded navigation rail shown expanded by default and expanded over screen content.

In immersive experiences, the expanded navigation rail can be hidden entirely, appearing only when the menu icon is selected.
The collapsed navigation rail should not be hidden.

![Navigation rail and hidden navigation rail with menu icon button for expansion.](https://lh3.googleusercontent.com/zpW2wW2qAXQJ-SEjOJkuv95_V67JRo_aXTjXch0H0gtAx2Iw1T2fhI6Uzf_ZTfOfZs9FFHQpcAGCq_gSQIaMaW1em5ZAq0BnAKQemP6ZvNwf=s1352)

*The expanded navigation rail can also be hidden, appearing only when the menu icon is selected*

> 图像说明：Navigation rail and hidden navigation rail with menu icon button for expansion.

## Anatomy

![10 elements of expanded and collapsed navigation rails.](https://lh3.googleusercontent.com/K29rVWuNxt7ZM-8IHZyjlk_cn-jUQMh0rl7RgA8YoO4CQy7gjAOEOTRjTOMVKHmqiqd__wFgg1x9S9XRivlYbpI5g8rMKMH72G6jcHxr9lM=s2048)

*Container Menu (optional) Floating action button (FAB) (optional) Icon - active Label text - active Active indicator Icon - inactive Large badge (optional) Large badge label Small badge Label text - inactive*

> 图像说明：10 elements of expanded and collapsed navigation rails.

### Container

The navigation rail should be placed on the leading edge of the window. This is the left side for left-to-right languages, and the right side for right-to-left languages.
The container fill can be turned off so the nav rail appears directly on the surface. When doing this, make sure all items have a minimum of 3:1 color contrast.

![Right-to-left navigation rail in Hebrew, and left-to-right navigation rail in English.](https://lh3.googleusercontent.com/bUgxCx9Tu3c9WuH91PXA2QjIevMBn6tgG1lBGIAba1wEGuskgY_Bz68v8lvSEtkODarYt0Len5yAMVjJ9Up8K6pdbSRtJx1Qs438vg_ljnqxvw=s1352)

*The navigation rail should be placed on the leading edge of the window*

> 图像说明：Right-to-left navigation rail in Hebrew, and left-to-right navigation rail in English.

The navigation rail should always run vertically along the side of a layout. Don’t make it horizontal.
Use a navigation bar for horizontal navigation.

![Horizontal navigation rail on timer screen.](https://lh3.googleusercontent.com/udxmG8gmZDlpZIz_P09IGCkCcBDr2nOF8J9W2dtLyJB-KK502wMs8wT0_3nJYHUha4nwHtkeZIlVTD2bCYEW8j_zElnJEcxiSiZWUdVaqKw=s1352)

*Don’t use the navigation rail horizontally. Use a navigation bar instead.*

> 图像说明：Horizontal navigation rail on timer screen.

Navigation rail items can be aligned as a group to the top or center of a layout. On tablets, use center alignment to make it easier to reach items.
The menu icon and FAB should always be top-aligned.

![Navigation rails with different alignments.](https://lh3.googleusercontent.com/uUzI0REj3W8Ikcg-8_A8B7ER0jn5ZqwQXPC7HNF-SjMTVOnvSAAHbxSKkj6svRbXnYpOc_WbWZGzWxhX_MmX6fYWcemiLFvOd0GaieKZCsI=s1352)

*Top and center aligned rail destination placement*

> 图像说明：Navigation rails with different alignments.

### Menu (optional)

The menu button can transition between the **collapsed**and **expanded** navigation rails.
Once expanded, the rail can reveal secondary destinations.
When the navigation rail is expanded, the menu icon should change to represent that it can be collapsed.

![Expanded and collapsed navigation rails controlled by a menu icon button.](https://lh3.googleusercontent.com/FWK4JSK7GSkUbSL0Ru5_wpHxyQtxJzXZBFp5VELaxbTlvB5-OvB0UdlyPqR_BC0PQnAWEGthb7Avm5Z-nQkaaxj_0Zw4xyxfpuGFK_T-Pu0=s1352)

*A navigation rail can expand to reveal more destinations*

> 图像说明：Expanded and collapsed navigation rails controlled by a menu icon button.

### Floating action button (FAB) (optional)

The container of the navigation rail is ideal for anchoring the FAB to the top of a screen, placing the app’s key action above navigation destinations.
When nested within another component, such as the navigation rail, the FAB's resting elevation should be [level 0](/m3/pages/elevation/applying-elevation).

![Navigation rail with a FAB button at the top of the screen.](https://lh3.googleusercontent.com/oYiKoFrv-NTEJMP1NoGGpnlw0RTHmfpGWDm7KmDgeKzvpXq6tMZvMjBzUcZkXpnEK2Lb_cbeWRkwS4i4RGn1zfW0N4RcwSGVgltbcvmD6vY=s656)

*A top-aligned FAB in the navigation rail*

> 图像说明：Navigation rail with a FAB button at the top of the screen.

![Navigation rail with a FAB button at the bottom of the screen.](https://lh3.googleusercontent.com/s5rQ7ZqMReiFJDuNTLI3QZG5nXThDc2zyXO9GOGOYkq5SqlmTt2irYuYcT3D1ttoAODetrzwhsWHgOINHMXnhJWYUNQQYtxs9NN3bXLlWQUE=s656)

*Avoid placing the FAB below navigation items*

> 图像说明：Navigation rail with a FAB button at the bottom of the screen.

The top of the rail can also be used for a logo, however avoid using logos that could be mistaken as buttons.
Don’t use a logo as a menu button to expand the navigation rail.

![Navigation rail with Material design logo at the top of the screen.](https://lh3.googleusercontent.com/C5Svb_WTSpM4Wfs3bueaMRbGCdza7F4CQv9RkTlLeDAluh5XgIXLWLCQxOQUbTQmXIGeQXogQwo-Y0b8XcZ7icjyxXMvRoVxa8VNiO0lFfvJ=s1352)

*Use caution when placing logos in the rail where they might be confused with an action or destination*

> 图像说明：Navigation rail with Material design logo at the top of the screen.

### Active indicator

The active indicator shows which page is being displayed.

![Navigation rail with active indicators present for the current screen.](https://lh3.googleusercontent.com/EF1CNNA3X7zt_QHwCG1cvRSyfzfHTyh--9qYIldY7eksw4aSesXKRw4SXPZnkSloADSqy_sRxI8i8AVCLiynW_8VNtJURJ2ZLbyJHNyIO85w=s656)

*Use the active indicator only for the current open page*

> 图像说明：Navigation rail with active indicators present for the current screen.

![Navigation rail with active indicators present for all navigation items.](https://lh3.googleusercontent.com/1R_loSHtVwuJdfRE5XgV_i_qRUFXYN_TpRvA0liP6Xsuu4VRKU6LceIH5-UeoFlrthRWYDSBrUxttJIo6sV30GM_D3ylSNk2gmYpsB0m-Jw=s656)

*Don’t use the active indicator for more than one navigation item at a time*

> 图像说明：Navigation rail with active indicators present for all navigation items.

The active indicator hugs the label text in the expanded nav rail. To achieve a similar style to the baseline navigation drawer, consider modifying the active indicator to fill the container.
The target area should always span the full width.

![Navigation rail with active indicator that hugs the text and icon.](https://lh3.googleusercontent.com/hOVfpPFEoDZCohfGG7Co6Jw6IMcc02YkOR3mLwULKpFWy7OMo0Mf6oqW6AOdThXoxAPO-2PBXJjbkym_fWjTJK9dvI55ndlDcIwdv-UOogTd=s656)

*The active indicator hugs contents in the expanded nav rail*

> 图像说明：Navigation rail with active indicator that hugs the text and icon.

![Navigation rail with active indicator that is larger than the content within it.](https://lh3.googleusercontent.com/tuFnEGxCHBbVdAXhhN_rJqIJnstmn0alBNH27dZEYXAToh5_iJt7ngKu_JuGe8vCrNOAt3tHHIOf_CF-W9FaFIdcPqdpPipEzAqCq0e3vhp9=s656)

*Override the indicator to fill the container to more closely resemble the baseline navigation drawer*

> 图像说明：Navigation rail with active indicator that is larger than the content within it.

### Icons

Navigation rail items must use icons that symbolize the content of their page. Browse popular icons on [Google Fonts](http://fonts.google.com/icons).

![Navigation rail with icons that fit the destinations, like a timer icon and label leading to a timer feature.](https://lh3.googleusercontent.com/r7F7H0DT3iS8O0phOqNEAAv8FXHqQqjoNXktFu9wZxgTECeTzMYEmL2v0BCkNmXHNYe1n5AFnzCxkTdnFrxla5bgN9BQm9Y9EsffBp33b-ho=s1352)

*Icons should symbolize the content of the page they open*

> 图像说明：Navigation rail with icons that fit the destinations, like a timer icon and label leading to a timer feature.

When a destination is selected, the icon fills and changes color. An active indicator appears behind the icon.

![Icons with and without an active indicator.](https://lh3.googleusercontent.com/5WVpp1TzshypJEsM_D97u8Se85vS1DVkFiDmfjCuM2NuuUFXwatbaOQvWZzSwTCL50vO6z2EJa9bAZ5pLOIlT5bhsBW1RCLl_2iPzkQxSK6R=s1352)

*Selected navigation items have an active indicator, a filled icon, and a more prominent color*

> 图像说明：Icons with and without an active indicator.

### Label text

The label text should be a short, meaningful description of each navigation destination and another way for users to understand an icon’s meaning.
All navigation items require a one word label text.

![Navigation rail with clear text labels.](https://lh3.googleusercontent.com/Fm-xtADVGRa-LHHZH2Ea4wv02JaN0BFg54-f-pC3orM700ksdkm5H9P7Pxy4ApBKhM8_FkiX8hM4fxI5Mf4XX8bOBmV14blkY6OZilAWhRKB=s1352)

*Write clear and concise labels that describe the destination page*

> 图像说明：Navigation rail with clear text labels.

Avoid wrapping long labels when possible. If necessary, create a line break between words, or hyphenate longer words.

![Navigation rail with lengthy text labels.](https://lh3.googleusercontent.com/jX9TPaBUelb9gCCCPz9ho9nGZMxINrWu6O3L07YR2m8VU9-6n_U2C0hTsKv6AI63x_peq9oRMhAd6PZl5blkXv-4Ei1rir_Bg9E7697bjpW0PQ=s1352)

*Break up longer phrases into two text lines if necessary*

> 图像说明：Navigation rail with lengthy text labels.

Labels should be short enough to not be truncated. Don’t shrink the type scale to fit longer text labels.

![Navigation rail with truncated text label with ellipses.](https://lh3.googleusercontent.com/k8Evv4hVCyB0VJ98WfSJG6NhGTmUYscPdjlnPoVZfn0O2pjjlllVVz3OkiaCX4U0HvMohqg1xpWyelhFTuDRrbZUjrsN3TBWH2RrQBnQpzlpTg=s656)

*Don’t truncate or display an ellipsis in place of label text*

> 图像说明：Navigation rail with truncated text label with ellipses.

![Navigation rail with small text label.](https://lh3.googleusercontent.com/Iq56THYxbtBUtYdv1v5MmRkefGqCFNx6jretIqaYBzO7FVSe2bvn0LXGetVP6S-_B78SXhqSq6Y3mvEtziIy9RLvLgIZ1oI3onVhVyh_rCg=s656)

*Don’t reduce the type size to fit more characters into a destination label*

> 图像说明：Navigation rail with small text label.

### Badges

Navigation rail icons can include badges to communicate dynamic information about the  destination, such as counts or status.
In compact nav rails, the badge is placed in the upper right corner of the icon. In expanded nav rails, the badge should be placed next to the label text.

![Navigation rail with badges on each icon.](https://lh3.googleusercontent.com/BIZA3N5sxhLdXtAlS5ZkQhxIp-YhBdIeJLsDctJhl7aeEBHPY23vJv_erv_TbghXBqJ7GiGEDwVvzRQQvvpDU4UWUUoE25w_FmO1Ad8jUcc=s1352)

*1. Small badge on a rail destination 2. Large badge with a number 3. Large badge with a maximum character count*

> 图像说明：Navigation rail with badges on each icon.

### Divider (optional)

A vertical divider can help separate the rail from app content. The divider should be positioned on the edge of the rail container that’s adjacent to the app’s content area.

![Navigation rail with divider separating it from screen content.](https://lh3.googleusercontent.com/jQkC6IMFITRhepIqyBdjoW3KlwZt5q8IQOMtBJk0RTM5xp-td0KrvW10eis31EiAPJR8LpAF-UU-7_YOM-amMlPQaqyb8BHcoXDdZJsJgsxKFA=s1352)

*A divider can make the navigation rail container distinct from other on-screen content*

> 图像说明：Navigation rail with divider separating it from screen content.

## Placement

In adaptive layouts, the navigation rail should be placed outside any panes, always along the leading edge of the window. Don’t place it within body content.
When the navigation rail is hidden, the body content can fill in the remaining space as long as the menu icon is still accessible.
Tabs can be used alongside a navigation rail to create an extra layer of visible navigation.

[▶ 观看视频：Expanded navigation rails can open from menu buttons on mobile](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fm3%2Fimages%2Fmapifwv9-GM3_Expressive_Nav-Rail_Guidelines_32_IA_V10.mp4?alt=media)

> 图像说明：Navigation rail collapsed next to screen content, and expanded overlaying screen content with secondary destinations.

## Adaptive design

For more, see [adaptive design](/m3/pages/layout-overview/adaptive-design/).

### Resizing

When moving from a large screen to a small screen, a navigation rail can transform into a navigation bar, providing the same quick access in a configuration that’s easier to use on smaller displays. Never use the navigation rail and navigation bar simultaneously.

Only use navigation rails for medium breakpoints and larger. Don’t use a navigation bar. If there are more than five destinations, consider using a modal expanded nav rail instead.

**Compact:** Don’t use a standard navigation rail for compact layouts due to space constraints. Use a navigation bar instead.

**Medium:** Use a navigation rail, especially if prioritizing persistent vertical navigation over maximizing vertical content space.

**Expanded to extra-large:** Use a navigation rail, not a navigation bar. Consider available horizontal space and the number of destinations when choosing between standard and modal.

![Navigation bar on a phone screen and navigation rail on a tablet screen.](https://lh3.googleusercontent.com/YdmDDB0mI20EU60e-SfZwoHC3LGV-nrD5Iitx4-sdrQFSKglu-pprmHxzLsZg2S2SPJ-EoPw7ZWL1gBzfjDONpgoglqdd0mScNwbghavBwxs=s1352)

*On smaller devices, use a navigation bar. On larger displays, use a navigation rail.*

> 图像说明：Navigation bar on a phone screen and navigation rail on a tablet screen.

### Presentation

When the navigation rail transitions from collapsed to expanded, the contents of the page should automatically adjust to fit.
The contents of the navigation rail also expand to fill the space. For example, the FAB should transition into an extended FAB. 
Extra destinations can be shown in an expanded nav rail.

[▶ 观看视频：Use a standard expanded rail when there are secondary destinations or actions that have lower priority than the main navigation items](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmalqalnw-GM3_Expressive_Nav-Rail_Guidelines_27_IA_V07.mp4?alt=media)

> 图像说明：Extra destinations in an expanded navigation rail.

## Behavior

### Scrolling

Destinations in the navigation rail should remain visible and fixed when scrolling vertically.

[▶ 观看视频：Rail destinations remain fixed while on-screen content scrolls vertically](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm5v1vvd7-J%20-%20Scrolling%20RENDER%20-%202x.mp4?alt=media)

> 图像说明：Screen content scrolls while rails stay fixed.

If a layout scrolls horizontally, the rail can scroll off-screen or remain fixed. To distinguish that content is scrolling underneath the rail, use a divider or add elevation to the rail.

[▶ 观看视频：A divider and color fill change create visual distinction between the rail and horizontally scrolling content](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0gtjndl-K%20-%20Side%20Scroll%20RENDER%20-2x_240821.mp4?alt=media)

> 图像说明：A nav rail with a divider between it and the page’s content.

[▶ 观看视频：Elevating the rail to level 1 creates visual distinction between the rail and horizontally scrolling content](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmbs2jj48-GM3_Expressive_Nav-Rail_Guidelines_30_IA_v01%20(1).mp4?alt=media)

> 图像说明：A nav rail with slight elevation.

### Selection

When a destination is tapped, the destination screen uses a [top level](/m3/pages/motion-transitions/transition-patterns#f852afd2-396f-49fd-a265-5f6d96680e16) transition pattern. In addition, the icon becomes filled and the active indicator expands from the center of the icon.

[▶ 观看视频：Tapping a destination uses a top level transition pattern](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0fvmjbe-L%20-%20NAV%20Selection%20-%20RENDER%202x_240821.mp4?alt=media)

> 图像说明：Selection transition between one navigation item and another.

### Back

On Android, a gesture called predictive back allows people to swipe left or right on the screen to go back or dismiss modal components.

- Previous screen is revealed in a preview to signal the destination
- Predictive back only applies to the **modal expanded** navigation rail.

A list of compatible components is available on the [gestures page](/m3/pages/gestures/).

[▶ 观看视频：The nav rail pops off the edge of the window during the predictive back gesture](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fm3%2Fimages%2Fmapifi58-GM3_Expressive_Nav-Rail_Guidelines_PredictiveBack_IA_V02.mp4?alt=media)

> 图像说明：Modal expanded navigation rail with Android predictive back feature.

### Selection

When a destination is tapped, several transitions occur:

- A touch ripple appears
- The outgoing icon color changes from a brand color to grey
- The outgoing icon moves down to align with the deactivated tabs, and then the label fades out
- The incoming icon color changes from grey to a brand color
- The incoming icon moves up, and the incoming label fades in

![A tapped destination transitions from inactive to active](https://lh3.googleusercontent.com/B7aiYo5IM932EzqTfX7bkS08Ebciat0LGJWQg8PM6ZD1tl7iIqXm2lmUyfQ56VoXLoaTaNmMuVgsSg5QLBA6q67v88RUwONUL0LfX01m5LU9=s676)

*Tapping a destination changes the outgoing icon color to grey, aligns the icon with deactivated tabs, allowing for the incoming icon to move up and change to a brand color*

> 图像说明：A tapped destination transitions from inactive to active

## XR

<!-- canonical tab URL: https://m3.material.io/components/navigation-rail/xr -->

> Note: star Note: This is a rapidly changing space. Guidelines are primarily intended for designers at this time. Find what’s implemented in code in the design kit .

Extended reality (XR) interfaces have special design requirements, like showing apps in 3D space. Material has XR-specific navigation rails with custom specs and guidance. See [XR developer documentation](http://developer.android.com/design/ui/xr/guides/foundations) for more details.

## Variants

There are two variants of navigation rail orbiters: the contained FAB and spatialized FAB navigation rails.

![Navigation bar orbiters with a contained FAB and a spatialized FAB.](https://lh3.googleusercontent.com/dPJqjYJCk9bPHeSRMvYPWuDtexUzZDMRBk6vNciqpu5z0dQG30QbaVle64vcI2dusE8aqPEUqFra47gf6R870mBGAhYghroP90OYqWugm180=s2048)

*Contained FAB rail Spatialized FAB rail*

> 图像说明：Navigation bar orbiters with a contained FAB and a spatialized FAB.

## Anatomy

![Diagram of navigation rail orbiter identifying 9 internal elements of the component.](https://lh3.googleusercontent.com/rU4TAGNiKzJj6z-L-jcKcfsZTlzzuIycA30T85HGQ_JyBo49apcjkI9TKY5yvPo4-heaO-X5nfrETlyizfZ9_FlQaV-z9BZQFNZ1S7N-MP-y=s2048)

*Container Active indicator Large badge (optional) Badge (optional) Large badge label (optional) Label text Icon Embedded or spatialized FAB (optional) Menu icon (optional)*

> 图像说明：Diagram of navigation rail orbiter identifying 9 internal elements of the component.

## Color & elevation

On XR, color is used to highlight elevated UI elements and orbiters. With [spatial elevation](https://developer.android.com/design/ui/xr/guides/spatial-ui#spatial-elevation), the navigation bar displays above the spatial panel, on the Z-axis. Color communicates elevation on UI elements and orbiters. Elevated nav rails can use any of these color options:

![4 versions of elevation color strategy.](https://lh3.googleusercontent.com/M6OH6zh7_zTrkS1zUDj-eceTyjgUMahrpEPl6WDJMMAuoODDcaGHDbMtZDzxApkri7IjSHwtCZnBxQnucLJCwA_zJawPO2gSn5i8Qo7-DxNp=s2048)

*Surface container with tertiary FAB Surface container high with tertiary fixed dim FAB Surface container highest with tertiary fixed dim FAB Tertiary container with primary FAB*

> 图像说明：4 versions of elevation color strategy.

## Measurements

![Measurements and padding for navigation rail orbiter with contained FAB.](https://lh3.googleusercontent.com/rLe0xRyUvCeR1tXOPjPJ-hELWYJVzjkIMhHriNOGkHBiJEzAGt7hAMOrn9O5uGpAapq6A1uzhFSbP9u7GChXoBzMVpGj-MJ_q72tJBrP0X0avA=s1004)

*Navigation rail orbiter padding and measurements with contained FAB*

> 图像说明：Measurements and padding for navigation rail orbiter with contained FAB.

![Measurements and padding for navigation rail orbiter with spatialized FAB.](https://lh3.googleusercontent.com/VGWnkF5eQPdJ2RNo4C0VAmVigdGhBqswyXKAYq0cQgHfCPwPFHm7JKlRPkOgAHxPTtww-Wmm2TnRan4iae_giCyC0KgU76nsh_2z6K2-lW-7=s1004)

*Navigation rail orbiter padding and measurements with spatialized FAB*

> 图像说明：Measurements and padding for navigation rail orbiter with spatialized FAB.

## Usage

In full space, a navigation rail can appear in an orbiter for a more immersive experience. Currently, spatial capabilities, such as orbiters, are only available in full space. In home space, use a regular navigation rail on the same plane as the body content to mimic a 2D experience.

[▶ 观看视频：Navigation rail orbiter behavior and placement changing when going from a 2D to a 3D experience](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm4cmf60w-navrail_01.mp4?alt=media)

> 图像说明：Interface showcasing navigation rail behavior and placement when transitioning from a 2D to 3D experience.

## Behavior

### Global context

Intended for global navigation, a nav rail orbiter should be centered along the left or right edge of the app it controls. It stays anchored to the app during layout or content changes to ensure controls are easy to find.

[▶ 观看视频：A navigation rail orbiter should be placed in global context, centered and anchored to the left or right of the app](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fma4acdxe-XR_Nav-Rail_Behavior_01_V02.mp4?alt=media)

> 图像说明：A navigation rail orbiter placed in global context.

### Local context

Don’t place a navigation rail orbiter in local context or [between spatial panels](/m3/pages/navigation-rail/xr#519a112b-51d6-4200-96a9-54af92fb787d). Local placement can make controls hard to find. Nav rails are designed for app-level navigation, so should only use the global context.

[▶ 观看视频：Avoid placing a navigation rail orbiter in local context. It can be hard to find if placed between two spatial panels.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fma4acsak-XR_Nav-Rail_Behavior_02_V02.mp4?alt=media)

> 图像说明：A navigation rail orbiter placed in local context.

## Placement

### Navigation context

The position of the navigation rail orbiter should communicate its navigational context:

- Use **offset positioning** for global actions that affect the overall app experience
- Use **inset positioning** for local actions that are specific to a spatial panel

A navigation rail orbiter can either overlap or be positioned adjacent to spatial panels with a 20dp margin for visual separation.

[▶ 观看视频：Position the navigation rail orbiter to reflect context: offset for global actions, inset for spatial panel-specific actions](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm4cmibon-navrail_02.mp4?alt=media)

> 图像说明：Navigation rail orbiter offset and inset positioning.

### Inset positioning

Don’t obstruct content. To ensure a balanced and uncluttered layout, a navigation rail orbiter should overlap spatial panels by 12dp and no more than half their width.

[▶ 观看视频：Avoid overlapping an inset navigation rail orbiter by more than half its width](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm4cmliqr-navrail_03.mp4?alt=media)

> 图像说明：Nav rail orbiter overlapping content by more than half its width.

### Vertical alignment

A navigation rail orbiter can be aligned to the top, middle, or center of spatialized panels, providing different levels of visual prominence and accessibility.
Align the navigation rail orbiter based on the specific design and user experience goals for the application.

[▶ 观看视频：Align the navigation rail orbiter at the top, middle, or center of spatialized panels](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm4cmooik-navrail_04.mp4?alt=media)

> 图像说明：Nav rail orbiter positioning moving from the top, to middle, to center of spatialized panels.

The navigation rail orbiter placement shouldn't exceed the height of adjacent spatial panels.

[▶ 观看视频：The navigation rail orbiter shouldn’t exceed the height of the spatial panel](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm4cmqshd-navrail_05.mp4?alt=media)

> 图像说明：A nav rail orbiter positioning above its spatial panel.

### Spatial panel alignment

Avoid placing a navigation rail orbiter between spatial panels. This negatively affects the interface structure.
For layouts that span more than two spatial panels, consider using a navigation bar orbiter.

[▶ 观看视频：Don't place a navigation rail orbiter between spatial panels](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm4cmtuvy-navrail_06.mp4?alt=media)

> 图像说明：A nav rail orbiter incorrectly positioned between spatial panels.

## Spatialized FAB

There are two variants of navigation rail orbiters with different FAB treatments:

- **Contained FAB rail:** A contained FAB within the rail. This offers a compact and familiar layout.
- **Spatialized FAB rail:** The FAB becomes an orbiter of it’s own and is placed outside the navigation rail orbiter. Use this for higher emphasis and a distinct spatial effect.

Use the spatialized FAB rail to emphasize key actions and leverage XR hierarchy. Use the contained FAB rail to be more subtle, and align the experience with the baseline navigation bar.

[▶ 观看视频：Choose between a navigation rail orbiter with a contained FAB or a spatialized FAB](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm4cmvtu0-navrail_07.mp4?alt=media)

> 图像说明：Interface showing the difference between a navigation rail orbiter with a contained FAB and spatialized FAB.

To maintain visual association, place the spatialized FAB in close proximity to the navigation rail orbiter. Material recommends a 20dp margin.
The spatialized FAB can be placed above or below the navigation rail orbiter.

[▶ 观看视频：Position the spatialized FAB close to the navigation rail orbiter](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm4cmyijj-navrail_08.mp4?alt=media)

> 图像说明：Spatialized FAB positioned close to the navigation rail orbiter.

While the spatialized FAB and navigation rail orbiter are typically positioned together, their placement is adaptable.

[▶ 观看视频：Use caution when positioning spatialized FABs. Keep them within the height of adjacent spatial panels](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm4cn0kcj-navrail_09.mp4?alt=media)

> 图像说明：Spatialized FAB positioned with excessive spacing between itself and the navigation rail orbiter.

## Accessibility considerations

[XR accessibility](https://developer.android.com/design/ui/xr/guides/get-started#make-app) guidelines are still evolving. XR navigation rails should follow applicable Material [nav rail accessibility standards](/m3/pages/navigation-rail/accessibility).

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/navigation-rail/accessibility -->

## Use cases

People should be able to do the following using the assistive technology:

- Navigate between navigation destinations
- Select a particular navigation destination from a set
- Get appropriate feedback based on input type

## Interaction & style

When a navigation item is tapped, the active indicator appears, providing the following feedback to the user that it is selected:

- A ripple passes through the indicator
- The icon switches from outlined to filled
- The icon and text change color

When hovered, the hover state appears, providing a visual cue that the destination is interactive.

![Colorful, purple navigation rail shown collapsed and expanded.](https://lh3.googleusercontent.com/Ci263B7ql0b4Czaq02IHo5sznQaqC7gz730zUeTew1s-bgUjONe6cNHyC_gLQIwSBToM2D7dpMkeitSBZo04hGdRm49hgeSxzDG8ce9b-SaOrA=s656)

*Touch: Tap*

> 图像说明：Colorful, purple navigation rail shown collapsed and expanded.

![Tap indicator on a collapsed nav rail.](https://lh3.googleusercontent.com/XriNYbNOmW6h6qbu5RqwsCa6lDQ-nxp0dSa4jmNKLtpqluVrXUOb1BfJSo7MRJr7XsuXiV9gYqYUszCh54fk-eC2dU6YpkJj5FELSBFBCnVe=s656)

*Cursor: Hover, Click*

> 图像说明：Tap indicator on a collapsed nav rail.

The target area for expanded navigation rails spans the full width of the container, even though the active indicator visually hugs the content.

![Touch indicator on a nav rail.](https://lh3.googleusercontent.com/VUSgnlqTQ9ujqmYqZtVolll55OqH0G4RObG_2MUcobykI90CmeLYAYyKe5MVP_NlZlJCJBTulWb6S9Xhetrxrey70HYAM6TjKX-Rixb3aVNc=s1352)

*Touch: Tap*

> 图像说明：Touch indicator on a nav rail.

Use a filled icon for the active destination and outlined icons for inactive destinations.
Active and inactive icon colors need sufficient contrast against the container.

![Navigation rail with filled element.](https://lh3.googleusercontent.com/P11BYk9Fv_cmWlxIseQtRXXjvSMLXWwbWNXOUV5qyK0WeFpJoA5QfgFXGKx_j2059FIqMck1TR2dzQb8-0ccDXRTZJE9bl8oN8nuYvoJGFXq=s656)

*Use the default color scheme to ensure proper contrast and emphasis on the active destination*

> 图像说明：Navigation rail with filled element.

![Nav rail with multiple navigation destinations and multi-colored contrast.](https://lh3.googleusercontent.com/HbxEj6ejSqgdpIRmodHugbJBL3c0fQ5KFlV5dgK_5V1n2dMk0NaxrYIjvJ9Av5zMQokqD9e5ehooRjjb_ojzXQ4u1nYiuuLEpCf1RPlHOVtn=s656)

*Don’t use more than two colors for destinations or low-contrast colors in the navigation rail. This will make distinguishing active items difficult.*

> 图像说明：Nav rail with multiple navigation destinations and multi-colored contrast.

If an icon doesn’t have a filled style, use the semibold icon weight instead.

![Icon button with semibold weight, without filled options.](https://lh3.googleusercontent.com/afrnDps3aaWrWrpfHjUIQcX7fFnx9RKgW5Px2lb-xFwVNl4RDLmbu5jcAt84LkN-IuEPPVzxQxns7gNVeZ4fcud01LiUywTQY4Sd_IUSBF4=s1352)

*An icon with no filled option should use the semibold weight when active*

> 图像说明：Icon button with semibold weight, without filled options.

### Text scaling and truncation

When someone sets their device to show a larger text size, the navigation rail items should grow vertically to accommodate larger labels while retaining the default padding. It’s okay for scaled text to wrap in navigation items.

To remain accessible, ensure the full label is always visible on-screen at up to 2x text sizing. Beyond this size, text can truncate.

![Nav rail with text scaled to 1.5x size. All labels are on one line.](https://lh3.googleusercontent.com/tYZmdIuJLLYBgueCi-0nF0dj5LjHfj9IE07vFdD0VF9lBv1KLVvWFEco95VwHAD_eBfAujatxKyuon_9snaYd6vsHpbtEDZFG6WJWCkQ_Kw=s656)

*Text scaled to 1.5 size*

> 图像说明：Nav rail with text scaled to 1.5x size. All labels are on one line.

![Nav rail with text scaled to 2x size. Some labels wrap to two lines.](https://lh3.googleusercontent.com/4XpLwZ0WQ6TRGOQ7KKmNzI2Fw6R3BB6FBZhcozSBM22_L-I2cI_8NT5SsPyg3MVwb-zMOfmqRb4W5COqsRQYHqGSM4U078HkiIrsbVGUhJ9J2w=s656)

*Text scaled to 2x size*

> 图像说明：Nav rail with text scaled to 2x size. Some labels wrap to two lines.

### Initial focus

Initial focus lands directly on the first interactive item, whether it’s the menu, the FAB, or the first navigation item.
From the FAB or menu, **Tab** brings the person to the navigation items. **Tab** or **Arrows** then navigate between items.

![Arrows help people move between pages.](https://lh3.googleusercontent.com/uka81fCCer15H1nGKqK-S58ciolCL58aPGBs06LD-BpVsLg3scVs98go8n9_t8hdTU2QVe6d9Oadlk6M0FELmpfSfBaU8aQUG49sRcAA6lQ=s656)

*Use arrows to move between navigation items*

> 图像说明：Arrows help people move between pages.

![Space/enter help people choose a navigation destination.](https://lh3.googleusercontent.com/wvS9THKaYToIBEs6d7JMXTHhHFHAHfZF0_VtDH3i66f5KVUXvDJhFHhT3zwjNJP2LhXzSGq974l62Ki0i98ujfePD0HJMrmFMSp_pf8bLbqc=s656)

*Use space/enter to activate the focused navigation item*

> 图像说明：Space/enter help people choose a navigation destination.

### Visual indicators

Icons give the dominant cue of the navigation state. Use a filled icon for the selected destination to contrast with outlined icons for the non-selected destinations.

![Nav bar with an active, filled icon button.](https://lh3.googleusercontent.com/XUqYMJah007No97r-DH6kM6T96t371aMBq49oVLCi6vuQW03_ATxqve3pHnA02HyT6LX71HF0SIANpZ2mQKMmJ_vKxVztyZidH9ROe_0nMY=s656)

*Use a filled icon variant on the selected navigation item to differentiate from inactive navigation items*

> 图像说明：Nav bar with an active, filled icon button.

![Selected navigation item without filled icon style.](https://lh3.googleusercontent.com/wLD1ss6voUdw678y9xn-lWPbyO4SQchmf7q7TzSQ4QRzXKavbM4v-akcaf4ml0h5fiRiUcoKDA3r1WVxQx5EtZGWZBhxfim237zGeiewPovc=s656)

*Avoid using the same unfilled icon style for both selected and unselected items because it lacks important visual feedback cue*

> 图像说明：Selected navigation item without filled icon style.

## Keyboard navigation

| Keys | Actions |
| --- | --- |
| Tab / Arrows | Navigate between interactive elements |
| Space / Enter | Selects an interactive element |

## Labeling elements

The accessibility label for a navigation item is typically the same as the adjacent text label.
When the visible UI text is ambiguous, accessibility labels need to be more descriptive. For example, a navigation item visibly labeled **Recent** would benefit from additional information in its accessibility label to clarify the destination's intent.
Note: On Android Views (MDC-Android), a more descriptive accessibility label is not available and the role is not announced.

![“Maps” is both the icon label text and the accessibility label.](https://lh3.googleusercontent.com/DPmL9wgUmaU1tw-HOqijb6oN-Ht_BplkLbIfQ_Dw85dGtwOcso18juzmgJuBpfiBpCQDVu0ptYIxB36LqpTdkYH7p75IiidEFXXN8wosM_Wp7A=s1352)

*While the visible label text reads Recent , the accessibility label for this switch clarifies its function: Recent images*

> 图像说明：“Maps” is both the icon label text and the accessibility label.
