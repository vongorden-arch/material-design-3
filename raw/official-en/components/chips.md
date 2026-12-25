# Chips

> 来源：https://m3.material.io/components/chips ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-12-08T06:58:08.043Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/chips/overview -->

- Use chips to allow user input or to filter information
- Two expressive variants: filter and input
- Four baseline variants: filter, input, assist, and suggestion
- Elevation configuration can be used to provide more visual separation

![2 expressive chip variants, filter and input, in 2 UIs.](https://lh3.googleusercontent.com/WzVdJ3CUyu3cpitepWud4_xrhsBAvLAD1lifIgWKEMsuWGKsX6RM0D98Dmupgqx62k-mLRyfkPcSS-PONEBIM-nDyqKSbXpn8CTCevDZlcoQ=s2048)

*Filter and input chips feature updated color and corner radii*

> 图像说明：2 expressive chip variants, filter and input, in 2 UIs.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| LIT_IMPLEMENTATION | Web: Expressive | Unavailable | — |
| Jetpack Compose | Jetpack Compose: Expressive - Elevated filter chip | Available | [打开](https://developer.android.com/reference/kotlin/androidx/compose/material3/ElevatedFilterChip.composable?hl=en#ElevatedFilterChip%28kotlin.Boolean,kotlin.Function0,kotlin.Function0,androidx.compose.material3.ChipShapes,androidx.compose.ui.Modifier,kotlin.Boolean,kotlin.Function0,kotlin.Function0,androidx.compose.material3.SelectableChipColors,androidx.compose.material3.SelectableChipElevation,androidx.compose.foundation.BorderStroke,androidx.compose.foundation.layout.Arrangement.Horizontal,androidx.compose.foundation.layout.PaddingValues,androidx.compose.foundation.interaction.MutableInteractionSource%29) |
| Jetpack Compose | Jetpack Compose: Expressive - Input chip | Available | [打开](https://developer.android.com/reference/kotlin/androidx/compose/material3/InputChip.composable?hl=en#InputChip%28kotlin.Boolean,kotlin.Function0,kotlin.Function0,androidx.compose.material3.ChipShapes,androidx.compose.ui.Modifier,kotlin.Boolean,kotlin.Function0,kotlin.Function0,kotlin.Function0,androidx.compose.material3.SelectableChipColors,androidx.compose.material3.SelectableChipElevation,androidx.compose.foundation.BorderStroke,androidx.compose.foundation.layout.Arrangement.Horizontal,androidx.compose.foundation.layout.PaddingValues,androidx.compose.foundation.interaction.MutableInteractionSource%29) |
| Jetpack Compose | Jetpack Compose: Expressive - Filter chip | Available | [打开](https://developer.android.com/reference/kotlin/androidx/compose/material3/FilterChip.composable?hl=en#FilterChip%28kotlin.Boolean,kotlin.Function0,kotlin.Function0,androidx.compose.material3.ChipShapes,androidx.compose.ui.Modifier,kotlin.Boolean,kotlin.Function0,kotlin.Function0,androidx.compose.material3.SelectableChipColors,androidx.compose.material3.SelectableChipElevation,androidx.compose.foundation.BorderStroke,androidx.compose.foundation.layout.Arrangement.Horizontal,androidx.compose.foundation.layout.PaddingValues,androidx.compose.foundation.interaction.MutableInteractionSource%29) |
| Android / MDC | Android Views (MDC-Android): Expressive | Unavailable | — |
| Android / MDC | Android Views (MDC-Android) | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/Chip.md) |
| LIT_IMPLEMENTATION | Web | Available | [打开](https://github.com/material-components/material-web/blob/main/docs/components/chip.md) |
| Flutter | Flutter | Available | [打开](https://api.flutter.dev/flutter/material/Chip-class.html) |
| Jetpack Compose | Jetpack Compose | Available | [打开](https://developer.android.com/develop/ui/compose/components/chip) |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |

## M3 Expressive update

The expressive update changed the shape and color of filter and input chips, and recommends migrating assist and suggestion chips to buttons. [More on M3 Expressive](https://m3.material.io/blog/building-with-m3-expressive)

> Note: star Note: Expressive is known as vibrant in Compose code.

**Aug 2026**

Variants

- Updated **filter chips** and **input chips** with expressive styles
- People chips are fully rounded in selected and unselected states
- **Assist chips** and **suggestion chips** are recommended to become XS buttons, with square and outlined or elevated styling

Expressive styles:

- Unselected corner radii is 12dp
- Selected state is fully rounded
- For filter, assist, and suggestion: Icon color uses **on surface variant** instead of **primary**
- For assist and suggestion: Label text uses **on surface variant** instead of **on surface**

![Chart showing assist and suggestion chips becoming buttons. Input and filter chips gain expressive corners and color.](https://lh3.googleusercontent.com/-yDjsIMwWglEKfvSFv2IiVCsWsfSSEnevk7xMD9PDer1w4t9dFlK_WAZeTMncLZe7APk5_XKZrLZ3VcFjwbOkXUQP9rAJoyMu-21l6NNF2vMWg=s1352)

*Only filter chips and input chips are used in expressive*

> 图像说明：Chart showing assist and suggestion chips becoming buttons. Input and filter chips gain expressive corners and color.

## Previous updates

### Stroke color softened to improve hierarchy

**Aug 2024**

Updated stroke color from **outline** to **outline variant**.

![A chip with a clear outline is now a chip with a subtle outline.](https://lh3.googleusercontent.com/7pZeGngHq7vBuFPmynyVRo0-d4ze7JuIrQcaGef_HSxr4HSivXeuNTSHG0TNhXwZ02vUznGDfzPgHTcmoi6185E2i2VYRV5UbKrlPjctZ-_GXw=s1352)

*The stroke color was softened to improve visual hierarchy between chips and buttons*

> 图像说明：A chip with a clear outline is now a chip with a subtle outline.

## Differences from M2 to M3 baseline

- Color: New color mappings and compatibility with dynamic color
- Shape: Rounded rectangle
- Variants: Action chips have been separated into assist chips and suggestion chips. Choice chips are now a subset of filter chips.

![M2 chip variants.](https://lh3.googleusercontent.com/2QvL9BG6dybkEq8-MxokwRvnU_5-Yxey0SZtSxa9o6KlczyP2t5hAtUxTyZRJbGF9i7m6oOrZCWKJT4CQikVZP3D0cxsKj0yYaMJT4QjnE5q=s1004)

*M2: Variants of chips are input, choice, filter, and action chips*

> 图像说明：M2 chip variants.

![M3 chip variants.](https://lh3.googleusercontent.com/3W0HJhJSBgfi_3TWYvZlXCPDg42elT_0VwxJmTTK5l61ZFdC9l9mPQPqPcUOBXNIce2r3aDWGNECHLcoe41RXvv2rr1bjDL6BsCCvjkxUto=s1004)

*M3: Variants of chips updated to assist, filter, input, and suggestion chips*

> 图像说明：M3 chip variants.

### People chips

People chips are the smallest representation of a person that contains rich info and actions.

![People chip with round avatar and fully rounded corners.](https://lh3.googleusercontent.com/dE5phBpKnx6L3zEEofBSfB5jfRWOiRR9J39vw8iROatxG0QIJtPhiHzc0PeM8JQoh43a_FPbxl7FNZNUECr9pV0E0-PgHhfqHxz96wHD85Y=s1352)

*People chips contain a person’s info and actions*

> 图像说明：People chip with round avatar and fully rounded corners.

## Specs

<!-- canonical tab URL: https://m3.material.io/components/chips/specs -->

## Variants

**Filter** chips and **input** chips have new colors and shapes in the expressive update. **Assist** and **suggestion chips** are no longer recommended, and should be replaced with extra-small buttons.

![2 expressive chip variants: filter and input.](https://lh3.googleusercontent.com/mZTHWc4IC2M-ar_-iZL6SIZcW88VNvBTvdxIHtNOKK9J70B7Zz2uRv1apSYGXFBodBGHo9DBpHcb_SMvDPOeoiXlwca8QR7qoGRrqPgm5zCwMw=s2048)

*Filter chip Input chip*

> 图像说明：2 expressive chip variants: filter and input.

### Baseline variants: Filter, suggestion, assist, & input chips

Baseline chips are still available to use, but don’t have the latest color update and corner shapes. [Jump to baseline chips specs](/m3/pages/chips/specs#0712b915-5d5b-4c1e-a023-ab28519003ad)

![4 baseline chip variants: assist, filter, input, and suggestion.](https://lh3.googleusercontent.com/ii36x1Xdp0R3Jf24goMqWlIIYFYa2g2KddE15be6r-rn_Vz8qbb7RQX9fsq0DBmA74VJX9rk-xt2TNYyJzSFHN8dXtF01uK6zDplH4oiB7Y=s2048)

*Baseline chips don’t have a fully rounded selection state and lack expressive’s color update*

> 图像说明：4 baseline chip variants: assist, filter, input, and suggestion.

| Variant | M3 | M3 Expressive |
| --- | --- | --- |
| Input chip | Available | Available |
| Filter chips | Available | Available |
| Assist chips | Available | Not recommended. Use XS button |
| Suggestion chips | Available | Not recommended. Use XS button |

## Configurations

### Filter chip: elevated or outlined

![Elevated configurations for an expressive filter chip, offering slight contrast between container and background.](https://lh3.googleusercontent.com/yF1JqnqUYiPUa_uCxajfcvti38_OZJt6DV1vVQuMczpmfPMroxXcgpH7A4nfzACWVQ9zWDnIoAZZqj7anrx3AbpjjJaKbHoWb-C-pQD5cuq2UA=s2048)

*Outlined Elevated*

> 图像说明：Elevated configurations for an expressive filter chip, offering slight contrast between container and background.

### Input chip: default or avatar

The avatar configuration rounds corners and adds a leading image. Use this configuration for people chips.

![Unselected and selected states for an expressive input chip’s default and avatar configurations.](https://lh3.googleusercontent.com/Dv2kItUaOy8pyxIwM7QFA8ZL77ZeN2aCmKwHU1e6lHUkm9UokKLduDqw062tf1u_5z8dze2Q-yOLIb7VDae7GKYEPXWVkZRby9W_z3FV5Ro=s2048)

*Default Avatar*

> 图像说明：Unselected and selected states for an expressive input chip’s default and avatar configurations.

| Category | Configuration | M3 | M3 Expressive |
| --- | --- | --- | --- |
| Style | Elevated, outlined | Available | Available |
| Input chip shape | Default, avatar | Available | Available |

## Tokens & specs

Select a component variant below to see its elements, attributes, tokens, and values. [More on design tokens](/m3/pages/design-tokens/overview)

_Interactive component token table (Chips) archived as `raw/source/dsdb/TOKEN_TABLE.484a63be03b01a17.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Anatomy

### Filter & input chip

![Expressive filter and input chip diagram numbering 4 elements.](https://lh3.googleusercontent.com/642XTu7zMOeFjQpZ-GppXQZrfsd45slSoo69cdE5KcumVg9Mgb0eet_LVZYrHVMfAm1ZXsjY4Gj1zIUbitVg8il2IvQ7HzouXGW_iRRmPqx1=s2048)

*Container Label text Trailing icon Leading icon*

> 图像说明：Expressive filter and input chip diagram numbering 4 elements.

## Color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview)

### Filter & input chip

![Diagram for expressive filter and input chips numbering 5 color elements.](https://lh3.googleusercontent.com/unRFdu6GzWGg5bywPghInTEYk5RIflQHDyBxXQLmkb1kxL6oolNjpElpfBuHTIuVZMoZf27n5ri_ZzLY2PHXeRdHc2ZtlI_n8qzlPZYKQaF3dw=s2048)

*Chip color roles used for light and dark themes: Outline variant On surface variant Secondary container On secondary container Surface container low (optional for outline)*

> 图像说明：Diagram for expressive filter and input chips numbering 5 color elements.

## States

States are visual representations used to communicate the status of a component or interactive element. [Learn more about interaction states](/m3/pages/interaction-states/overview)

### Filter chip

![24 expressive filter chips showing combinations of elevated, non-elevated, selected, and non-selected styles, and 6 interaction states.](https://lh3.googleusercontent.com/OBSweioeLX6CX0n7vtjW2iurIXAmh4I4y4izB7Pzq7wl25aRD2x3ksmqX297XslLW42j8_PBmJ9PJVXtWB5p_pklaoVr-ODVBqGrb7b1PxGi=s2048)

*Selected and unselected filter chip states: Enabled Disabled Hovered Focused Pressed Dragged*

> 图像说明：24 expressive filter chips showing combinations of elevated, non-elevated, selected, and non-selected styles, and 6 interaction states.

### Input chip

![33 expressive input chips illustrating combinations of styles, selection and non-selection, and 6 interaction states.](https://lh3.googleusercontent.com/-6laRBh8a_v1c56XdYuyH5GORDsVRdtyk1k4G0sd3-SUlWEGC4AaMW3OwfQMExjXSMMAKlaD5jUeke2_uFVv_GYOhu18tcMrlCxrjKgOEfY=s2048)

*Selected and unselected input chip states: Enabled Disabled Hovered Focused Pressed Dragged*

> 图像说明：33 expressive input chips illustrating combinations of styles, selection and non-selection, and 6 interaction states.

## Measurements

### Filter chip measurements

![3 expressive filter chips with measurements for leading, trailing, and no icon.](https://lh3.googleusercontent.com/L2VWyX4dnYMiJ1Nz8cMTp3YOXxBq7Btiku7jw1Rup8zPaeCe3ks5_nQKNqXN0lcO19VVDheeIFabIzXtfKuEsZ7Cf97o7-Bmq4AFrpHglow=s2048)

*Filter chip padding and size measurements*

> 图像说明：3 expressive filter chips with measurements for leading, trailing, and no icon.

### Input chip measurements

People chips are fully rounded in both selected and unselected states.

![2 expressive input chips with measurements: 1 with a trailing icon only; 1 with an avatar as a leading icon and a trailing icon.](https://lh3.googleusercontent.com/ryv0ckMJ6Uehahblgc4byr__KtViRaBGLWfSDN9menkKhQmuUgD_YdTi9TNCQAg0w3e3Ljw69j_ztrBKgovG2ctlNdudZjGhNPT5OqFcsanxWA=s2048)

*Input chip padding and size measurements*

> 图像说明：2 expressive input chips with measurements: 1 with a trailing icon only; 1 with an avatar as a leading icon and a trailing icon.

### Multi-action component

Filter and input chips can have multiple actions. Each action's tap target needs to be at least 48x48dp.

For a filter chip:

- Tapping the left target selects the chip
- Tapping the right target reveals more filter options in a menu

![Diagram showing left and right tap targets for a filter chip.](https://lh3.googleusercontent.com/1Qf5oNw-BsPT9Ap5VaRBp99QN3NWKb1i75TrG-lfT6BT3ZwDFNxyf-6kufa9eR_PFNjqA7mZEyK4T75w6g-BkF72Ec2CYIYX-8oPpUOL-HPY=s1352)

*Filter chip tap targets allow: Selection Opening additional filter options*

> 图像说明：Diagram showing left and right tap targets for a filter chip.

For an input chip:

- Tapping the left target selects the chip and prepares it to be edited or moved
- Tapping the right target, with a **Remove** icon, deletes the chip

![Diagram showing left and right tap targets for an input chip.](https://lh3.googleusercontent.com/1loR8237GQqeVRfJK1APPFUospT9z_h3PijyTcIh0PT8Ny18-E5rx9x7AQ9bJ6-oEQvbVxMu4kHBFNcGbx-z6u-W0ktergTxxRLwdt6o7cHKrw=s1352)

*Input chip tap targets allow: Selection Deleting the chip*

> 图像说明：Diagram showing left and right tap targets for an input chip.

## Baseline chips

**Assist** and **suggestion** chips are only available in baseline. They’re no longer recommended in M3 Expressive; use extra-small [buttons](/m3/pages/common-buttons/overview) instead.

### Tokens & specs

Select a component variant below to see its elements, attributes, tokens, and values.

_Interactive component token table (Chip - Assist, Chip - Filter, Chip - Input, Chip - Suggestion) archived as `raw/source/dsdb/TOKEN_TABLE.484a63be03b01a17.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

### Configurations

#### Elevated or outlined

![Elevated configurations for baseline filter chip variants, offering slight contrast between container and background.](https://lh3.googleusercontent.com/m4WbtN-cdAjHg960mNAL-R82hQBXLTs-3yOojglv40CFCUByo17T4BCuKO7Q1Asa1hz-ZpXPt7MNHmlpAIV6PGCXN0crlb8qKgzYRUFg8lKb=s2048)

*Assist, filter, and suggestion chip outlined Assist, filter, and suggestion chip elevated*

> 图像说明：Elevated configurations for baseline filter chip variants, offering slight contrast between container and background.

#### Input chip: default or avatar

![Unselected and selected states for baseline input chips’ default and avatar configurations.](https://lh3.googleusercontent.com/zwzGD4YtTGXhk8xODVbbDxgt8su7iMnrIoqQzRxLobojEnQeP9dUh9qvUCucEaHbwZRUaEem6ksRsMjk78409No8hombU9eW1AEMiPSyFol8=s2048)

*Default Avatar*

> 图像说明：Unselected and selected states for baseline input chips’ default and avatar configurations.

### Anatomy

#### Suggestion & assist chips

Suggestion and assist chips have the same anatomy in expressive and baseline.

![Baseline assist and suggestion chip diagram numbering 3 elements.](https://lh3.googleusercontent.com/_M4MUi_KSQ8cVBjHz6BbAqgwycQuJADdRAg_-wT9sOZmO2GkBNj5FXWhm17aNF1G_N-LurnaxBjs2qKhvwN6k7mdLFM4MhYYrh7o7J9UZGK4=s2048)

*Container Label text Leading icon*

> 图像说明：Baseline assist and suggestion chip diagram numbering 3 elements.

### Color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview)

#### Filter chip

![Baseline filter chip diagram numbering 6 color elements.](https://lh3.googleusercontent.com/AjHCMTv2LU-DWGYuAY-o54kCykyHub2tVWVBdbXHKumH-YfRPPZ58nbcTnWurA2zQdLsH1NdwIghfX9qq8htBpxRDtvBwt73cA41-FUDXMvQ=s2048)

*Suggestion chip color roles used for light and dark themes: Surface container low (optional for outline) On surface variant On surface Outline variant On secondary container Secondary container*

> 图像说明：Baseline filter chip diagram numbering 6 color elements.

#### Input chip

![Baseline input chip diagram numbering 7 color elements.](https://lh3.googleusercontent.com/hxPX0vIYGZZV-o82SXEPMoM4Q0ekXwQd7I0qmvM-u4dn8DaRoTfHk-NHGXb6ydtm01yEdkFOnTsOj-DaNduDJdFAfoQAbuMkTSFckKqjQjKz=s2048)

*Suggestion chip color roles used for light and dark themes: Primary On surface variant Outline variant On secondary container Primary Secondary container Surface container low (optional for outline)*

> 图像说明：Baseline input chip diagram numbering 7 color elements.

#### Assist chip

![Baseline assist chip diagram numbering 4 color elements.](https://lh3.googleusercontent.com/BGltGjS3XSQkO5NpIswU-7DCwp9Cen7qV0H9Xz9ykTAeXFbKcyi9Ad7r2a1PdDo3xFBA3wwSD6SrFA2yKtu0JoxJANeELKcSyaxTVo7G-OYy=s2048)

*Assist chip color roles used for light and dark themes: Surface container low (optional for outline) On surface Outline variant Primary*

> 图像说明：Baseline assist chip diagram numbering 4 color elements.

#### Suggestion chip

![Baseline suggestion chip diagram numbering 3 color elements.](https://lh3.googleusercontent.com/N4tAFM3aPZ32JvQsWwjabAVchoWQCU8dIHKNjibdxZQ8Kvw0DatVLKpgPSHO9EceFfHA76YQeKdebZI61TQQFRDF0_zNZgjU0O7RMS0rxe1SKw=s2048)

*Suggestion chip color roles used for light and dark themes: Outline variant Surface container low (optional for outline) On surface variant*

> 图像说明：Baseline suggestion chip diagram numbering 3 color elements.

### States

States are visual representations used to communicate the status of a component or interactive element. [Learn more about interaction states](/m3/pages/interaction-states/overview)

#### Assist chip

![36 baseline assist chips illustrating combinations of styles, selection and non-selection, and 6 interaction states.](https://lh3.googleusercontent.com/x-GzLPRuKunUKbfJ4nQJfft61UDtiwdaI4oK5MMOAZ1DT8fLBS4wSWATtQFBhowtIWu4Hci98S2kkr5hnZm4PPE_o_QQnBnpG2_HcGkqDsZYaA=s2048)

*Regular and elevated assist chip states: Enabled Disabled Hovered Focused Pressed Dragged*

> 图像说明：36 baseline assist chips illustrating combinations of styles, selection and non-selection, and 6 interaction states.

#### Suggestion chip

![24 baseline suggestion chips illustrating combinations of styles across 6 interaction states.](https://lh3.googleusercontent.com/Ofyeusdmd5uNcWoItyg881i0zxsgPBbUAkBzvHj9tCNGP97T3-dUKOvWwko54nc9KIRJ4IfGH7fHkyzY3Ob_wHLpvgetz4fmyMNt26UOSK29=s2048)

*Regular and elevated suggestion chip states: Enabled Disabled Hovered Focused Pressed Dragged*

> 图像说明：24 baseline suggestion chips illustrating combinations of styles across 6 interaction states.

[State specs are in the token module above](/m3/pages/chips/specs#0712b915-5d5b-4c1e-a023-ab28519003ad)

### Measurements

#### Filter chip

![Baseline filter chip measurements, including leading, trailing, and both leading and trailing icons.](https://lh3.googleusercontent.com/VUDZEPJT1Esbar8Inr-nK_ZMvUkpvljgw3D7vOx66snfojtH3prZPOIvw9IXYJFava3u_jiN8Ex-OI9DB8TVF10rdHzpVKSu3T3A8O0EALg=s2048)

*Filter chip padding and size measurements*

> 图像说明：Baseline filter chip measurements, including leading, trailing, and both leading and trailing icons.

| Attribute | Baseline | M3 Expressive |
| --- | --- | --- |
| Padding between elements | 8dp | 4dp |
| Left/right padding with icon | 8dp | 4dp |
| Corner radius | 8dp | 12dp |

#### Input chip

![Baseline input chip, in both default and avatar configurations.](https://lh3.googleusercontent.com/8Q8A6_3OqfxC0k6iBUKwjbr8buYe4OGgyQWceMx_ctCYwwMNZE3i0Sq_N6SnMzo5v4O3xjPiu8-0yCRJgTqfZzoMPCO_dote_N4lLdnLNofzxQ=s2048)

*Input chip padding and size measurements*

> 图像说明：Baseline input chip, in both default and avatar configurations.

| Attribute | Baseline | M3 Expressive |
| --- | --- | --- |
| Right padding for avatar | 8dp | 4dp |
| Space between elements | 8dp | 4dp |
| Corner radius | 8dp (people chips fully rounded) | 12dp |

#### Assist chip

![3 baseline assist chips with measurements shown for variants with and without a leading icon.](https://lh3.googleusercontent.com/b9IlArowYX65W5m6AgcXKUbzAdkz9ntffNJC_Up2mL2XC8A2p3r0sIklh8JiT6vTfKtiTP6OnTILOFFTCy0GHHB84aCczdZrdmlhBzUw23s=s2048)

*Assist chip padding and size measurements*

> 图像说明：3 baseline assist chips with measurements shown for variants with and without a leading icon.

| Attribute | Value |
| --- | --- |
| Height | 32dp |
| Shape | 8dp corner radius |
| Icon size | 18dp |
| Vertical label text alignment | Center-aligned |
| Horizontal label text alignment | Start-aligned |
| Left/right padding | 16dp |
| Left/right padding with icon | 8dp |
| Padding between elements | 8dp |

#### Suggestion chip

![2 baseline suggestion chips with measurements shown for variants with and without a leading icon.](https://lh3.googleusercontent.com/ogPZjsrXzt2O_m1W346SEdTeNeBqjMPIhfxd1X18xaf3bviJyHbKGwwKM-dZf80PNxrRrDxL7tpe-WHcjvYNkvJhr1eAdJ6JaL6gpHIpumQ2zQ=s2048)

*Suggestion chip padding and size measurements*

> 图像说明：2 baseline suggestion chips with measurements shown for variants with and without a leading icon.

| Attribute | Value |
| --- | --- |
| Container height | 32dp |
| Container shape | 8dp corner radius |
| Icon size | 18dp |
| Vertical label text alignment | Center-aligned |
| Horizontal label text alignment | Start-aligned |
| Left/right padding without icon | 16dp |
| Left/right padding with icon | 8dp |
| Padding between elements | 8dp |

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/chips/guidelines -->

![A UI using expressive filter chips to sort restaurants and an email compose UI using expressive input chips for a recipient.](https://lh3.googleusercontent.com/pXHl5un-bj4izfVb_q7Ete8MA4fKzbgn8FEH3yp65cZvsy-2FMbGLWQtQ3Tkzmp3pxnBpDPYkLsx0FEzbgoH4WgjOt4homqPz3GfoIbhVaw=s2048)

*There are two expressive variants of chips: filter and input*

> 图像说明：A UI using expressive filter chips to sort restaurants and an email compose UI using expressive input chips for a recipient.

## Usage

Chips help people enter information, make selections, or filter content. Use them to help people accomplish their current task faster and easier.

Use buttons for primary choices, like starting or ending tasks. Use chips for secondary choices, like refining results or offering additional options.

![4 filter chips filtering notes by personal, work, health, and learning.](https://lh3.googleusercontent.com/5wkDREyqQkkGp54qACSPdPBlKMcvz0D_a4RuzGmGioDSC_CGaP3Trz58Yg7jTl2NVfWwdJtYOdm7cHdDek8Zrh7w37SPfmQl0GYbUtBaHjM=s1352)

*Chips can help narrow down results*

> 图像说明：4 filter chips filtering notes by personal, work, health, and learning.

### Choosing a chip

Choose a chip based on its purpose and author:

- For actions, use an assist chip
- To filter results, use a filter chip
- For content generated by a product, use a suggestion chip
- For content generated by a person, use an input chip

![2 expressive chip variants: filter and input.](https://lh3.googleusercontent.com/xOdoMToManGtGv5SncVIKo4kv22cJA6DcQG30drKRf03QAEaCfiKV54R8EVzjtX17eQHYo8N76EbcK6oUyUtyB-zUDrA7laiyMYhsvsEBKSl=s1352)

*There are two expressive chip variants: Use filter chips to narrow down results Use input chips for options generated by a person*

> 图像说明：2 expressive chip variants: filter and input.

### Filter chips

Filter chips use tags or descriptive words to filter content. They can be a good alternative to button groups, multi-select button groups, or checkboxes when viewing a list or search results.

A leading checkmark icon can be added to the starting edge of the chip to clarify selection.

Write filter chips with nouns that describe the category to **include** in the results. Avoid negative phrases like **Exclude images**.

![4 filter chips labeled “Docs,” “Slides,” “Sheets,” and “Images” with “Slides” and “Sheets” selected.](https://lh3.googleusercontent.com/2374HvlMzGQzLjE7OjKlCVONjlPl71F6ml0HIuq5OQtTUwTzl38Xa_VQRB63Qww90Y72Y0GhpXUIBJSh0fSGTTZfvBegtt5Y5Icc_hXLlsYJxg=s1352)

*Filter chips rely on tags or descriptive words to filter content*

> 图像说明：4 filter chips labeled “Docs,” “Slides,” “Sheets,” and “Images” with “Slides” and “Sheets” selected.

Tap a chip to select it. Multiple chips can be selected or unselected.

![6 filter chips representing apartment amenities in a real estate app. 3 selected chips include checkmarks.](https://lh3.googleusercontent.com/dHJ_sARDe4YNQHcy1ZPar2sQlAvzFUBvmQrJeTed146Opeu9g_2NKrhEl7YdWS4zGPteEMGkPyKjMO3WoE8RSpoLM6O-Cf2N5SyLThnXUZI-=s656)

*An checkmark can be added to indicate when a filter chip is selected*

> 图像说明：6 filter chips representing apartment amenities in a real estate app. 3 selected chips include checkmarks.

![2 amenities chips and 2 neighborhoods are selected, with chips produced based on previous selections.](https://lh3.googleusercontent.com/OCzLUm-qge_caQHeTims31Bbm3AxFackiw5n5gqj26NwwNB97gNRS8W-GdETAdbZhUBa-q7TIWfq7629hcg0Gd9OzPqcagLxiNRwoSymNA8H=s656)

*Filter chip suggestions can dynamically change as a person starts to select filters*

> 图像说明：2 amenities chips and 2 neighborhoods are selected, with chips produced based on previous selections.

Avoid mixing chip set behaviors. All chip sets on a page should be either single-select or multi-select.

[▶ 观看视频：Filter chips can be set so that selecting a single chip automatically deselects all other chips in the set](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmwdold95-GM3%20-%20Chips%20-%20Guidelines%2036%20-%20v01%20(1).mp4?alt=media)

> 图像说明：4 filter chips labeled “Extra soft,” “Soft,” “Medium,” and “Hard.” First, the “Extra soft” chip is selected, then it deselects as the “Medium” chip is selected.

When combined with a menu, the filter chip opens a list of a limited set of selectable options.

Note: Full support for Wiz, with a clear button affordance, is in progress.

[▶ 观看视频：In compact windows, make sure the whole chip opens the menu. Otherwise, the target area is likely too small to be accessible.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmwd6zw7m-GM3%20-%20Chips%20-%20Guidelines%2039%20-%20v01.mp4?alt=media)

> 图像说明：In a trail selector mobile app, a person selects the whole chip to change the menu selection from Walking to Cycling.

Filter chips can be used with other components, such as search fields and sheets.

![4 filter chips below a search field.](https://lh3.googleusercontent.com/3zEA1otLiN46KsJtkf84HRuKusqMDlgI_WqeDxSqLz0XHD553gIUBwI03BAkOKDrVWEBbcj8sPv8_qm-nwWrQ3ULjpKPz7zpDxdK1LIx0dNTpw=s1352)

*Filter chips can be shown underneath a search field*

> 图像说明：4 filter chips below a search field.

![Filter chips used as tags in a side sheet on a file application.](https://lh3.googleusercontent.com/iN0LJnFFuyXTXAoi4ZwJDOmzBd6yEcWLuLGjc3Cj7MOHCNgtlsh7Y_yrU2hamg9yp6YpMAfnLBANS9KaIGZzn_fySy1fCQ6fg7kV33rRb7ZJ=s2048)

*Use a side sheet to organize many filter chips*

> 图像说明：Filter chips used as tags in a side sheet on a file application.

Filter chips should be used to present multiple options.

![Single filter chip option of “Apartment” beneath the header “Category.”](https://lh3.googleusercontent.com/JLaF_OWEqlMrNLRtLNnQfX7MUHQZjjrlMx5oPemNROUVWyo6U7mLk4nga6RP3Xi8NRKmb5cQo5yUT-ZsmJ9Bfjkq3YKOjM9OtDDPndZg6CIA_A=s1352)

*Avoid using filter chips to present only a single option*

> 图像说明：Single filter chip option of “Apartment” beneath the header “Category.”

### Input chips

Input chips are usually paired with text fields or search. Text input by a user should be converted into input chips.

![Contacts as 2 input chips in a draft event invite.](https://lh3.googleusercontent.com/BB2kiebq5OKcHSjo1VW1-gN6x8IoUBhe_UEqEeJXC0XERNLPi6RGinxXclphb0lantZ9H40gAkOT9UhesOQ4eOKdbz2YJ2TXTDzLAQWA7Pw=s1352)

*Input chips transform text based on a person’s input*

> 图像说明：Contacts as 2 input chips in a draft event invite.

Input chips should be editable when selected.

[▶ 观看视频：Input chips converted from email addresses are editable](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmwddatbi-GM3%20-%20Chips%20-%20Guidelines%2047%20-%20v1.mp4?alt=media)

> 图像说明：Input chip transformed into a contact in the “To” field of an email draft.

[▶ 观看视频：Using the Backspace key with the cursor before a chip selects the entire chip. The chip can then be deleted when the user taps the Backspace key again.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmwddiaxr-GM3%20-%20Chips%20-%20Guidelines%2049%20-%20v1.mp4?alt=media)

> 图像说明：Animation showing selection of chip with Backspace key.

A single field can contain multiple input chips. These chips can be reordered or moved into other fields. This makes it easy to add, rearrange, and remove contacts.

![2 input chips in the “To” field of an email draft.](https://lh3.googleusercontent.com/7ctA79YTArmfWp-F1dnj4dUuyvJWpmlfg7QcaC-mayGHgSKY-GD84l9p_UGuNpZj1zilCFjBLqZqur4bthyUexG7NvfNxV_SLIW3aF9FNPC_=s656)

*Multiple input chips can go into one field*

> 图像说明：2 input chips in the “To” field of an email draft.

![1 input chip moved from the “To” field to the “CC” field of an email draft.](https://lh3.googleusercontent.com/VbirrV02fq2tqQMfcWvWfsG8n7pQDbkfpk047zorA69imj7w_lngEyXMdRgpKuTBt6xatTsFg71PBH3yBeCsYu2T0XGqpary2IfP_u3CDQkNDw=s656)

*Input chips can be moved from one field to another*

> 图像说明：1 input chip moved from the “To” field to the “CC” field of an email draft.

Input chips can expand to show more information or options. A container transform transition pattern is used to reveal additional content.

[▶ 观看视频：Input chips can expand to display contact information](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmwdetqfc-GM3%20-%20Chips%20-%20Guidelines%2054%20-%201P%20-%20v1.mp4?alt=media)

> 图像说明：Contact input chip expands to show multiple email addresses for that contact.

Input chips can work as custom filter chips.

![Input chips for “Bread,” “Lettuce,” and “Cheese” are used to filter.](https://lh3.googleusercontent.com/ltUo-s0eKQHoNyFK1l8TJZyI6O906I4-pwfCMikdUeAtwB8xsO0eeBaWveuJZ7eTkIcX5QAP0GVqp57ZzwxeP29C8_4PefKqsqNDasXn9RQGZA=s1352)

*Input chips can be a more flexible way to filter search results, compared to filter chips*

> 图像说明：Input chips for “Bread,” “Lettuce,” and “Cheese” are used to filter.

### Chips vs. buttons in expressive

For expressive, replace all assist and suggestion chips with XS buttons. They have a single action, which is easily replaced by a button. [More information on baseline](/m3/pages/chips/guidelines#8d453d50-8d8e-43aa-9ae3-87ed134d2e64)

Input and filter chips should still be used in expressive. They are both [multi-action](/m3/pages/chips/specs#4e6e7711-0aa3-449e-8196-4bca8793c4d4), with functionality that can’t be replaced by buttons.

![Assist and suggestion chips becomes XS buttons.](https://lh3.googleusercontent.com/BgFv6VFB--KW8FOM4IHFZIDEKIMOD6UX6R-BisM6tnhZPU5fcrC9jmCAI2a_D3Ml4HDlAZOxbHCvhgaF8ZWKSXwfbxiBA6Ak798JS10qM9by=s1352)

*Replace single-action chips with XS buttons*

> 图像说明：Assist and suggestion chips becomes XS buttons.

### Trailing icon

On input chips, the trailing icon is required and must be used to remove the chip.

On filter chips, it's optional, and can be used either to open a menu or remove the chip.

Trailing icons must have a 48x48dp target that doesn't interfere with the chip's primary action (select, edit, drag).

The minimum width for multi-action chips is 88dp. This allows the two touch targets to remain accessible while providing adequate spacing for other chips.

![A chip with 88dp min width has 2 touch targets of 48x48dp.](https://lh3.googleusercontent.com/hMdk14jSyBm-qWF3gpCPCMC_itkr-Oujant67llzVl93huR0P8rnwE1AAdhIOX3K4YWlgrc2AKT4dshp8r6f-w4iZ5cksv0I70D_IOFbXQ0=s1352)

*Interaction targets for actions like Edit or Close have a size of 48x48dp. This can be comfortably achieved by setting the minimum container width to 88dp.*

> 图像说明：A chip with 88dp min width has 2 touch targets of 48x48dp.

### Leading icon or image (optional)

Chips can contain a leading icon, logo, or circular image. Leading circular images are larger than leading icons, at 24dp rather than 18dp. Use a system icon to help identify a chip's category.

![2 input chips, one with a leading circular avatar and the other with a leading icon.](https://lh3.googleusercontent.com/lSrSGfwijsSI-p3XHiGONSooOYWwKL0xILG7eUTYEX1Ejnni4xUazgi12XZwSkZkT9gK851RQCRKAzp9Exq7Z6ds93QIiXmQ1FTz6LiWXwc=s1352)

*Chips can contain a logo, icon, or circular image*

> 图像说明：2 input chips, one with a leading circular avatar and the other with a leading icon.

### Shadows & elevation

Chip containers can use an elevated configuration if placed on top of an image or dynamic background.

If placed directly on the page, use the outlined configuration instead.

![3 elevated filter chips above image of tents.](https://lh3.googleusercontent.com/x3Mu_9YjEDyyD7BtuAwfiuSnhZXszqqvWEkc6kLH5BwE4QZT4fu0TTwHRaMjrlCopgqtRN_1QCH8ZZolg7zkYDF_1hPxAFAhD2RaHCcTJx0=s1352)

*When on complicated backgrounds, chip containers can be elevated*

> 图像说明：3 elevated filter chips above image of tents.

![4 elevated chips above blank background.](https://lh3.googleusercontent.com/Vzfi3gyVUICQPl-sUDPnT8Wte-dYC4g3syVJk4h64Bbj4K8AsKzqtHy-akGPm9nuPGbbHHMD6ZxgFIIr5H58VjJ6xdUv7Ytj3kKh4tNe74Q=s1004)

*Chips shouldn't be elevated when placed directly on the page*

> 图像说明：4 elevated chips above blank background.

![Elevated chip in pressed state.](https://lh3.googleusercontent.com/opJNaZGS4ruZ1GKtowKvim4KnQFUSf6FiypbYfIPi-GP-QUKSE6OZDV-a2UaA1z6dV1sB-ht2tmC1Jxq5HnNKgsXYMJjxuLA0eQXQnqEFRud=s1004)

*Avoid using elevation to indicate a chip's pressed state. Instead, use the visual ripple effect.*

> 图像说明：Elevated chip in pressed state.

### Label text

Keep labels short. Since chips often scroll horizontally, labels should be 20 characters or fewer to avoid fatigue.

Skip conventional grammar rules, such as articles (find “the” fastest route), to save space.

![Filter chip in maps app labeled “Fastest route.”](https://lh3.googleusercontent.com/JQmn-9y12G3N8-ve77dnlK1yaNmB0HOyMCnPX72x8xKW6v8GSi-2eAEFXUfYXLoVZLcfs63XajaUvs4Swc2bgnxDtVXzSSIxtddmzB2mQDc=s656)

*Keep chip labels short*

> 图像说明：Filter chip in maps app labeled “Fastest route.”

![Filter chip in maps app labeled “Find the fastest route.”](https://lh3.googleusercontent.com/IreKTPFQw5g5hSX3I9v-DBWUpr8Mr10s4ipAVAET3WnsVfiL_r1mgIaqO57hcWsfwEPq6ExWP_6HB01OhVYATZsvoC4mnj_AFYESHIIziocf=s656)

*Avoid chip labels longer than 20 characters*

> 图像说明：Filter chip in maps app labeled “Find the fastest route.”

## Placement

Keep an 8dp gap between chips, and maintain 48x48dp target sizes.

![Diagram of margins between a set of chips.](https://lh3.googleusercontent.com/pzSoghob28-WAkGtLL5IYFpyQqEjd2pWOcaoPAwaherd2AVTHtqjsH6-CPdtiofYvjiecnpwCpiNwsV9g-n_WBgBkqJ7kg5-8KTFhyqk1usV=s1352)

*Margin between chips Margin between each line*

> 图像说明：Diagram of margins between a set of chips.

Chips should be used in a set. If space is tight, the set can scroll horizontally, otherwise chips should overflow to the next line. Chips should truncate when the full label can't fit on screen.

Chips can be integrated with other components, like input chips in a text or search field.

![4 input chips wrapping to 2 rows.](https://lh3.googleusercontent.com/drQY67OR3SSC8NHMIrsPdIaXuEAAXN_yf0QJRhbpkl-wF51Wu65TWdzB3XAHNKhFb1fnyDSPsRW5y3f9F43J-BcErqo9J4AlCYTF8aQFH_uB=s656)

*Input chip sets can wrap to a new row if all chips need to be visible*

> 图像说明：4 input chips wrapping to 2 rows.

![3 input chips horizontally scrolling.](https://lh3.googleusercontent.com/Mgg6k0WP8F9DALtCElgSGwdDT_KR-qqIM9pToxUZ57pO33D_Q-q4CNbjRAcOXhV4lJGjMXE5BxRMCbxWHO5lTn2h04XTTNtQpYhPBvHY4wc=s656)

*Input chip sets can scroll horizontally*

> 图像说明：3 input chips horizontally scrolling.

[▶ 观看视频：Overflowed chips in a text field should follow the same behavior as regular text. An unfocused text field with overflowed content should display the beginning of the input. Tapping the field snaps the user to the end of the input with the cursor and keyboard active.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmwjwb3gu-GM3%20-%20Chips%20-%20Guidelines%2064%20-%20v01%20(1).mp4?alt=media)

> 图像说明：Animation of overflowed chips in a text field.

### RTL languages

The trailing icon is always aligned to the end side of the container. It’s placed:

- On the right for left-to-right (LTR) languages, such as English
- On the left for right-to-left (RTL) languages, such as Farsi

![UI in Farsi with right-aligned text and trailing icons on left.](https://lh3.googleusercontent.com/S0hcyCvVKlttAxAPcfIsKgtp_GIo7_BXlhE96_hWHT-x36dttiVzElFYs-zLUO9aOmb8ZJ3ffsVJB4TEd0gDEgidFYFIOEhC51HOkm7E92U=s1352)

*Place the trailing icon on the left for a RTL language like Farsi*

> 图像说明：UI in Farsi with right-aligned text and trailing icons on left.

## Assist chips (baseline)

Assist chips represent smart or automated actions that can span multiple apps, such as opening a calendar event from the home screen. Assist chips function as though the person asked an assistant to complete the action. They should appear dynamically and contextually in a UI.

In expressive, replace assist chips with XS buttons. As they are single-action, they can’t be toggled, and have no selection state.

![2 assist chips labeled “Add to my itinerary” and “12 mins from hotel” on map screen about Los Cantantes.](https://lh3.googleusercontent.com/A8aE6m3bjKAPnp44p51pT4xDdnkT-GVG3xftpPp1Oox2g_nO6RmEuKftggx6oybxqbUiE-6nvE5v0f9Acf4bo4YpITirJ85MLEglVe_T6i5J=s1352)

*The text in most assist chips begins with a short verb, like Get or Add*

> 图像说明：2 assist chips labeled “Add to my itinerary” and “12 mins from hotel” on map screen about Los Cantantes.

![2 assist chips labeled “Event location” and “Chat” on phone lock screen.](https://lh3.googleusercontent.com/izMBDLs9eKWva-qHQaGHf5ZrRDtHupn4RjcRZ-QieCW1jBF-pKb201V2N4zAONSq9YxV2aYXnA8myqOSNntfF4pOOg1ISmGiVpCZRzarX4aM=s1004)

*An assist chip can surface supplemental information like a calendar event, as well as provide contextual actions*

> 图像说明：2 assist chips labeled “Event location” and “Chat” on phone lock screen.

![Assist chip transformed into time picker with radio buttons.](https://lh3.googleusercontent.com/cIXbl8UUDzHK55LY17njKeLqBXlnPQpuxHHImqOr8SPa3HexvRukON4v9bXtofPXgj9x4_IiNuFNzcbav6Gq5o9Li29iTmiqAy58fMIcegT8ag=s1004)

*During an interaction, assist chips can transform into modals, transition into full-screen views of new content, or readjust to display more results inline*

> 图像说明：Assist chip transformed into time picker with radio buttons.

Assist chips can trigger an action or show progress and confirmation.

Write assist chips like buttons: start with a verb. Adjust text dynamically if the state changes, like **Save** to **Saved**.

[▶ 观看视频：Tapping an assist chip triggers a contextual action](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmwdfwhoo-GM3%20-%20Chips%20-%20Guidelines%2027%20-%20v1.mp4?alt=media)

> 图像说明：Assist chip to “share with Ping” generates means to share over chat, email, and video.

[▶ 观看视频：Assist chips can show progress and confirmation feedback](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmwdfx0oe-GM3%20-%20Chips%20-%20Guidelines%2029%20-%20v1.mp4?alt=media)

> 图像说明：Assist chip showing confirmation upon selection.

Assist chips are displayed after primary content, such as below a card or persistently at the bottom of a screen.

![3 assist chips labeled “Turn on lights,” “Set alarm,” and "Close blinds" on "Welcome home" screen.](https://lh3.googleusercontent.com/vap3l3SKxxHlNNwiP-mVUJobXkaSEAeGvBveR7gtUSMNrEo4TVGZyRUUPCq7BlW76ETuJjoGLJNHCJjVx8WA3oYYZjh4lQjbQw3uwr2W18cz=s1352)

*Assist chips should be shown underneath primary content*

> 图像说明：3 assist chips labeled “Turn on lights,” “Set alarm,” and "Close blinds" on "Welcome home" screen.

## Suggestion chips (baseline)

Suggestion chips help narrow a person’s intent by presenting dynamically-generated suggestions, such as possible responses or search filters.

Write suggestion chips as nouns or short phrases, depending on context. Avoid exceeding 20 characters when possible.

In expressive, replace suggestion chips with XS buttons. As they are single-action, they can’t be toggled, and have no selection state.

![3 suggestion chips offering ID options in a photo-recognition app.](https://lh3.googleusercontent.com/CupOxitDPx4snv8xuQNvD9N6tjn5hUQxC4XkvmPvsElL1sB_H0576tCvEGDUpHagtE12rWeEEcqM8yEpaIXQ0CTlOtA1gonyl0nZHZ9CRhm6=s1352)

*The text labels within suggestion chips are most often nouns or short phrases*

> 图像说明：3 suggestion chips offering ID options in a photo-recognition app.

![3 suggestion chips with automated reply options in a chat app.](https://lh3.googleusercontent.com/NUSDClhY1q36xX-_725ly_8zYLMhkIHLGxcg5rRuZpPoAbPknZq2cn2_z1jhmzDoXJkcb4aUNtUcJBmPEr8BKvZxKjm11HZb0vUSbz81vKXl=s1004)

*Suggestion chips can offer quick-reply options in a chat or email app*

> 图像说明：3 suggestion chips with automated reply options in a chat app.

![2 visible suggestion chips with search options “What song is this?” and “What are the lyrics?”](https://lh3.googleusercontent.com/30iMqYMLjHfuffI7zuKc7hj4Evj_vPBZ9ELZ5WE4QZmfu_GeJ92_YKK-l96F7kAhzda9rB6QmQC9SfCCU1PhpelfeEoaF79Ydx5q4u-HvWs=s1004)

*A suggestion chip can help the user start a search*

> 图像说明：2 visible suggestion chips with search options “What song is this?” and “What are the lyrics?”

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/chips/accessibility -->

## Use cases

People should be able to do the following with assistive technology:

- Use a chip to perform an action
- Navigate to a chip
- Activate a chip

## Interaction & style

The chip label needs at least 3:1 contrast with the background.

![UI with chip label that passes 3:1 contrast.](https://lh3.googleusercontent.com/-NDaYIIklw1qVBvNNj-pssX9-_zVVRDs_nMZoXSbto-e80I6-JOEkcGnKl1ntaGRiq6MOhn-ZaI85_lAqV32WO8ZFAKQq_QpK6LYnUq-65JK=s1352)

*High contrast helps differentiate chips clustered together*

> 图像说明：UI with chip label that passes 3:1 contrast.

### Reflow methods

When there are too many chips to fit on one row, provide a way to display them all at once and avoid scrolling.

**Reflow method:** Use a button as a leading element to reflow the horizontal set. This should shift down the content below and make room for all chips to show.

[▶ 观看视频：The Show all button is used to reflow the set, displaying all chips at once and pushing down the content below](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm9a4c1yw-GM3_Chips_Guidelines_07_IA_v01.mp4?alt=media)

> 图像说明：Selecting a filter chip pushes chips previously reachable only by scroll below, making them all visible.

**Menu method:** Create a leading button to preview all chip categories in a menu. Use this option to avoid shifting the position of the content below.

[▶ 观看视频：The Show all leading button shows a menu of chip options, keeping the place of content below](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm9a4cs1u-GM3_Chips_Guidelines_08_IA_v01.mp4?alt=media)

> 图像说明：Selecting a filter button produces a menu displaying all previously hidden categories.

### Avoid applying density by default

Don't apply density to chips by default — this lowers their targets below the standard 48x48 CSS pixels. Instead, provide a way to choose a higher density, like selecting a denser layout or changing the theme.

To ensure that this density setting can be easily reverted when it's active, keep all the targets to change it at minimum 48x48 CSS pixels each.

## Keyboard navigation

| Keys | Actions |
| --- | --- |
| Tab | Moves focus to an enabled chip or chip set |
| Space or Enter | Activates, selects, or deselects the focused chip |
| Backspace or Delete | Removes currently focused input chip |
| Arrows | Moves focus between chips |

## Labeling elements

The accessibility label for a chip is the chip's label text. Additional actions, like **Remove**, are labeled separately.

Chips should use a **Button** role, with the exception of single-select chips, which should use a **Radio button** role.

![Accessibility label for a chip is the same as the label text: “Hard.”](https://lh3.googleusercontent.com/xHP-RusAKWxPsrVp3cKO8K6N5CFSwM3oMNCqC6Qj4IuD9_raEMQSzPl8oLjyk-crrFztEvh7JrN8pitrWFbHAgmrf5JPrew3jHpBSWipkqgk=s1352)

*The role for single-select chips is Radio button*

> 图像说明：Accessibility label for a chip is the same as the label text: “Hard.”

### Selection

**Space** or **Enter** toggles selection on the focused chip.

- Single-select chip sets: Only one chip can be selected at a time. Selecting another chip from the set deselects the current one.
- Multi-select chip sets: Multiple chips can be selected at once from the group. They must be focused, and selected, one at a time.

![A multi-select chip for “Slides” has an accessibility label of “Slides” and role of “Button.”](https://lh3.googleusercontent.com/lg_T0bU5bA3DJohuj2vI_l7Lbs3oTEFhVbW7ObYjJODtW0NDfN2aFrJbYuGyu9VP3r6SMWQsjvuV1xZPYoQrwSH-L9IWRxSRl9-yIRBwiL34=s1352)

*While multiple chips can be selected, only one can be in focus*

> 图像说明：A multi-select chip for “Slides” has an accessibility label of “Slides” and role of “Button.”

### Input chip remove action

There are two ways to remove an input chip:

- Focus and select the trailing close chip.
- Press the **Delete** key to remove the entire chip.

![A focused remove action within a chip.](https://lh3.googleusercontent.com/adeE08rYrooSWQh8XiLwvVnhKP2cCrfWyQt7ip-waA5t_j5d8dv4DtF3LbK7TtBbC8Ui3-3mMZfSXxGBfl4hYAL_OmWVyR6I5zVi7BSa_gU=s1352)

*Focus and select the trailing close icon as a second way to delete input chips*

> 图像说明：A focused remove action within a chip.

### Showing chip interactivity

Material requires that chips use a secondary indicator to show that they are interactive in context, allowing users with low vision and cognitive disabilities to see them.
Use one of the following methods:

- Add a label before the chip group suggesting interaction, such as **Select type**

![Label saying “Select type” above a series of chips, with “Extra soft” selected.](https://lh3.googleusercontent.com/gkYkp2thJm8NuXg0WkQDTthTjMCckk44U7U8HKxA322oYbQbIfE60aLw8mRpl4zG3yP9iM7xRKvISOEvSe0IzALT4v90lUxmkhX8Gk7tgYVg=s1352)

*Labels introducing a chip group can indicate that they are selectable*

> 图像说明：Label saying “Select type” above a series of chips, with “Extra soft” selected.

- Provide interactive page context, such as **Filter results**, indicating chips can be selected to narrow results

![Page context saying “Filter results” above chips listing different categories.](https://lh3.googleusercontent.com/jEO4v0siZwhGUJRWwN3qHEggxZU7YO42T-yV1X2_7zuBm9bW_mHSE1cJ1U2YAh6fDxdvjv10zK9Jzn9tbNH7qdhR7ftNlEZUoNmMlN4oCjcPQg=s1352)

*Page context can indicate how search results will be narrowed by selecting chips*

> 图像说明：Page context saying “Filter results” above chips listing different categories.

- Use the **outline** color role, instead of **outline variant**, to ensure a minimum 3:1 contrast
- Include an interactive chip label, such as **Turn on lights**, or leading icon

![Chips using darker outline to enhance contrast.](https://lh3.googleusercontent.com/3mkdqveEbxIinncg25_qmQvewzApIKUm8jK3Nml2ratbJLBLBhBUCNYcrGFsb-7nevBxFssZdACgsezFIgK8Rh_1MrIi8kmE2fxWpLg1iDSQ=s656)

*Chips can show they are interactive with a darker outline color stroke*

> 图像说明：Chips using darker outline to enhance contrast.

![A chip labeled “Turn on lights” with a leading icon related to lights.](https://lh3.googleusercontent.com/-PJSF2Rl5Xam0GLsqoqkWXhm3VNqDgZh7B3Ck1pLkVFTuPzwhSR9H-DXgfQOVggcz-CaZrqh4kh8DAR0LsSUZuwOBKeyMN75JYf5L_e2rKigVQ=s656)

*Chips can also use a leading icon or label to show interactivity*

> 图像说明：A chip labeled “Turn on lights” with a leading icon related to lights.
