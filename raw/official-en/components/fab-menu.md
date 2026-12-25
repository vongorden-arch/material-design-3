# FAB menu

> 来源：https://m3.material.io/components/fab-menu ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-07-17T06:58:33.953Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/fab-menu/overview -->

- Opens from a FAB to show 2–6 related actions floating on screen
- One FAB menu size for all sizes of FABs
- Not used with extended FABs
- Available in primary, secondary, and tertiary color sets

![3 FAB menus in different color schemes.](https://lh3.googleusercontent.com/4NNLXzm4nDAd6W_7uLB-8CcLX6QHB50HcSv_pKTMvf0vUXT8jFO8D1XIk9bmSmqDTGskEM78fdU6fACAqtrQGhFEECfCX2MbanbvgFzQe-5-=s2048)

*The FAB menu comes in three color sets: primary, secondary, tertiary*

> 图像说明：3 FAB menus in different color schemes.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Android / MDC | Android Views (MDC-Android): Expressive | Unavailable | — |
| LIT_IMPLEMENTATION | Web: Expressive | Unavailable | — |
| Jetpack Compose | Jetpack Compose: Expressive | Available | [打开](https://developer.android.com/reference/kotlin/androidx/compose/material3/package-summary#FloatingActionButtonMenu(kotlin.Boolean,kotlin.Function0,androidx.compose.ui.Modifier,androidx.compose.ui.Alignment.Horizontal,kotlin.Function1)) |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |

## M3 Expressive update

**May 2025**

The FAB menu adds more options to the FAB. It should replace the speed dial and any usage of stacked small FABs. [More on M3 Expressive](https://m3.material.io/blog/building-with-m3-expressive)

New component added to catalog:

- One menu size that pairs with any FAB
- Replaces any usage of stacked small FABs

Color:

- Contrasting close button and item colors
- Supports dynamic color
- Compatible with any FAB color style

![4 screens. The FAB menu is on the first, and 3 FABs of different sizes are on the others.](https://lh3.googleusercontent.com/G_I6cD3muqeYtklKnjBuRoD4EyX3kY8eA0VMkhuEoB0uyxvkbuDyQDDJwoS2qaPp23sq4mRr7JJA4gLDxPSKwmy9_VwMlveQiMVoU9XjRiE=s1352)

*The FAB menu uses contrasting color and large items to focus attention. It can open from any size FAB.*

> 图像说明：4 screens. The FAB menu is on the first, and 3 FABs of different sizes are on the others.

## Differences from M2

![M2 speed dial.](https://lh3.googleusercontent.com/1XufzBWGaegzF3zxzv4wMrDpP29HPwuI4LZeI6pfvqKXICOO6W1KzhkwH7Mh3blPyF89uQp4xMPefinvZCDW7xgK9dpGIbn38u1GdjnJDPn2=s1004)

*M2: The speed dial used small round FABs*

> 图像说明：M2 speed dial.

![GM3 FAB menu.](https://lh3.googleusercontent.com/6YuuxvgzJGqCoaOT6irc_OIDVSuBu0qdJx0Wkq6QtbTMqsIDL1tjl3QVbCxBIOZI8zcIdzOpqyPnWymZxDALptsf-lM03EB5LcMlyhhqSWJy=s1004)

*M3: The FAB menu uses dynamic color and a larger item size*

> 图像说明：GM3 FAB menu.

## Specs

<!-- canonical tab URL: https://m3.material.io/components/fab-menu/specs -->

## Variants

![The FAB menu in its single variant.](https://lh3.googleusercontent.com/aEJrDU0HXKoBxMGFWOq1I7O6QB2fl6EPJGEDSP0L7CVDgvAjMdaM_LX10txGb1GDquvp0R-IiszOHSY23xw1qRcCit1YcAxSgB4P3HKa4wGs=s2048)

*There’s one variant of FAB menu*

> 图像说明：The FAB menu in its single variant.

| Variant | M3 | M3 Expressive |
| --- | --- | --- |
| FAB menu | -- | Available |

## Configurations

![3 color configurations of FAB menus.](https://lh3.googleusercontent.com/ysJ9Ea896_EYwed_YofScZMv_HuE8BH4IJVkWyw4v2Xw-KInaEtXmOyWaaQNTTAZw0oLB9neXbgOnHTv2rPWRCii81v_hwh0ZkDiyQp2seY=s2048)

*Three color sets: Primary Secondary Tertiary*

> 图像说明：3 color configurations of FAB menus.

| Category | Configuration | M3 | M3 Expressive |
| --- | --- | --- | --- |
| Color | Primary set, secondary set, tertiary set | -- | Available |

## Tokens & specs

Use the table's menu to switch token sets. The FAB menu has a common token set and six color sets, three for each element (close button and menu item). [Learn about design tokens](/m3/pages/design-tokens/overview/)

_Interactive component token table (FAB menu - Common, FAB menu close button - Color - Primary, FAB menu close button - Color - Secondary, FAB menu close button - Color - Tertiary, FAB menu list items - Color - Primary, FAB menu list items - Color - Secondary, FAB menu list items - Color - Tertiary) archived as `raw/source/dsdb/TOKEN_TABLE.1a076cec8bc202c2.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Anatomy

![2 elements of a FAB menu.](https://lh3.googleusercontent.com/CsC2u7L3QL6svcrFzmZM2foCzJxzUjF93lwZuZ-oJW7RK-lKsp4Ei0iNdLiNhbFST2y9U34PClKaRDJVJK8dT582gl98nYYhiCGKAwXNSKO6=s2048)

*Close button Menu item*

> 图像说明：2 elements of a FAB menu.

![5 FAB menus showing the range of 2–6 items.](https://lh3.googleusercontent.com/KIWWfbv6JG0LIK8rzUSHcalH5BrNbW8_o8_U3uLqVkUDcdZNw4VS_nwoQ33DaomQXt95s6R_EY49aEQsWTQhxxDn2aYrDvU4ZSv4_arxasPc=s2048)

*The FAB menu can have up to six items*

> 图像说明：5 FAB menus showing the range of 2–6 items.

## Color

Color values are implemented through design tokens. For designers, this means working with color values that correspond with tokens. In implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview)

![12 colors of the FAB menu.](https://lh3.googleusercontent.com/tZxH6WCjbJBIqPlpd4_nt_npacUlh9WWyrIqJWs6Z1BCdGKbGFPt_BaW0CrG9HHNVQzBFYxxGU4hYm8LnEeWldCP9dezTNn3BwRy0uvJR2FoEw=s2048)

*On primary container Primary container On primary Primary On secondary container Secondary container On secondary Secondary On tertiary container Tertiary container On tertiary Tertiary*

> 图像说明：12 colors of the FAB menu.

## States

States are visual representations used to communicate the status of a component or interactive element. [Learn more about interaction states](/m3/pages/interaction-states)

### Close button

![4 states of the FAB menu close button.](https://lh3.googleusercontent.com/IBxWcDPavbWf55MsedxQZnCouJM3OZfbOudsfZQNrILcXhsyU_EI9iIEZ1UeKo-BwB7btsT0_0ZApQFHjZA4TOMjuOaY7TDtozX-qV09ssI=s2048)

*Close button states in light and dark themes: Enabled Hovered Focused Pressed*

> 图像说明：4 states of the FAB menu close button.

### Menu item

![4 states of the FAB menu items.](https://lh3.googleusercontent.com/GHST3WLAtYjpsKWjXfoTtSy1pybwjIFPYgrw1GBjynLRHHSxmZWT-t8VhnSMGbOvYWG0O65po5ceeOVrqt5KKtMzyxazm1PLFiTj4KMgg-CB=s2048)

*Menu item states in light and dark themes: Enabled Hovered Focused Pressed*

> 图像说明：4 states of the FAB menu items.

## Measurements

FAB menu items share the same measurements as the medium button specs.

The close button should always be 56dp.

![FAB menu size measurements.](https://lh3.googleusercontent.com/6K5OibGh_d83LTRduhambKrHPD8JMVCHm19eHlen8e58fVWnoLyh8wWGZyLrdCPSO8Q3m01icndNcp7uuA0LLzeHzKWk60mGzGS3wrlB78o=s1352)

*FAB menu size measurements*

> 图像说明：FAB menu size measurements.

The FAB menu animates from the top trailing edge of the FAB to ensure a smooth animation.

![FAB on a mobile screen with 16dp margins annotated.](https://lh3.googleusercontent.com/WhBYTHZseZ9EfjdiU3CqPLeEC36wFENc3fV_9h5eR9T5ze6ooQya6w3-f1JWj7bBOkJnQHFL3LpbcmG_N1zDZC9RT3dkok2EOHrbxNP5-rQ=s656)

*The FAB should always have 16dp margins*

> 图像说明：FAB on a mobile screen with 16dp margins annotated.

![FAB menu opened from a FAB has matching margins of 16dp.](https://lh3.googleusercontent.com/HWYLNxfsd_aBEZRMazrMRxUthRgVqeA8_evmV1IZrkKg878uq7DK0dg5EZaR8q7n-QP_kLrEaYALuBpmKtQjnBiVXhjfz_1-yYZw-CG0MTQ=s656)

*The close button and FAB share the top trailing corner as an anchor and appear in the same place*

> 图像说明：FAB menu opened from a FAB has matching margins of 16dp.

Larger FABs will place the FAB menu slightly higher, with larger margins underneath.

![Medium FAB on a mobile screen with 16dp margins annotated.](https://lh3.googleusercontent.com/gce3Kgv0OcZSOCiWq672oYOzAE9YJhGCC0oGLAcdxJ59BPnVhlV3HdjJPyrHiJy1LgUNnQkTKyOc9d6e2N7EL7hyrzOoMq8kRrAZwtFYUDJz=s656)

*The medium FAB placement has 16dp margins*

> 图像说明：Medium FAB on a mobile screen with 16dp margins annotated.

![FAB menu opened from the medium FAB has a 40dp margin from bottom of screen.](https://lh3.googleusercontent.com/kfovl3xRwL77xd7_XYJlFsLMybMdv16Nd0U9T5f87iZTyW3lo8gU72nkr81ZLumjSbxXIYnkvJX7ea84B8WmUtmukv4fhG1Wppp4IGnOgENn=s656)

*The close button is placed higher to align with the top of the medium FAB*

> 图像说明：FAB menu opened from the medium FAB has a 40dp margin from bottom of screen.

![Large FAB on a mobile screen with 16dp margins annotated.](https://lh3.googleusercontent.com/_9hh4PDq9vnfiJ2AAOX8VKeIFe9De47Av_acmKjjFbTkWQOGjZTLOqGY5cWqLsxkDLWjG4bgquVe81njJP9pL12nQlj_F7iNMl7KTugTGLWP=s656)

*The large FAB placement has 16dp margins*

> 图像说明：Large FAB on a mobile screen with 16dp margins annotated.

![FAB menu opened from the large FAB has a 56dp margin from bottom of screen.](https://lh3.googleusercontent.com/zGkr1v4xtHihId5hAGO-4ESfqwzsweXE2xqXba2w8m0zl9Hswn3RWimV53apAvslPo7y0G2yrUchBqCB8sR1_96IAzSaJyALM8gE8GshfO85=s656)

*The close button is placed higher to align with the top of the large FAB*

> 图像说明：FAB menu opened from the large FAB has a 56dp margin from bottom of screen.

On web, the FAB menu opens from the FAB, and inherits its states and specs from the baseline menu component.

The gap between the FAB and menu can vary, but 4dp is recommended.

![FAB menu on web states and specifications.](https://lh3.googleusercontent.com/EvVSXxIPCIQmi5H_Tf238AlVWE4QCT1NNKDXE9IYMtRbF3FF7S-t0Y_sxaQ1dCGsRSQGM6EkWT2LI5yHx3lpiF-agl1JQ8D670U0NjvwG8Jd=s2048)

*Spacing and interaction on FAB menu for web: Enabled Hovered Selected*

> 图像说明：FAB menu on web states and specifications.

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/fab-menu/guidelines -->

![On a page of music albums, a FAB menu shows options to make a new playlist, collection, or station.](https://lh3.googleusercontent.com/PMmH6xpwmZM4yj-ApFHewNeEk5XCgyio1C2wrT_m8UnrxkXR-eFHqmKN16fJPFVuzmmhNLrRnsHeFrAzJ-1hNvyft1IZxgU7-1poFOaWCMTl=s2048)

*Use the FAB menu to show multiple related actions in a prominent, expressive style*

> 图像说明：On a page of music albums, a FAB menu shows options to make a new playlist, collection, or station.

## Usage

A FAB menu opens from a FAB to show multiple related actions. It should always appear in the same place as the FAB that opened it.

This makes actions immediately accessible, and keeps the UI clean by concealing actions when they’re not needed.

Don’t open a FAB menu from an extended FAB or any other component.

![1 mobile screen with a FAB, 1 with a FAB menu. Both are right aligned.](https://lh3.googleusercontent.com/zzjTWNN7v-gmeU4dV7vqx_ULMh28n2NkxewunNENloCwbccrvUFb8sOS0ijN_g8vdY3H5gwYHS2bo_2o2uVqKjrWkOa4ulqfpmviqEr2uZad=s1352)

*The FAB menu should always open from a FAB*

> 图像说明：1 mobile screen with a FAB, 1 with a FAB menu. Both are right aligned.

The FAB menu should be aligned to the trailing edge of the window.

In right-to-left (RTL) languages, this means the FAB and FAB menu should be aligned to the left edge, and the layout of elements should be mirrored.

![1 mobile screen with a FAB, 1 with a FAB menu. Both are left aligned and mirrored for a right-to-left language.](https://lh3.googleusercontent.com/iH0fXaiROtZIxxPFHAOFgE2MUP8uujWzk3r41e2bIqtq_XlQ-IimlUw6phxNMZx7tbYwxt8_aLPLQK0cbGyMQtVFAot__vUbJHBek7AqKRVP=s1352)

*In RTL languages, the FAB menu should be left-aligned with the icon and text placement mirrored*

> 图像说明：1 mobile screen with a FAB, 1 with a FAB menu. Both are left aligned and mirrored for a right-to-left language.

FAB menus can contain 2–6 items. These should be closely related under a single action, like **Share**.

Avoid grouping unrelated actions in the same FAB menu.

![A FAB menu with 5 options on a photo gallery UI.](https://lh3.googleusercontent.com/dGhYg3tfb04SCvjCqqWTRIROixRX35V1CWlWmyldcyavw05ZcBD1Ot3DkVsa1HyIVGkufaMgfF18Vsmd9q5ujsGGUUAGcBeBYxBWliZsTSk=s656)

*FAB menus can have 2-6 items*

> 图像说明：A FAB menu with 5 options on a photo gallery UI.

![A FAB menu with 1 option on a photo gallery UI.](https://lh3.googleusercontent.com/QiZRmcQ8Z5uNYIyxQp5iTvl3DYpsibDM4Co-rHS9tdxcUuZHlP29HZs5Gv97vFJ-yu4XZekz357D1pqEpFzh9J28lgQwKznbaM4_9qy3Ed8=s656)

*Don’t use a FAB menu with one item*

> 图像说明：A FAB menu with 1 option on a photo gallery UI.

When a FAB is paired with other components, like the floating toolbar or navigation rail, don’t use the FAB menu. This prevents cognitive overload and interface clutter.

![A toolbar with a FAB directly next to it.](https://lh3.googleusercontent.com/NjKMQMJDYvlyXdzFFUGzE_6YJKIhVHZP0jjKpjn-3miUiyqGc2fKUlHuFNeb4DZ9vVscuDZe40_LeXHqa97qY37HbseF6Qas6XaY7wq4ytnk=s1004)

*FABs can be placed next to toolbars and other components*

> 图像说明：A toolbar with a FAB directly next to it.

![A toolbar with a FAB menu next to it.](https://lh3.googleusercontent.com/5Iv1hHk3JkBTF-BMNbuHvcBBaoOnqTiTolFoph8izjBbBcM27Gem0AcGlKeOGH8kOPppYBK_eNfmAVwEyFQCAzROO4hutX3JCGohJ7Yk_5m1dg=s1004)

*Don't use a FAB menu with a toolbar or navigation rail*

> 图像说明：A toolbar with a FAB menu next to it.

### Color sets

FAB menus have three color sets: primary, secondary, and tertiary. Use the color set that best matches the FAB color style.

Use the primary FAB menu color set with the **primary** or **primary container** FAB color styles.

![A FAB menu using the primary color set.](https://lh3.googleusercontent.com/wQ6xmlOaRMTkbDOEKz8TpAYOhfaLUuIMODY5F2RBhAYyG7OnTGZrn0MqNKlfseG0mbMZKm2_XSK0jn6wI4OOR6yanxVPy0zzPSV6SfE6xEE=s1352)

*A primary FAB is paired with a primary FAB menu*

> 图像说明：A FAB menu using the primary color set.

Use the secondary FAB menu color set with the **secondary** or **secondary container** FAB color styles.

![A FAB menu using the secondary color set.](https://lh3.googleusercontent.com/TkAPGDnhdGydgdl-m0gTH6ta8fFHQQNM6bNXrglPwxr2wdDz5P_tZ_BK3eQUVlantjTOd7JwvJwTTCpoVAVi8olFAiCZjZJdQ8qhu3yn8ya5Vw=s1352)

*A secondary FAB is paired with a secondary FAB menu*

> 图像说明：A FAB menu using the secondary color set.

Use the tertiary FAB menu color set with the **tertiary** or **tertiary container** FAB color styles.

![A FAB menu using the tertiary color set.](https://lh3.googleusercontent.com/waDL6w0M5piuNXh7pEu4E1q3Xej-gB3GQI1Xh62dRPk0LeGngypl48UtV-1feikybxUkzt1Am-fhdNRjmFBFQDYK68JwPsSKvHwVL2ug_5Jg=s1352)

*A tertiary FAB is paired with a tertiary FAB menu*

> 图像说明：A FAB menu using the tertiary color set.

## Anatomy

![2 elements of a FAB menu.](https://lh3.googleusercontent.com/fQHZTlGj9kDddi63QYj5AmDGlZiWrUIk1h0M_RH-cX_ghu4p-_WXDwE0VMRML7UKJymsuURWSwv_e1bPKRlhv5i8EyL9PKw4iY8kCyDnXN6R=s2048)

*Close button List item*

> 图像说明：2 elements of a FAB menu.

FAB menu items should always have label text. The icons shouldn’t be removed since they make each item easy to identify.

![A FAB menu with 3 options for selecting Food, People, or Nature. There are no icons next to the text.](https://lh3.googleusercontent.com/9uSsZV6a20LptQbRI_9CBhGTECT8AAHqEQ4JUT9fT3Wc_88LzRIRX0niUSUHpQCPC_Y1yhuXIndfjy7YiNxuFUkvnZtRrq5hYgkWJskgZmc=s656)

*Only remove the icon if necessary. The icon provides a differentiation between items.*

> 图像说明：A FAB menu with 3 options for selecting Food, People, or Nature. There are no icons next to the text.

![A FAB menu with 3 options for selecting Food, People, or Nature. The options are only icons, no text.](https://lh3.googleusercontent.com/coovoYmlSQ-_aqvZ2hvxNELrJiAKSRzWgHmNMwzW5beHnwSWcHnwtQSfuoRaRmRQdP4zE8A6tdYUdaiPMWZALTCJKGtFVxbbr2JYkb5EAlJT=s656)

*Don’t remove the label*

> 图像说明：A FAB menu with 3 options for selecting Food, People, or Nature. The options are only icons, no text.

The list item should always hug its contents and look consistent. Avoid truncating text or setting fixed widths. All FAB menu elements should be rounded.

![A FAB menu used out of the box with no configurations.](https://lh3.googleusercontent.com/yVjO85caA5ESA_CaN9fmVhUNGdMKmPsx8AqclHAdxlfQj3wP-5SAcLKxw2ew-Fu_QRe4B_7ziFZvuJNxsMr2ELqmzy4I_eKiDmOuc3h-GoI=s656)

*Keep the padding between the container and icon, icon and text, and text and container consistent*

> 图像说明：A FAB menu used out of the box with no configurations.

![FAB menu items are equal width despite having different lengths of text.](https://lh3.googleusercontent.com/MxETk_nV8H9A0nTR3gKW3F_CcbIvFsRhAU2prS7KVnJzYIVZDX-qSRcmy8T4vEFKXXf4KG6VVpXub6tXjg0YykdEV4K5h1SquIrKeTNOTFFU=s656)

*Don’t expand container sizes*

> 图像说明：FAB menu items are equal width despite having different lengths of text.

![FAB menu items are square instead of round.](https://lh3.googleusercontent.com/KTBPbfoNhYT1rvUXJnQfndH7H4phmcJ191P_RXZxSyODwWe1I3yH1zjO_1cu5k2Ym9zopeXA18XdzhsJZdZILr9mZ6Wbt6KuMSK4Qoup2bgM=s656)

*Don’t change FAB menu shapes*

> 图像说明：FAB menu items are square instead of round.

## Adaptive layout

The FAB menu can open from any sized FAB. Use with a FAB size suitable for the window size class. For example, larger FABs are recommended for larger windows.

[▶ 观看视频：The FAB menu works in any window size. Pair it with the FAB suitable for that window size.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmc0tzxol-GM3_Expressive_FAB_Guidelines_FAB-Menu%20D_v01.mp4?alt=media)

> 图像说明：The same FAB menu used in medium and compact window sizes.

The FAB menu should remain anchored to the same corner or edge regardless of window size.

In large and extra large windows, the FAB and FAB menu margins should increase from 16dp to 24dp.

![A FAB menu with 24dp margins from the edge of the window.](https://lh3.googleusercontent.com/CShmPGRWBSzlOohcrT8bDJCNgJRReYs16Fd-mr8P7Cj8Ivbvt9hqJmeg0-gJj5bWXFq7uSU8dCej7VjoEhC1ffLyjyvB4YOPUiVfpfoGGOOk=s1352)

*On desktop, use larger FABs and margins*

> 图像说明：A FAB menu with 24dp margins from the edge of the window.

On web, the FAB menu uses a menu component for an experience that's consistent with other desktop apps.

![A FAB menu using menu component on web and traditional FAB menu on compact screen.](https://lh3.googleusercontent.com/JR39TV-vwPs6mYgmYNupLSLvGTNxo5S0wG8x-r0qVa89Q8qAGCVWxuhQLATpYedNHvIvXtfJrhfK7HIHn99Hr2LR1_hqchcKnNdofvRXj2lL=s2048)

*The same FAB menu options on both large window (left) and an Android compact window (right)*

> 图像说明：A FAB menu using menu component on web and traditional FAB menu on compact screen.

## Behavior

### Appearing

The FAB should transform into the close button of the FAB menu. The menu items should appear using the [enter and exit](/m3/pages/motion-transitions/transition-patterns#e1c2a650-d7a4-4a6d-9025-e6b7845291ed) transition.

Originate the transition from one of the FAB's trailing corners, preferably the top-aligned corner.

[▶ 观看视频：Animate FAB menus from the top-aligned corner of FABs](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm23g9t73-FAB-Menu-A-1.mp4?alt=media)

> 图像说明：A FAB transforms into a FAB menu while anchoring the animation to the top right corner of the FAB.

To ensure accessibility for keyboard users on the web, avoid positioning the FAB menu to completely obscure the focus indicator of an actionable element. 
Partially covering the desired element is fine, as long as the focus indicator is visible.

![FAB menu doesn’t obscure actionable element and its focus indicator.](https://lh3.googleusercontent.com/k3ujVVW4TiCi-y5nbYEfBFpzpmEEtFLsuRDcu1lseCzpp_M-ZX9QFBBVsvU5BkCyYWZ_rRD9n_bLqQA3iHVqWez575ttUdlVlzzADX_jths=s1312)

*Ensure the actionable element and its focus indicator are visible behind the FAB menu*

> 图像说明：FAB menu doesn’t obscure actionable element and its focus indicator.

![FAB menu obscures both an actionable element and its focus indicator.](https://lh3.googleusercontent.com/Ml43Mzm13VIS2Aba2PY44zHvoqX-i5w6RjL07em9onUE1-oqE6pjpJ1LBFTL6VmefoOP2__y8uL4ZDS40-TI7OilGdqrCy2RU8wmtHtaZVVWKQ=s1312)

*Don’t block an actionable element and its focus indicator completely with the FAB menu*

> 图像说明：FAB menu obscures both an actionable element and its focus indicator.

### Scrolling

When window height is limited, like when viewing phones in horizontal orientation, FAB menu items can scroll.

The items should scroll behind the close button.

[▶ 观看视频：FAB menus can scroll if the window height is too short to contain all the options](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0fevuhp-FAB-Menu-B.mp4?alt=media)

> 图像说明：A FAB menu with 6 items scrolls off screen on a horizontal-oriented device. Scrolled items move behind the close button.

### Expanding

Any FAB menu item can expand and adapt to any shape using a [container transform](/m3/pages/motion-transitions/transition-patterns#b67cba74-6240-4663-a423-d537b6d21187) transition pattern. This includes a surface that is part of the app structure, or a surface that spans the entire screen.

[▶ 观看视频：FAB menu items can transition into any kind of shape when selected](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0few8ot-FAB-Menu-C.mp4?alt=media)

> 图像说明：A FAB menu item expands and transforms into a full screen dialog.

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/fab-menu/accessibility -->

## Use cases

People should be able to do the following using assistive technology:

- Navigate and interact with the FAB menu
- Ensure focus is correct when navigating through the menu

## Interaction & style

FAB menu elements meet the minimum target size of 48dp.

![FAB menu measurement annotations. All elements are larger than the minimum target size.](https://lh3.googleusercontent.com/bTqZU964ExBif2zJDzJ1RlU4GGAEndz8HhFKuwChkELsZj-6qlA5HVWLwJu4o7_ootLiM--rmI2fuVAf1TrAEdDt-0WqR3pzxpCsM3O35JA=s1352)

*FAB menus have 48x48dp minimum width and sufficient spacing by default*

> 图像说明：FAB menu measurement annotations. All elements are larger than the minimum target size.

When the FAB menu can scroll, make sure the items scroll behind the close button.

The close button should always be easy to access and unobstructed.

![FAB menu items are scrolling behind the close button.](https://lh3.googleusercontent.com/yTbw875QAT4ytp0R2c41CMyREs22xFiX8sYCbaPKkrWPC_haPFOPIO7EC_w5dI0jD4N977f-nYYPtxPYknrm5pw7cTdbDbURjXMqzJhxw9Js2g=s656)

*Allow the menu items to scroll behind the close button*

> 图像说明：FAB menu items are scrolling behind the close button.

![FAB menu items are scrolling in front of the close button.](https://lh3.googleusercontent.com/4NWGzQrASEVifQaqs51WdeXR8aKNmUKlMe1GkE_fkJcXJG2sHGl093q_BI5u4vbZTKDaNu7bpUwZOl16B-D-8QCUw6z0h2ASHX29VI1XBBic=s656)

*Don’t obstruct the close button in short screens like horizontal orientation*

> 图像说明：FAB menu items are scrolling in front of the close button.

## Initial focus

When the FAB is selected, the FAB menu opens, and initial focus remains on the close button, which takes the place of the original FAB.

Then the focus moves from the top menu item to the bottom.

![4 FAB menus with the focus order labelled. Focus moves from the close button at the bottom to the topmost menu item next.](https://lh3.googleusercontent.com/qtTdQQMyproawFF91-oseFDRIad0aYN1ndmRNOllywM4_Lr6M4mUIiY8pgYM5Tx9ingR0wfeEKAzM5M8m5dycVvqgNAla8VnbQkP6Gq8kEI8ig=s1352)

*Focus lands on the close button. People can then navigate through all the items. Close button First menu item Second menu item Third menu item*

> 图像说明：4 FAB menus with the focus order labelled. Focus moves from the close button at the bottom to the topmost menu item next.

## Keyboard navigation

| Keys | Actions |
| --- | --- |
| Tab | Navigate to the next interactive element |
| Space or Enter | Activate the focused button or item |

## Labeling elements

### Android

On Android, a FAB menu’s close button should include a state to tell screen readers what action will occur when it's toggled. The close button should be labeled:

- Label: Toggle menu
- Role: Button
- State: Expanded or collapsed

![Accessibility labels for the close button on an Android device.](https://lh3.googleusercontent.com/V7F1ZA_WGVNMjXzdu69q2DWHXogAZF3H_ONgLzgOnkVZ6ZU42ylvaLySc2IhzJ5ui5efOIsrGuCe6bDdI7kpYWhCgjO1e2YwBWFMVXKgGaLj=s1352)

*On Android, the close button accessibility labels should include a toggle menu label, button role, and an expanded or collapsed state*

> 图像说明：Accessibility labels for the close button on an Android device.

FAB menu items should be labeled:

- Label: Match the item’s UI text, such as **Reply all**
- Role: Button

![Accessibility labels for a FAB menu item on an Android device.](https://lh3.googleusercontent.com/3gsKEizll36--1E8rl9k45lCiYSl6_UHSwncKdsef3dZi6m8tIcugcXcJC8CqzuCXCRcvqNLbZ7FFWezCxRkU2eQ7p-m8JsHF8Dpun_gVWJr=s676)

*Label FAB menu items to match their UI text, like Reply all , and use the button role*

> 图像说明：Accessibility labels for a FAB menu item on an Android device.

### Web

On web, a FAB menu is a combination of a FAB and a menu component. The FAB opens the menu. Follow the [accessibility guidelines for FABs](/m3/pages/fab/accessibility) and [menus](/m3/pages/menus/accessibility).

The FAB's accessibility label should describe the menu that the FAB will open.
