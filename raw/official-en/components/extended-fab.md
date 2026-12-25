# Extended FABs

> 来源：https://m3.material.io/components/extended-fab ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-07-27T13:55:30.401Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/extended-fab/overview -->

- Use for the most common or important action on a screen
- Three variants: small, medium, and large
- Use instead of FAB when label text is needed to understand action

![3 extended fab sizes.](https://lh3.googleusercontent.com/aSY4JTQtr-16bZez--QaCke6kEm3ONMVDbpO9BBUxmn2gH8STZvBKX2I2QWZv1AZljv5B3iSi4GfsyH8ZPAeNYm6pTcVEqb3KbT1hpKEjTU=s2048)

*Small extended FAB Medium extended FAB Large extended FAB*

> 图像说明：3 extended fab sizes.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Android / MDC | Android Views (MDC-Android): Expressive | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/FloatingActionButton.md#extended-fabs) |
| Android / MDC | Android Views (MDC-Android) | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/FloatingActionButton.md#extended-fabs) |
| Flutter | Flutter | Available | [打开](https://api.flutter.dev/flutter/material/FloatingActionButton-class.html) |
| Jetpack Compose | Jetpack Compose | Available | [打开](https://developer.android.com/develop/ui/compose/components/fab?hl=en#extended) |
| Jetpack Compose | Jetpack Compose: Expressive | Available | [打开](https://developer.android.com/reference/kotlin/androidx/compose/material3/package-summary#ExtendedFloatingActionButton(kotlin.Function0,androidx.compose.ui.Modifier,androidx.compose.ui.graphics.Shape,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.material3.FloatingActionButtonElevation,androidx.compose.foundation.interaction.MutableInteractionSource,kotlin.Function1)) |
| LIT_IMPLEMENTATION | Web: Expressive | Unavailable | — |
| LIT_IMPLEMENTATION | Web | Available | [打开](https://github.com/material-components/material-web/blob/main/docs/components/fab.md) |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |

## M3 Expressive update

**May 2025**

The extended FAB now has three sizes: small, medium, and large, each with updated type styles. These align with the FAB sizes for an easier transition between FABs. The baseline extended FAB is no longer recommended and should be replaced with the small extended FAB. Surface and FABs are also no longer recommended. [More on M3 Expressive](https://m3.material.io/blog/building-with-m3-expressive)

Variants and naming:

- Added new sizes

  - Small: 56dp
  - Medium: 80dp
  - Large: 96dp
- No longer recommended

  - Baseline extended FAB (56dp)
  - Surface extended FAB

Updates:

- Adjusted typography to be larger

![The baseline extended FAB and the small, medium, and large extended FABs from the expressive update.](https://lh3.googleusercontent.com/o8RP_K8msVBonOVgmcnANIcH_obxNxoaP2OKhzTpcLR6f6W8f2TJH0x2t0k703n-EIp_WM4_fMyA4JBqwpHbw0Z7Xdvpub3Ulltel37QN-8=s1352)

*The baseline extended FAB is replaced with a set of small, medium, and large extended FABs with new typography*

> 图像说明：The baseline extended FAB and the small, medium, and large extended FABs from the expressive update.

## Differences from M2

- Color: New color mappings and compatibility with dynamic color
- Layout: Extended FAB is the same height as the FAB
- Shape: Boxier style with smaller corner radius

![Diagram comparing the M2 FAB and extended FAB.](https://lh3.googleusercontent.com/CLwhLFrMkpEgnOAWORcnTMHBqt8gZ67coHMiSw1taCuxR0nRqasV1w7XWJ50w6ZT6gD6aZql87KrxZHdqiWya-bPwCnZx20ibdoKjagt7kyW9Q=s1004)

*M2: Extended FABs are pill-shaped and have a different height and elevation*

> 图像说明：Diagram comparing the M2 FAB and extended FAB.

![Diagram comparing the M3 FAB and extended FAB.](https://lh3.googleusercontent.com/Ps8bVqXJq4OWP2_QDYerBtEe-_F-zufOvzFYDrB0m3_7HQQmeMhAwqXpgvaM_pt_hVKF62Q1hIiMtXSpVUXSHzRKSFTzmgESj6HlPrMp_226=s1004)

*M3: Extended FABs share the same height, boxier shape, and simpler elevation model as FABs*

> 图像说明：Diagram comparing the M3 FAB and extended FAB.

## Specs

<!-- canonical tab URL: https://m3.material.io/components/extended-fab/specs -->

## Variants

![3 variants of extended FABs.](https://lh3.googleusercontent.com/BU02XKNQEFAuGts8-NpS5UG9q4WN58-z0DM-KPlHoM4MBqV_R39vdorWW1ONyIKGphkVugmYfKEvEwPEUG4QsmAosBurPXcfoTs_RT4w4hta=s2048)

*Small extended FAB Medium extended FAB Large extended FAB*

> 图像说明：3 variants of extended FABs.

### Baseline variants

The baseline extended FAB is no longer recommended in the M3 expressive update. Use a small extended FAB; the type style was updated from **label large** to **title medium**, and the inner padding was reduced. [View baseline extended FAB specs](/m3/pages/extended-fab/specs#01e114e6-8c3d-4d39-9376-65aa5c10e01b)

![1 baseline extended FAB.](https://lh3.googleusercontent.com/pcW-KzjKYIkI08HsYSKw2bRaDPQgikxhsVRQWVzMTObgMoJCv-Mx_IIXFzbhIDUXMXq-MaTXPrPWHipLOx_6LBdmJSC9UwJDsmg-rL9oxDU=s2048)

*Extended FAB*

> 图像说明：1 baseline extended FAB.

| Variant | M3 | M3 Expressive |
| --- | --- | --- |
| Small extended FAB | -- | Available |
| Medium extended FAB | -- | Available |
| Large extended FAB | -- | Available |
| Extended FAB (baseline) | Available | Not recommended. Use small extended FAB. |

## Tokens & specs

Use the table's menu to select a token set. Extended FAB tokens are organized by size and color.

_Interactive component token table (Extended FAB - Size - Small, Extended FAB - Size - Medium, Extended FAB - Size - Large, Extended FAB - Color - Tonal primary, Extended FAB - Color - Tonal secondary, Extended FAB - Color - Tonal tertiary, Extended FAB - Color - Primary, Extended FAB - Color - Secondary, Extended FAB - Color - Tertiary) archived as `raw/source/dsdb/TOKEN_TABLE.36500f77b86d20a5.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Anatomy

![3 elements of extended FABs.](https://lh3.googleusercontent.com/I81VtVjjXN2Snx8X1zpMv5Jp-q12chYm4QYjLJqDyHlxc6WVWKEa7y9y6NC761EXd6tsmGOBMY6xr0JQogHrvMTu0kC_4od3QLnE-OpJcy7J=s2048)

*Container Label text Icon*

> 图像说明：3 elements of extended FABs.

## Color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview/)

### Color styles

Extended FABs can use several combinations of **color** and **on color** styles, such as **primary** and **on primary**. The following color mappings provide the same level of contrast and functionality, so choose a color mapping based on visual preference.

![6 extended FAB color styles.](https://lh3.googleusercontent.com/1n9kpQw8OhgILXZOD3kA6RzO20NmwQzt184w4PvBbS4qJxqseyJ81kr9yk5cbyr824e7gKDu01_ZzLI6OHKLZGRg9wAoqMG-0062EIHSGDc=s2048)

*Extended FAB color roles used for light and dark schemes: Primary container & on primary container (default) Secondary container & on secondary container Tertiary container & on tertiary container Primary & on primary Secondary & on secondary Tertiary & on tertiary*

> 图像说明：6 extended FAB color styles.

### Baseline color styles

Extended FABs should no longer use surface color styles. They’re still available, but not recommended.

![1 baseline extended FAB color style.](https://lh3.googleusercontent.com/SSZr-dBlNa4O7kbOQi9byJEQSVaZzUOBXZnNoDoxhb5G8Fbd3pQdTfo14YWIS6QTQTIcd70uYAYZWbp1gKwJoUoGZTam2-L5DOYQOHRU0Xnr=s2048)

*Surface container FAB*

> 图像说明：1 baseline extended FAB color style.

## States

States are visual representations used to communicate the status of a component or interactive element. [Learn more about interaction states](/m3/pages/interaction-states/overview)

When using a non-default color mapping for extended FABs, make sure the state layer color is the same as the icon color. For example, the state layer color for primary mapping should be md.sys.color.primary.

![4 states of extended FABs.](https://lh3.googleusercontent.com/vHxV15QsYc98EQyLenfT7dOu3npLcTkKTLpe5YY2K0m6eNsWU8yXQs_d6XBpaPJ44MJODwpB8iCIgKlZcfnnuHEoReYQZyiWB4QmGyekbJ1I1g=s2048)

*Enabled Hovered - elevation 4 Focused Pressed*

> 图像说明：4 states of extended FABs.

## Measurements

![Extended FAB padding and size measurements.](https://lh3.googleusercontent.com/9IwzFk5XDN4m9vzImfQxg0mR1AtQJ86eAkPH3xC5h2GPFNLw5Wqd0VWHGgMOUOSFF32Iv3M3ypdaXDq9lJRUf9xBuZXQcPS3iw7oWPLa3zqV_A=s2048)

*Size and padding measurements of the small, medium, and large extended FABs*

> 图像说明：Extended FAB padding and size measurements.

![Extended FAB margin measurements.](https://lh3.googleusercontent.com/mirVSM4EDUYdZY4eF-l65mg6of6d1WI8u5nP3qZcTjDUZK8BdZl7QTjSzFtzkr-XBjVBzDFZpQ2CLi8k1gdYhc8LyHnqulU-U2XbkHumiIA=s2048)

*Extended FABs should have margins of 16dp*

> 图像说明：Extended FAB margin measurements.

## Baseline extended FAB

![3 elements of baseline extended FAB.](https://lh3.googleusercontent.com/BfVkr1OjcKMdwpCyy_0JfIAuGNx2Z_AlwSDie5SKQmAIXXlRW1yGqf7UTrO1Vfn95sgY935-quSQmFr0p01AFg6fKCqv6G-a6Kt0XVpt1fM=s2048)

*Container Label text Icon*

> 图像说明：3 elements of baseline extended FAB.

### Baseline configurations

![Baseline extended FAB with icon.](https://lh3.googleusercontent.com/6_OCmL-IgDTNGgDG2E6_5sUGlzaM1D_glmAKdNWtLl2P-8vOR1ur1HBHKt1pfb1gp8TmMRFu3_ukbqP80rXfE7QL4JDjql7OuYuJLR_2UPfiFw=s1004)

*With icon*

> 图像说明：Baseline extended FAB with icon.

![Baseline extended FAB without icon.](https://lh3.googleusercontent.com/BHRB4fj8KQKyqwOGul6DN_sqlayRB3Gs5AMUQ5xbnA0jWl5JIDr7a6oM3eKNUM927e8s92y-w1T_S_Q8FJWVz_NLhMSkZkARwYIKXh8ayw0=s1004)

*Without icon*

> 图像说明：Baseline extended FAB without icon.

### Baseline tokens

Use the table's menu to select a token set. The baseline extended FAB token sets are organized by common tokens, then by surface and branded color styles. Other color styles like primary, secondary, and tertiary are still used by the latest extended FABs.

_Interactive component token table (Extended FAB - Color - Tonal primary, Extended FAB - Color - Primary, Extended FAB - Size - Large, Extended FAB - Size - Medium, Extended FAB - Color - Tonal secondary, Extended FAB - Color - Tonal tertiary, Extended FAB - Size - Small, Extended FAB - Size - Baseline, Extended FAB - Color - Tertiary, Extended FAB - Color - Surface, Extended FAB - Color - Secondary, Extended FAB - Color - Branded) archived as `raw/source/dsdb/TOKEN_TABLE.36500f77b86d20a5.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

### Baseline colors

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview/)

![3 baseline extended FAB color roles.](https://lh3.googleusercontent.com/Z_RWOWfuQ9kdznoWiL_ox5ol2kDw2Th205LV2FDuX-rbxH3Rb1FZnDcgdSThvYwkuetWn9d2z62KhvWafnAuQ0e_Pwpt99WKFDwe8X6HegxGxA=s2048)

*Extended FAB color roles used for light and dark schemes: Primary container + shadow On primary container On primary container*

> 图像说明：3 baseline extended FAB color roles.

#### Additional color mappings

Extended FABs can use other combinations of container and icon colors. The color mappings below provide the same legibility and functionality as the default, so the color mapping you use depends on style alone.

![3 deprecated extended FABs with different container and icon colors.](https://lh3.googleusercontent.com/xbMM1zoCiBMpqJ8DQ-gHGAoRRZ79UMQ5YGIaQyTy66Y5xKkq336JfbSeJzydBNoWJ_ojOQ4O2LfNwOp5SPEFBvASSLg1i1-WW1_he1W705r9rA=s2048)

*Extended FABs can use different combinations of container and icon colors*

> 图像说明：3 deprecated extended FABs with different container and icon colors.

### Baseline states

States are visual representations used to communicate the status of a component or interactive element. [Learn more about interaction states](/m3/pages/interaction-states)

![4 states of baseline extended FAB.](https://lh3.googleusercontent.com/9NboEFx6AmMw3XNkz0ES2hdV0_-I3cQ50CSV64-QsxrOzwZO38CynMks9fxg3wvvq6GSZAQnWv1R-opDSxGpXn1O9g9PHbkKu-ah-ppXsEXa=s2048)

*Enabled Hovered Focused Pressed*

> 图像说明：4 states of baseline extended FAB.

### Baseline measurements

![Margins of baseline extended FAB.](https://lh3.googleusercontent.com/60hw0Nm5mZX8sW8xBY_eU64kA2Ju_GszCM_g9H5tr_aDrtbv_7lq2939sVn0QF8aZfjIrSoz9dUBK3EDw96wDCoQn8XEPoAqrwF_JPTZu3JZ=s1004)

*Extended FABs have a padding of 16dp*

> 图像说明：Margins of baseline extended FAB.

![Size of baseline extended FAB while on screen.](https://lh3.googleusercontent.com/oOjTBewuhKfDILRyn0mW8Y_Qv5I9nnTgLUnNJEwEARSu_ocixeZ9V2CTUmz5fjkT8G04_iXPUQWdMq3qFHG7deqTR5G8nXh8SxWqipbdWWdoQw=s1004)

*Extended FAB height, width, and icon size*

> 图像说明：Size of baseline extended FAB while on screen.

| Attribute | Value |
| --- | --- |
| Container height | 56dp |
| Container width | Dynamic, 80dp min |
| Container shape | 16dp corner radius |
| Icon size | 24dp |
| Padding | 16dp |

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/extended-fab/guidelines -->

![Vibrant extended FAB on an email screen.](https://lh3.googleusercontent.com/YSX_7mzey9YBenAaXfn97GKV8F_BXe-2HzF5tdeYvF6dYuNY3oWCZ8bIo3VhMtsjmur7VChPrp_zInM1u7RpNPFIB3uW4L06EDMH37Wgghqkug=s2048)

*Extended FABs are more prominent than regular FABs*

> 图像说明：Vibrant extended FAB on an email screen.

## Usage

Use an extended FAB on screens with long, scrolling views that require persistent access to an action, such as a checkout screen.

Use it when label text helps understand the main action, or to add further emphasis to the button.

![A centered extended FAB is used to check out in a shopping app.](https://lh3.googleusercontent.com/c0lQe1c-5wRMj3CrFF-C5H24HX36iKcoOf3YiL0BxTFfZ6d6RS5HWJcWe0PEbnmWyJ7DShS1f7KEnksrjHu7BtQ7c0m3Z5Fwih5cyGeC9Ow=s1352)

*Extended FABs ensure the main action is visible at all times*

> 图像说明：A centered extended FAB is used to check out in a shopping app.

![Extended FAB on an article with lots of body content to publish that article.](https://lh3.googleusercontent.com/mm_Gt057JmBUbI_UFUKBTfm3Hsv_IaAyvhI9gNLA_0HJcG3Dsk7wPJ2cQ2ugPPm-_qAd8eKL3C9_9EYKZRdyqOlDflaxefjfsM1Npi-DBUCd=s1004)

*Use an extended FAB to provide constant access to a primary action above long-scrolling surface content*

> 图像说明：Extended FAB on an article with lots of body content to publish that article.

![Extended FAB on a task list to create a new task.](https://lh3.googleusercontent.com/tDXMOdhdNT4k6lRc5RlrFMa1_pREWk9DmMflX2EThQ21zQxo_bj4gIMCVl1SJzsQ69OGr5ZdkTnNAMkdLlXSKCwe2rUpzgwxTiY_W-YymxNh=s1004)

*Use an extended FAB to emphasize a page’s primary action*

> 图像说明：Extended FAB on a task list to create a new task.

### Additional emphasis

The extended FAB can provide more emphasis and clarity to a product’s primary action.

Since it has room for both a text label and icon, the extended FAB can be effective where an icon alone is ambiguous. However, the relationship between an extended FAB's icon and label should be clear.

![Extended FAB labeled “find flights” with an airplane icon, which would be unclear on its own.](https://lh3.googleusercontent.com/fJH3zQD20bNMlLbHVHGt5dMbG3ktXGxtZoBsShibMLRHuQV0mggIbxaO5wdrLJwdBWI7attUP6-HMtCCpAwMPRn-5JgJy-SNhwGH0OB4yCbt=s1352)

*An extended FAB can be effective where an icon alone is too vague*

> 图像说明：Extended FAB labeled “find flights” with an airplane icon, which would be unclear on its own.

Like the regular FAB, only one extended FAB should be used per screen.

Multiple FABs compete for attention.

If additional high-level actions are required, consider adding more buttons elsewhere on the page.

![An extended FAB used on a screen.](https://lh3.googleusercontent.com/9r3c9I04HHXSAQTXdwhGZevWqW3DZ4OrhB2CRCxsCLr6L4Qd_rpJrP8i4MSbm1KKZY-xnImh7i8_nBBGFukvRlEWQzRotCHtNc9oVxlymf-mKQ=s656)

*Only show one prominent action at a time with the extended FAB*

> 图像说明：An extended FAB used on a screen.

![2 extended FABs used on 1 screen.](https://lh3.googleusercontent.com/i4JusdPBXErFV7GCDvR_sFSSotJI5md-BT3icRVSzDh1jD4gtQE-rkZZa-K8fCyd6L-IAQ-VgQ7wzuLaOyI8kELOoL4fjUNb8JyiuqyWjIw=s656)

*Don’t use multiple extended FABs in one screen as it disrupts visual hierarchy*

> 图像说明：2 extended FABs used on 1 screen.

The extended FAB shouldn't be used as an option in a set of actions.

Instead, use filled buttons for a similar level of emphasis.

![Filled button labeled “finish setup” next to a “back” button.](https://lh3.googleusercontent.com/uAVpp-d4TJq3YrgmD6bk1vjvBeO1f0AskSz1YCCnK_pOnAomgMT8s_1lKSpBUHHpPhBoqogh_CXJJ3VqencRb_69UeqsuTBQrQhbqgg6Inr3=s656)

*Use a button with appropriate styling to emphasize it in a group of buttons*

> 图像说明：Filled button labeled “finish setup” next to a “back” button.

![Extended FAB labeled “finish setup” next to a “back” button.](https://lh3.googleusercontent.com/OcuXq218XyitkrBocrj91iTnxmjz4eXjR1CfdtGAtvgw-5SJI1Zr6jUmfhNNe-0TLyBSBYHQTrUYmbYaFA6YreL5W1mT1bXUx1e-j8bzG38=s656)

*Don’t use the extended FAB to convey an option in a set of actions*

> 图像说明：Extended FAB labeled “finish setup” next to a “back” button.

### Choosing a size

There are three variants of extended FABs: small, medium, and large.

Choose an appropriately-sized extended FAB to add the right amount of emphasis for an action.

In compact windows with one prominent action, the large extended FAB can be appropriate.

In larger breakpoints, use a medium or large extended FAB.

![1 large, 1 medium, and 1 small extended FAB on 3 different screen sizes.](https://lh3.googleusercontent.com/fOKWA6qRUUDWjr0VCzzQWtrN8H68rY9frgnKlQgaCcLpOsaKOY8oq96zOX61Y__ecI4ZvYqzjw9nJqER1G-JfqHZnEnOP_o0dYc59Es38xU=s1352)

*There are three sizes of extended FABs*

> 图像说明：1 large, 1 medium, and 1 small extended FAB on 3 different screen sizes.

## Anatomy

![3 extended FAB elements.](https://lh3.googleusercontent.com/ffKSWOYqLcs2PskMAeydykdg_Sw6cgZsg-SqcC2PCUCG8ZY0YXLS9WpnGKKjhvwxhkdwtk_lt-H-JTlHshJaA039_4KrRczhJCZCe551xc7f=s2048)

*Container Label text Icon (optional)*

> 图像说明：3 extended FAB elements.

### Container

The extended FAB container is a rounded rectangle that hugs its contents.

The extended FAB grows and shrinks with text length.

![Fixed-width extended FAB, centered, ignoring layout grid.](https://lh3.googleusercontent.com/tXyfJWX7_GREljMGcdr-okyLk0JHKqKYqTsTfgxZGlBbm6uvQNjnm3mFw4C0PCKXrMxyeKLpJ1zEbOVzBkp_xWv4Pb8R1XQ67UI_4BJzHywJ=s1352)

*The extended FAB container hugs the icon and text*

> 图像说明：Fixed-width extended FAB, centered, ignoring layout grid.

### Icon (optional)

An extended FAB's icon should intuitively represent its action.

![Extended FAB without an icon, labeled “Save draft”.](https://lh3.googleusercontent.com/yngMGLyRucNXZRKG2Pfq6VgMODKFRzgB-mxOVZHGl54m7-aGfNJdUaVJOKIaAPCtvAZd1srrtfeEABulSaveN4YaMQZPfC_jMT1WRNVKGtiYgQ=s1004)

*Unlike standard FABs, extended FABs don't require an icon*

> 图像说明：Extended FAB without an icon, labeled “Save draft”.

![Extended FAB with icon only, with no label text.](https://lh3.googleusercontent.com/XVdqvDeZEt6ZZiK2Qb21QHD9HfQCT-oDGNeM0bW-395MT9oHa3UuBoZ3MzWx4jt-UCe6q2i8lGHtEh_9u77uNp2_GOqT38f1PoK3i-Up9pcS=s1004)

*An extended FAB can't have an icon without a text label*

> 图像说明：Extended FAB with icon only, with no label text.

### Label text

The extended FAB’s label should clearly describe its action.

Use 1–2 words at most. Keep in mind that localization may increase the amount of characters and width of the extended FAB.

![Extended FAB with short text “Save”.](https://lh3.googleusercontent.com/bZRiCAZYJSKbEr-a7RyquO-_zVrHVA1hmGOLY5q3-PJj3KuIW9wqPUgGdLN1wG5jnY_Xyrf_qPm8rAP0j6rj_hOfS50ZrPBGbrBlpk2Bpccj=s656)

*Shorten the text as much as needed. Include an icon for additional context.*

> 图像说明：Extended FAB with short text “Save”.

![Extended FAB with wrapping text “Save draft in folder”.](https://lh3.googleusercontent.com/xiHNtMeevqx2ATS3UPjeG4QPzZEbrBo7XWtGFc9tSzfQhLBgpsaUa8Ud6IT39abtJ7wHsmzi-DAsi0lV60ZMxagBSRrJgoKKL5RjiiMyRMjHOA=s656)

*Avoid wrapping or truncating text*

> 图像说明：Extended FAB with wrapping text “Save draft in folder”.

## Placement

![Extended FAB placed above navigation bar.](https://lh3.googleusercontent.com/cOVwClU1vrGLAJFqui1y3Nwfc-g1UizOmFYgLuEzpkldJq34ihcFYGnNw_AICuDZ_yRUy_CYP0iTAHVM5lBOQJ46CU76RMf03myqleBoDQ2b=s1004)

*Place the extended FAB above the rest of the UI, off of elements like app bars*

> 图像说明：Extended FAB placed above navigation bar.

![Extended FAB overlaid on a docked toolbar.](https://lh3.googleusercontent.com/8dbhEJl5zJWkaqkcd5MrzNc5FONLKQGNcSVJXrZOjkI_-YkH7W734d3DEVNfmKa7Bonfxyjlzm1GuD-hTGAVvCz2nOEEGs9bC7tJh1-Jmmae=s1004)

*Don’t place the extended FAB on top of toolbars. It disrupts the consistency of the elevation and surface layers.*

> 图像说明：Extended FAB overlaid on a docked toolbar.

![Extended FAB below an app bar at the top of a mobile screen.](https://lh3.googleusercontent.com/a468DFAjCZ2i2-ZcfEp_yxUTLEKmvbOjv39w0irCCAMYpbuFlzV1YGAY6WWL2rML_OA7_m9GhsQJS-YRENzsPq_zrpGwajMhCkKW7sf4sSg0Yg=s1004)

*Don’t place the extended FAB in the upper half of a mobile screen, as it disrupts the reading of the UI*

> 图像说明：Extended FAB below an app bar at the top of a mobile screen.

![An extended FAB labeled "Confirm" on a dialog to "Confirm your location".](https://lh3.googleusercontent.com/rbvX9a9KJF_SP_pF6EYU-Q0xlJPcAmfrebm7KL0tz4S8q0b--j59kB2ogNVpReQr0_KHeJ85MW-1fg4pXaLQJl1kxEUesXDjG0ZRHN4BLho=s1004)

*Don’t place extended FABs on cards or inside other containers*

> 图像说明：An extended FAB labeled "Confirm" on a dialog to "Confirm your location".

Avoid putting other floating components, like the floating toolbar, on screen with the extended FAB.

![The extended FAB is next to a floating toolbar.](https://lh3.googleusercontent.com/sKIzd9idgZCEv-u3znrbagig791ja4gcun_Y2yq447eUk7HQHYmGHVnY24p4eOx-txU6Gp_i7J0dhgNdwvYcAem_ihNksBrWRbihTjvpC4Q=s1352)

*Floating toolbars can be paired with FABs, but not extended FABs*

> 图像说明：The extended FAB is next to a floating toolbar.

## Responsive layout

The FAB and extended FAB can transform into each other depending on available space and layout.

In a collapsed navigation rail, a FAB would be used. When the rail is expanded, the FAB can transform into an extended FAB.

![Example of extended FAB transforming into standard FAB.](https://lh3.googleusercontent.com/m8cp5Rr1dbjIdJp4y7qPBg14aSbUIFBpNOWDqmg8GNijOWW3KAQifpqiQJGtJekKc-bM5HWPxfgEHnnV4ECj4YFRhyiu0IU-Zar_nSyBqyT0=s1352)

*When space is limited, an extended FAB can transform into a FAB*

> 图像说明：Example of extended FAB transforming into standard FAB.

### Right-to-left languages

Extended FABs should mirror their elements in right-to-left (RTL) languages.

![Extended FAB in a left-to-right language placed at the bottom right of a screen. The icon is to the left of the text.](https://lh3.googleusercontent.com/xxQCsDioZbmSiEd0uf6AiloG_pZjz2sU5yRv7tcr5b5lBVNZHyPIKBLPCs_gGK0Z-WlZvSRgkmyHcSHCoVZ0_OBtoRkoavmFZlkVVs8ruxAz5A=s656)

*Icons should be placed to the left of labels for left-to-right (LTR) languages*

> 图像说明：Extended FAB in a left-to-right language placed at the bottom right of a screen. The icon is to the left of the text.

![Extended FAB in a right-to-left language placed at the bottom left of a screen. The icon is to the right of the text.](https://lh3.googleusercontent.com/pVYnmjHUNqe6SPfFDmkCklu7ylgGvVrVEpif2PnHTlXmEG3D4Vaj6TfeHYyvu_aUpugJbgP1xSUjXn638b3-V0S9g6jd58x69fKzTCCQz4DG=s656)

*Icons should be placed to the right of labels for RTL languages*

> 图像说明：Extended FAB in a right-to-left language placed at the bottom left of a screen. The icon is to the right of the text.

### Breakpoints

In compact and medium breakpoints, the extended FAB should be placed at the bottom of the screen, either center-aligned or aligned to the trailing edge of the window.

![Extended FAB center-aligned on a mobile screen.](https://lh3.googleusercontent.com/uan8IDeDBw9FpQ1LaBWvvnaik0jq_OPA80esF7apfa08D6wIih36nWAnYF9-Aw-itaCSCDq_pLF56Iz9lI6euAK_GqCCEbFPWj3s0s5vqMwk=s656)

*The extended FAB can be center-aligned*

> 图像说明：Extended FAB center-aligned on a mobile screen.

![Extended FAB right-aligned on a mobile screen.](https://lh3.googleusercontent.com/Bt9nOYjY_deyco5ECPaFIcpSoNE6mGYQM3WgLavBcOdLRu920oLpqBMCdtK31wiuyzYP1uqVs3PrzVJDF4x_ZFRrRb9uXmqoiWh6DqllS1JpBA=s656)

*The extended FAB can be aligned to the trailing edge of the window*

> 图像说明：Extended FAB right-aligned on a mobile screen.

In expanded and larger breakpoints, the extended FAB should appear either:

- At the bottom right edge of the window, in both LTR and RTL languages
- Within the navigation rail

![Extended FAB at bottom right of screen.](https://lh3.googleusercontent.com/UPdZsTpKmHKVqZvSm2nEmcXcUzXA9Yg3IKk4dR4C8Uj0mytbMTA8SFzlpVYKOrM_gVK3fnb7Osm1aIYSAiYqH9ZV6zosiYDvsyXfaSPrQJVy=s656)

*The extended FAB can be right-aligned in both LTR and RTL languages*

> 图像说明：Extended FAB at bottom right of screen.

![Extended FAB in navigation drawer.](https://lh3.googleusercontent.com/5m26nUw0xwXvCBodtxSGZwXpZvVup7PVnWNeLG0DrbXlJ-FJsqra7lElXbv9aKKa479OnLvmz8WjdmQvAvFp2PkZSqxyFiT3QszmJeoNw7ga4Q=s656)

*The extended FAB can be at the top of the expanded navigation rail*

> 图像说明：Extended FAB in navigation drawer.

## Behavior

### Appearing

The extended FAB surface expands when appearing on screen using an [enter and exit](/m3/pages/motion-transitions/transition-patterns#e1c2a650-d7a4-4a6d-9025-e6b7845291ed) transition pattern.

[▶ 观看视频：An extended FAB expands when appearing on screen](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm23g68f9-EFAB-A_1.mp4?alt=media)

> 图像说明：Extended FAB appearing on screen.

### Expanding

The extended FAB can expand and adapt to any shape using a [container transform](/m3/pages/motion-transitions/transition-patterns) transition pattern.

This includes a surface that is part of the app structure, or a surface that spans the entire screen.

[▶ 观看视频：An extended FAB can expand and adapt to any shape](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0e6w6vv-EFAB-B_1.mp4?alt=media)

> 图像说明：Extended FAB adapting to various shapes.

### Transforming

The extended FAB can transform into a FAB on scroll to temporarily take up less space on screen.

[▶ 观看视频：An extended FAB can transform into a FAB](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0e6wsqu-EFAB-C.mp4?alt=media)

> 图像说明：Extended FAB transforming into a FAB when the page is scrolled.

### Scrolling

The extended FAB can transform into a FAB when scrolling down, and back to an extended FAB when scrolling up.

[▶ 观看视频：An extended FAB collapses and expands when scrolling](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0e6x271-EFAB-D.mp4?alt=media)

> 图像说明：Extended FAB transforming while scrolling.

When the FAB switches to an extended FAB, the following transitions occur:

- The FAB shape changes
- FAB icon moves to the left
- FAB text label fades in

[▶ 观看视频：FAB switches to an extended FAB](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm23g6lbk-EFAB-E_1.mp4?alt=media)

> 图像说明：FAB transforming into extended FAB.

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/extended-fab/accessibility -->

## Use cases

People should be able to do the following using assistive technology:

- Navigate to and activate the extended FAB

## Interaction & style

To make it easier for users of screen readers to reach a primary action such as an extended FAB, consider placing the action in the upper left region of large web screens, like in an expanded navigation rail.

In smaller windows, the best place for the extended FAB is the lower right corner of a screen.

![On a large screen, the Compose FAB is placed on the upper left region in an email app with the expanded window on the right.](https://lh3.googleusercontent.com/qA52ZMS3KkG1W5v5vsB7gfWvT59s0FIrAHqW0gYHM_0hCLTCBEBDpEKqbfcFfDmc3uU9gelraW2AHMtTtGt0IBf18c6WUJwLndsHzlbheS8r=s1352)

*Extended FABs can be placed in the expanded navigation rail*

> 图像说明：On a large screen, the Compose FAB is placed on the upper left region in an email app with the expanded window on the right.

![In a compact window, the Compose FAB is placed on the lower right region in an email app.](https://lh3.googleusercontent.com/kotT806d-Hyl3Rt-WZ650JKe_4NdyhhxWjWk9FmGkWM1a8nL6nnTousbr_nwlckbKqX38J5cb4KDx0fiDpLLVzIYpPmk3rYzRb0q_RBkPYwV=s656)

*Place extended FABs in an easy-to-reach place that doesn’t obstruct other actions*

> 图像说明：In a compact window, the Compose FAB is placed on the lower right region in an email app.

![In a compact window, the Compose FAB is overlapping other buttons in an email app.](https://lh3.googleusercontent.com/diV9qIeFpo8tw4ArhTfbW7NKJSohqOclvfkVlIL2wIV5qZT-qxdP6V4kUB-18OZtgpTinTKfo1Hg6uYtfOszCYEq29Q3DOBeXF2Hrm6uH24=s656)

*Don’t place extended FABs over another actionable element*

> 图像说明：In a compact window, the Compose FAB is overlapping other buttons in an email app.

## Initial focus

Ensure the extended FAB is prioritized in the overall focus order to create an efficient experience for people who navigate UIs with assistive tech.

On mobile, the focus order may start with the app bar, move to the navigation bar, and then skip past any other content on the page to land on the extended FAB.

When using an extended FAB, both the visible label and icon should be treated as one focusable element. The extended FAB doesn’t need a tooltip because it already has a visible label.

![A focused extended FAB in the lower right region of a mobile screen.](https://lh3.googleusercontent.com/B-Xvrkk9Xil9dIFQ5q59A6eiYnVtFtIW_57JTgqml5BHlFg9zTyGKXYZLfoJLZDGz0wQujvSA_cjjvLlUZWowKDZ1t9ETL-clQ1by6Xls0E5Pg=s656)

*Ensure extended FABs get focus when navigating with assistive technology*

> 图像说明：A focused extended FAB in the lower right region of a mobile screen.

![A focused extended FAB with a tooltip matching the text label.](https://lh3.googleusercontent.com/uhrx6j5wmozGeRdzGAWjnPWvqXsswskmZ5HiZAQfT9DwyMjdcsWnDcnW3NGx974I-I_aNf3zvjOWsmCd2XnFDknYTyqnYHswGdQKv9ZWV7La=s656)

*Tooltips aren’t required since the extended FAB has label text*

> 图像说明：A focused extended FAB with a tooltip matching the text label.

## Keyboard navigation

| Keys | Actions |
| --- | --- |
| Tab | Moves focus to the extended FAB |
| Space or Enter | Activates the extended FAB |

## Labeling elements

To ensure the action is clear, use consistent icons and text labels, such as a **Compos****e**icon with a **Compose** text label.

The icon and text label combination should have one distinct purpose.

The accessibility label must include the same first word as the visible label. For example, if the visible button is **Create**, then the accessibility label might say **Create a new invite**.

![Accessibility labels of an extended FAB.](https://lh3.googleusercontent.com/9VgugbPDMH37kQuPinaKdadmhUyAwV3YZC80AGHa51eE7zQWFqNceY079SyK1MTVqqGxTV1zKWnX2-stg7t9dsAmh4P1mJwJprCjy-wlKGs=s1352)

*The accessibility label reads Compose to match the extended FAB's displayed label*

> 图像说明：Accessibility labels of an extended FAB.
