# Split buttons

> 来源：https://m3.material.io/components/split-button ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-09-08T09:29:35.572Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/split-button/overview -->

- Use to show an action with a menu of related actions
- Same size range as buttons and icon buttons: XS, S, M, L, XL

[▶ 观看视频：Split buttons are made of a common button and a menu icon button](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm4ilqvqh-Split-Button-B.mp4?alt=media)

> 图像说明：An extra large split button. It has a label and icon on one part of the button, and a menu icon on the other part.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Android / MDC | Android Views (MDC-Android): Expressive | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/Button.md#split-button) |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |
| LIT_IMPLEMENTATION | Web: Expressive | Unavailable | — |
| Jetpack Compose | Jetpack Compose: Expressive | Available | [打开](https://developer.android.com/reference/kotlin/androidx/compose/material3/package-summary#SplitButtonLayout(kotlin.Function0,kotlin.Function0,androidx.compose.ui.Modifier,androidx.compose.ui.unit.Dp)) |

## M3 Expressive update

**May 2025**

The split button has a separate menu button that spins and changes shape when activated. It can be used alongside other buttons of the same size. [More on M3 Expressive](https://m3.material.io/blog/building-with-m3-expressive)

New component added to catalog.
Sizes:

- Extra small
- Small
- Medium
- Large
- Extra large

Color styles:

- Elevated
- Filled
- Tonal
- Outlined

![5 sizes of split buttons.](https://lh3.googleusercontent.com/uFatPBav-6xjMNpaLnUO8JhUf1qLzVPkVLwQU8UsnlDOM469ny08x9AFnlJHYc6h2qUI_AmCUKDByvo-Qdul8xDDvNy5A5q1r9EhzQV6Sb2c=s1352)

*Split buttons have the same five recommended sizes as label and icon buttons*

> 图像说明：5 sizes of split buttons.

## Specs

<!-- canonical tab URL: https://m3.material.io/components/split-button/specs -->

## Variants

![1 type of split button.](https://lh3.googleusercontent.com/F2kUnhi2ZrsjiRH1K8Vru69-_x8fiFll-_4x9F4Nn-Y2X-KktX3SGtz5KBK4EkCQx5So3aXSeDexmjR-VUeVsm7EfqLTcZ5TKCRA9NwTSNlUNg=s2048)

> 图像说明：1 type of split button.

| Variant | M3 | M3 Expressive |
| --- | --- | --- |
| Split button | -- | Available |

## Configurations

![4 colors and 5 sizes of split buttons.](https://lh3.googleusercontent.com/1yQajxz3WCQRMH3AdX8Tg7OPVxOT2Lcj8f3T7pDYmRcVZhFzkHR55JK8u7zD0did-AL95AJrs_xn2391HKaueEvxnZKkfV6Z_rC5C7T5YPE5=s2048)

*Color configurations: Elevated, filled, tonal, outlined Size configurations: XS, S, M, L, XL*

> 图像说明：4 colors and 5 sizes of split buttons.

| Category | Configuration | M3 | M3 Expressive |
| --- | --- | --- | --- |
| Size | XS, S, M, L, XL | -- | Available |
| Color | Elevated, filled, tonal, outlined | -- | Available |

## Tokens & specs

Use the table's menu to select a token set. Split button token sets are organized by size. [Learn about design tokens](/m3/pages/design-tokens/overview/)

_Interactive component token table (Split button - Size - Xsmall, Split button - Size - Small, Split button - Size - Medium, Split button - Size - Large, Split button - Size - Xlarge) archived as `raw/source/dsdb/TOKEN_TABLE.624e8f2da4007fc8.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Anatomy

![4 elements of a split button.](https://lh3.googleusercontent.com/y1PQA-NhEihuhB7tNeqbtGZu6b_yL6_kxPmh2Hghbj4dahZfyaxnimD4KhbRfGdnXlsy0NKEyxaMuWbrlq4Lq-YHo4BMsGJkg3zOnahM--N7=s2048)

*Leading button Icon Label text Trailing button*

> 图像说明：4 elements of a split button.

The leading button in split buttons can have an icon, label text, or both. The trailing button should always have a menu icon.

![3 customizations of the leading button in the split button.](https://lh3.googleusercontent.com/136pHVBxZ_A3wzi6-X1sKmbfnuqeUu_FIMeP4lGM3iVNjPqQH-SA62_w0wEZPalIigsfGp_6G4V08WZH8fY1REmGTJzfISQTJCdyIJdQjQam=s1352)

*Label + icon Label Icon*

> 图像说明：3 customizations of the leading button in the split button.

## Color

Color values are implemented through design tokens. For designers, this means working with color values that correspond with tokens; in implementation, a color value will be a token that references a value.

Split buttons use the same color schemes as standard buttons. However, unlike toggle buttons, the split button color doesn’t change when selected—only a state layer is applied.

Split buttons use the same colors and state layers as buttons, shown in the following token module. [Go to buttons](/m3/pages/common-buttons/overview) for more details.

![4 color roles of the split button when unselected and selected in light and dark theme.](https://lh3.googleusercontent.com/ocKi_dfwn4Uv_N5ArrzqUKti6uAj79S5f8KVg0BvXDI_BLYgT1-VC55NzHO8NHePXEQ6ygQevbqAq8rZdMxm9hcJF63fW-UjWnfPjpoynjQC=s1352)

*A: Unselected, B: Selected trailing icon Elevated Filled Tonal Outlined*

> 图像说明：4 color roles of the split button when unselected and selected in light and dark theme.

_Interactive component token table (Button - Color - Elevated, Button - Color - Filled, Button - Color - Tonal, Button - Color - Outlined) archived as `raw/source/dsdb/TOKEN_TABLE.624e8f2da4007fc8.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## States

States are visual representations used to communicate the status of a component or an interactive element.

Split button states use the same colors and state layers as buttons and icon buttons. Go to those specs for details.

### Leading button shape

The inner corners change shape for hovered, focused, and pressed states.

![5 states of the leading button in the split button.](https://lh3.googleusercontent.com/HXNWWohWOFX1IuFh8xMMnWtDczymOUA8I7CDja4WgwY3y_9LL-Ns0MjX2KsGanjBtco9oWxaL-tY3t7Vw50DPpdpKhM71bj7uUSY01gKkxiIAg=s2048)

*Enabled Disabled Hovered Focused Pressed, pressed with focus*

> 图像说明：5 states of the leading button in the split button.

### Trailing button shape

The inner corners change shape for hovered, focused, and pressed states, and the icon becomes centered when selected.

![6 states of the trailing menu button in the split button.](https://lh3.googleusercontent.com/h_N1go5ViA5xTyg6nI2IBVOYKAqFx_-KIIRe4x3G3zHumq0gfQTZ3RUz1nUquSZJgSjeTLW5cRqDjcCAvuV2O6yCpoft71pelUWNsxAbTys=s2048)

*Enabled Disabled Hovered Focused Pressed, pressed with focus Selected, selected with focus*

> 图像说明：6 states of the trailing menu button in the split button.

## Measurements

Text and icons are optically centered when the buttons are asymmetrical. They’re centered normally when symmetrical.

![Padding and size measurements of the split button.](https://lh3.googleusercontent.com/e6qwxAXA90nObGQBZ7-_IkTOn31Iw8LdEp8ua6AHcsG-8wRtfxpgADUbK2qbkwUwJkNad-EAPoVxOhilJKArd9vUhHVkesOXbCjlGTK-8tF4jw=s2048)

*Menu icon offset when unselected: XS: -1dp from center S: -1dp from center M: -2dp from center L: -3dp from center XL: -6dp from center*

> 图像说明：Padding and size measurements of the split button.

The inner corner radius changes depending on button sizing. The space should always be 2dp.

![Inner padding and inner corner measurements of the split button.](https://lh3.googleusercontent.com/JOPyvu0AZccMCkuvHxbfK-M5B8_rVrEfV4GQ0Zgy0heMSDFJWtwU20dCLmW2HU4SM4JiEu-AfEg7BxqAHXYNCc58ehjVESFTlqZFhhYYuyD1=s2048)

*Extra small 4dp Small 4dp Medium 4dp Large 8dp Extra large 12dp*

> 图像说明：Inner padding and inner corner measurements of the split button.

## High contrast

Maximize legibility by using a limited color palette, following the same guidance for buttons.

![4 states of the split button in high contrast mode.](https://lh3.googleusercontent.com/I2c2eN_AckLSNOKP4rkripJ1FLZr-9dRwzTfuw7enBPsxKGmgQhTsgDzYNGFw5UyuH7VUNWf98lS2Y1fRG1l8FdORlq4hGnZ0XXKUXBK73YK=s2048)

*Enabled Focused leading button Focused trailing button Selected trailing button*

> 图像说明：4 states of the split button in high contrast mode.

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/split-button/guidelines -->

![Split buttons of many colors and sizes scattered.](https://lh3.googleusercontent.com/G_E13z8qShhYgangRawOVD3DQ8pqCpBMrtrPhsDwviqG6sTEBBKBSd0mUYKwCAPGmrCGBz4HNXTYqBn9QJVSbmwJsiFjA7PNbIWXqZv5DRwmWg=s2048)

*Split buttons come in many sizes and colors*

> 图像说明：Split buttons of many colors and sizes scattered.

## Usage

Split buttons are used to add a menu of actions alongside a main action. This reduces visual complexity by hiding extra options. Split buttons work well alone or alongside common buttons and icon buttons.

![A split button applied a filter of “Canada” to a list of activities. Three narrow buttons are next to it to share, favorite, and bookmark.](https://lh3.googleusercontent.com/9UfkZE4_cZigzNlvBgN4B7ahe-tzvOBPxn_pzLUChLFUIKQitLU2y7pNJTXoW-K4aM2tVthNrk3BNxSYV5fVllZJH7GucTZT7TYcqGAu7_VISw=s1352)

*Split buttons on their own can grab attention*

> 图像说明：A split button applied a filter of “Canada” to a list of activities. Three narrow buttons are next to it to share, favorite, and bookmark.

Split buttons have five recommended sizes. These sizes match the sizes offered on buttons and icon buttons:

- Extra small
- Small (default)
- Medium
- Large
- Extra large

Scale up the split button in large breakpoints, or to create more emphasis in smaller windows.

![A large split button in a compact window draws attention to buying an enamel mug in an online store.](https://lh3.googleusercontent.com/yB4UTK0qURQspBTDBIrSJT4FUhOddanagBqFg0cIbA1fNxKjLAffJKH9TomXO6NyIYdw7o7JsbmvzzRd904emilA52TpYW29r9E2bc8h18pV=s1352)

*Using large split buttons on small screens can add extra emphasis for hero moments*

> 图像说明：A large split button in a compact window draws attention to buying an enamel mug in an online store.

Split buttons can be used alongside other buttons and button groups.

![A vibrant split button for starting a car drive is next to 2 muted icon buttons for bookmarking and sharing the trip.](https://lh3.googleusercontent.com/Turc0DcKZCGWSBcrDdTm6FOB4Gp75yNvHMY2VCFtcRbANzxuLOTmxxEDqD04QSMLNvJX82VyJeo-4-BPmQkk3n_Z4Dza1lXAVfxRLzW61wJOHQ=s1352)

*Split buttons work harmoniously with regular buttons*

> 图像说明：A vibrant split button for starting a car drive is next to 2 muted icon buttons for bookmarking and sharing the trip.

Split buttons can be of different sizes from other buttons on the page, especially since they take up more space.

![A media player has a split button for changing the speed quickly, or opening a menu of options.](https://lh3.googleusercontent.com/7_hq0oCdR_NBGqig5II8p7J0JzYg6LaHaiSFhvN314t90gt5XMccJceEYM8JU9fREQ4O96cNrj032Q7rAm9_KP8X1y-xRFa1RB9fR7_GD3Tw=s1352)

*The most prominent controls can be larger while secondary controls in a split button can be smaller*

> 图像说明：A media player has a split button for changing the speed quickly, or opening a menu of options.

The split button typically opens a menu, but can be customized to open other components like cards.

![A split button opens a menu with a vibrant color scheme.](https://lh3.googleusercontent.com/QHQ-WapPPfPRemBzDXM28Hxqkh5s9ATF73_AYFFylN1vnOqtt48LnzXU2y3WSTEt70FijmJRMbOlmmfiebwv8vzundyoBo8wWQFl4snNoKw=s656)

*Open a menu from a split button*

> 图像说明：A split button opens a menu with a vibrant color scheme.

![A split button opens a menu with an irregular shape highlighting the selected item.](https://lh3.googleusercontent.com/J_2oPSgKGuGwq6BR9rxHggGOlVMiQpjr5h8Y_3Da75v-clfALZW5gHA983qhJDthbyiUfgM_MO2BIo6Sn4uUiUsBgmt7xhY8Of8-Y8tH5mDnmw=s656)

*Avoid modifying the menu in unusual ways*

> 图像说明：A split button opens a menu with an irregular shape highlighting the selected item.

## Anatomy

![4 elements of a split button.](https://lh3.googleusercontent.com/clyOt-B4NpD2I9cKaFo-mf3WL2pDyJ-8p_a59gCq0lf7cyhBcdyBjioX4URHO_XcxYFtqlSi1RCsYgX7iAB3DOFlKlORm0bQ6dA4_dxzhZTTLg=s2048)

*Leading button Icon Label text Trailing button*

> 图像说明：4 elements of a split button.

The leading button should be brief, just one or two words, with an icon that best matches the action.
The trailing button should always have the expand and collapse icon since it rotates when selected. Avoid modifying the icon.

![A split button for starting driving directions has a label “32 minutes away” and a refresh icon instead of a menu icon.](https://lh3.googleusercontent.com/fdz078-_Lf4BY86CmVN25MJ1bQUzM_ZIkMiLutCQN7D83gXJbkX-QtU24_C0M3HkTbwm3_9A_bCssHOqWLK1bng5OMkLUW3YLnEBFKcw4mQ=s1352)

*Avoid using very long labels or changing the trailing icon*

> 图像说明：A split button for starting driving directions has a label “32 minutes away” and a refresh icon instead of a menu icon.

In right-to-left languages, the component layout is mirrored.

![The split button elements are reversed in a right-to-left language.](https://lh3.googleusercontent.com/43s7j0gcA5ez0PmFtHcj6TNeZLo7IqSGHqlOTKi2whopiRe66fXmJylV_V3M7SUNoFR4NtxZoeAqCATEMI3ACWzbwWg8dvl1R7ueH32Vt2U=s1352)

*Split buttons mirror the order of elements in right-to-left languages*

> 图像说明：The split button elements are reversed in a right-to-left language.

## Behavior

The split button uses the standard motion scheme (not the expressive motion scheme) when rotating the menu button.

The menu button rotates inwards 180° when opened and closed.

[▶ 观看视频：Selecting the menu button rotates the icon inwards and applies shape morph](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm4ilqjvz-Split-Button-B.mp4?alt=media)

> 图像说明：The trailing menu button spins 180° to point up, and applies a 10% state layer when selected.

### Menu placement

When using the split button with a menu, align the menu with the trailing button when possible.

![A split button with an open menu. The leading edge of the menu is aligned to the leading edge of the menu button.](https://lh3.googleusercontent.com/TpmWIXhBsO8C0hnBvE288L7-zD3hipfhkngujkeS7FKZZgHlHoIEIjHcM7fbW40nu-bO6dD2WkZD0ShApUUKYnH-9cnP4derQpAXoRsYJxM=s1352)

*Align the menu with the trailing button*

> 图像说明：A split button with an open menu. The leading edge of the menu is aligned to the leading edge of the menu button.

If there’s not enough room, align the menu to one of the sides of the button.

![A split button with an open menu. The trailing edge of the menu is aligned to the trailing edge of the menu button.](https://lh3.googleusercontent.com/b59DdcUSW5OBQcA61GDenf7AY--bheKkCjLwICwmrulsxM_BmWA-xaI0Fz4KnBwczm7QNGfCzLtcVA6gvcYzcQiIxh4Q1TJy9y3-WGzP2LEJ=s1352)

*If not possible, align the menu to the side of the leading or trailing button*

> 图像说明：A split button with an open menu. The trailing edge of the menu is aligned to the trailing edge of the menu button.

Depending on breakpoint, scroll position, and other factors, the menu may need to appear elsewhere around the button. Always try to align it with one of the edges of the button.

The menu should be 4dp from the split button.

![6 other ways the menu can align to the split button.](https://lh3.googleusercontent.com/6rkcivJoQBoudD4ZlYwgF8msiBfZ_NJdbB78jbqB_gpy6Cuhi5dKMhollz7uMxkD-qPdvQMGumQnBpNOn8HZuy5IVMY1r9ouXBljbL0w326z=s2704)

*Top aligned to trailing button Bottom aligned to trailing button T op right-aligned Top left-aligned Bottom right-aligned Bottom left-aligned*

> 图像说明：6 other ways the menu can align to the split button.

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/split-button/accessibility -->

## Use cases

People should be able to do the following using assistive technology:

- Navigate to each button and interact with them
- Navigate to any element opened by the trailing button
- Understand the current selection state of the button

## Interaction & style

Each button in the split button needs a minimum target area of 48x48dp. Extra small and small split buttons are shorter than 48dp, so the target areas around them need to be at least 48dp tall.

![Diagram showing extra small and small split buttons with visible 48x48dp target areas.](https://lh3.googleusercontent.com/cP_vkO6Q1STvzyQ8ZxJo-NQu_a9C9gItpRJXRLQlNG5E0aSUF9UjuboluoLP4cn6nwTQsxkPXHQAAqc9R04P3FqFgESqquzoioTSYUBUhAAB=s1352)

*Target areas should be at least 48x48dp Extra small Small*

> 图像说明：Diagram showing extra small and small split buttons with visible 48x48dp target areas.

## Initial focus

Focus should land on the leading button then move to the trailing button. This can depend on the operating system’s settings.

![Focus on the leading button and trailing button for both LTR and RTL languages.](https://lh3.googleusercontent.com/Hxb_s-kioHaVoJt_tb0g2lLobKLWCPoTiVio9TRl21G3_8Ss0_qrmvpKS-bFeozlGusX8XxyQlG8s9rBSF2VaA_n569tXLPN4Qq9n93ibtBO=s1352)

*Left to right Right to left*

> 图像说明：Focus on the leading button and trailing button for both LTR and RTL languages.

## Keyboard navigation

| Keys | Actions |
| --- | --- |
| Tab | Navigate between buttons |
| Space or enter | Activate focused button |

## Labeling elements

The accessibility label for the leading button is the same as buttons.

![“Watch later” is both the button label text and the accessibility label.](https://lh3.googleusercontent.com/2tIk43o-q_aKFsSMHmQyMD3-BJSJTBLwYK3qJ-psyRGUlGDqUM1fEZYSqpOHmNhlIJxIqpMz4nOTJkd4rjbvnhD5mycA7e3BCNVZZ9B1gdw=s1352)

*Leading buttons should have the same labels as common buttons*

> 图像说明：“Watch later” is both the button label text and the accessibility label.

The trailing icon button should have an extra state or similar label indicating that the menu is expanded or collapsed.
Label the button to clearly indicate that there are more options. The label of the secondary button should indicate that it provides additional choices related to the action of the main button. For instance, if the main button says "Watch later," the secondary button should be something like "More watch options."
Label the opened menu according to the [menu accessibility guidance](/m3/pages/menus/accessibility/).

![Collapsed state indicated for the trailing button.](https://lh3.googleusercontent.com/oz96BBVsCpOrkH32ZBw0plDVVmsoPivmSK0DG-ScyD98pPp6xIqbINehNzLGkToXR5NE6SuAn4Dqbxh3wcDcVP4VIqwH0_3xqbM6i3GFCQLv=s1352)

*Trailing buttons should communicate the state of the menu and that more options are available*

> 图像说明：Collapsed state indicated for the trailing button.
