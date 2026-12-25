# Icon buttons

> 来源：https://m3.material.io/components/icon-buttons ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-07-17T07:05:03.790Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/icon-buttons/overview -->

- Icon buttons must use a system icon with a clear meaning
- Two variants: default and toggle
- Many configurations: Color, size, width, and shape
- On web, display a tooltip describing the action while hovering
- In toggle buttons, use the outlined style of an icon for the unselected state, and the filled style for the selected state

![5 kinds of outline buttons.](https://lh3.googleusercontent.com/X5649OcrP8FCZkSTkjh2TbADxFB2QV_jxxS5uIo7pqVAPw7IU7bGbbhsHRJosI-bd_VmRGkh2yrEmMtmVSuZr_cUw3l5zd31k7Vbuu0zcFwx=s2048)

*Standard, filled unselected, filled selected, filled tonal, and outlined icon buttons*

> 图像说明：5 kinds of outline buttons.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Android / MDC | Android Views (MDC-Android): Expressive | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/Button.md#icon-button) |
| Android / MDC | Android Views (MDC-Android) | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/Button.md#icon-button) |
| Jetpack Compose | Jetpack Compose | Available | [打开](https://developer.android.com/develop/ui/compose/components/icon-button) |
| LIT_IMPLEMENTATION | Web: Expressive | Unavailable | — |
| Jetpack Compose | Jetpack Compose: Expressive | Available | [打开](https://developer.android.com/reference/kotlin/androidx/compose/material3/package-summary#IconButton(kotlin.Function0,androidx.compose.ui.Modifier,kotlin.Boolean,androidx.compose.material3.IconButtonColors,androidx.compose.foundation.interaction.MutableInteractionSource,androidx.compose.ui.graphics.Shape,kotlin.Function0)) |
| LIT_IMPLEMENTATION | Web | Available | [打开](https://github.com/material-components/material-web/blob/main/docs/components/icon-button.md) |
| Flutter | Flutter | Available | [打开](https://api.flutter.dev/flutter/material/IconButton-class.html) |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |

## M3 Expressive update

**May 2025**

Icon buttons now have a wider variety of shapes and sizes, changing shape when selected. When placed in button groups, icon buttons interact with each other when pressed. [More on M3 Expressive](https://m3.material.io/blog/building-with-m3-expressive)

Variants and naming:

- Default and toggle (selection)
- Color styles are now configurations. (filled, tonal, outlined, standard)

Shapes:

- Round and square options
- Shape morphs when pressed
- Shape morphs when selected

Sizes:

- Extra small
- Small (default)
- Medium
- Large
- Extra large

Widths:

- Narrow
- Default
- Wide

![Icon buttons can vary in size, shape, and width.](https://lh3.googleusercontent.com/trSmqE-9vGr2vWc9siENHjG3612ZVYWIDpzFweRg_w2L2nGu-N2wdlpYazQQmYaxXAwljmPMUbjR2lzj8PPVAeVciNKC1D9CHnrrDgtM1LOv=s1352)

*Five sizes Two shapes Three widths*

> 图像说明：Icon buttons can vary in size, shape, and width.

## Differences from M2

- **Color:** New color mappings and compatibility with dynamic color
- **Variants and naming:** Icon buttons were called toggle buttons. There are now two variants of icon buttons: default and toggle.

![Icon buttons were known as toggle buttons in M2.](https://lh3.googleusercontent.com/kHHEG7qTk-K1RhI9tROjdJlu-VevJV7zxTQrofhNMBw55T22QCAXFic5MJmhmUZtrQvMgsL-XDGvNM15AHYwwZukMlhCRYCHbcnQ52fzPI8FYw=s1352)

*Default icon buttons Toggle icon buttons*

> 图像说明：Icon buttons were known as toggle buttons in M2.

## Specs

<!-- canonical tab URL: https://m3.material.io/components/icon-buttons/specs -->

## Variants

![Side by side view of default and toggle icon buttons.](https://lh3.googleusercontent.com/eJRJf0S1ywGr8CdhzgukcRgQpKxbZOCEZ12g2HeJrldunvEVBgg_65CzvyHntvAMJWJYApy-BpompKTbjsHQl2sd6YGjoQriSC1O9nfooyw=s2048)

*Default icon button Toggle icon button*

> 图像说明：Side by side view of default and toggle icon buttons.

| Variant | M3 | M3 Expressive |
| --- | --- | --- |
| Default | Available | Available |
| Toggle (selection) | Available | Available |

## Configurations

![Side by side view of size, shape, color, and width variations.](https://lh3.googleusercontent.com/8uQEXQa18WJuSmuK5CLloUJ69m6TGCdj5C9FBDFAETglM5PWdtNDxW62KriOfOjurHZ9ThRY_yfM_pfRVEsYl-R5oeob6wY3nFADhcFPF5hk=s2048)

*Five sizes Two shapes Four color styles Three widths*

> 图像说明：Side by side view of size, shape, color, and width variations.

| Category | Options | M3 | M3 Expressive |
| --- | --- | --- | --- |
| Size | Small (default) | Available | Available |
| Size | XS, M, L, XL | -- | Available |
| Shape | Round (default) | Available | Available |
| Shape | Square | -- | Available |
| Color | Filled (default), tonal, outlined, standard | Available | Available |
| Width | Default | Available | Available |
| Width | Narrow, wide | -- | Available |

## Tokens & specs

Icon button token sets are organized by common tokens, color, and size. Select the token set from the table’s menu. [Learn about design tokens](/m3/pages/design-tokens/overview/)

_Interactive component token table (Icon button, Icon button - Color - Filled, Icon button - Color - Tonal, Icon button - Color - Outlined, Icon button - Color - Standard, Icon button - Size - Xsmall, Icon button - Size - Small, Icon button - Size - Medium, Icon button - Size - Large, Icon button - Size - Xlarge) archived as `raw/source/dsdb/TOKEN_TABLE.0fe2282006ae098b.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Anatomy

![Diagram indicating anatomy of filled icon button.](https://lh3.googleusercontent.com/awRYSAQ6XdaVBsLtLmUSRj56cqySERCiE8qj36eLHxsk8YXYMMkaU_tkx606qnJKv41RtQKLV9uSyAwkVXOmY4iJBuioKS30Lg9UvZEVFpW41w=s2048)

*Icon Container*

> 图像说明：Diagram indicating anatomy of filled icon button.

## Color

Color values are implemented through design tokens. For designers, this means working with color values that correspond with tokens; in implementation, a color value will be a token that references a value.

There are four built-in color styles: filled, tonal, outlined, and standard. Default and toggle buttons use different color roles per style.

> Note: star Note: These color roles were chosen to create design coherence and familiarity. Other color roles can be used as long as the container and text have a 3:1 contrast ratio. For example, tertiary and on tertiary.

![Color roles of default and toggle buttons in 4 visual styles.](https://lh3.googleusercontent.com/_CWKvmXvNaFk4LwtZcFhYyOOgq-OJEnRgXVifhpYTwewAHQXGsA8SAcHgpi4_BO2o6CIT-ERoIMpSI41hwGU2dvTE3OoJql9XZ_WQ6mxoPrK=s2048)

*A: Filled, B: Tonal, C: Outlined, D: Standard Default Toggle, unselected Toggle, selected*

> 图像说明：Color roles of default and toggle buttons in 4 visual styles.

| | 1. Default | 2. Toggle, unselected | 3. Toggle, selected |
| --- | --- | --- | --- |
| Filled container Filled icon | Primary On primary | Surface container On surface variant | Primary On primary |
| Tonal container Tonal icon | Secondary container On secondary container | Secondary container On secondary container | Secondary On secondary |
| Outlined container Outlined icon | Outline variant (outline) On surface variant | Outline variant (outline) On surface variant | Inverse surface Inverse on surface |
| Standard icon | On surface variant | On surface variant | Primary |

## States

States are visual representations used to communicate the status of a component or interactive element. State layers slightly change button color. Disabled states have different base colors. [View tokens for details](/m3/pages/design-tokens/overview)

### Filled button states

#### Default

![5 states of filled icon button.](https://lh3.googleusercontent.com/f_CiuCyosU5CvebQEKN5zF51JfbHKIee5oqSFrP2od51IfqDJ3SLx35_e9J-heZw83g2JpUqslKhGoeMeZfW-wcc0zeBqKRkbVzZ7249PjU=s2048)

*Enabled Disabled (10% state layer) Hovered (8% state layer) Focused (10% state layer) Pressed (10% state layer)*

> 图像说明：5 states of filled icon button.

#### Toggle

![5 states of filled toggle icon button.](https://lh3.googleusercontent.com/Sv4DWzeNFz0bHgKddC2o6jcm4_Mg65zw0e9QF5y_PHOChQFHOkMGw_c05fE1srSoY50_RoTis4N2-bKguC9xAl8oGJaDeQGTOWWXI7SehwOD=s2048)

*A: Unselected. B: Selected Enabled Disabled (10% state layer) Hovered (8% state layer) Focused (10% state layer) Pressed (10% state layer)*

> 图像说明：5 states of filled toggle icon button.

### Tonal button states

#### Default

![5 states of tonal icon button.](https://lh3.googleusercontent.com/tgEuyiPL-Ux4Egj4kNTjvchlPIoplTaK_XukYj-4rC8T0MY8-7lsHzNq6wVpithFm43UqjQC-Ymy9Ek9CRxqm6805RePIN3eVccZY_92YFf8SA=s2048)

*Enabled Disabled (10% state layer) Hovered (8% state layer) Focused (10% state layer) Pressed (10% state layer)*

> 图像说明：5 states of tonal icon button.

#### Toggle

![5 states of tonal toggle icon button.](https://lh3.googleusercontent.com/3K-szMHugOwyybK3LjFoitWWxa6kcW8TKvzoBTvLDYFKK2hePutHe3uPnaZlY9-87q4g-CJ_cNUXZJF4SaZs44JyIk2K5RtADtMViVDZn-M=s2048)

*A: Unselected. B: Selected Enabled Disabled (10% state layer) Hovered (8% state layer) Focused (10% state layer) Pressed (10% state layer)*

> 图像说明：5 states of tonal toggle icon button.

### Outlined button states

#### Default

![5 states of outlined icon button.](https://lh3.googleusercontent.com/yinTmVHDt3kOx1KIpfsX9V_-EkqnaUvj7hBjMWu90VQ3MgbEsjFJFPlV_-i4k9ACyP1Vt4uJMABCGejEbVBWDjKzhfkR9vpVrLhYJHB01srG=s2048)

*Enabled Disabled (10% state layer) Hovered (8% state layer) Focused (10% state layer) Pressed (10% state layer)*

> 图像说明：5 states of outlined icon button.

#### Toggle

![5 states of outlined toggle icon button.](https://lh3.googleusercontent.com/BcxmjH6ecztV2npud8AveNazSZr__0H66nlq-j3xggQLcQvKLxLCXDbyXs13fVtB-A3l_zU1wq8aY84brugu8Mrtr2L_PRvoJBtDUAWT0-1H8w=s2048)

*A: Unselected. B: Selected Enabled Disabled (10% state layer) Hovered (8% state layer) Focused (10% state layer) Pressed (10% state layer)*

> 图像说明：5 states of outlined toggle icon button.

### Standard icon button states

The standard icon button’s container is invisible at rest, but visible when the state layer is applied.

#### Default

![5 states of standard icon button.](https://lh3.googleusercontent.com/dwZOlhE1Y0s7U-eyHTYVA9aLYhUf9oSQBoay9bRBmlE-yPvG59Cu80jkcB3VNU6876dcNy34dIYjt_OCu5vwgkNcpiB104tJ89iIK72pYSk=s2048)

*Enabled Disabled (10% state layer) Hovered (8% state layer) Focused (10% state layer) Pressed (10% state layer)*

> 图像说明：5 states of standard icon button.

#### Toggle

![5 states of standard toggle icon button.](https://lh3.googleusercontent.com/Saes8VH33LRUx0xEd2BgfqFb39GzpjdT-z4HRzdjv3hST24J--BeF4JV_r0do5wk4jbPBb-AsSLMeWqIp9y8y8W8Jfa5zAJeK2WrBKNp4UE=s2048)

*A: Unselected. B: Selected Enabled Disabled (10% state layer) Hovered (8% state layer) Focused (10% state layer) Pressed (10% state layer)*

> 图像说明：5 states of standard toggle icon button.

## Shape morph

### Pressed state

While pressed, icon buttons can morph to become more square.

Both round and square icon buttons should have the same pressed shape radius.
The corner radius value differs for each button size. [See full icon button corner measurements](/m3/pages/icon-buttons/specs#b3df1f02-d313-44e9-9542-37f7e0e24dc7)

![Shape changes for round and square icon buttons in 3 states.](https://lh3.googleusercontent.com/R4g7sI29Fu5i_IbuatO_g8K3lOfiXc5bWqBhR3s_5fhlg_yRXIbj6n26wEoi5SKZBszsh2CYiN6iioN9se4O1tXedkR6Lb5ANXj5oc45ZY0RQA=s1352)

*A. Round, B. Square Enabled Hovered Pressed*

> 图像说明：Shape changes for round and square icon buttons in 3 states.

### When selected

In addition to changing shape when pressed, toggle icon buttons also change the resting shape from round (unselected) to square (selected) by default.
If the resting shape is square, the selected shape should be round.

![Shape changes for round and square toggle icon buttons in 3 states.](https://lh3.googleusercontent.com/BnUdAgpdenC-evMYsprXRd489dyTMpWrSuPeQgbXSYXyJipJESFG-v4OLvX9K0aWOHkWjS7-k7qXXmQjGaDhSW4a4CoPGZ6-1RcxxeL5cgY=s1352)

*A. Round, B. Square Enabled Hovered Pressed Selected*

> 图像说明：Shape changes for round and square toggle icon buttons in 3 states.

## Measurements

![Diagram of 5 sizes of icon buttons in 4 widths.](https://lh3.googleusercontent.com/_jjXoUxycgTulKAlvK7SJG4QJ6ok6z-OJVsuMM4Q79_6fBauVYYA_TBTzTFzKa3-HvqYbWV9SR13zv35HwMK-BFmV8oFF6evAThLTcUCvA8=s2048)

*A. Extra small B. Small C. Medium D. Large E. Extra large Icon size Default width size Narrow width size Wide width size*

> 图像说明：Diagram of 5 sizes of icon buttons in 4 widths.

### Target sizes

Extra small and small icon buttons must have a target size of 48x48dp or larger to be accessible.

![Diagram of target sizes.](https://lh3.googleusercontent.com/elGowRNNI3axprldZYy7RbpofXNr_DB-TAdJep-DZ_sRF0WCCACN-pxCEBBeF6_5FJADjm_fVuRgRNNGdsvbAXi7Msuc6MjYF0pnW5rVzfmN3Q=s1352)

*A. Extra small icon button size B. Small icon button size Narrow width Default width Wide width*

> 图像说明：Diagram of target sizes.

### Button corner radius

![Diagram of icon button corner radius.](https://lh3.googleusercontent.com/qbTMBYNLCAPi3CIr8hTDFwdc0GclxQmGaA67KohT7UMz509-iBAlMzevRQwXVvthTGyaA_7lA4DR060wRA3zc6dp2ztd7-WdJpUolTX3F1U=s2048)

> 图像说明：Diagram of icon button corner radius.

| | XS | S | M | L | XL |
| --- | --- | --- | --- | --- | --- |
| A. Round button | Full | Full | Full | Full | Full |
| B. Square button | 12dp | 12dp | 16dp | 28dp | 28dp |
| C. Pressed state | 8dp | 8dp | 12dp | 16dp | 16dp |

## Baseline tokens

Use the table's menu to select a token set. Filled, tonal, and outlined icon button tokens are now deprecated in favor of the new token sets. All other tokens are still available in the module at the top of the page.

_Interactive component token table ([Deprecated] Icon button - Filled, [Deprecated] Icon button - Tonal, [Deprecated] Icon button - Outlined) archived as `raw/source/dsdb/TOKEN_TABLE.0fe2282006ae098b.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/icon-buttons/guidelines -->

[▶ 观看视频：Icon buttons can be a wide variety of sizes, shapes, and colors. When placed in a button group, adjacent icon buttons respond to one another when pressed.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm34mdbc5-icon-buttons-A_2.mp4?alt=media)

> 图像说明：Illustrative example of icon buttons in a variety of sizes and shapes.

## Usage

Use icon buttons to display common actions. There are two variants: **default** and **toggle**.

- Default icon buttons can open other elements, such as a menu or search.
- Toggle icon buttons can represent binary actions that can be toggled on and off, such as **favorite** or **bookmark**.

Icon buttons can be placed directly on the background or in most container components, such as cards, app bars, and toolbars.

Multiple icon buttons can be placed in a standard button group to add interaction and motion between the buttons when pressed. [More about standard button groups](/m3/pages/button-groups/overview)

![Icon buttons in a toolbar.](https://lh3.googleusercontent.com/OmlO_MHsQXFEPI2IjN3VbuPyvOvrxoVwJ8ghmU7hdiLHVeiiySKxUuY05nEilCXpjB561zwiQOHcpqpYR8xKiQEIkTvk0pf8auu0kUzVI4-3=s1352)

*Icon buttons can be used within other components, such as in a toolbar or card*

> 图像说明：Icon buttons in a toolbar.

### Color

There are four icon button color styles, in order of emphasis:

1. Filled
2. Tonal
3. Outlined
4. Standard

For the highest emphasis, use the filled style. For the lowest emphasis, use standard.

![Diagram of default and toggle icon buttons in 4 color styles.](https://lh3.googleusercontent.com/zX0RmAg_m2LHij-KQp9s644fx6zWH5Vq47EOpwR4OcSeSxQE4MnZPtq4RtAJj0pKfTLaOsRCrEEAocb7CO7cEEdy4M0jI9TpzsmkCW96us9N=s1352)

*The default (left) and toggle (right) icon buttons are available in all four color styles*

> 图像说明：Diagram of default and toggle icon buttons in 4 color styles.

Use a filled, tonal, or outlined icon button when the button needs more visual separation from the background.
Choose the right style and emphasis for the situation.

![‘Heart” icon on a background about a cooking show.](https://lh3.googleusercontent.com/3BUotUp9vm4IrQe7lEynpeHGLtGSAhowV7W7Y19rASWBi-ARisUcNB_E_Hr8qUU8AErc1Wr7Pspv5ihqZum67JX9kYhBvmMRlsQaFkXv8Es=s656)

*Use icons with a background to make them easy to see on any surface*

> 图像说明：‘Heart” icon on a background about a cooking show.

![Text button and icon button in an app together.](https://lh3.googleusercontent.com/yQfNxA-IvVnHl3hmi9yEZqur7FkWI4oMejTqTLzgDZJYbMRmUlyGBrEjtwJceSM-GGdTPtaofWpd8gb6iySY6FNbCJmgN5FvgcfFOugEzmnE=s656)

*When mixing button variants, use color styles to make the primary action clear*

> 图像说明：Text button and icon button in an app together.

Use the **filled** style for visual impact and key actions that require high emphasis.
Avoid overusing the filled style on a screen. Use them sparingly.

[▶ 观看视频：Use filled icon buttons for high emphasis actions, such as downloading or deleting](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm34mf3vo-icon-buttons-B_1.mp4?alt=media)

> 图像说明：Cards that swipe to reveal buttons with actions.

Use the **tonal** style as a middle ground between filled and outlined icon buttons. It’s useful for secondary actions paired with a high emphasis action.
For example, use the tonal style for actions like **Raise hand** in a video meeting. When selected, its visual emphasis is greater than the outlined menu button, but less than the filled **End call** button.

![Icons found on the bottom of a telephone screen, including a “hang up” icon with a bright red tone.](https://lh3.googleusercontent.com/cKsqInrNojJ2Oqlocdf4HcFIuLRtdoJkMVWrcPQyOxKU4aLIjxgMGX3YvQE0Lz2UdVWjzyxK3BVuO1WnWJAi-CufvkmfpZfVo_0pnUP6JyYv-w=s1352)

*Leverage the different color styles to establish emphasis and direct people to important actions*

> 图像说明：Icons found on the bottom of a telephone screen, including a “hang up” icon with a bright red tone.

Use the **outlined** style for medium-emphasis buttons. It’s useful when the button isn’t the main focus of the interaction, such as browsing through sets of cards.
Use the **standard** style for low-emphasis buttons, or when placing buttons on a colorful surface.

![Left and right arrow outlined icon buttons indicating that more cards are available to browse.](https://lh3.googleusercontent.com/tnzBqjkED5lHOXEHsk43wFkJbNrnyt8PFpKvI-qzYMvnp_WiBeT1gi_sRAsMRwvprACFC2sc_-2mzXbKMVoJEKtIqL01K-hg_FPJaufZDk2d=s1352)

*Outlined buttons indicate that more content is available without grabbing attention*

> 图像说明：Left and right arrow outlined icon buttons indicating that more cards are available to browse.

### Size & width

Icon buttons are available in five different sizes:

- Extra small - 32dp
- Small - 40dp (default)
- Medium - 56dp
- Large - 96dp
- Extra large - 136dp

And three widths:

- Default
- Narrow
- Wide

Use size and width to provide emphasis and visual hierarchy in a page with multiple buttons. The main action should be the most visually prominent, whether through color or size, like starting and stopping a timer or playing and pausing a song.

![Variety of buttons in a timer app.](https://lh3.googleusercontent.com/LoI0XCOWn_7bS01M3hf9LXcHdAKE5B_fYorc1hJxwg8n3ZYeJbxXCX_INPyfQWXfNL9lS97AX0OAQPM3qSZYmEqM9LqUd66wPOD_S8buVkO-=s1352)

*Use different button colors and sizes to provide visual hierarchy and emphasize primary actions*

> 图像说明：Variety of buttons in a timer app.

Not all icon buttons will need to emphasize a primary and secondary action.

When buttons have a similar importance, they should be the same size.

![Uniform button sizes in a calculator app.](https://lh3.googleusercontent.com/xCB1ezQGhZ8n6LcIlfpkJhTP-cziJEyQRycEmz_Eu8GlnA9CBQiY4Zuf5BZHpCf50WOMBNVbzi8nNt2eyJyiuMgR184equbhVVrP6qI5I10=s1352)

*When everything should have the same emphasis, use icon buttons that are the same size*

> 图像说明：Uniform button sizes in a calculator app.

## Anatomy

![Diagram of anatomy of outlined, standard, and filled icon buttons.](https://lh3.googleusercontent.com/N5LxkhuBOfitFaOPUp47Ohd9Qceioo7tsDoNGeT82lki6mXgh1owz16sWYUJI8bjOQmZwpe0qBxxjA2fwla7nXNo-Ihy8mlwS-lkd5pwrJzv=s2048)

*Icon Container*

> 图像说明：Diagram of anatomy of outlined, standard, and filled icon buttons.

### Icon

Icons visually communicate the button’s action. Their meaning should be clear and unambiguous. [Browse popular icons](https://fonts.google.com/icons)
Default icon buttons should use filled icons.

Toggle buttons should use an outlined icon when unselected, and a filled version of the icon when selected.

![“Heart” icon in a restaurant app.](https://lh3.googleusercontent.com/Mqojuuhob1L93zpMm8M9OXDE1MXQMSpcvbsriW5gCSjSXs7D8c35FeNDEb3SQ8NmJslMHtDrE7f0zS58x3lwZvQhld9dO6134vt0IErtd_zd=s1352)

*Ensure the meaning of the icon is clear, such as a heart indicating Favorite*

> 图像说明：“Heart” icon in a restaurant app.

#### Icon accessibility requirements

For selected toggle buttons, if a filled version of an icon doesn’t exist, increase the icon weight to semibold. If semibold doesn’t provide enough visual change, use bold.

This is to ensure that selection is communicated through at least two properties, rather than just color. This requirement doesn't apply to default non-toggle buttons.

![Selected, semi-bold icon in a text editing app.](https://lh3.googleusercontent.com/WlJwCfuBY1Q541JoSnQlMRnQK77D7bjNnaLrojXxV7WJxGkYJOIwZdwMo0FnRu_qw0HMjfx5hso_QMCL6QHjhGgy0bpZ9JCGSqT3j_Ju33g=s1352)

*Icons without a fill should be semibolded when selected*

> 图像说明：Selected, semi-bold icon in a text editing app.

### Container

The container provides increased contrast and hierarchy in places that need more visual separation from the background or other elements.

![Container separating a video call preview with actions you can take.](https://lh3.googleusercontent.com/9M3kwvU90I1dzr8lRoQBdOA7C-wXfyt5yki70EjXIAZtThzaIkpQcso0Dffbut7u7WuerUEjkn4r9ndap6MTvVqSP4rBFlg7-b9VcAj95LM=s1352)

*The container provides visual separation from the background image*

> 图像说明：Container separating a video call preview with actions you can take.

## Placement

Icon buttons are commonly used in other components, such as app bars and cards.

These buttons should be used for common, easily understandable actions.

Only use a few icon buttons at once.

![App bar with icon buttons.](https://lh3.googleusercontent.com/CGIvhfEtBWTK4BeD6aGyk9c-e7BnMLXhkv00ltiHf-xBfMEMexf9WVePPFZNYL_FBe3YUpr-9nwS6xXl1Al-rv3jLR2mJ1bhjjHDTPehHG3UqA=s1352)

*App bars often contain icon buttons*

> 图像说明：App bar with icon buttons.

In dense layouts, group popular actions by placing many icon buttons next to each other in components like a toolbar or button group.

These components draw attention or add interaction between buttons.

![Toolbar with icon buttons and FAB.](https://lh3.googleusercontent.com/W_ZjOaOlGDjv7D4texOKgTkQTdSP_WXtbcZHuxJ7zWvNixv8STNbuInjhTBaIcwipRvWx4U_lhuHEDOnN2z2iATzKAKrw3MjO5apq7d-7wgNYw=s1352)

*A toolbar is a collection of icon buttons and other components*

> 图像说明：Toolbar with icon buttons and FAB.

## Behavior

### Hover

On hover, the icon button displays a tooltip describing its action, rather than the name of the icon itself.

[▶ 观看视频：The tooltip label text should be clear and concise](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm8q92iv1-Gm3_Expressive_Icon_buttons_guidelines_18_IA_v02.mp4?alt=media)

> 图像说明：The text Add to favorites appears as a tooltip when the curser is placed on a heart shaped icon.

### Selection

Toggle icon buttons allow a single choice to be selected or deselected, such as adding or removing something from favorites. 
When placed in a button group, icon buttons change shape to help the selected button stand out.
[More on button groups](/m3/pages/button-groups/overview)

[▶ 观看视频：Use toggle icon buttons when the icon can be selected](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm34mfwtu-icon-buttons-D-2.mp4?alt=media)

> 图像说明：A star-shaped toggle icon button to add or remove a song from favorites.

[▶ 观看视频：Don’t use toggle icon buttons for actions that don’t have a selected state, such as an icon button for an overflow menu](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm34mg1cq-icon-buttons-E-2.mp4?alt=media)

> 图像说明：A toggle icon button to open an overflow menu.

The icon should become filled to represent selection.

If a filled version of the icon doesn't exist, use semibold weight instead.

[▶ 观看视频：When making a selection, such as bookmarking or saving a video, the icon transitions from outlined (unselected) to filled (selected)](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0dz2qbs-icon-button-F.mp4?alt=media)

> 图像说明：An outlined-style bookmark icon in an unselected state changing to a filled-style selected state.

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/icon-buttons/accessibility -->

## Use cases

People should be able to do the following using assistive technology:

- Understand meaning of the icon
- Navigate to and activate an icon button
- When applicable, a tooltip should be available to help describe the icon button's purpose

## Interaction & style

Ensure the icon has contrast of at least 3:1 with the surface or background.

![Icon button with correct contrast ratio.](https://lh3.googleusercontent.com/sxEm_qQA7j39jtqbpiH6Lnec5G_ZIJs-b8cWfSYYldZIAEjGTT52yeEfaF8M1HLTZCe0_0zqKfBBPGW9s6i9C0qFg75AEtWXiQmEzv4VVEEozQ=s656)

*Icon buttons should have a 3:1 contrast ratio with the surface or background*

> 图像说明：Icon button with correct contrast ratio.

![Icon button with insufficient contrast ratio.](https://lh3.googleusercontent.com/FqCMh3l6_zJ396vQUK3U2--BcmNuXzVzQHPsd2a9kOXz6CjN4pE_mugSVMkSsZep6dHnnmhA-1_JIycaz0vxATA36JS_voTYg8Fc_zJDH_5f=s656)

*Avoid using colors with contrast below 3:1*

> 图像说明：Icon button with insufficient contrast ratio.

## Keyboard navigation

| Keys | Actions |
| --- | --- |
| Tab | Focus lands on (non-disabled) icon button |
| Space or Enter | Activates the (non-disabled) icon button |

## Labeling elements

The accessibility label for icon buttons describes the action the button is executing, such as **Add to favorites**, **Bookmark**, or **Send message**.

![Icon button label and role.](https://lh3.googleusercontent.com/Veran4xIuwOjaUK-TME0CkyE4D03sjgbC1O1fGyyeie01_pz6s0p7PoibSPSPzTNT7bmFKJy4kG40AnFtMviria4wR7kDBMlNQI6OuqqES8tBQ=s1352)

*The icon button label describes the action, such as Add to favorites for the heart icon*

> 图像说明：Icon button label and role.

## Layout & density

Groups of similar components can be nested together inside a component, or they can stand alone.
The target size of each icon button should be at least 48dp, even when nested.

![Icon buttons with 48dp target sizes.](https://lh3.googleusercontent.com/3ELwfHVe0KLX2C3vSV3odiLAP1reTQZVkCJ3zkOBd150XNQiH9QZzxKj0PmqahbnLKv7CaSQqzOG0K-2e-VrAp2DCOpF3FOc-6tkBaO3jdw=s1352)

*Icon buttons can be used within other components, such as an app bar*

> 图像说明：Icon buttons with 48dp target sizes.

### Avoid applying density by default

Don't apply density to icon buttons by default. This lowers their targets below the required 48x48 CSS pixels minimum size.

Provide density options that allow people to choose a higher density, such as selecting a denser layout or changing the theme. Controls for adjusting density must maintain a target size of at least 48x48 CSS pixels.

## Hover

On web, icon buttons should display a tooltip with an accessibility label.

![“Heart” icon with "Add to favorites" tooltip on hover.](https://lh3.googleusercontent.com/b72MpNPmmJSNvTsx0PfW_PFalZ5HAD8zQpHe1h-9qqbnjIVffBKew_TB29AdDYrIGlkh1Xxs1pMcU0RyypsekIQ80rFl8XPKOvXRM6ibNoU=s1352)

*The tooltip label text should be clear and concise*

> 图像说明：“Heart” icon with "Add to favorites" tooltip on hover.
