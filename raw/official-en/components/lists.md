# Lists

> 来源：https://m3.material.io/components/lists ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-12-08T13:03:06.128Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/lists/overview -->

- Use lists to help people find a specific item and act on it
- Order list items in logical ways, like alphabetical or numerical
- Keep items short and easy to scan
- Show icons, text, and actions in a consistent format
- Choose between standard and segmented styles

![1 list contains 3 items, each with a label text, supporting text, and trailing text. A music app shows list items with leading images.](https://lh3.googleusercontent.com/5ilyZp82W4LVbMqJJBJE5p-qQMjUrTtPnN6CHWzpHybquU2crRI77p8awsPjqKDc9LtjD9ta_60o8j7mdysW2ddeBFuWp6zywvaOBIzBglUf=s2048)

*A list item's label text, supporting text, image, and trailing icon can be customized to create a variety of lists*

> 图像说明：1 list contains 3 items, each with a label text, supporting text, and trailing text. A music app shows list items with leading images.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Android / MDC | Android Views (MDC-Android): Expressive | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/List.md#m3-expressive) |
| Android / MDC | Android Views (MDC-Android) | Available | [打开](https://developer.android.com/develop/ui/views/layout/recyclerview) |
| Jetpack Compose | Jetpack Compose: Expressive | Available | [打开](https://developer.android.com/reference/kotlin/androidx/compose/material3/package-summary#ListItem%28kotlin.Function0,androidx.compose.ui.Modifier,kotlin.Function0,kotlin.Function0,kotlin.Function0,kotlin.Function0,androidx.compose.material3.ListItemColors,androidx.compose.ui.unit.Dp,androidx.compose.ui.unit.Dp%29) |
| WIZ_IMPLEMENTATION | Web: Expressive | Unavailable | — |
| WIZ_IMPLEMENTATION | Web | Available | [打开](https://github.com/material-components/material-web/blob/main/docs/components/list.md) |
| Jetpack Compose | Jetpack Compose | Available | [打开](https://developer.android.com/develop/ui/compose/lists) |
| Flutter | Flutter | Available | [打开](https://api.flutter.dev/flutter/material/ListTile-class.html) |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |

## M3 Expressive update

Lists have a new segmented visual style, improved selection treatment, and support for slots. [More on M3 Expressive](https://m3.material.io/blog/building-with-m3-expressive)

**December 2025**

Variants:

- Added **expressive** list

  - Recommended for new designs

- List (baseline) is still available

New visual styles:

- Standard or segmented
- Highlighted selection states
- Flexible slots

Supported platforms:

- [Android Views (MDC-Android)](https://github.com/material-components/material-components-android/blob/master/docs/components/List.md#m3-expressive)
- [Jetpack Compose](https://developer.android.com/reference/kotlin/androidx/compose/material3/package-summary#ListItem%28kotlin.Function0,androidx.compose.ui.Modifier,kotlin.Function0,kotlin.Function0,kotlin.Function0,kotlin.Function0,androidx.compose.material3.ListItemColors,androidx.compose.ui.unit.Dp,androidx.compose.ui.unit.Dp%29)

![2 party planning lists with 2 completed list items each. In 1 list, the selected items are highlighted.](https://lh3.googleusercontent.com/aZQDQrOmxOHKU9NXEhpDljSiecQU610QuWpapWc-wRJETAG_tRuxb4bPO3UCaGL2t22pO5H_EbAUrlXpClKLSLIe9Ls-Yr82QRvn7bdc_NGMHw=s1352)

*Expressive lists feature improved selection states*

> 图像说明：2 party planning lists with 2 completed list items each. In 1 list, the selected items are highlighted.

## Differences from M2 to M3 baseline

- **Color:** New color mappings and compatibility with dynamic color
- **Layout:** Padding and spacing rules are updated to be more consistent
- **Height:** The tallest element within a list item determines the list item’s height - either 56dp, 72dp, or 88dp
- **Alignment:**

  - In most cases, elements in a list item are middle-aligned
  - If a list is 88dp or larger, or contains three or more lines of text, elements are top-aligned

![3 variants of lists in M2.](https://lh3.googleusercontent.com/-ERmIN3ebfcWUsAjwwx7W1CUvVNYOETmEJtLYRBZMA5kXrIkr1KGvg79qpxKSdiMJv2v3u_GUwSoflm12oWSJHmJ9oDjSNJ9NzrfnB6kPXY=s1004)

*M2: Non-standard heights and alignments*

> 图像说明：3 variants of lists in M2.

![3 variants of lists in M3 baseline.](https://lh3.googleusercontent.com/nDpEPooV48YENxWJ1a_yAPBG6bHGNxIgbUm7j_maSqatkWmG7jEiRsAKkXDG3zDz8Kjk8d99heiSVgAT_thookEoWe4wuree1ydyOmyOK6I=s1004)

*M3 (baseline): Standardized heights and alignments*

> 图像说明：3 variants of lists in M3 baseline.

## Specs

<!-- canonical tab URL: https://m3.material.io/components/lists/specs -->

## Variants

### Expressive lists

Use the expressive list variant for more flexible styling, highlighted selection states, and customizable slots.

![2 expressive lists: a photos list on a tablet, and a song list on mobile.](https://lh3.googleusercontent.com/za34_v9MVYFLgx4_LMophxugdmjrYW0gWSPfWtA_ntmDC74Lx_qID9YyOa7IEqJ73xCrYnCAXghjFmDugBK86DdvpEUUKbkfWTYCA2pV5iwt=s2048)

*An expressive list has a segmented style and round corners*

> 图像说明：2 expressive lists: a photos list on a tablet, and a song list on mobile.

### Baseline lists

Baseline lists are still available to use, but don’t have the latest visual style, selection treatment, and slot functionality.
On web, expressive lists are built on top of baseline lists.

[See baseline list specs](/m3/pages/lists/specs#94cf7f4d-fe29-4fab-9aae-a99e9b754329)

![3 baseline list items with square corners.](https://lh3.googleusercontent.com/N4Dqm-y0qh8NW2KuKAqcRAmf_oyfUyeY2HgR3cHvoCwL-cM6j7fuAg97gGrX73Rs25WTv-POEG1ZSlXeyFPRkjhexmngaaSJMDJV0azeZXhV=s2048)

*Baseline list items have square corners and standard colors*

> 图像说明：3 baseline list items with square corners.

| Variants | M3 | M3 Expressive |
| --- | --- | --- |
| Lists (expressive) | -- | Available |
| Lists (baseline) | Available | Not recommended. Use expressive lists instead. |

## Configurations

### Styles

The standard and segmented styles are a visual choice, and don’t affect a list’s behavior.

![A standard list and segmented list in dark mode.](https://lh3.googleusercontent.com/AjWZ3hS3wVVBYsai8chTl-DhNYum8MkyLgX24Q1dLLV43O6P2gRIbTqcrvQMXwyFG9Jai3R-zExVwkBZ5A3QZGW4EryAzfylOS6N0FB1brD8=s2048)

*Standard Segmented*

> 图像说明：A standard list and segmented list in dark mode.

### List selection

A list can have only one selection mode at a time. For example, a single-action list can change to a multi-select list, but can’t be both at once.

![A single-action list with 4 items and no additional actions.](https://lh3.googleusercontent.com/b5GgNFwCct9zCo3T-5FIclsjz95tsQWzwwptHqyfIs9ooGmMg8C4FLlknKKmivn_ho5bbYRLRnaxophUvZLmKrLqm1bkGF4tEyHNR4_CObV0og=s1004)

*In a single-action list , each item is a single tappable area*

> 图像说明：A single-action list with 4 items and no additional actions.

![A list with 4 items. Each item has 2 trailing icons for additional actions.](https://lh3.googleusercontent.com/YZNJPefhDxEZHejO2AZtRcJlJmExP5SKLT5whDkHInauUNxfIgYBOXhlhXukAnjNfZRDhVUlk5fRz8QNgGAWqUaDPYkKANg3ZJ1vyK0GXZA=s1004)

*Multi-action list items include a primary action, and one or more secondary actions*

> 图像说明：A list with 4 items. Each item has 2 trailing icons for additional actions.

![A list with radio buttons and 1 item selected.](https://lh3.googleusercontent.com/Ae4NqbHq-42wYyqeQJBm-w2bCH9I5IQyRRlx1_EB59pHQQWtYHBqT-cGphkKJ72hzXOQTNwRKFGybc2fiqf5PR7-Z95s7i3ag5GiFypTLKbnLg=s1004)

*A single-select list*

> 图像说明：A list with radio buttons and 1 item selected.

![A list with checkboxes and 2 items selected.](https://lh3.googleusercontent.com/4oFMb4hREp_LqkREAM0K-TBBQ4qJDceF-v1lZqPiCI-ya1MuNkuO1AyWPUhwTpxljqTqpUDIy0j4v1cdbwJ9VegJGAihuvHqEqtdfrE_tBFU5A=s1004)

*A multi-select list*

> 图像说明：A list with checkboxes and 2 items selected.

### List interactions

Lists can:

- [Expand and collapse](/m3/pages/lists/guidelines#90a236ee-b587-4361-8911-34006f25a6f1)
- [Swipe to reveal](/m3/pages/lists/guidelines#01204f7d-ce32-4739-aece-e95db24858c9)*

[More on list interaction accessibility](/m3/pages/lists/accessibility#a6f937f5-3e1f-4db4-ba35-ac6dd9fef140)

[▶ 观看视频：A list can expand to include multiple items](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fm3%2Fimages%2Fmshrflwe-GM3%20-%20Expressive%20-%20Specs%2008%20-%203P%20-%20v01%20(2).mp4?alt=media)

> 图像说明：1 list item expands into a list with 6 items, then collapses.

![A list item is swiped, and reveals 3 more actions.](https://lh3.googleusercontent.com/7CIUKy6Fim2680D81iGn6XanxNoVlnFioAJfyYiwtTyF2xh2_RvyyLsLSFZoUj6LRfn6MVEyvaHyv_W0q2Al0pNkZL2JYjKuWHfF8q1vLvk=s1004)

*A list item can be swiped to reveal more actions*

> 图像说明：A list item is swiped, and reveals 3 more actions.

| Category | Configuration | M3 | M3 Expressive |
| --- | --- | --- | --- |
| Styles | Standard | Available | Available |
| Styles | Segmented | -- | Available |
| Selection modes | Single-action, multi-action, single-select, multi-select | Available | Available |
| Interactions | Expand, swipe* | Available | Available |

* Swipe-to-reveal interactions are only available on Android Views

## Tokens & specs

Use the table's menu to select a token set. The **common** set combines baseline tokens with new expressive shapes and sizes. The **expand** set has tokens for the expand interaction. [Learn about design tokens](/m3/pages/design-tokens/overview)

_Interactive component token table (List - Common, List - Expand) archived as `raw/source/dsdb/TOKEN_TABLE.6c818a16475113bd.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Anatomy

![Diagram with 10 elements that can be included in lists.](https://lh3.googleusercontent.com/Sa8xghsBnkEPnF8eS5BsRjuohsdTmqbkr_f1sENLSXj6Vvj60a-fAE32n9nUI8ErJeIbxkQPPl7wExD8qwxOM1aUbjPPV60s-E5vfR6EN6i7=s2048)

*Container and label text are required. All other elements are optional: Container Overline Label text Trailing text Supporting text Trailing icon Divider Leading avatar Leading icon Leading media - image or video*

> 图像说明：Diagram with 10 elements that can be included in lists.

### Flexibility & slots

The [M3 Design Kit](https://www.figma.com/community/file/1035203688168086460) includes lists with custom slots for designing flexible item layouts. Think of a custom list as a container with three different slots: leading, content, and trailing. Each slot can hold a different element.

#### **Slot accessibility**

Slots are not accessible by default. Consider the following:

- Elements must follow the rules, structure, and interaction patterns for lists
- Use standard list item padding
- Target size must be at least 48x48dp
- Don't add interactive elements that make the list item difficult to navigate, especially for people using screen readers

[More on required accessibility guidelines](/m3/pages/lists/accessibility#538f23f7-689c-4516-bfc8-5f6933a43f5e)

![A diagram with leading, content, and trailing slots.](https://lh3.googleusercontent.com/xpDca9BbXlTiv20zpU4gfBwt6MkKXaY5ZNLRcxAljGC5QsVXgH3mKaHiaEI6okSs2gUhacnLEdM2zCIC5raKpqBZl476yJ8Qchx5bxvt6Kywwg=s1352)

*Reserve the use of slots for use cases that maintain the list’s accessibility and functionality Leading slot Content slot Trailing slot*

> 图像说明：A diagram with leading, content, and trailing slots.

> Caution: warning Caution: Slots require custom code implementation that you must create and maintain

The **leading** and **trailing** slot positions must be a smaller width than the **content** section.

1. **Leading slots** can contain:

- Elements: Avatar, checkbox, icon, image, radio button, switch, or video thumbnail
- Customizations: Badge* or larger image

2. **Content slots** must be the largest-width slot and can contain:

- Default content: Label text, supporting text
- Optional add-ons: Badge*, icon, in-line label, or more text elements
- Avoid long lines of text to preserve readability

3. **Trailing slots** can contain:

- Elements: Checkbox, icon, icon button, radio button, or switch
- Trailing text

* Adding badges isn't supported on web

![Slot diagram showing slot placement in the middle of the list.](https://lh3.googleusercontent.com/vR7IVSUFnit-WdHURBDXg61_0KrDmKd5y5fAkH8xtnnzeM-K6jJ1iRp5iRQ-x9GYlvUrCZ9g-pGvMG-j9fnX6jPCKv5LUsDxTGLWKaIf7HvU=s1352)

*The content slot must be the largest section, placed in the middle of the list item*

> 图像说明：Slot diagram showing slot placement in the middle of the list.

#### Selection lists

For selection lists, use only one selection interaction per list item.

![A selected list item with a checkmark in the leading slot.](https://lh3.googleusercontent.com/_cCLtqaTv3_VJ2Su5-NcT91PPqYvyAFZeK-5w0av-NbLChQrKPvD3HSBWsc6adlc9M1DQGkIVd_eisASsmoVyA_2nO23ObPXfcuLp6O9sMU=s656)

*Use only one selection interaction per list item*

> 图像说明：A selected list item with a checkmark in the leading slot.

![A selected list item with both a checkmark in the leading slot and a bookmark in the trailing slot.](https://lh3.googleusercontent.com/7ikqKMFSD3KqUsrjy_D0FguVESN7UimX34YCtDgR8Cqm5sbof9nysVBBnBgjQukuuXjAQooDRC5mtopWMuGcpNL6TIQDNjGzQ3fkSDJVFfLZrg=s656)

*Don't use multiple selection interactions in one item*

> 图像说明：A selected list item with both a checkmark in the leading slot and a bookmark in the trailing slot.

## Color

Color values are implemented through design tokens. For designers, this means working with color values that correspond with tokens. In implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview)

![10 list element color roles in light mode and dark mode.](https://lh3.googleusercontent.com/ARd2jFHJp7QY8tjQqnTd9qITF5sD6WqWXpapVsC25_-ej0okbpB1kkGYkJ8V7jSl-iFv0cW18ZGseOUM3x1CqZflXxkdU7T4znEQ0bJ3qCvx=s2048)

*List color roles used for light and dark themes: Surface On surface variant On surface On surface variant On surface variant On surface variant Outline variant Primary container On primary container On surface variant*

> 图像说明：10 list element color roles in light mode and dark mode.

## States

States are visual representations used to communicate the status of a component or an interactive element. [Learn more about interaction states](/m3/pages/interaction-states/overview)[More on list focus](/m3/pages/lists/accessibility#f7e067e1-722f-40c5-a95a-63929869bf3e)

### Default list items

![6 default list states in light and dark mode.](https://lh3.googleusercontent.com/WfsQdzz9ydTMtaG8lRdHEb8GmuDilZ3RVX7fNys6QemgIc3Euv0bnB2eKnFMZNxvApj-l2ZNNVTtCrgdS3CfuR6FmBFEv8ppLObmmykaM6yO=s2048)

*Enabled Disabled Hovered Focused Pressed Dragged*

> 图像说明：6 default list states in light and dark mode.

### Selected list items

![6 selected list states in light and dark mode.](https://lh3.googleusercontent.com/plktb9RXA8a9SyxyQIpnF8qX_hMwZP0_SIXh-vuSRreRX9e8DbpLs90qXW4rIrtZyNyTmEbJTYmenlpK0EjS_q6HyaoZmb4ERojsZU2trNc=s2048)

*Enabled Disabled Hovered Focused Pressed Dragged*

> 图像说明：6 selected list states in light and dark mode.

## Measurements

![Size and padding measurements for list items.](https://lh3.googleusercontent.com/i93JWmCnwH8J71-rjNfpGP1SCy_v1gjfHOkLAph3y86kvhmpo9uT_x75vfDsKz_NxDbnt9C5GWA4xX0rba-hRzTmxtfWPw-zncFBcbmzKiLm=s2048)

*List item alignment, padding, and size measurements. The icon button height is dynamic, and automatically adjusts to fill the list item height.*

> 图像说明：Size and padding measurements for list items.

### Shape morphing

When a list item is selected, the corner shape changes to highlight the active item:

- Unselected corner radius: 4dp inner, 16dp outer
- Selected corner radius: 16dp

![A 3-item list. The middle item is unselected, with a 4dp corner radius.](https://lh3.googleusercontent.com/ZP5JjdhEst35JLSuCdpnHvXs58yyjQdBREYdsNON0wtg-iHRjNtjvaPF6ekO3e3ceRrJWfJrP0ZfMVZ2EKbIqmfaRTuupnuHkDOkn1zwGORY=s656)

*Unselected list items have a 4dp inner corner radius, and 16dp outer corner radius*

> 图像说明：A 3-item list. The middle item is unselected, with a 4dp corner radius.

![A 3-item list. The middle item is selected, with a 16dp corner radius.](https://lh3.googleusercontent.com/UeCgyEiHh76y34mk1S7ebdWal471s5Yjj34uWFbNb0sEgl-iICDps6JeHuje-47Lb8h1F1ii1GsWSra-8nEeqSH5Mp1R4KVCD_ff9IU9Bagi=s656)

*Selected list items have a 16dp corner radius all around*

> 图像说明：A 3-item list. The middle item is selected, with a 16dp corner radius.

## List (baseline)

The baseline list variant is available and continues to work in existing products. However, the [expressive list](/m3/pages/lists/specs#ebf87f58-d5bf-4cb5-a856-d2bb104eec4d) variant is recommended for new designs.

### Tokens & specs

Baseline list tokens are in the **common** token set. Note: This set also includes several expressive tokens.

_Interactive component token table (List - Common) archived as `raw/source/dsdb/TOKEN_TABLE.6c818a16475113bd.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

### Color

Color values are implemented through design tokens. For designers, this means working with color values that correspond with tokens. In implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview)

![9 baseline list element color roles in light and dark mode.](https://lh3.googleusercontent.com/c7bwcYNZe1HFiYuQW2r1uEEhDr_8PMPrgH911ney_P2AQnEZ64a34YKs47JbQnNjPbrtMfhw0FA7oQ3T1Euqx9HQ45ItoppUNl_7LUN5dX8=s2048)

*List color roles used for light and dark themes: Surface On surface On surface variant On surface variant On surface variant Outline variant Primary container On primary container On surface variant*

> 图像说明：9 baseline list element color roles in light and dark mode.

### States

States are visual representations used to communicate the status of a component or interactive element.

![6 baseline list states in light and dark mode.](https://lh3.googleusercontent.com/5lf9R5VeSpT9MZ52tQ1Gr9G6LJSo3T61BAkwRTHYYL4e0_ymdXq3TFfAieV8fBpokbyEkAP1dql3Z23YsmOgHwTzZclYa1v5eLG9J7lTYcJu=s2048)

*1. Enabled 2. Disabled 3. Hovered 4. Focused 5. Pressed 6. Dragged*

> 图像说明：6 baseline list states in light and dark mode.

### Layout

#### One-line lists

![Alignment, padding, and size specifications for baseline list items with 1 line of text.](https://lh3.googleusercontent.com/miRLDzfc-ZIBMbzfFek4PLGtMh3XK6ZStYHYHBJV0y_7fIYBptjCY-B7ycWiACODe-dCehQFCuMA0A9HamHoiFkKKlBR7W2noBruYKV9qzg=s2048)

*Baseline one-line list alignment, padding, and size measurements*

> 图像说明：Alignment, padding, and size specifications for baseline list items with 1 line of text.

![Measurements for a 3-item list with 1 line each.](https://lh3.googleusercontent.com/khpu5JdGUDNFXqPEgOJ5ZWoXXvptYxD57jKRlck-ECQ1ge8a4pIcPdajOsbR3theeOCNLC8HoON7F71IWL5LsM5dFl_74zbveiiwPsZnriIqtQ=s2048)

*Baseline list item measurements and padding*

> 图像说明：Measurements for a 3-item list with 1 line each.

#### Two-line lists

![Alignment, padding, and size specifications for baseline list items with 2 lines of text.](https://lh3.googleusercontent.com/LxLM2jQt0STwJFF6mM7jaAxeP09Gu8KXxM8a2gg_tCprAziEoUSMbqhONXIWU-yKoahTjXATtmhpqTaSxfe7x7UoAhhTD157g0YkJwJS-tse=s2048)

*Baseline two-line list alignment, padding, and size measurements*

> 图像说明：Alignment, padding, and size specifications for baseline list items with 2 lines of text.

![Measurements for a 3-item list with 2 lines each.](https://lh3.googleusercontent.com/UIM_5cKOrqy1Jgy2wF6ND6qMT0cXmrXlqkqpSr1hUtJoShVECpFJt1jn39e7aoczco9L3ABwR7O4gd366Fdwg7tfQnWGas_8LRAM0LWM7z0NRg=s2048)

*Baseline list item measurements and padding*

> 图像说明：Measurements for a 3-item list with 2 lines each.

#### Three-line lists

![Alignment, padding, and size specifications for baseline list items with 3 lines of text.](https://lh3.googleusercontent.com/eoubrmM-Nl9VlpagzZuJBlQ7Ze1c-LjzmdIfk2sIxw16gjTgSUXdPTTLa1P1o1klSZk9SP6JZjG3BrVkBCnvatvekRTyo1Qkq2SoN5eSHEWy=s2048)

*Baseline three-line list alignment, padding, and size measurements*

> 图像说明：Alignment, padding, and size specifications for baseline list items with 3 lines of text.

![Measurements for a 3-item list with 3 lines each.](https://lh3.googleusercontent.com/mX9bAsTDGyRcmgR60R9k2JBak4FqR4Iq5BHj_D9vHhsd3GwzcWjsnjvUzz4UDdrcd4KZE27gqKYtovW1ejGeDrnmqzdeoUULLnR8dLqTLZsf=s2048)

*Baseline list item measurements and padding*

> 图像说明：Measurements for a 3-item list with 3 lines each.

| Attribute | Value |
| --- | --- |
| Label alignment | Center |
| Label alignment when height is 88dp or taller | Top |
| Label left padding | 16dp |
| Leading element alignment (vertical) | Center |
| Leading element alignment (vertical) when height is 88dp or taller | Top |
| Leading element left padding | 16dp |
| Leading icon alignment (vertical) | Top |
| Leading icon top padding | 8dp |
| Leading icon top padding when height is 88dp or taller | 12dp |
| Trailing element alignment (vertical) | Center |
| Trailing element alignment (vertical) when height is 88dp or taller | Top |
| Trailing element left padding | 16dp |
| Trailing element right padding | 24dp |
| Padding above/below divider | 0dp |
| Targets | 48dp |
| Divider full-width | 100% |
| Divider inset left padding | 16dp |
| Divider inset right padding | 24dp |

### Configurations

#### Leading avatar

![1, 2, and 3-line list items with and without a leading avatar and trailing checkbox, in dark mode.](https://lh3.googleusercontent.com/YtV6g40j9-XQCPCAVu67QZhyyBxdzXse8Aq4zgVnIWxg5eL0YP-62b5XRWhoQFLGZ77XDbPLnnLnc6cQrbdVy0vdd5Qop9rt2L0vbVMrGlw=s2048)

*With leading avatar With leading avatar and trailing checkbox*

> 图像说明：1, 2, and 3-line list items with and without a leading avatar and trailing checkbox, in dark mode.

#### Leading image or thumbnail

![1, 2, and 3-line list items with and without a leading image and trailing checkbox, in dark mode.](https://lh3.googleusercontent.com/7K4R5eQvQLtvBGZ8iDlPrwl6-HftUdcPx0S6MRj8QLMuQMLlHQXj0EYkvlawvcIQOlaTsf1CAq8GIXC-zPanjI8B5o0Wznt8P_Os0Bir_Fq92A=s2048)

*With leading image With leading image and trailing checkbox*

> 图像说明：1, 2, and 3-line list items with and without a leading image and trailing checkbox, in dark mode.

#### Leading video

![1, 2, and 3-line list items with and without a leading video and trailing checkbox, in dark mode.](https://lh3.googleusercontent.com/811g1L2vKGQ0BTtqAoZPO-jApLgGPEDiV-7oi308iwDk-GrwrWTuQmCkNSok5-5XqCp7iNaldpc6cnpOL2Xe1RfUSfURXuucBF8O5k5WUomf=s2048)

*With leading video With leading video and trailing checkbox*

> 图像说明：1, 2, and 3-line list items with and without a leading video and trailing checkbox, in dark mode.

#### Leading icon

![1, 2, and 3-line list items with and without a leading icon and trailing checkbox, in dark mode.](https://lh3.googleusercontent.com/F_D2HGWtWYSMxDVgfkIRpfgvy8O26m5Gq1uzE8tvEuo9m9sMLfRhcnuVfZSE6hyxoICYNuSzjIfA1yRVpcXvaJG1b02lEpkYn-l0scGCQTmt=s2048)

*With leading icon With leading icon and trailing checkbox*

> 图像说明：1, 2, and 3-line list items with and without a leading icon and trailing checkbox, in dark mode.

#### Text-only

![1, 2, and 3-line text only list items with and without a trailing checkbox, in dark mode.](https://lh3.googleusercontent.com/0D-xONvUbyoPV0EMlMrBItgWHQXbW1IV2dBVpIslSFeHc0mUoHbJsP3y9on5ym7Ch1ICbFcFH7026UzSdnQvTABrsRQhYe8yRiG2imFaK00=s2048)

*With text only With text and trailing checkbox*

> 图像说明：1, 2, and 3-line text only list items with and without a trailing checkbox, in dark mode.

#### Leading checkbox

![1, 2, and 3-line list items with and without a leading checkbox and trailing text, in dark mode.](https://lh3.googleusercontent.com/3pOgKx-2m1N3ewCJ-joHRZ0IFwf-GHaxzimTyF_4-SYx_80TL6UnaBywa7ogFoCCil_KQgEFXoNmwKuXP_6dGsFC0uMqCLGE5qQpUqHOGdrxZQ=s2048)

*With leading checkbox With leading checkbox and trailing text*

> 图像说明：1, 2, and 3-line list items with and without a leading checkbox and trailing text, in dark mode.

#### Leading radio button

![1, 2, and 3-line list items with and without a leading radio button and trailing text, in dark mode.](https://lh3.googleusercontent.com/-Eph6i5PJ8k8D5ABIpITkh-WLe2a-gMsM-sq2qCDM1cFBVfQN3FGAYAwiryrXRkrF8-8Q3Exypco2Ir4iP0s0IRbZ_n-ZvFI2ZTuNUzz7bs=s2048)

*With leading radio button With leading radio button and trailing text*

> 图像说明：1, 2, and 3-line list items with and without a leading radio button and trailing text, in dark mode.

#### Trailing switch

![1, 2, and 3-line list items with and without a leading icon and trailing switch, in dark mode.](https://lh3.googleusercontent.com/6qcPlbTkPuUN2vByfw3QiZU3_haTWYgitgstbbYGI9ugO1r8LknZ2RPovveQ18B9EOKQNu5robyVqrQs0AvZchLuQXeckUeWZEn2meby2vkA=s2048)

*With trailing switch With leading icon and trailing switch*

> 图像说明：1, 2, and 3-line list items with and without a leading icon and trailing switch, in dark mode.

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/lists/guidelines -->

![3 list items show different layout options, with varying sizes of elements in the leading slot.](https://lh3.googleusercontent.com/oeCxmhD4mOgNJ3GHUMLmo95RgX-pqcb0uAnL2t9xNDlqQKk_1-zxHaErPQFdYe7PsoPOko2IurKseWvTC5rj0ReFPzwbxJ2AqeBqkI9BLXlB=s2048)

*Lists can include a range of layout combinations: Leading images, videos, icons, or avatars Trailing text, icons, or icon buttons*

> 图像说明：3 list items show different layout options, with varying sizes of elements in the leading slot.

## Usage

Lists are vertical groups of text, icons, images, and other elements, optimized for reading comprehension.

List items can contain multiple actions at once, like selection, icon buttons, overflow menus, and more.

![3 list items with avatars using different expressive shapes.](https://lh3.googleusercontent.com/vZ63GvTDiG4D4x3WS08_ODkeUMuRsXbK9zpP986QhgeKK19hj34-eGe0paGG4d2bazvTtKHEa3M_pDaNS-Kr6_D84Kb2zqnJ73m665wRaKlf=s1352)

*A clear visual hierarchy makes lists easy to scan and read*

> 图像说明：3 list items with avatars using different expressive shapes.

Use lists for communicating or selecting discrete items, such as choosing from a set of colors.

![A list of colors with Periwinkle selected.](https://lh3.googleusercontent.com/I6RHIWaXaqRTwL1SR3xwV--52D1Y9DHdqIGbGvccdQc3NGIrF0TCH-YbtNyDgOsHInn6wFgBsk_KMkLi2hgN1RY10m0RSRYFSQD--T3XsSehXA=s1352)

*Lists are an organized way to add imagery and supporting elements to selection. In this color selection example, the list contains color swatches, color names, and a checkbox action.*

> 图像说明：A list of colors with Periwinkle selected.

A list should be easy to scan. Any element can be used to anchor and align list item content.

Place supporting visuals and primary text in the same position in each list item.

Don’t vary the position of elements within a list.

![4 versions of the same list highlighting avatar and text alignment.](https://lh3.googleusercontent.com/URE0QTfPe42nM5Wdjc9SxEiUwm-YMAnw-220nrTVasa_QlWWz8SMy7nxw7I78pAbQZOGmsHtOtjYpFOpmCEkChaVclfPCR9fFORsDal39xFE=s1352)

*Sample list Content placement in a row Supporting visuals are aligned for easy scanning Primary text is aligned for easy scanning*

> 图像说明：4 versions of the same list highlighting avatar and text alignment.

List items can adapt to different lengths of text:

**Label text only**A list item can contain a single line of label text. If the text doesn’t fit on one line, it can wrap or be truncated.

**Label text with supporting text**A list item can include supporting text below the label text. Both the label and supporting text can wrap or be truncated.

![3 lists show items with label text only, label text with 1-line of supporting text, and label text with 2-lines of supporting text.](https://lh3.googleusercontent.com/SoVxufmtnhmYwa7Rp2DrYVfHgsYNh3S8kGDaUN2czbJtvflnXb7dIuozLeXwadXI4KzToIYkpc2YNwXk6ugntvZmFl6xq3SuZGYmn49NcPVQEw=s1352)

*Three examples of list item sizes: Label text only Label text with supporting text on one line Label text with supporting text that wraps to two lines*

> 图像说明：3 lists show items with label text only, label text with 1-line of supporting text, and label text with 2-lines of supporting text.

## Anatomy

![List diagram with 10 elements.](https://lh3.googleusercontent.com/-8MqwReKqpH1jfhISu-4U5dbZdXaRCw19loQNmhTOu3QQF-oPtN_yinb06GpjzNcKQHBszSx_6mJqdkv7g3Eg8_SULbkjEaunWi2h-QBXSG-=s2048)

*Container and label text are required. All other elements are optional: Container Label text Supporting text Trailing text Trailing icon Trailing selection control - checkbox, radio button, switch Leading avatar container Leading avatar text Leading icon Leading media - image or video*

> 图像说明：List diagram with 10 elements.

### Container

List containers hold all list items and their elements. List item size is determined by the tallest element within the list item. [See layout measurements](/m3/pages/lists/specs#1824b94d-7d17-4a29-889f-d277037a1313)

When a list item features an image, consider customizing the container color to use a content-based color scheme. This should be applied to either the enabled state or for an interaction.

[▶ 观看视频：A list item can include a leading image and a vibrant color](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmiewwh4p-GM3%20-%20Expressive%20-%20Guidelines%2007%20-%20v02.mp4?alt=media)

> 图像说明：A song list with a leading images. When selected, a list item’s container matches the image’s color scheme.

### Label & supporting text

Keep label text brief.   
To ensure list items are scannable:

- Limit supporting text to one to three lines
- Truncate supporting text, depending on screen size

[See adaptive guidance](/m3/pages/lists/guidelines#561cc637-aa43-4055-be1e-0716faeef7af)

![A list item with a leading image, concise label text “Art events”, and 2 lines of truncated supporting text.](https://lh3.googleusercontent.com/EoD4DfBRAlsz4w1KjpcDHdt6yd43BADKkM2rxJZKTZNgCpCOXGMdQYgWglNa7Kk5TPljzHxmDIIppHJhrjRxHhA5dyrD72VDFpdDMl2NauB1GQ=s1352)

*Limit supporting text to one to three lines*

> 图像说明：A list item with a leading image, concise label text “Art events”, and 2 lines of truncated supporting text.

### Icons

**Leading icon**
A leading icon should provide a quick visual cue that relates to the item's label text, helping people scan the list.

**Trailing icon**
A trailing icon shows an item's status, like locked or pinned. It isn't interactive.

To add a trailing action, use an icon button instead. Use [selection controls](/m3/pages/lists/guidelines#b40fa0fa-91da-4dd0-baa4-fe4010a7b53c) to let people select an item or turn a setting on or off.

![A list of items with leading and trailing icons on a mobile device.](https://lh3.googleusercontent.com/mYuxanb1ipBIJqiesp37I7-du47Q3PciF5mnLLgDbuzKl5_iU_2IQvMn-lKT6ggkOMY6grMqgqEf4ooPzTFKR9l9RNPxKz6Lfuwx4MuVkWOY=s1352)

*A leading icon should relate to the label text A trailing icon shows status, like a locked or pinned state*

> 图像说明：A list of items with leading and trailing icons on a mobile device.

### Leading media

List items can contain a leading avatar, image, or video. Anchor visuals to the leading edge of the list to improve scannability.

Leading video thumbnails can open a video player or even play within the list.

![A list of plants with images at leading edge.](https://lh3.googleusercontent.com/jbwFEOLU2l10IiFjb9VVYc_ska095ejcGZ5-mk2oHvAFWNO9ehyzr4zB9hbOMnShTta8zsMLJw6zt27UVQvL-RIHKV3PRAwLLydFBP0HASxo=s656)

*Place supporting visuals, like thumbnails, at the leading edge of a row to improve scannability*

> 图像说明：A list of plants with images at leading edge.

![A list of plants with an image in the middle of the row makes it difficult to align the name and price.](https://lh3.googleusercontent.com/NIp4wqlm3gLnvXVywtUnK3GPdbgsEnXSF1nEQqyrcU2w5dj4IkFjzmGTGf0Mm2DamNIQUChYAQ4DRDSXHYB0_e0ZTHp_iTxJfddwkDSsa9g=s656)

*Avoid placing visuals in the center of a row because it makes the list difficult to scan*

> 图像说明：A list of plants with an image in the middle of the row makes it difficult to align the name and price.

#### Avatars

List items can include images in circular or expressive shapes to represent a person or entity.

Use square or rectangular images for other content, such as products or videos.

![List of contacts with avatars with a circular, expressive crop to indicate a person.](https://lh3.googleusercontent.com/yzH_kxU2jcdxixacMWN2WmGraGFqwNtCAQPPaqgdpdHev-5GO-3Z7tQHcxW1tbti72tKELa3C2agMD1S-8YjeNUuEErIqyJnC7cw3pGSuI3a=s1352)

*Use an expressive, circular avatar to represent a person or entity*

> 图像说明：List of contacts with avatars with a circular, expressive crop to indicate a person.

#### Primary & secondary action areas

Use size and color to draw attention to the most important aspect of the list item, usually the primary action area or key content.
[More on multi-action lists](/m3/pages/lists/guidelines#db85439b-0e67-43b0-a2dc-61395738af64)

![A folder icon in the primary action area takes up the full height of the list item.](https://lh3.googleusercontent.com/BTAK2knx6SGZap40sIIdSE-Mx2ef_ieYBTyj1QpGmKo0YuAgXEYVBZEJf3NpddcM7Ig0HFpXvZg5Nb1cLAaVtQvUTtrWnDhWIo9ghNIRhCDp=s656)

*The primary action takes up more space: 1. Primary action area 2. Secondary action area*

> 图像说明：A folder icon in the primary action area takes up the full height of the list item.

![A list item has an avatar in the more distinguishing content position on the left, and “15 mins” trailing text on the right.](https://lh3.googleusercontent.com/-o81W7gWIFhMfMQuzElEnQ-cduspMrAFcG8NAu_ODk_wTjOiCbqsUmp4nlIIaIcmGlItN64pOVN5wxrQEnwu0fT7LaWi2LfFW9EZHq5zJUU=s656)

*Align content by importance: 1. More distinguishing content 2. Less distinguishing content*

> 图像说明：A list item has an avatar in the more distinguishing content position on the left, and “15 mins” trailing text on the right.

### Trailing text

Trailing text can provide additional meta-information about a list item, such as a price, count, or other details.

![The date “Nov 17” as trailing text in a concert ticket list item.](https://lh3.googleusercontent.com/uNgsRQWc7Zc0KnLv54c80us5aeT7ZOutEA3CZ1iSXlLx81goDsYRRVc6voFWrVu7HrzUq9GPxKzUde_OqMwcy6nNO8QyX-s7QYUBt-pPdWWr=s1352)

*Use trailing text for supplemental details, like a price, count, or date*

> 图像说明：The date “Nov 17” as trailing text in a concert ticket list item.

### Selection controls

Selection controls display list item actions. Position controls at the leading or trailing end of a list item:

- Use checkboxes to select multiple items
- Use switches to toggle settings on or off
- Use radio buttons to select a single item

![3 lists with different selection controls.](https://lh3.googleusercontent.com/snBqgegKFzxM2JO3cgDZOWRPrZ5V-h8S8NJaZUAQLBoGrv0teB1V-WWe2LsNeP_LjoYDAIKI8kLzUvtjB2XVQmPnKrYSSFYoGudnOEtz7gx2=s1352)

*List items with: Checkboxes Switches Radio buttons*

> 图像说明：3 lists with different selection controls.

### Gaps & dividers

Gaps or dividers can separate lists into items and groups:

- Use **gaps** for contained lists. Gaps leverage expressive shape and containment tactics.
- Limit **dividers** to uncontained or complex lists, only when a stronger visual separation is necessary.

![Filled list items in an inbox separated by gaps.](https://lh3.googleusercontent.com/jazNfSHAo9unB_bS9p8kM9TWfIE7CPFe5q_a35QTGWeIy2ZHItbxIt7tYOsgcQJb88xeu2L0BRkm88Zmf7RsBQvfww2BD29o358gIKkKJc9p5w=s656)

*Use segmented gaps and filled list items to define a list group*

> 图像说明：Filled list items in an inbox separated by gaps.

![An uncontained list with city names separated by dividers.](https://lh3.googleusercontent.com/hHnDwzurNJlrSaP40bHTabLwGdjW4VN7ZK5CUlRpKd8igAu-yoVv0fE6SbxYIfpxT5y8EVHmsiBwaM5yO4r_-nMvKgL-nPXRRhG7-I6DAPw=s656)

*Limit the use of dividers to uncontained lists*

> 图像说明：An uncontained list with city names separated by dividers.

## Adaptive design

### Line length

In fluid layouts, avoid excessively long lines of text when expanding containers and text-heavy components. This often means changing margins and typography properties as the container scales.

![4 list items with 2-line supporting text have adjusted margins to preserve readability.](https://lh3.googleusercontent.com/Wx13heC6fUB3mMvsuGPbluQidNmk9YsnA0tAL4kVsK5dd7I7WWUIR9mYjlTsZcJuEej4M_2rnIIcA9jOtJsqhM11En8VvZuxpka31Cbef5Bh=s1352)

*Adjust margins to create a more comfortable line length for reading*

> 图像说明：4 list items with 2-line supporting text have adjusted margins to preserve readability.

Adapt the width of the list container based on a line’s length, or by switching to a multi-column layout.

![List items in a 2-column layout, with each item showing text preview.](https://lh3.googleusercontent.com/gKwFz3PbWV0N3-647bttXUWI-DQ0G5FJwWOpjOp0KMjtQDzV9IBqTvSdlMu_NOPpWVcgWA0sx9OkIn-mBS6sjCG298Py9qWe2cBJ2G11AseXJg=s2048)

*A multi-column layout can help break up content when needed*

> 图像说明：List items in a 2-column layout, with each item showing text preview.

The ideal line length for text is typically between 40 to 60 characters, but large-screen devices can accommodate up to 120 characters per line. If a line of text is close to 120 characters in length, consider increasing the line height to improve readability .

![List items with elongated line length.](https://lh3.googleusercontent.com/-Wn77RkMsXOSISelEGQfe9Y2LcqjKtZKuLYTUWNi4Km2Go-5xXC55wDBQLADu9jaz4a94kAXQfUxiBFHu2wTkyn5DXJJZJw67T52h-1UjeaZ=s2048)

*Don’t scale components without adjusting other affected areas of the screen, such as text length. This can result in line lengths that make reading difficult.*

> 图像说明：List items with elongated line length.

A list with a compact breakpoint can become part of a two-column layout at an expanded breakpoint, adjusting the amount of information shown in each list item.

[▶ 观看视频：Reduce the amount of information shown at compact breakpoints](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmif043uk-GM3%20-%20Expressive%20-%20Guidelines%2022%20-%20v02.mp4?alt=media)

> 图像说明：Animation of a list on mobile and the same list adapted into a 2-column layout on desktop.

### Adapt list elements & layout

Lists can change their layout to adapt to different breakpoints. This affects the size and placement of content.

For example, a list at a compact breakpoint can adjust margins, spacing, or density to better fit an expanded window.

[▶ 观看视频：On larger screens, lists can show more content, like supporting text and larger imagery](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmif0dffm-GM3%20-%20Expressive%20-%20Guidelines%2023%20-%20v02.mp4?alt=media)

> 图像说明：Photo list on mobile expands to allow larger images and longer descriptions on a tablet.

### Swap components

Lists are just a compact composition of images, text, and actions. Other components, like cards and carousels, use the same elements but take up more space.

At larger breakpoints, consider swapping a list to a component with a similar purpose to take advantage of available space.

[▶ 观看视频：Information displayed in list items on mobile can change to cards on tablet and desktop](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmif0fb1t-GM3%20-%20Expressive%20-%20Guidelines%2024%20-%20v02.mp4?alt=media)

> 图像说明：A mobile photo list changes into cards in a larger window.

### Compact breakpoints

Lists should extend edge-to-edge in compact windows. Selecting a list item should open a page with the details.

[▶ 观看视频：On small screens, people can navigate between lists and full-screen detailed views](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmif0hg20-GM3%20-%20Expressive%20-%20Guidelines%2025%20-%20v01.mp4?alt=media)

> 图像说明：When opened, a mobile photo list item expands to fill the width of the screen.

### Medium & expanded breakpoints

Medium and expanded breakpoints, such as tablet and desktop screens, can display primary and secondary content in the same view.

For example, a list and the detailed information can appear side-by-side.

![A larger screen displays list items and a detailed expansion of one item on the same screen.](https://lh3.googleusercontent.com/8TSuE-tAlYLwrqoOxXrIKkpy_1vq5yHtP6FYWDqa16bfb2yVEoEX_MebunMGw2oU88E20x-6frcL2V3kxhEl3ZT4oEV_b2PUSDE5DAJIIx-i=s1352)

*On larger screens, a list-detail view can be more appropriate*

> 图像说明：A larger screen displays list items and a detailed expansion of one item on the same screen.

At a larger breakpoint, a list may transform into a carousel.

[▶ 观看视频：Lists can transform into carousels in expanded windows](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmif0mtl7-GM3%20-%20Expressive%20-%20Guidelines%2027%20-%20v02.mp4?alt=media)

> 图像说明：A photo list with thumbnails in a compact window expands into a carousel with large images in an expanded window.

Lists can also show more or less content as they scale up and down in size.

For example, a list item can reveal more content when the component expands.

[▶ 观看视频：List items reveal supporting text at expanded breakpoints](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmif0onle-GM3%20-%20Expressive%20-%20Guidelines%2028%20-%20v02.mp4?alt=media)

> 图像说明：A list expands from a compact to a medium window. The expanded items show supporting text.

## Behavior

### List selection modes

The selected state applies to the entire list item. For example, when an item with a checkbox is selected, both the list item and the checkbox show a selected state.

#### Single-select

Lists can feature a single-selection component such as a radio button.

Single-select list items:

- Don’t support multi-actions
- Can’t have secondary nested actions
- Shouldn’t use checkboxes

![A 3-item list with radio buttons, with 1 item selected.](https://lh3.googleusercontent.com/wjto6X5I95mdU8568saoKxuf_OYEhW9V_d5FtTH_6rC7tZqUXSrM_OKTxW5XuSUgZ1aDS1bwPuMJo9gJeD5BwEDFeDSig4CzpT4BlrlZH5_c=s1352)

*Use radio buttons to allow a single selection in a list*

> 图像说明：A 3-item list with radio buttons, with 1 item selected.

#### Multi-select

Multi-select lists allow for multiple list items to be toggled on.

Multi-select list items:

- Pair well with checkboxes and switches
- Can’t have secondary nested actions
- Shouldn’t use radio buttons

![A 3-item list with checkboxes and 2 items selected.](https://lh3.googleusercontent.com/MROaMnlkpx-geIo_VycJphJVTV0VBpmYhFl9A1tAVkhjOow0uFBKLmM_vsFViTkMNtmAYDGSesnCRiK9NYxUV2SBmWyivV4vwL_qOZTdxcI5Mw=s1352)

*Use checkboxes or switches for multi-select lists*

> 图像说明：A 3-item list with checkboxes and 2 items selected.

#### Single-action

In a single-action list, the entire list item performs one action, such as navigating to a new page.

Single-action list items:

- Can’t have secondary nested actions
- Can’t be toggled into a persistent selected state

![A 3-item list where each item is a single tappable area.](https://lh3.googleusercontent.com/exHXH8ii4kQq0A2D-BmAIe8Jbv_nSTD7j5EDZmWyOyWo0PgTro19Jx7g2ohIavoxXHbTuiDk2zfZPrv920ScnB8Sbvn6sk21EhNgqeHXKDI=s1352)

*Use a single-action list for a primary action, like navigation*

> 图像说明：A 3-item list where each item is a single tappable area.

#### Multi-action

Multi-action lists can support multiple nested actions within a list item.

The primary action should take up the majority of the space in the leading and content positions.

Place secondary actions, like a bookmark or menu, in the trailing position.
Limit trailing actions to two or three.

[More on multi-action accessibility](/m3/pages/lists/accessibility#b69b89a9-7ca0-4249-b25b-2d0c85a41dc0)

![A 3-item song list where each item has 2 trailing icon buttons: a bookmark and overflow menu.](https://lh3.googleusercontent.com/lR2zgBPSq2T2CPfvLHmIxYBHXTQHYusHCdDP8itEQ3zNEjd0de4_WxpwPnEJhaX4IU20orWQ8uM9veIId6BBn1OF-ZrkSh1f__ZZed3nfR6u=s1352)

*Place secondary actions in the trailing position of a list item*

> 图像说明：A 3-item song list where each item has 2 trailing icon buttons: a bookmark and overflow menu.

#### Non-interactive

Non-interactive lists can organize information in a scannable way. They don’t perform any actions and can’t be selected.

![A 3-item non-interactive list showing a historic timeline of space travel.](https://lh3.googleusercontent.com/GfDb6kHhm_vUkNo2HinKJpj3OrhvvwrBzR6wbmkruzhO8cHxmZEqrT7EDTvOxaPBik_Z2X2Dy9X3MUV4syKCe1jUtFG6mpz4V74KjMsfKCMuqg=s1352)

*Use non-interactive lists to make information easy to scan*

> 图像说明：A 3-item non-interactive list showing a historic timeline of space travel.

### List interactions

#### Expand & collapse

List items containing other list items can expand and collapse in a folder-like manner, to reveal or hide content.

Tapping a list item expands it vertically across the entire screen using a container transform transition pattern.

[▶ 观看视频：To expand a list item, display a parent-child transition](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmiem9cox-GM3%20-%20Expressive%20-%20Guidelines%2034%20-%20v02.mp4?alt=media)

> 图像说明：On a to do list, an item expands, revealing nested child items.

#### Swipe

On Android, list items can reveal buttons on swipe. Use a mix of button styles for visual interest and hierarchy.

The primary action must be the final end-aligned option. A full swipe triggers this action, clearing the list item and all other actions off-screen.

Swipeable list items should include alternative ways to access hidden actions, such as a more icon.

[More on swipe accessibility](/m3/pages/lists/accessibility#32f5115c-b15e-4af6-8c1a-4807bee2bf7a)

![List of recipes with “Fresh baked breads” swiped to reveal a archive icon.](https://lh3.googleusercontent.com/whv4UBDrHwFI4FsSXM00LQKZRElnKwQlBxGDxsLtzzQy-fxyf91aKfgIKy4Gwu-mQjZriXloodTaLXsGS9UgMALkyrZhZ8-uWeCaCkWedGoB=s1352)

*When a list item is swiped, it can be archived or reveal more actions*

> 图像说明：List of recipes with “Fresh baked breads” swiped to reveal a archive icon.

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/lists/accessibility -->

## Use cases

People should be able to do the following with assistive technology:

- Navigate to a list item
- Select a list item

## Indicate selection with more than color

To make selected items clear for everyone, don't rely on color as the only visual cue.

Use an additional indicator that an item is selected such as:

- Radio buttons or checkboxes
- Leading or trailing icons
- A visual style not related to color, like underlined text

![A selected list item with a colored background, and a check as the leading icon.](https://lh3.googleusercontent.com/CR4IllYpfvdHNgjAp3pxnY32wv8iAnDwGgU5TxcKlRqZ7jlpS3R0xv4nCPyy_AccblM2nZdIcBQya00CZxwXitUTJTW-MATjiFihMaVjlEHV=s1352)

*Use two visual cues to show a list item is selected, like a leading checkmark and filled color*

> 图像说明：A selected list item with a colored background, and a check as the leading icon.

## Interaction & style

### Touch

When a person taps on a list item, a touch ripple appears, indicating interaction feedback.

[▶ 观看视频：A ripple appears when a person taps on a list item to select it](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmif1hthv-GM3%20-%20Expressive%20-%20Accessibility%2002%20-%20v01.mp4?alt=media)

> 图像说明：A 3-item list shows a touch ripple animation as the second item is tapped and selected.

### Cursor

When hovered, the hover state provides a visual cue that a list item is interactive.

![A list with the second item visually altered while hovered over, with a cursor and darker fill.](https://lh3.googleusercontent.com/Yad14mZnbelr0CqK-LyY47O9gZP7cbBAEdRNpdLTvcFy5LQ6cN-Jqpul_zDCuCU10vd8RQpyLo1pfXB5ayOciZUGrokXaiA43pkbD0eYYklAeQ=s656)

*Cursor: Hover*

> 图像说明：A list with the second item visually altered while hovered over, with a cursor and darker fill.

![Selected list item with cursor, colored fill, and checked box.](https://lh3.googleusercontent.com/79RRjtUbEqYu_LBYtbALNR5dWXlIYsMQfKKhW4biyOS9WH6C6uqReNa3L5MbrUFPVPOKSToIdD5GZYfBC3cjNn1KxXAbZEbW6sWKbIJI8es8jQ=s656)

*Cursor: Selected*

> 图像说明：Selected list item with cursor, colored fill, and checked box.

### Keyboard & switch

When a person tabs to a single-action list, a focus indicator appears, providing a visual cue that the first list item is now focused and action can be taken.

When a person interacts with the focused list item via **Space** or **Enter**, the action is performed.

[▶ 观看视频：Tab key navigates to the list. Space or Enter keys activate items.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmif1rzoz-GM3%20-%20Expressive%20-%20Accessibility%2005%20-%20v01%20with%20Keyboards.mp4?alt=media)

> 图像说明：A focus indicator appears on the first item of a 3-item list, which is then selected.

### Swipe

List items that can be swiped should include alternative ways to access hidden actions, such as a **more** icon.   
Swipe alternatives can be:

- Single tap
- Double tap
- Long press
- Other single-point interactions

![A list item has a “more” button selected to reveal additional actions.](https://lh3.googleusercontent.com/78cCl5yYShnFNyzeVTQ1cRua-b9mcWr8ES9iTEmpiZACuP16LqVvQ8IGaJr4kzkmFHruFdBGRe8_ZXlOu_r60zLxgCT7HZ7ZPBgaUP3lwZlRkQ=s1352)

*List items can reveal more actions from swiping or using an accessible secondary action such as a double tap*

> 图像说明：A list item has a “more” button selected to reveal additional actions.

## Focus

### Single-action lists

The first element in a list should always receive focus, unless the list has a selected element. In that case, focus should go to the selected list item instead.
After an element is focused, a person should be able to navigate within the list using arrow keys.

![The first list item is automatically focused.](https://lh3.googleusercontent.com/c8rMog1UQMRIyipSZ41WM9jR37PfFofWTWeQkMVZIPUbCHA2tNTAUutgo81mS5vFZuKSD6zFlRpN3BU4kvusgbRvl0y-GHCYJOpPsJ3kFUY=s656)

*Tab key focuses on the first item or the selected item*

> 图像说明：The first list item is automatically focused.

![A second list item focused using an arrow key.](https://lh3.googleusercontent.com/p1k0cnvYyU8WexQ7Mj0hVIrpCKzr6ZjIVchjAhj17Bs852MFy7eZ-GAjZYSkY8-4pMe77mzzWo9053TBwr6cAEZcRNjKspM3XN_Id8RyDvpzQg=s656)

*Arrow keys navigate up and down through list items*

> 图像说明：A second list item focused using an arrow key.

All list items must be able to be activated using the **Space** or **Enter** key.  
[More on single-action lists](/m3/pages/lists/guidelines#3e45f939-457a-44a8-8551-a2354c521d26)

![List item with focus indicator and filled checkbox, selected using the Space or Enter key.](https://lh3.googleusercontent.com/6tqYlf0yCcI6aXwXgLFAE7cCgkncrstKtJEdf176rAzhaE_WTUhAShoaT7N9ZANQmWXP9GLYUPIaLfaCzFo-gtfQw8smuK681CZNc0U4A6IX=s1352)

*Space or Enter keys activate an element in a list*

> 图像说明：List item with focus indicator and filled checkbox, selected using the Space or Enter key.

### Multi-action lists

Multi-action list items contain a primary action and at least one secondary action.  
The list item as a whole isn't selectable; only the individual actions are.

 A person should be able to use a keyboard to:

- **Tab** to the list item, which focuses the first element
- Move between between all focusable elements in the list using the arrow keys
- Activate a focused element using **Space** or **Enter**

[More on multi-action lists](/m3/pages/lists/guidelines#db85439b-0e67-43b0-a2dc-61395738af64)

![The first element in a multi-action list is focused automatically.](https://lh3.googleusercontent.com/8VqU-CMIY_UQoIpq3ks2PPq4y9Ek6WkZvwLj2y_yBd3lODx7l6IdCs1c4qvs-7yfi83WimW4LX8711ah-yq692rmDziu81Wh4hX0Q-kROmBK=s656)

*Tab brings the focus to the first action*

> 图像说明：The first element in a multi-action list is focused automatically.

![The list action, a bookmark, is focused using the Down or Right arrow.](https://lh3.googleusercontent.com/D_PbrNIozEZFf0M97eU0UclUijABLesawkvBw61YkRpUokfpFDFJpq4HNOgXz2s-Uy8cu52cenn-8vu8ry_1J-6SD0nclOpjAVR_sGIRczB59w=s656)

*Down and Right arrow keys move focus to the next action of the list item, or to the first action in the next item*

> 图像说明：The list action, a bookmark, is focused using the Down or Right arrow.

![A trailing bookmark icon is focused in the second list item.](https://lh3.googleusercontent.com/hTRcC5i-uloApl_Ak15A7wOoxYS5BNM_yEqWtKTwUMRDqmqYnzWDiZbSE5eBgWwWPrEFxmnUS0c9wggp1UYszrjdAqoMnOO8kEEwoMfkRyn7=s656)

*Up and Left arrow keys move focus to the previous action of the list item*

> 图像说明：A trailing bookmark icon is focused in the second list item.

![Label text and supporting text of the second list item is in focus using the Up or Left arrow.](https://lh3.googleusercontent.com/xGtLMRi9NzYBkBBwdDoobDQqZNp8t4mxf0hqyckZ-Qrg3wPazIndJVjOUrYNUlbF-E0QiByPrjudNqJN83ZqGfqbXWNkuIAJLkgVX43VLJ7KtA=s656)

*If the focus is on a list item’s first action, the Up and Left arrows move focus back to the last action of the previous item*

> 图像说明：Label text and supporting text of the second list item is in focus using the Up or Left arrow.

![The Space or Enter key activates an overflow menu on a list item.](https://lh3.googleusercontent.com/WVCH63-7UhngRWB1faYCLxMreqWCLux23kYvPYxDN4I-TdoAYCY528GWoMShXXYgHoXSKDOc4zsO21m7CTqUiwCFgIy4lrOIvGAxL3WLzvw=s656)

*The Space or Enter key activates a selected action in a list*

> 图像说明：The Space or Enter key activates an overflow menu on a list item.

## Keyboard navigation

| Keys | Actions |
| --- | --- |
| Tab | To move focus to the first list item, last list item, or outside of the list component |
| Down and right arrow keys | Moves to the next element in the list; if the focused element is the last in the list, it wraps back to the top of the list |
| Up and left arrow keys | Moves to the previous element in the list; if the focused element is the first in the list, it wraps back to the bottom of the list |
| Space or Enter | To select a list item not yet selected |

## Labeling elements

Accessibility labels are used with assistive devices like screen readers.

The accessibility label for a list item is typically the same as the **label text** and **supporting text**.

Some labels, roles, and states are [dependent on platform](/m3/pages/lists/accessibility#09e32b7d-78a1-45c1-be12-4c6646cfe1d1).

![List item selected to show label of “Bread, sourdough or wheat”.](https://lh3.googleusercontent.com/TxRc_r954BYhUfCBzB5IrXvuevR1gOXEiYwCtYLDNp5B8amZ8DbLeBMAg59AUa8CItCq-CBb3wiNZcNSrKCNcCJ65gZl4_LsL8XdTFAX56KT=s1212)

*A list item’s label text and supporting text is used for its accessibility label*

> 图像说明：List item selected to show label of “Bread, sourdough or wheat”.

### Platform-specific labels

#### Single-select lists

| Trait | Web | Android Views (MDC-Android) | Jetpack Compose |
| --- | --- | --- | --- |
| Aria label | Container label: Should describe selection type List item: Should match the visible label text | List item: Should match the visible label text | List item: Should match the visible label text |
| Role | Container: List box  List item: Option | List item: Radio button | List item: Radio button |
| State | Selected or Not-selected | Checked or Not-checked | Checked or Not-checked |

#### Multi-select lists

| Trait | Web | Android Views (MDC-Android) | Jetpack Compose |
| --- | --- | --- | --- |
| Aria label | Container label: Should describe selection type List item: Should match the visible label text | List item: Should match the visible label text | List item: Should match the visible label text |
| Role | Container: List box  List item: Option | List item: Checkbox | List item: Checkbox |
| State | Selected or Not-selected | Checked or Not-checked | Checked or Not-checked |

On web, a list container’s accessibility label describes the type of selection that can be made, and the role is **List box**.

![A list container is selected, showing a label of “Select either bread, pita, or rice” and role of “List box.”](https://lh3.googleusercontent.com/Cmco_tA1wxHF-_yrzWW-6cgab3DuTypELxRtd6BhlB_AIZ4d6ZHhBeAlf7eM2nFAe2HAXylgZAU5dgzUz7pdNcirmq2tNWwt5smT0Gzt93A=s1212)

*On web, a list container’s role is List box*

> 图像说明：A list container is selected, showing a label of “Select either bread, pita, or rice” and role of “List box.”

On Jetpack Compose, the role applies to the list item as a whole.

If a list isn't selectable, the label text is read out without a role.

![A selected list item shows a label of “Bread, sourdough, or wheat” and role of “Checkbox.”](https://lh3.googleusercontent.com/oRRSOmGF1lRxREMuDg57K7o6HK67ZUSu6vekxBP3zKEbBBZUP3HGveqtoi9JcxDhedkx3JjWV6VHicTVX-xkOb_4jDMrCeNC5Arc9l3rUrF3=s1212)

*When selectable, the role Checkbox applies to the entire list item on Jetpack Compose*

> 图像说明：A selected list item shows a label of “Bread, sourdough, or wheat” and role of “Checkbox.”

On Android Views (MDC-Android), components contained within the list should be labeled according to that component’s specific guidelines:

- [Checkbox](/m3/pages/checkbox/accessibility)
- [Radio button](/m3/pages/radio-button/accessibility)

![Checkbox of a selected list item shows label of “Bread, sourdough or wheat” and role of “Checkbox.”](https://lh3.googleusercontent.com/gFUJASSJnj74CXL01mu-C6ubbSHWXjCWV-Uzvq781p2CZpMNnmJH4jDMqPbRGVAosJRplo1S7M9ZEoMqjDn7adit_oKP05C4V5nXkBJcooHH=s1212)

*On Android Views (MDC-Android), the accessibility label and role are applied to the interactive component by default*

> 图像说明：Checkbox of a selected list item shows label of “Bread, sourdough or wheat” and role of “Checkbox.”
