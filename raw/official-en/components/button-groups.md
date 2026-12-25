# Button groups

> 来源：https://m3.material.io/components/button-groups ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-09-16T18:22:44.866Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/button-groups/overview -->

- Two variants: **standard** and **connected**
- Applies shape morph when pressed and selected
- Connected button groups replace the segmented button
- Works with all button sizes: XS, S, M, L, and XL
- Support for single-select, multi-select, and selection-required

![A standard button group and a segmented button group.](https://lh3.googleusercontent.com/bJAA6Ygw5EElf6KT1QctMPaj0VyIay0y4r7CMoVUfMhMiXO3ocYO3Q5SegZCQaKy0Ix7TDD3QaIpUN6Hznk74vFA1vI-cdhAzbSQppMwJ9eq=s2048)

*Button groups can contain buttons and icon buttons*

> 图像说明：A standard button group and a segmented button group.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Android / MDC | Android Views (MDC-Android): Expressive | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/Button.md#button-groups) |
| LIT_IMPLEMENTATION | Web: Expressive | Unavailable | — |
| Jetpack Compose | Jetpack Compose: Expressive | Available | [打开](https://developer.android.com/reference/kotlin/androidx/compose/material3/package-summary#ButtonGroup(androidx.compose.ui.Modifier,kotlin.Float,androidx.compose.foundation.layout.Arrangement.Horizontal,kotlin.Function1)) |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |

## M3 Expressive update

Button groups apply shape, motion, and width changes to buttons and icon buttons to make them more interactive. [More on M3 Expressive](https://m3.material.io/blog/building-with-m3-expressive)

**May 2025**

New component added to catalog.
Variants and naming:

- Added standard button group
- Added connected button group

  - Use instead of segmented button, which is no longer recommended

Configurations:

- Works with all button sizes: XS, S, M, L, and XL
- Applies default shape to all buttons: round or square

![Standard button group in 3 of 5 available sizes, and segmented button group with just icon buttons and just common buttons.](https://lh3.googleusercontent.com/LeBV9IzkusAJyp2VhyWDiyFKWAsogkxJyR6MTV1CnO5Sv1Im63WVq5L3_1ogbNMEmJXn4iZXfBwXHQ4jXGnXwIPBqvkBRRqV5-HPscHm5H55=s1352)

*Button groups are containers that hold buttons of many shapes and sizes*

> 图像说明：Standard button group in 3 of 5 available sizes, and segmented button group with just icon buttons and just common buttons.

## Specs

<!-- canonical tab URL: https://m3.material.io/components/button-groups/specs -->

## Variants

![Various colors and shapes of standard and connected button groups.](https://lh3.googleusercontent.com/Zlys4Fta71zY-GAiCcT-oqug62NMk2muBeMcrPxVq_ZyoZhWxZrY5QlyYMHMI8wb6GSstakH8BmszYQQIEMg14U8WI6cX4v1uKZ_jSFIIYJGZA=s2048)

*Standard button group Connected button group*

> 图像说明：Various colors and shapes of standard and connected button groups.

| Variant | M3 | M3 Expressive |
| --- | --- | --- |
| Standard button group | -- | Available |
| Connected button group | Available as segmented button | Available |

## Configurations

![Five sizes of button groups and two shapes of button groups.](https://lh3.googleusercontent.com/tXvGi5QNHXaEdYS0QIwTTJHGUdhlUv1s8dzEvt3yvdhs0CCvXGe3Y3bBOTJvHKv2VA3DPdHEWmLb9UAY_h5Gls6mTe6ihCadt0qIZbdLS7SY2g=s2048)

*Configurations for both variants of button groups: Extra small Small Medium Large Extra large Single-select and multi-select Round and square*

> 图像说明：Five sizes of button groups and two shapes of button groups.

| Category | Configuration | M3 | M3 Expressive |
| --- | --- | --- | --- |
| Size | XS, S, M, L, XL | -- | Available |
| Default shape | Round, square | -- | Available |
| Selection | Single-select, multi-select, selection-required | Available as segmented button | Available |

## Tokens & specs

Standard and connected button group tokens are organized by size. Select the variant and size from the token set menu. Go to the [button](/m3/pages/common-buttons/specs/) and [icon button](/m3/pages/icon-buttons/specs/) pages to view their tokens. [Learn about design tokens](/m3/pages/design-tokens/overview/)

_Interactive component token table (Button group standard - Size - Xsmall, Button group standard - Size - Small, Button group standard - Size - Medium, Button group standard - Size - Large, Button group standard - Size - Xlarge, Button group connected - Size - Xsmall, Button group connected - Size - Small, Button group connected - Size - Medium, Button group connected - Size - Large, Button group connected - Size - Xlarge) archived as `raw/source/dsdb/TOKEN_TABLE.082d7fd6e058b011.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Anatomy

Button groups are invisible containers that add padding between buttons and modify button shape. They don’t contain any buttons by default.

![The container outlined on both variants of button groups.](https://lh3.googleusercontent.com/909fUN1vEim33Fg-tzKVqEEl_EQRq_GsNWP9dPCSA181-jk63D2BmlLmh8pisBn2zBlyE581QGQUAggrzVLnD1e2dAv10jtBVs8_BMY5XsItOQ=s2048)

*Container*

> 图像说明：The container outlined on both variants of button groups.

### Common layouts

Mix and match buttons and icon buttons for different scenarios.

![4 common layouts of button groups.](https://lh3.googleusercontent.com/mB9JxUhRXlbUJhjAnZciD7yqHtJQpwyqJME-B-dTSOz6AQVQbdOHskFsAM7E60jDTOOPx9qjA7YiJt_46pxLrbnr8_wHmIAWBts0Nl1sd0IloA=s2048)

*Label buttons Label buttons and icon buttons Extra small icon buttons Large icon buttons*

> 图像说明：4 common layouts of button groups.

### Color

Button groups have no color properties. They can use the default button or toggle button color styles, like filled, tonal, and outlined. Avoid using standard icon buttons or text buttons, as they have no container treatment.

![The container outlined on both variants of button groups.](https://lh3.googleusercontent.com/9hbmv_ziBEblvbLNhjPIK994tZijzcHgGhHBn_z-e52FBeulOHrdGeVlk4y0G8YWkUVABgf5EvmfpWPJnsSxad4N_QjZ5bW-x3LJ4xRqO0s=s2048)

*Filled Tonal Outlined Elevated*

> 图像说明：The container outlined on both variants of button groups.

## Selection & activation

**Standard button groups** add interaction between adjacent buttons when a button is selected or activated.
This interaction changes the width, shape, and padding of the selected or activated button, which adjusts the width of buttons directly next to it.

[▶ 观看视频：A selected button changes shape, and briefly changes the width of itself and adjacent buttons](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fm3%2Fimages%2Fmack7ok2-GM3_Expressive_Button%20Group_Selection%20activation_Standard_3P_AI_v01.mp4?alt=media)

> 图像说明：A selected button in a standard group bounces against its adjacent button, changing their widths.

**Connected button groups** don’t add any interaction between buttons when selected or activated.

They only affect the shape of the button being selected or activated.

[▶ 观看视频：A selected button changes shape without affecting adjacent buttons](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fm3%2Fimages%2Fmack8xlo-GM3_Button-group_Specs_Selection-%26-activation_Connected_IA_v01.mp4?alt=media)

> 图像说明：A selected button in a connected button group only changes its own shape.

## States

### Standard button group

When a button is pressed, standard button groups modify the width and shape of that button and adjacent buttons.

![5 states of a standard button group.](https://lh3.googleusercontent.com/gQSD-N83stSwtNWu4Vgei7se_1vFmSqc8L7QyZ_u66ja9ZsX_71o7I8800O7qg8TBICKzr6L2vBtv09cuWq4NAzoND8_lIYAS0DqxkrOh6tM=s1352)

*Enabled Disabled Hovered Focused Pressed*

> 图像说明：5 states of a standard button group.

When a toggle button is selected in a standard button group, its shape should change between square and round. The color should change according to the [button specs](/m3/pages/common-buttons/specs).

![5 states of a standard button group with toggle buttons.](https://lh3.googleusercontent.com/81FApYiTXho8D7eyhKVzVF5qhIRk02bF6rEp6QoLXRtnuW94g2EoBt1EQLLK7h2vRiKsRbNHUyYa3OCvVQRVW3jGBVlkBqaiNrK6oiVZEIad1w=s1352)

*Enabled Disabled Hovered Focused Pressed*

> 图像说明：5 states of a standard button group with toggle buttons.

### Connected button group

Connected button groups have different shape changes than standard button groups. Selecting a button does not affect adjacent buttons.

![5 states of a segmented button group.](https://lh3.googleusercontent.com/zh7Dh6_ChlGUt5mWmhDpY_dTPHFXlFOmdfy2AJEpn013_utxmX5it3VZuG3iyveqk3N3Pj07dV4a2XtWhOkmn4FbvwvuPHUVa0YYRuTa6WJ3vw=s2048)

*Connected button group unselected states: Enabled Disabled Hovered Focused Pressed*

> 图像说明：5 states of a segmented button group.

![4 states of a segmented button group with toggle buttons.](https://lh3.googleusercontent.com/N09iT9pfuy2j_ZfeAqJIUzPo31zdiKwWd0P-BH5eVSj3QR3JWxULGnjVnTbavy0VNZX5lhBc9Dyw1NTBThW5rbaOUcJ25kePIXmYaKTB0Ikx=s2048)

*Connected button group selected states: Enabled Hovered Focused Pressed*

> 图像说明：4 states of a segmented button group with toggle buttons.

## Measurements

### Standard button group

Standard groups apply padding between all buttons. The amount of padding changes based on button size to ensure a minimum accessible target size of 48dp. More details on padding: [Button specs](/m3/pages/common-buttons/specs), [icon button specs](/m3/pages/icon-buttons/specs)

![Standard button group padding measurements.](https://lh3.googleusercontent.com/RGY_WzbLD07B3K6DGITtC-0NcW5LQI1HS1L-g0O4Lt0wttv2BWMZQWR2LqpG39dzWUHBNqCx12noXUfNGg2PKUhJVJcW-ndLNWd0LJ-H8wVW=s2048)

*Standard button group inner padding: XS: 18dp S: 12dp M: 8dp L: 8dp XL: 8dp*

> 图像说明：Standard button group padding measurements.

### Connected button group

For all connected button groups, use 2dp padding. This provides visual consistency at scale.

![Connected button group padding and corner radius measurements.](https://lh3.googleusercontent.com/tyj4mLRYzA86JWOUFPOV0mFMQxD7ckw1kX2zjPh0iOs4KV_jy6SCEtBmeQASzBTE9ULLNl0NY_jT32BX76pcZDRzLsRJ4PQgdvoi0IfOyLs=s2048)

*Round connected button group inner padding is 2dp at every size. The outer shape is fully round, and the inner shape remains square with the following corner sizes: XS: 4dp S: 8dp M: 8dp L: 16dp XL: 20dp*

> 图像说明：Connected button group padding and corner radius measurements.

![Connected button group padding and corner radius measurements for square buttons.](https://lh3.googleusercontent.com/DiysV2VqS8bJV3jH34XtaPeeGGi2Svo6ZIFJhmjAeYH0zOw7-6P-5qgZeRy2A6CoXA2mgQ0WMXanpp3k0FqLX7ez6AhGTGnztpRBRiqQzND0=s2048)

*Square connected button group inner padding is 2dp at every size. The outer shape has the following corner sizes: XS: 4dp S: 8dp M: 8dp L: 16dp XL: 20dp*

> 图像说明：Connected button group padding and corner radius measurements for square buttons.

### Minimum widths

Extra small and small connected button groups have 48dp target areas and a minimum width of 48dp.

![48x48dp accessible target areas on the XS and S connected button groups.](https://lh3.googleusercontent.com/3YpaF7-0WXRLTv6vxHgKCSJBsLTOFIaTw5JZ5795oi7393Y_y8hlC-gNbJh57zwFbM8SJ6VsaQMH9dVZW3E6RTF2ZtysUXJaufAilOko_hZV=s2048)

*Extra small Small*

> 图像说明：48x48dp accessible target areas on the XS and S connected button groups.

## Density

Button groups adapt to density of the buttons inside. [More on density](/m3/pages/grids-spacing/density)

![Connected button groups at 0, -1, -2, and -3 density.](https://lh3.googleusercontent.com/yW6GJfPC6vob2O0uaXXiMDGwKXMv7majvHsxv9MEQGBjXCtZg0YERe27DGduNwB1ofpRLw4evKy_CZWsciavxwo6bvOHrDwnL_tjvUGXmB6t=s1352)

*Button groups adapt to the height of the buttons inside, including when density is applied*

> 图像说明：Connected button groups at 0, -1, -2, and -3 density.

## High contrast mode

High contrast mode is an accessibility feature that aims to maximize legibility by using a limited color palette.

Follow the contrast mode set by the buttons.

For selection, use white.

![Connected button groups in high contrast mode.](https://lh3.googleusercontent.com/MPfnO0UzrchHG3SjviLh4k44rL-H4HoNDJHG0lBELyMVYZdAqMFhQDTYFfZKzAf3tT2z2OZS1K3nG0indiR282AgLZBrjQP014YCdblkvv4=s1352)

*Enabled Selected Focused*

> 图像说明：Connected button groups in high contrast mode.

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/button-groups/guidelines -->

[▶ 观看视频：Standard button groups add interaction between adjacent buttons](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm34lmgn1-Button-Group-Hero-alt-2.mp4?alt=media)

> 图像说明：A video call with a standard button group. Selecting the mic changes shape and color, and bounces against adjacent buttons.

## Usage

There are two variants of button groups: **standard** and **connected**. 
**Standard button groups** add interaction between adjacent buttons so they respond to each other. When a button in a standard group is selected:

- The selected button changes shape and width
- A selected toggle button also changes color
- Adjacent buttons move and temporarily change width

![A welcome screen with a colorful standard button group. 2 pink icon buttons are narrow, and 1 purple button is labelled “Get started".](https://lh3.googleusercontent.com/i1R3127-eGu4ncbwJ4uSlrBH8Wc5D9ICiiRKMpxm0Fq5iZ-hwW6i0AMs9s247jPlstxQJp4UhSNwyeSavHHxeMrZN_slsBk-oYg-7ENY2JuLMg=s1352)

*Button groups add more expression to a product*

> 图像说明：A welcome screen with a colorful standard button group. 2 pink icon buttons are narrow, and 1 purple button is labelled “Get started".

Mix and match the different button variants, widths, and colors to emphasize what’s important, and to visually group related buttons.
By default, all buttons in a standard group should be the same size (XS to XL) and shape (round or square).

- Only use multiple sizes in a group for hero moments
- Avoid mixing sizes frequently
- Only use a different shape in a group when a button is selected, or to add meaning or contrast

![A standard button group with 3 buttons of different colors but the same square shape.](https://lh3.googleusercontent.com/8tvokFaBeUH2BRv-FVLe7SR5bwZBrWQMcBQ2jdDAqM6Y_l4dhWRQhogAzIAfw11HZyaQOhtcuS8p4xQ7TAzRcmgAOScH8pXwbhxxRS5xWHgT=s656)

*Use the same shapes for buttons in a group, but change other properties like width and color*

> 图像说明：A standard button group with 3 buttons of different colors but the same square shape.

![A standard button group with 3 buttons, including a round primary button. A square button is used to add items.](https://lh3.googleusercontent.com/gp_zYgsEFDtdyDNe2uU5HUxVEGCwGAUhNwLPE8ENPotG6DK4PQLETjpW8r9B1pLmtcMraOiFUj49nKBb_JnOjsyBmA5eHZDIbS4MWDJYsvTe1A=s656)

*Reserve shape differences in button groups for key interactions*

> 图像说明：A standard button group with 3 buttons, including a round primary button. A square button is used to add items.

**Connected button groups** help people select options, switch views, or sort elements in a page.

They behave similarly to standard groups, except they don’t affect adjacent buttons.

Connected groups should replace the baseline segmented button, which is no longer recommended.

[▶ 观看视频：Connected button groups can be used to toggle between similar actions](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm34llls1-Button-Group-B-2.mp4?alt=media)

> 图像说明：Selecting a button in a connected button group labelled “My files,” “Shared,” and “Computers.”

Use connected button groups when the button content is related, and buttons can be selected.

![A shopping app with an option to choose the volume of an item using a connected button group.](https://lh3.googleusercontent.com/VdmChondy4whfUluHjB6h_dSAsaikjPIw8Vxlz8V_c9XB5xcYTPUn83OTBrM0Txs9HYvvvPVvxM47X7g5gQ4x0XCx63o1bbq1YBTnlHFHwQ=s1352)

*Closely related actions work well in a connected button group*

> 图像说明：A shopping app with an option to choose the volume of an item using a connected button group.

Connected button groups should be used for single or multi-select patterns that use toggle buttons.

Avoid using a connected group when none of the buttons can be toggled.

![2 filters using connected button groups of 2 and 4 items. The group with 4 items has multiple buttons selected.](https://lh3.googleusercontent.com/hAjH8vaCDaoDkT-Tu2Y4TK_Pj7YFndIjodl108s4jbJaeSbZ_0_kXWXH0_Rdmd0mIUPsLR-BlouvnaBLN_bpwd2Mtygtwr7fBf7pckmbpbSg=s1352)

*Use the connected button group with single or multi-select patterns*

> 图像说明：2 filters using connected button groups of 2 and 4 items. The group with 4 items has multiple buttons selected.

### Color

Avoid mixing color styles in connected button groups; it can make selection and emphasis unclear.

![Selecting a button in a connected button group labelled “My files,” “Shared,” and “Computers.”](https://lh3.googleusercontent.com/eUF5jkygvsUgcQm3ey4C4f3n04x79AaJvSz9AmeLk9FBserFzb7VbHkTo316YyrAMQAv62NxJdQy0p7LWIONggFliGMGnjLUbSuFjulASYcx=s1352)

*Don’t mix color styles in connected button groups*

> 图像说明：Selecting a button in a connected button group labelled “My files,” “Shared,” and “Computers.”

## Anatomy

![1 element of a button group.](https://lh3.googleusercontent.com/9RmbgDF_oDFDK733vKIzj5lIviOHwmY8IPSP4pUmqWRNpgOIrsqbSwwEbrGwZnwfsDp0zNUWJmCohhsHAfylLH7-4khPBBvu_-iar3kRyHuE=s2048)

*Container*

> 图像说明：1 element of a button group.

### Container

The standard button group container has padding between buttons so they can animate width and shape without disrupting the product layout. 
The standard button group hugs the width of the buttons inside.

![The container hugs the buttons. Inner padding is highlighted.](https://lh3.googleusercontent.com/-Kd6OQWrXtnzsv08TO9wn5fOXK7ENOcm1G9tu5Gbdd0j0ecnKjp6ZZSzPlpXloniIz2uZn1Yu9kh_J37E5XcL4zSdmG2Ul8xUAuEE0DcZac=s1352)

*Button groups can animate without affecting their surroundings*

> 图像说明：The container hugs the buttons. Inner padding is highlighted.

The connected button group should span the width of the page or surface it’s placed on, increasing the button widths inside.

In larger windows, consider adding a maximum width to the connected group to avoid it growing too wide.

![2 connected button groups, with 2 and 4 buttons respectively, spanning the same width on a screen, with margins from the edge.](https://lh3.googleusercontent.com/KYGp5BPhyvvff-_xEZDOcPV1BW0Tr5XkRCb8zeIiqBVpyJLKU8uQN9qnnIGPn9GyzgYj0ED1cBP-nKOABVA-LckruV7FfubiD6lG8q8M-eHn=s1352)

*Connected button groups increase the widths of each button inside and expand to their container width*

> 图像说明：2 connected button groups, with 2 and 4 buttons respectively, spanning the same width on a screen, with margins from the edge.

## Adaptive design

Adaptive design allows an interface to respond or change based on context, such as the user, device, and usage. [More on adaptive design](/m3/pages/layout-overview/adaptive-design/)

### Resizing

Button groups should move through layouts together in a single line. They shouldn’t wrap to a second line. Multiple button groups can be stacked to keep items close together. However, button groups don’t interact vertically.

Button groups and individual buttons can be set to **fixed** or **flexible** resizing:

- **Fixed**: Manually define the button width (narrow to wide), size (XS to XL), or padding at each breakpoint.
- **Flexible**: Automatically increase or decrease the width of buttons and the button group. Button groups grow until all flexible buttons are at their largest width.

If adjusting button width manually, avoid stretching icon buttons beyond the wide setting.

![Two button groups, each with distinct width, size, and padding adjusted to fit two different window sizes.](https://lh3.googleusercontent.com/1hNsA_ac2OtB7PLYV5rBNpDvyKp6wdX-pkFzrkf4IBjg7MCap4wXqdnqPerhkDfIgILWEHAmGCFT0z-Og_Kq6Wy7KbWNFvzUGarNemOXxrw=s1352)

*Buttons can have width, size, and padding manually adjusted to fit different breakpoints*

> 图像说明：Two button groups, each with distinct width, size, and padding adjusted to fit two different window sizes.

In compact windows, consider using smaller, narrower buttons so all buttons in the button group can fit. In large and extra large windows, consider using larger, wider buttons to better fill in the available space.

Flexible buttons or button groups will automatically adjust width.

[▶ 观看视频：Set the size, shape, and padding to manually adjust the button group at different breakpoints](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fma2ph39h-GM3_Expressive_Button-Groups_Guidelines_12_IA_v01.mp4?alt=media)

> 图像说明：Button group is adjusted to fill the window size.

When scaling to larger breakpoints, make sure that the visual hierarchy of each button is preserved using qualities like color and size. 
For example, the primary action should remain the largest, widest, or most visually prominent button at all breakpoints.

[▶ 观看视频：Maintain hierarchy across layouts and devices](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fma2pii3g-Gm3_Expressive_Button-groups_Guidelines_13_IA_v01.mp4?alt=media)

> 图像说明：Narrow buttons in a group on a compact window become a mixture of wide and narrow buttons on a larger window.

### Presentation

Buttons at the trailing edge of the button group can be customized to collapse into an overflow menu at smaller breakpoints, and become visible again at larger sizes. Place the overflow menu at the trailing end of the group.

Buttons outside the group aren’t affected by button group behavior.

[▶ 观看视频：Buttons should become hidden in an overflow menu or visible again, depending on screen size. Buttons outside the button group, like the end call button, will not be affected.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fma2pjcic-GM3_Expressive_Button-Groups_Guidelines_14_IA_v01.mp4?alt=media)

> 图像说明：Buttons collapse into an overflow menu when window size shrinks, and reappear when window size expands.

## Behavior

### Pressed

When a button is pressed, it changes width and shape.
In a standard button group, pressing a button also affects the width of adjacent buttons.
In a connected button group, only the shape of the pressed button changes.

[▶ 观看视频：Pressing buttons in a standard group changes the width of adjacent buttons](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0fljnt9-Button-Group-D.mp4?alt=media)

> 图像说明：In a calculator app, pressing numbers changes the width of adjacent numbers.

### Selected

A selected button should change shape from round to square, or square to round.

[▶ 观看视频：Selected buttons should change shape](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm34lm16p-Button-Group-Hero-alt-2.mp4?alt=media)

> 图像说明：A video call with a standard button group. Selecting the mic changes shape and color, and bounces against adjacent buttons.

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/button-groups/accessibility -->

## Use cases

People should be able to do the following with assistive technology:

- Navigate to and interact with each button in the group
- Identify when buttons are selected

## Interaction & style

Each button in a group should have a minimum 48x48dp target. 
Extra small and small button groups have larger inner padding to ensure accessible targets. Avoid reducing the padding in these sizes.

![Extra small and small button groups with 48x48dp target areas annotated over top. The area is larger than the buttons.](https://lh3.googleusercontent.com/wzKZ1x9K2xF29CMDPHsSoyW5Pk_V_LJ-VWEIInhPxK3oMyRgMdZ5H_KLfPUUbR4VUy5C7s4ocNMjeLoKX51dfGHzQvjQ60EuLFpK6dCxjK8=s1352)

*Extra small button group Small button group*

> 图像说明：Extra small and small button groups with 48x48dp target areas annotated over top. The area is larger than the buttons.

### Initial focus

The button group container is not a focusable element. Initial focus should land on the first button in the group and then move to each button.

![Focus order lands on the first button, then the next buttons.](https://lh3.googleusercontent.com/Nqil_HxLWlVeajfBoetTSOnPXxa3fy1AXJV9XVH6IGFv8gKW05NVVWEtw5ZK9aJBsgag3m3hqiMwqwFl8oT9cEMNd1CthRBGQcwhu-7xQOE=s1352)

*Initial focus should land on the first button, not on the container*

> 图像说明：Focus order lands on the first button, then the next buttons.

Use **Tab** to navigate to a button group, the arrow keys to navigate between each item in the group, and **Space** or **Enter** to select a focused button.

![Button group with annotations for navigation with Tab and selecting with Space or Enter.](https://lh3.googleusercontent.com/W7FAr9Dn10dgTuuGggTWJBYtPqTbNADilcxyMcJ_vIsdY1aOZZajw8SuhVRim51fEPeKfu9Uzv4EI75PJxZgfA2_t82wpJPz0JzwIm-COFA=s1352)

*Tab : Initial focus lands on the first button Arrow keys: Navigate between items Space or Enter : Selects a focused item*

> 图像说明：Button group with annotations for navigation with Tab and selecting with Space or Enter.

## Keyboard navigation

| Keys | Actions |
| --- | --- |
| Tab | Navigate between buttons |
| Arrow keys | Navigate inside the component |
| Space or Enter | Activate a focused button |

## Labeling elements

The button group container doesn't need to be labeled. Label each button according to the button and icon button accessibility guidance.

![In a messaging products, an email icon is labelled “email” with the role “button”.](https://lh3.googleusercontent.com/1-gQVLB-6AcTyVuYQwC3zxKkq4xVO1PezI_8TeO4dVxYVAA24shyBNjUZNTpuYG5KQ9K6F0RzTVpDuwe8DQK4zphFX_GohXJ0VuM6cbj2f4=s1352)

*Label each button within the button group*

> 图像说明：In a messaging products, an email icon is labelled “email” with the role “button”.
