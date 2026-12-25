# Buttons

> 来源：https://m3.material.io/components/buttons ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-12-08T15:10:05.334Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/buttons/overview -->

- Two variants: default and toggle
- Can contain an optional leading icon
- Five color options: elevated, filled, tonal, outlined, and text
- Five size recommendations: extra small, small, medium, large, and extra large
- Two shape options: round and square
- Keep labels concise and use sentence case

![5 variants of buttons.](https://lh3.googleusercontent.com/SzhGLdM821wIDv8M7qLxiLWWn91vXRFM86Rguz7wh4oXbcEf127-sk9OG4SYpYCD7K80WNfx9P_GiFYEWM9ix_q6ZdWavu8FX0MFbwFMXPlU=s2048)

*Elevated button Filled button Tonal button Outlined button Text button*

> 图像说明：5 variants of buttons.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Android / MDC | Android Views (MDC-Android) | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/Button.md) |
| Android / MDC | Android Views (MDC-Android): Expressive | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/Button.md) |
| Jetpack Compose | Jetpack Compose: Expressive | Available | [打开](https://developer.android.com/reference/kotlin/androidx/compose/material3/package-summary#Button(kotlin.Function0,androidx.compose.ui.Modifier,kotlin.Boolean,androidx.compose.ui.graphics.Shape,androidx.compose.material3.ButtonColors,androidx.compose.material3.ButtonElevation,androidx.compose.foundation.BorderStroke,androidx.compose.foundation.layout.PaddingValues,androidx.compose.foundation.interaction.MutableInteractionSource,kotlin.Function1)) |
| LIT_IMPLEMENTATION | Web: Expressive | Unavailable | — |
| LIT_IMPLEMENTATION | Web | Available | [打开](https://github.com/material-components/material-web/blob/main/docs/components/button.md) |
| Jetpack Compose | Jetpack Compose | Available | [打开](https://developer.android.com/develop/ui/compose/components/button) |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |
| Flutter | Flutter | Available | [打开](https://api.flutter.dev/flutter/material/ThemeData/useMaterial3.html) |

## M3 Expressive update

**May 2025**

Buttons now have a wider variety of shapes and sizes, toggle functionality, and can change shape when selected. [More on M3 Expressive](https://m3.material.io/blog/building-with-m3-expressive)

Variants and naming:

- Default and toggle (selection)
- Color styles are now configurations (elevated, filled, tonal, outlined, text)

Shapes:

- Round and square
- Shape morphs when pressed
- Shape morphs when selected

Sizes:

- Extra small
- Small (existing, default)
- Medium
- Large
- Extra large

New padding for **small** buttons:

- 16dp (recommended to match padding of new sizes)
- 24dp (no longer recommended)

![4 button changes in the expressive update.](https://lh3.googleusercontent.com/s66JiBDmSncD59oj-ZKoWX0PoSZ88FrbqWwg_dQg2Yk3uHg5RvnpfWH9_A9HYrqSFzxYvlXiREwIUxVBX39dLhkNJRwL1rxydZ5LMOlYzFs=s1352)

*Five sizes Toggle (selection) Two shapes Two small padding widths*

> 图像说明：4 button changes in the expressive update.

## Differences from M2

- Color: New color mappings and compatibility with dynamic color. Icons and labels now share the same color. Neutral text button is no longer recommended.
- Icons: Standard size for leading and trailing icons is now 20dp
- Shape: Fully-rounded corner radius and additional height options

![Rectangular M2 buttons.](https://lh3.googleusercontent.com/khSzcXEQ8HUdukdddQJIH9FEViYoCiWBc4a7s0bJWNQ8DI_t5bRTCrQIs5AC_-rt4SialSE8waFKnjyrsvxiEZG8fk2NfsAKnmwhBBf-nus=s1004)

*M2: Buttons have a height of 36dp and slightly rounded corner radius*

> 图像说明：Rectangular M2 buttons.

![Round-cornered M3 buttons.](https://lh3.googleusercontent.com/AIig4BTvZwsp4xybFfhX1xsucgoxBWemTh1ymosp_-oJBAUt_t5CNcQe71B_QZZ277YxQAlW0ZQTrbZZd5b-vOaAmx60Zg_RDN-abS0kGV0G=s1004)

*M3: Default buttons are taller at 40dp and have fully rounded corners*

> 图像说明：Round-cornered M3 buttons.

## Specs

<!-- canonical tab URL: https://m3.material.io/components/buttons/specs -->

## Variants

![Diagram comparing buttons with toggle buttons.](https://lh3.googleusercontent.com/aWhLmNGkz1dTgFMtkYbi73APlAcBdOgT9xviQJI1Riu10oLOdnakrGGJv6HBp6_9LHBw9lPT-lqF_xNp_Es_lsO2J0W-zT4MewEEILa9OQZZzw=s2048)

*Default button Toggle button*

> 图像说明：Diagram comparing buttons with toggle buttons.

| Variant | M3 | M3 Expressive |
| --- | --- | --- |
| Default | Available | Available |
| Toggle (selection) | -- | Available |

## Configurations

![Diagram showing configurations of buttons.](https://lh3.googleusercontent.com/qtqOoy4NuC3QFb7pfhfLLiZPXFCDrM-rLo38WY2V4ao1NGmIml-wNHF0Gk4ydIEttrZsWWGMlACpZAu5YiQZTrK5NaG52Zqr0PSE4IpQVBoi=s2048)

*Size Shape Color Small button padding*

> 图像说明：Diagram showing configurations of buttons.

| Category | Configuration | M3 | M3 Expressive |
| --- | --- | --- | --- |
| Size | Small (default) | Available | Available |
| Size | XS, M, L, XL | -- | Available |
| Shape | Round (default) | Available | Available |
| Shape | Square | -- | Available |
| Color | Elevated, filled (default), tonal, outlined, text | Available | Available |
| Small button padding | 24dp | Available | Not recommended. Use 16dp |
| Small button padding | 16dp | -- | Available |

## Tokens & specs

Use the table's menu to select a token set. Button token sets are separated into common tokens, color, and size. [View baseline tokens](/m3/pages/common-buttons/specs#c305d304-a6c0-466a-a48c-8d0718a29ae2)

_Interactive component token table (Button - Color - Elevated, Button - Color - Filled, Button - Color - Tonal, Button - Color - Outlined, Button - Color - Text, Button - Size - Xsmall, Button - Size - Small, Button - Size - Medium, Button - Size - Large, Button - Size - Xlarge) archived as `raw/source/dsdb/TOKEN_TABLE.1c4257f8804f9478.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Anatomy

![Diagram labeling 3 parts of a button.](https://lh3.googleusercontent.com/Vd3wDLwuuQXUGiUdmogIFMY3V4WzpDIz9WvepaTJAmdJhaiKXTxshhrlEwJizdXlvsISt1vMjtSw5AdEr74lkf-uocBR-renjDhE95DrK05r=s2048)

*Container Label text Icon (optional)*

> 图像说明：Diagram labeling 3 parts of a button.

## Color

Color values are implemented through design tokens. For designers, this means working with color values that correspond with tokens. In implementation, a color value will be a token that references a value.

- There are five built-in button color styles: elevated, filled, tonal, outlined, and text
- The default and toggle buttons use different colors
- Toggle buttons don’t use the text style

> Note: star Note: These color roles were chosen to create design coherence and familiarity. Other color roles can be used as long as the container and text have a 3:1 contrast ratio. For example, tertiary and on tertiary.

![Diagram shows dark and light color schemes for buttons.](https://lh3.googleusercontent.com/rniAgyk0C8Ys1AH7Lxciu7xnv8p_HA8iVm0AmoTKx5Ntedg_FdE0W66BG1udiPwCbGek3f0g8R2vlirupxprvRfYX8ID2uslj_bVROAMHgI=s2048)

*A. Elevated, B. Filled, C. Tonal, D. Outlined, E. Text Default Toggle: unselected Toggle: selected*

> 图像说明：Diagram shows dark and light color schemes for buttons.

| | 1. Default | 2. Toggle unselected | 3. Toggle selected |
| --- | --- | --- | --- |
| Elevated container Elevated icon & label | Surface container low Primary | Surface container low Primary | Primary On primary |
| Filled container Filled icon & label | Primary On primary | Surface container On surface variant | Primary On primary |
| Tonal container Tonal icon & label | Secondary container On secondary container | Secondary container On secondary container | Secondary On secondary |
| Outlined container Outlined icon & label | Outline variant (outline) On surface variant | Outline variant (outline) On surface variant | Inverse surface Inverse on surface |
| Text icon & label | Primary | -- | -- |

### High contrast

High contrast mode is an accessibility feature that aims to maximize legibility by using a limited color palette, like black and white. Focus rings are shown when buttons are focused.

![High contrast mode for each variant and style of button.](https://lh3.googleusercontent.com/_tYHX68cKBpEq_B76i-5wFN35FbBrcfoR63c2jovhDSd4gzZEpW-qVszpzxQW5SqTRGre4nxnTdhCFS10OWiulbjt-5sA2u5L9DAhI1y0kjQ=s1352)

*A. Elevated, B. Filled, C. Tonal, D. Outlined, E. Text Enabled Enabled & focused Selected Selected & focused*

> 图像说明：High contrast mode for each variant and style of button.

## States

States are visual representations used to communicate the status of a component or interactive element.

### Elevated button states

The elevated button style has an elevation of 1 by default and 0 when disabled.

#### Default

![Elevated button states.](https://lh3.googleusercontent.com/n_5apeWPNXiSqDwG3UYvNY5A-FyHJOvbkdqH0Mq47KIxzVbHAq76C6DM1jG_TYTWiHgMPMjgdWA8N3zSKVM2ISe5HiS3MdV5P_u6A8rscjg=s2048)

*Enabled Disabled Hovered Focused Pressed*

> 图像说明：Elevated button states.

#### Toggle

![Toggle elevated button states.](https://lh3.googleusercontent.com/GQDxPmCDjJpgGWRA_VTNzseTsmouIs0lh8IVP8woIQk4cgCiAnDMZThBIfxG1GHEqTlUoL585KoCLj8c-1gmGB4OXQJs9qhHkSyjVB0ad6tE=s2048)

*A. Unselected, B. Selected Enabled Disabled Hovered Focused Pressed*

> 图像说明：Toggle elevated button states.

### Filled button states

#### Default

![Filled button states.](https://lh3.googleusercontent.com/RwG9SEB4yIRACbW517DyRW2mUveISG198EE64jJb0f277Q33MLyuP9uiKdCmeWhZeWKXDx_yRiSQtlWlpaFp2kRVRX7LlCN5TWc-QwwqszbX3Q=s2048)

*Enabled Disabled Hovered Focused Pressed*

> 图像说明：Filled button states.

#### Toggle

![Toggle filled button states.](https://lh3.googleusercontent.com/oM057IT2WiygsF0GMglnN22051Pgx_Xop2in-So8huFo-CUC5_gyPnBYksLf-wCXu4r6pZJQ1Qg9tPTvn5MUNHjXHilHCB-dPu7kkAF4PhVc=s2048)

*A. Unselected, B. Selected Enabled Disabled Hovered Focused Pressed*

> 图像说明：Toggle filled button states.

### Tonal button states

#### Default

![Tonal button states.](https://lh3.googleusercontent.com/wdF2kYSVD8W-FnPza7kOisTKCDc5FZKUskKzi8j3yZ0m7Ras4cKeoBCwUjpRr4EXjlSia_UfiRWFCCXl4VhbU9ZiwpbpVZetlqdtRGey0LU=s2048)

*Enabled Disabled Hovered Focused Pressed*

> 图像说明：Tonal button states.

#### Toggle

![Toggle tonal button states.](https://lh3.googleusercontent.com/SKh3_709LukNHRLX1h-4h3GWRx_g-PfrLaU28b33QM11qyAwNH2d-NPumu2KYhi9TECvF2QqeQ4ptDYUxgdMvdYTbcTiwmm-dsg6CS8Bd_0=s2048)

*A. Unselected, B. Selected Enabled Disabled Hovered Focused Pressed*

> 图像说明：Toggle tonal button states.

### Outlined button states

The outlined button’s container fill is invisible at rest, but the opacity and state layers behave the same as other button styles when disabled, hovered, focused, or pressed.

#### Default

![Outlined button states.](https://lh3.googleusercontent.com/0RiSKbIPPzMC64WPAmZrA0Xi2bxyaBAQ8vmzHpEp1yjrhjSJqC0xv3_4jJgYaqh7v4BH7lAJZXkkN_HVyyIupF2JQQWfsYkCl5w2Pd_HEq90=s2048)

*Enabled Disabled Hovered Focused Pressed*

> 图像说明：Outlined button states.

#### Toggle

![Outlined button states.](https://lh3.googleusercontent.com/U9yJ0EWfejvgr2j2FQRTLwN2Fk4H0pM4JxoYvRkql-jgBFGSqS26j--nqv_a23AL1Fhsjk5GAjgK4E1h_zDezwK_14acNyWL1Gy4_DWIgkY=s2048)

*Enabled Disabled Hovered Focused Pressed*

> 图像说明：Outlined button states.

### Text button style states

The text button’s container is invisible at rest, but the opacity and state layers behave the same as other button styles when disabled, hovered, focused, or pressed. There is no toggle text button.

![Default text button style states.](https://lh3.googleusercontent.com/BYjS_Tdp0yXd5Dh1aupX_ELYzONtiZU21cT0y1kA5Pb3ne2T43AcIQ85r6jYIkHW6yRp0kQb7TNPiw5qKB9OuAyLUK1GKAa84krq1YOktFnf=s2048)

*Enabled Disabled Hovered Focused Pressed*

> 图像说明：Default text button style states.

## Shape morph

### Pressed state

When pressed, buttons can morph to become more square. Both round and square buttons should have the same pressed shape.

The corner radius value differs for each button size. [See full button corner measurements](/m3/pages/common-buttons/specs#b1f39738-6f3a-409b-8f08-4cab6d78d756)

![Shape changes of a button.](https://lh3.googleusercontent.com/Si9asaI7X7SFuvDU46W5nHcZ9p9EVqCsu1Tb4Qfp1iPp2ho_kp85z_RXtK9EcyBqT5eoV-A4i8sJSQeDlY-tBGTl21KSLqLGpzM66hTvyZ67=s1352)

*A. Round button, B. Square button Enabled Hovered Pressed*

> 图像说明：Shape changes of a button.

### When selected

In addition to changing shape when pressed, toggle buttons also change the resting shape from round (unselected) to square (selected).

If the resting unselected shape is square, the selected shape should be round.

![Shape changes of a toggle button.](https://lh3.googleusercontent.com/5hC5Vdz-txbFAuGYY8Bkij-tCNyyjHc1B2zDoFQ5WWkR9Aw6yCNB8hKYi3CO0DJ2xlNab2JbXSPsm4HrByy21SU6_KVLN7PYaiSOeDlSmsbc=s1352)

*A. Round button, B. Square button Enabled Hovered Pressed Selected*

> 图像说明：Shape changes of a toggle button.

## Measurements

![Diagram of measurements of all button sizes.](https://lh3.googleusercontent.com/JI2E9iCMwHgDDeC9fzCaTP1M974jPyBdpsV1OJoM83PKO0IINS4OUaPbdn9iT6ogQQqtFeBYb_IBT_sycEUkj3S6t4KEjZbGE1xT7-RL0JDX=s2048)

*Padding and size measurements of each button size Extra small Small Medium Large Extra large*

> 图像说明：Diagram of measurements of all button sizes.

### Target areas

Extra small and small icon buttons must have a target size of 48x48dp or larger to be accessible.

![Diagram of small button target areas.](https://lh3.googleusercontent.com/35JMIvVuBd4UPv4LMpZ6rM_Hkn4S2UZlra92CcqY20cPp9334PxNr8KPaR-1P1d8q6Emonifwrp79hmxD5e2Ia_FQBDuKQhTKptbwn8uvPNZUQ=s1352)

*A. Extra small B. Small Round button Button with icon Square button*

> 图像说明：Diagram of small button target areas.

### Corner sizes

![Diagram of corner radii of buttons.](https://lh3.googleusercontent.com/sULNWNl9-8wPo3EiYHaqeFSTE3FnFXFotQmIJzabpV-JJPCaSWvwhK3u82A6CeaMqBYmQz3dyWBArTDULDf2FRWfTYV2ZtrX0IA2na9bdbJa=s2050)

> 图像说明：Diagram of corner radii of buttons.

| | XS | S | M | L | XL |
| --- | --- | --- | --- | --- | --- |
| A. Round button | Full | Full | Full | Full | Full |
| B. Square button | 12dp | 12dp | 16dp | 28dp | 28dp |
| C. Pressed state | 8dp | 8dp | 12dp | 16dp | 16dp |

## Baseline tokens

Use the table's menu to switch token sets. The baseline button token sets are organized by color.

_Interactive component token table ([Deprecated] Button - Elevated, [Deprecated] Button - Filled, [Deprecated] Button - Tonal, [Deprecated] Button – Outlined, [Deprecated] Button - Text) archived as `raw/source/dsdb/TOKEN_TABLE.1c4257f8804f9478.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/buttons/guidelines -->

![Buttons in various shapes and sizes.](https://lh3.googleusercontent.com/DRgbdL6yt_h0PfCYtUHtS9IeOno_f_cjhuadVtenZZ2PHlXdikL-TniEWMFCWPnibzu4q_Giiv3AZLj9SllN2Sl5xoGsUCtQfd4LrnFJ3D0L=s2048)

*Buttons and icon buttons come in many shapes, styles, and sizes*

> 图像说明：Buttons in various shapes and sizes.

## Usage

Buttons communicate actions that people can take. They are typically placed throughout the UI, in places like:

- Dialogs
- Modal windows
- Forms
- Cards
- Toolbars

They can also be placed within standard button groups.

[▶ 观看视频：Use visually-prominent filled buttons for the most important actions](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmmlqnl0b-GM3%20-%20Commom%20Buttons%20-%20Guidelines%2002%20-%20v01.mp4?alt=media)

> 图像说明：Video call app with prominent filled button to join and end a call.

Buttons are just one option for representing actions in a product and shouldn’t be overused. Too many buttons on a screen can disrupt the visual hierarchy.
Consider placing additional actions in a navigation rail, set of chips, text links, or icon buttons.

![1 button placed on bottom right of screen.](https://lh3.googleusercontent.com/A6Jh5bEaXtY1s7kvCg7OwOQAFBlxaCAlIWCnOiydGZ8ghE9aPuGw_pUlr0jJJUwrEZZN20Fh4gOwa-fNi6kxPPqYbVs6gssUcKlTBJO-BQZU=s1352)

*Use buttons for discrete actions*

> 图像说明：1 button placed on bottom right of screen.

![3 buttons side by side on bottom of screen.](https://lh3.googleusercontent.com/0q28-eXUXEeYYeGM66cq3S5a_VWHFba4z72AetmsshVqTV9wMGcHXPcn-PEDBIeogXddzPfZgORooPfFTmzmkO1bjjMfhoeIFoHEuD_xx27kzQ=s1352)

*Don’t clutter your UI with too many buttons. Consider presenting low-priority actions in overflow menus or as icon buttons.*

> 图像说明：3 buttons side by side on bottom of screen.

![Filled button on menu screen.](https://lh3.googleusercontent.com/_3VPNwfATJpoNeTlwDSdL9cpMBGwr8Q_HnVaPcIc59szCwvjpoN_E5T_hfhoAU5bFP5iRPuGGg4dWTvxQfdzn46OxvmoDkhKUsTmDexdI2S9=s656)

*A button container’s width is dynamically set to fit its label text*

> 图像说明：Filled button on menu screen.

![Filled button as wide as layout grid.](https://lh3.googleusercontent.com/07OAY6HnEtZceot36F60LOtyUcfbaHtmjoeWiHn4xIih4rnUt5-QRhU79cPJfHtPnTdyJ4EcZGNqmkmTTb0s0gxKtRWsGhnPa9T51NDQzCM1Ag=s656)

*Button container width can be responsive, which allows it to stretch horizontally*

> 图像说明：Filled button as wide as layout grid.

![Filled button with label text overflowing the container.](https://lh3.googleusercontent.com/mKSP7e46VPPqNk1NsCPsdH_M24XoRVVCql67xVHcZFuyCPS2-QG4Rw6nyLB4dPzQjjubd7SYa2OWstppQ2kWb2zMSouZXwrNw-8JE3oZv7Su=s656)

*A button container’s width shouldn’t be narrower than its label text*

> 图像说明：Filled button with label text overflowing the container.

![Diagram of button styles and toggle behaviors.](https://lh3.googleusercontent.com/3TiFBYZtm4UwHA79nOfkcjfhseYmQtFxPiVWP9ZHXX_HETcRRcHoRS1PW8y31kTb3ATE3F5b8Subs61KOpni5R1p93pZ8PZB71PTVoCCFKcxjw=s2048)

*A: Default button; B: Toggle (unselected); C: Toggle (selected) for five button styles, in order of emphasis: Elevated button Filled button Tonal button Outlined button Text button*

> 图像说明：Diagram of button styles and toggle behaviors.

A button group is a collection of buttons that relate to each other and can respond to one another. Both buttons and icon buttons can be used inside a button group.
In some cases, there are primary and secondary actions within a button group. Buttons with primary actions should have a higher visual emphasis through size, color, or shape.

[More on button groups](/m3/pages/button-groups/overview)

![Audio app with play, next, and back buttons.](https://lh3.googleusercontent.com/4cxzSMlFAL9PKH8JnnAvgFg2Ex8cWknmNH2Kc_AS05k3Ep6YQ9ngETQRzCeXH9kUt-O6dE6DIDow9Ucdr2fKEXNbhIdHfbG44EZZo-YJL8hURA=s1352)

*Different sized buttons in a button group help emphasize the main action from secondary actions*

> 图像说明：Audio app with play, next, and back buttons.

## Toggle buttons

Toggle buttons should be used for binary selections, such as **Save** or **Favorite**. When toggle buttons are pressed, they can change color, shape, and labels.

Toggle buttons should use an outlined icon when unselected, and a filled version of the icon when selected. If a filled version doesn’t exist, increase the weight instead.

By default, toggle buttons change from round to square when selected.

[▶ 观看视频：Use toggle buttons for binary actions](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmmlt2zdp-GM3%20-%20Commom%20Buttons%20-%20Guidelines%2010%20-%20v01.mp4?alt=media)

> 图像说明：Toggle “stop” button in timer app.

If the label changes on selected or unselected states, be mindful of the character count. Changing the label significantly is disruptive to the user and the page layout.

![Toggleable “start” and “reset” buttons.](https://lh3.googleusercontent.com/bs7uHjoALfcMT2UwCl9M1blQ7UBoPOWBwPWlvAD_HsAK5kCjZAAUgWYAYSC_vE0zQXfvrRFFYRfCYUqMovw3KWtMrrkiaUSN7lXkAmrqiMY=s656)

*When using toggleable buttons, keep the label character count a similar length for both states*

> 图像说明：Toggleable “start” and “reset” buttons.

![Toggleable “start” and “reset back to beginning” buttons.](https://lh3.googleusercontent.com/q5G3uCEJBxjS9Psg_iYUym5faiml3-DzFudlucXk3ssGuEAQ1CUDZuZc1IMDY5nAP847jX7ewDS2SP6PVGQaHayWdsuXkVh3jEdS1_JBvunzwQ=s656)

*The label length shouldn’t change dramatically to be longer or shorter*

> 图像说明：Toggleable “start” and “reset back to beginning” buttons.

## Anatomy

![3 parts of a button.](https://lh3.googleusercontent.com/iyCDsM0NVOPRyshCiUlVciUYuXPPz5BvrFrzr-XC7PSIyVtnzS-iISPb1agbpDiVw4wP8AC5MuWn_-30xbHPTq3wnM-oqOKE5grCayeCk75_=s2048)

*Label text Container Icon (optional)*

> 图像说明：3 parts of a button.

### Label text

Label text is the most important element of a button. It describes the action that will occur if someone taps a button. It should be very brief, ideally 1–3 words.

Use sentence case, which only capitalizes the first word and proper nouns. This allows the text to distinguish proper nouns, for example: **Book with Flights**, not **BOOK WITH FLIGHTS**.

Don’t truncate or wrap label text. It should always be fully visible on a single line.

![Button with label text “See all recipes.”](https://lh3.googleusercontent.com/aXCbhZ-x_ACX1s8a9VG08rBqvV4vTqPyKnzKFpSn2EhhMWoKAaLCsVQu8FbBXkY6B5AjLOFGQLHOIlpNyr6kJ3GgTZK6zCzn4KUhishymWu2=s656)

*Use sentence case for button label text, capitalizing the first word and proper nouns*

> 图像说明：Button with label text “See all recipes.”

![Button with wrapped label.](https://lh3.googleusercontent.com/-GcC5g-iJvjLCl_RsH3FKAYtp1PMp1FX1ZuDxOvqj59anacrIZYQ6WiZRXF4Q35Ab_nvEIW51t2ETvTq2Ghi3tCzy8bEDgB1ptgUPmViPfSo=s656)

*Don’t wrap text. For maximum legibility, label text should remain on a single line.*

> 图像说明：Button with wrapped label.

Buttons with the **outlined** and **text** color style depend on the colors to be recognizable from other text and elements. Use caution when putting these buttons next to visually similar elements, such as chips or large text.

![Chips next to an outlined button, highlighting their similarities.](https://lh3.googleusercontent.com/15hlEHVONqb4aIIGs-jvKb6Tnub832rM4H_vCRzAy7KgV1lLQWZ-eaQcRr0YtJL-QCjKnOkpkbBceizsQAQRuwSrH2zsX78WgbE6VG0JhNbO6A=s1352)

*The outlined button style is very similar to chips. Consider using a filled or tonal button instead.*

> 图像说明：Chips next to an outlined button, highlighting their similarities.

### Container

Button containers hold the label text and optional icon. Buttons with the **text** color style have a visible container only when hovered, focused, or pressed.

Buttons with a round shape have containers with fully rounded corners.

![Round button.](https://lh3.googleusercontent.com/pB8zttQ0MBAU1Xxs2nvAgOlwVImxEkbtLM0kYKJGnmIDh0zPznYLurHW7noWkMjrAArvUTw2qc7gsWJuk-Cukg0H_wKcjxthZ4pLCkWssQBc=s1352)

*Round buttons have containers with fully rounded corners*

> 图像说明：Round button.

Buttons with a square shape have containers with more subtle rounding that changes based on button size.

![Square buttons with different radii.](https://lh3.googleusercontent.com/d8xQcxtY_0itwtxMiGgm6afom3noo0bQ7jv3dT165LiMYFhbnutExwjiZAzn6trixw8ICvKk-GytkiXxpHofkvmkm3VWxbwlMi9Oqfv-AMHi=s1352)

*Square buttons have square containers and change radius as the button size changes*

> 图像说明：Square buttons with different radii.

![Button with the label text “Edit playlist” within the container.](https://lh3.googleusercontent.com/AFfGbShy0vxoWKOVjxOEvNW3uYfbF94e0gGsGi6WQ7ajH14IWdBayebk8ifhWPap9PClZmwG72O0X9PY8tLYhvhr2wja-I9QSWBfPxjJcYPZ=s1004)

*A button’s width dynamically adjusts to the label text*

> 图像说明：Button with the label text “Edit playlist” within the container.

![Button with text larger than its container.](https://lh3.googleusercontent.com/Am9Gg_SDaNDgW_aYJcd_hcGxT2OU0TGUJKACNPFMjaEMRkVfJVsExC4YDFdWT_Vp-m7cmCIj98NGpwnJWIy6armKjXNSmy5GPrQwPtsci5S7=s1004)

*Avoid setting a fixed width smaller than the label text*

> 图像说明：Button with text larger than its container.

### Icon (optional)

Icons visually communicate the button’s action and help draw attention. They should be placed on the leading side of the button, before the label text.

![Filled button with the icon to the left of the label in a left-to-right language.](https://lh3.googleusercontent.com/A3BMAuFNjAMEn1bnxI7heumhsNvY7EuxE3eu8rs9Z3CvbNK_WC01b11LouFifwD1tjULhciK6SMtgRoPihCyv_QnJ8PDxdXXZ4Y4EImdHW2A=s656)

*Place the icon to the left of the label in buttons with text in left-to-right languages*

> 图像说明：Filled button with the icon to the left of the label in a left-to-right language.

![Filled button with the icon to the right of the label in a right-to-left language.](https://lh3.googleusercontent.com/Svl5Ah71PVPzOZ50rhKl8FaAWaR_UTpaIaH5klHO8T-jUTKqTP_GiQCgd1ao75_oGHp89Xo8_3P9e3OjE6vP8Al3Suanufza87NxzL8A2qrX=s656)

*Place the icon to the right of the label in buttons with text in right-to-left languages*

> 图像说明：Filled button with the icon to the right of the label in a right-to-left language.

![Button with shopping cart icon and text label “Add to cart”.](https://lh3.googleusercontent.com/_l03tPhUpc48PRB626_a4vQgxOio-7Vpe2PJIrPEYCnfpwiMbzbb_nHYJ_zTktDiXdZ_hNQcTckNYehoCbYn9Zc86O-PBMehyxQB1p1tAdVO8A=s656)

*Use icons that clearly communicate their meaning*

> 图像说明：Button with shopping cart icon and text label “Add to cart”.

![Button with Plus icon vertically above the text label “Add to watch list”.](https://lh3.googleusercontent.com/XmJ5xJIC0TXJTyUItI7z89I9wTa87jCDzXb4jxcxmo1zKpf-Blc3Usft82N-Kv0txan9bQtHQ1RFfMpmbK4H19AMm-rbk16aVtnImEEKJ1vS=s656)

*Don’t vertically align an icon and text in the center of a button*

> 图像说明：Button with Plus icon vertically above the text label “Add to watch list”.

![Button with two icons.](https://lh3.googleusercontent.com/-YI_trbUROlwswIkBBYVCsh41GwAS-zolFKctNXUUJipbpS5Da6idtPGWLjsZfECR4i0yEPu6uu5U7buYs2kBOB7VOh5lYRPDXAozqUeMuBz=s656)

*Don’t use two icons in the same button*

> 图像说明：Button with two icons.

## Color styles

### Elevated style

The **elevated** button style is the same as the tonal button, but with a shadow.

To avoid overusing shadows, use the elevated style only when absolutely necessary, such as when the button requires visual separation from a visually prominent background.

![Elevated button on a scrim background.](https://lh3.googleusercontent.com/XxEzZMGTPp7KanHPmKPIYEmSOyh4Z0r7kuWGD4h6M565qjaCOrFmAiSr2M7uWv8pybArZR3ARBTS6VNlI07BgjWXSdd7ClM-h00jEu5b15pr=s1352)

*Elevated buttons provide separation from a visually prominent background*

> 图像说明：Elevated button on a scrim background.

Buttons at higher elevations typically have more emphasis in a design, and should be used sparingly. For high emphasis, consider the filled style instead.

![Elevated button in a shopping experience.](https://lh3.googleusercontent.com/KWbt5NEuYgSPyGcdTAb-rSoBf5OnWWkPJW5_DZZnzuKHHyR6dm_39XOMNi3W6ALYDoNywYI6jwBSnXyec3TmYikwDGUxdjlL300UEVtGm9c=s1352)

*Higher elevation increases the emphasis of a button*

> 图像说明：Elevated button in a shopping experience.

### Filled style

The **filled** button style has the most visual impact after the FAB, and should be used for important, final actions that complete a flow, like **Save**, **Join now**, or **Confirm**.

![Filled button reading “Make payment.”](https://lh3.googleusercontent.com/i9vDCfuUQKskeLhBAUTzhjGbJbSoxATEfP2FWIltowOz4IO4Hlh23SO4YHePsZgp4_FDILiVe2ohLScha5wcheovs7UgDuyQyKl4s1F6ZHA=s1352)

*Filled buttons have high visual impact when used for important actions*

> 图像说明：Filled button reading “Make payment.”

Since they have such strong emphasis, the filled style should be used sparingly, ideally for only one action on a page.

In some cases, filled buttons can use tertiary colors.

![Filled “pause” button in a music app.](https://lh3.googleusercontent.com/ef-xFFG6kqpchSz5cq_ZWhYgtfVCFX25rDmtphKSn9tbzgpaBv2bqw9N9PZ0hFzP_P557rMJ1tfhRfqPO-ERdHEZewo0FVJRWWr-SboHuBOp=s1352)

*Filled buttons can be responsive to the layout grid and help emphasize main actions*

> 图像说明：Filled “pause” button in a music app.

### Tonal style

The **tonal** button style is useful in contexts where a lower-priority button requires slightly more emphasis than an outline would give, such as **Next** in an onboarding flow. Tonal buttons use the secondary color mapping.

![Shopping app with 2 tonal buttons.](https://lh3.googleusercontent.com/t0n4eaC-V29QuPOmQyH8DJYDiMahpYbViRaogNWxpQN2Tx6iiVhuKTRtjmWC3d5wT9ZOReoP-Br5S6OKmz-ryOvLnRBtYkyPP0daI30VcTHlVg=s1352)

*The tonal style has less emphasis than filled or emphasis*

> 图像说明：Shopping app with 2 tonal buttons.

### Outlined style

The **outlined** style is ideal for medium-emphasis buttons which contain actions that are important, but aren’t the primary action in a product.

Outlined buttons pair well with filled buttons to indicate alternative, secondary actions.

![Outlined buttons for less important actions, including a back button and a button that reads “Next movie.”](https://lh3.googleusercontent.com/KBW47bMNHI0eIWz-yXuhuqsSdVtXgOsJSGUw8QUL9Rizblotmoh0xEh8pbaZPaBUc6n4-xAY96rdAeJfFm_Z9EXMeltpySFmd8qdbNRB4YJp=s1352)

*Outlined buttons contain less important supporting actions*

> 图像说明：Outlined buttons for less important actions, including a back button and a button that reads “Next movie.”

Outlined buttons display a stroke around the button container, and have no fill by default. 
They should be placed on simple backgrounds, not visually prominent backgrounds such as images or videos.

![Outlined button for “add to cart” in shopping app.](https://lh3.googleusercontent.com/4w18lAHSqDOyVpMnDe66CYFQP_A_BC07MoW-97NpG3-BNW5MCsSg9YUPJXd-Gcsa6WLkdNFOPBFd7ZwVbFOP7gdQWL0n22tQDU-3_HWHiWo=s1352)

*Outlined buttons display a stroke around the button container*

> 图像说明：Outlined button for “add to cart” in shopping app.

![Outlined button labeled Add to calendar on a pink/purple background.](https://lh3.googleusercontent.com/RultxfvyKz3uBe2WvYl7RCRns8BSThIh8bC1hW0bZyk5V_q3XvnId9kCGcrUC26rEdd5HUbHqc6fuNmix8f2uPQ-r40rsVIYntyxdiMlPA-E=s1004)

*Outlined buttons can be used on backgrounds with a color gradient*

> 图像说明：Outlined button labeled Add to calendar on a pink/purple background.

![2 photos, each with an outlined button with a custom fill.](https://lh3.googleusercontent.com/_9aq1geRutoqO1jYzo-9VfhW8kMaVbQhjqQH1gQBl0FCs0RWlM499McwWQrav0i-wRBs9gAYqj4QhE7oPU0fq7p-Ozj2efd9OkLlFDU8spQ=s1004)

*Use caution when placing outlined buttons on top of images. Customizing the button to have a contrasting container fill can help ensure legibility of label text. Or, use a filled button instead.*

> 图像说明：2 photos, each with an outlined button with a custom fill.

### Text style

The text button style should be used for the lowest priority actions, especially when presenting multiple options.

They should be placed on simple backgrounds, not visually prominent backgrounds such as images or videos. The container isn’t visible until someone interacts with the button.

Don’t underline the text button. Use hyperlinked body text instead to emphasize links. [More on hyperlinks](/m3/pages/typography/applying-type#24856f70-f759-45df-a06c-92018f286083)

![Example calendar screen with 2 text buttons and 1 split button.](https://lh3.googleusercontent.com/o-Swbqu9mnKS3tUn0JQh6uEz00rLyxPeqPvR2keVs03akTeattnc19L1KhEbbsWg6FgDXw81XlrW23jjzUALvTaBmpjyLctZWg8LxqDq9GWJ=s1352)

*Use text buttons for the lowest priority actions*

> 图像说明：Example calendar screen with 2 text buttons and 1 split button.

Text buttons are often placed within components such as cards, dialogs, and snackbars. Since text buttons don’t have a visible container in their default state, they don’t distract from nearby content.

However, since there’s no container, the label text color must always be recognizable from non-button text and elements.

![Text button labeled “Retry” in a snackbar.](https://lh3.googleusercontent.com/ZKHlYq6AYu9yaHvCH9IeZUw1yaUkcj2CIQWo_OMcH4QOkOGjaFyAcgiqmK3t3vTygSxIW20c6LhndtFkiZPtmixBSOt05Gd4BkKGViNL6anF=s656)

*Text button in a snackbar*

> 图像说明：Text button labeled “Retry” in a snackbar.

![Text button labeled “View album” on an album cover background.](https://lh3.googleusercontent.com/bsDhJjvAUjVUbkeADgJFiuXk4E_eWAXNsQmK-EukmZxoexUGT6oHea1epeSB3cYluQhYxkY62yl-n0FZfBHGlqHewu2DiHQoGP-WBO2pO2oj7w=s656)

*Text button against an image background*

> 图像说明：Text button labeled “View album” on an album cover background.

In cards, text buttons help maintain an emphasis on card content.

![Text button labeled “Learn more” in an information card about sourdough bread.](https://lh3.googleusercontent.com/ZLB9ki8nck7r7u_2M1iTnxf9iewlZRupr7IV9rHV7ZY1YeXBrmYxgqsoQXwPNI23m3MVAOfwNfPfhyWAGG0INISDOzjNw_2QjXULNzlucmdihA=s1352)

*Text button in a card*

> 图像说明：Text button labeled “Learn more” in an information card about sourdough bread.

Dialogs use text buttons because the absence of a container helps unify the action with the dialog text.

Align text buttons to the trailing edge of dialogs, on the right for left-to-right languages and on the left for right-to-left languages.

![Modal dialog with the title “Subscribe to our newsletter?” and trailing buttons “Cancel” and “Subscribe”.](https://lh3.googleusercontent.com/IpS4UHZMlcWet2FB6C_HUdKh1icoNVaSFyFB33Z-oejS3pRTGj118ttUp_oh9YX8iOfiVGEVgP8QMJ4yCwu0h7Ebmo27RCb9F-hm3qOofaUG=s1352)

*Text buttons in a dialog*

> 图像说明：Modal dialog with the title “Subscribe to our newsletter?” and trailing buttons “Cancel” and “Subscribe”.

## Adaptive design

### Resizing

When scaling layouts for large screen devices, buttons can adapt their visual presentation, size, alignment, and arrangement to fit different contexts and user needs.

Choose the best button position based on screen size.

![Flights app in compact screen with buttons below flight information.](https://lh3.googleusercontent.com/tHN2U1zky47VAN2ZWBs2c_uNmBaQcGOclaEfCK7L4ExDaypR-i-Oq_7SxAl9XkcvwGfQf9UCZVRwFpjbXynNMpBEloD0N_Z-BMQDMHX4Hhs=s1352)

*Filled buttons are end-aligned below flight information in a compact window*

> 图像说明：Flights app in compact screen with buttons below flight information.

![Flights app in large screen with buttons to the left of flight information.](https://lh3.googleusercontent.com/l13mTf9lbjI7h0ImB7XupOTMMIrNMRCcuLriw69_a1tGkb8qPLxFo8U5UPjPRCsZdjWm9d86Me14ipsU-lDCWYdVqud-lCCnHXI08i7UyTQ=s2048)

*Filled buttons are start-aligned beside flight information in a large window*

> 图像说明：Flights app in large screen with buttons to the left of flight information.

The icon and label text in a button stay centered and grouped as the button's width changes.

![2 buttons with horizontally centered text labels.](https://lh3.googleusercontent.com/avm2-V65tb0KvIenv7GkmPk8xp8UpxeUJuC8H2agnIIrcmGnqt8ztLpjbmzfwBER_0zn-q8IMI4SaZwG7M8KHAhhgddHNnCIaJ9AdpBovH-x=s656)

*Keep the icon and label text grouped and centered*

> 图像说明：2 buttons with horizontally centered text labels.

![1 button with centered text label, 1 button with icon and label aligned to opposite edges.](https://lh3.googleusercontent.com/TgTksy4Z62vbapWmP1-VEKTIQndX0xrgw_DxNu93djEwe9pG2S8KzenZrJMg3z8-_4MdvK8DEOD4w1J9LgoHWoGm6MoLcpA8hzTkuikkfA786g=s656)

*Don't ungroup the icon and label text or let them anchor to opposite sides of the button*

> 图像说明：1 button with centered text label, 1 button with icon and label aligned to opposite edges.

Buttons can be customized to change size and scaling behavior across different breakpoints.

To avoid creating very long buttons in large windows, constrain button width or place buttons beside other elements.

![Button width is over-stretched with screen width.](https://lh3.googleusercontent.com/nvuHWXA0bvzlHAbn0JZDqCctPnD3n2TMtDExErREAiLezNztJroHlDE2HFk7fv0a3LWvOWAPoI8xAtgQA7boDut50Y19Xm-w4uFsWKSKFuI-5A=s2704)

*Don’t allow the button to stretch in a way that creates long, flat buttons with very little content inside*

> 图像说明：Button width is over-stretched with screen width.

### Presentation

The size and placement of buttons can change as parent containers, such as cards, adapt for larger screens.

Keep items, including buttons, in the same order between large and small screens to provide a consistent experience for screen readers and keyboard navigation.

![2 buttons scaling to accommodate different device sizes.](https://lh3.googleusercontent.com/kRtg9tUBFPt28Xw5YExXgI7B6ny7p265H48Dgf6-sSmZPO6zYfL4mt_pSJ_cGM14C1xHapr7NFip7SwOPLSLoP07P0LZWuKpABa8QRIfMvItLQ=s1352)

*Buttons can move in the layout, but elements should remain in the same order*

> 图像说明：2 buttons scaling to accommodate different device sizes.

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/buttons/accessibility -->

## Use cases

People should be able to do the following with assistive technology:

- Use a button to perform an action
- Navigate to and activate a button

## Interaction & style

### Color contrast

Enabled buttons need a 3:1 contrast ratio with the background to meet accessibility best practices.

This is measured from the container for elevated, filled, and tonal button styles, and the label text for outlined and text button styles.

![Diagram of color contrast ratios for buttons.](https://lh3.googleusercontent.com/kesejMRhpoPfQexyNQO_EiwFsk3c5D10Btc--PHegd-47SW4rtOFlVt_GnpQ8IwJoHDP4dexSTC5OOBrp1PgHcd2FDofgM-seoJeWjX4qS7EBg=s1352)

*Higher contrast helps differentiate elements*

> 图像说明：Diagram of color contrast ratios for buttons.

### 200% text size

Avoid excessive text wrapping or truncation by choosing concise strings.

On Android, button labels should be kept concise enough to fit within two lines after the text size is increased to 200%. If a button label exceeds this limit and gets truncated, provide an alternative way to access the full content in a single tap.

![200% text size on a mobile screen. The overly long button text wraps to a second line: “Download playlist for offline access”.](https://lh3.googleusercontent.com/OEXRIqv8XwNHJ_7l1B8FJAqUYTOlCyaXxXT0m_w6_lnDk75qa-uX4sGgFfHv5LkBfyAM8NzRqYjOStCR9TvJ6C8mZEXbDkNfbku0TMdRyjiz=s1352)

*Avoid excessive text wrapping or truncation by choosing concise strings*

> 图像说明：200% text size on a mobile screen. The overly long button text wraps to a second line: “Download playlist for offline access”.

### Rapid clicks

On the web, you can use a modified motion curve to avoid resonant effects from overlapping animations. This provides a smoother experience for interactions where you anticipate multiple clicks or taps in succession.

[▶ 观看视频：Use the modified motion curve if rapid click or pointer interactions are expected](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmmm15x7t-GM3_Buttons_Accesibility%2004%20-%20v02.mp4?alt=media)

> 图像说明：A media player where the “next track” button is clicked rapidly, and is transformed with a smooth motion effect.

## Keyboard navigation

| Keys | Actions |
| --- | --- |
| Tab | Navigate to a button |
| Space or Enter | Activate a button |

## Labeling elements

The accessibility label for a button should match the visible label text on the button such as **Done**, **Send**, or **Reply**.

It can contain extra contextual information if necessary.

![Accessibility tags for a text-only button.](https://lh3.googleusercontent.com/dhtb0lwtinG5pt5RC74yKUKJdIO6C7pGvssgtUkyWdQzZlDAG_gkHFDZzHmyq9dJdhBD_EoWdFmIMQgi_G6POXR1JyNt7ukZSnkvee1zn20=s1352)

> 图像说明：Accessibility tags for a text-only button.
