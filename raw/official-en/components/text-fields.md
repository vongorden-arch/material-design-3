# Text fields

> 来源：https://m3.material.io/components/text-fields ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-12-09T22:00:41.776Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/text-fields/overview -->

- Text fields commonly appear in forms and dialogs
- Two variants: filled and outlined
- The text field’s state (empty, populated, error) should be visible at a glance
- Keep labels and error messages brief and actionable

![Expressive, filled text fields in connected and standard arrangements.](https://lh3.googleusercontent.com/h5lspBSX-J8tW6NLfTVI0f3om_LU7JQoSr1iDbSfNIQhjJGX0sw8cVDM-njwRqi8hpY00Q0YltN_GYdvqcZldcCO4K2JsXKxHuWqfPijkuM=s2048)

*Text fields have an updated color and rounded shape that aligns with expressive*

> 图像说明：Expressive, filled text fields in connected and standard arrangements.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Jetpack Compose | Jetpack Compose: Expressive | Available | [打开](https://developer.android.com/reference/kotlin/androidx/compose/material3/TextField.composable) |
| Jetpack Compose | Jetpack Compose | Available | [打开](https://developer.android.com/reference/kotlin/androidx/compose/material3/TextField.composable) |
| LIT_IMPLEMENTATION | Web: Expressive | Unavailable | — |
| Android / MDC | Android Views (MDC-Android): Expressive | Unavailable | — |
| Android / MDC | Android Views (MDC-Android) | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/TextField.md) |
| LIT_IMPLEMENTATION | Web | Available | [打开](https://github.com/material-components/material-web/blob/main/docs/components/text-field.md) |
| Flutter | Flutter | Available | [打开](https://api.flutter.dev/flutter/material/ThemeData/useMaterial3.html) |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |

## M3 Expressive update

The expressive update changed the color, layout, and shape of filled and outlined text fields, and removed the active indicator. [More on M3 Expressive](https://m3.material.io/blog/building-with-m3-expressive)

**June 2026**

Variants and naming:

- Updated **filled text field** and **outlined text field** with expressive styles

Expressive styles:

- Removed active indicator
- Updated to fully-round shape from square shape
- Moved label on **outlined text field** to match filled text field placement
- Label text changed from **primary** to **on surface variant**. Filled surface container changed from **container** to **surface container**.

![Expressive filled and outlined text fields.](https://lh3.googleusercontent.com/Nh3w6WhO6XK6kA1R1wz2383ZFRycESIES-JPy0j4kWw473KgMtfEMaIPW19P4POOTqFXFnDebVJfKc5yD_XNoJFyPHr9i4YkTY4BAiHYS-w_=s1352)

*Filled text field Outlined text field*

> 图像说明：Expressive filled and outlined text fields.

## Differences from M2 to M3 baseline

- Color: New color mappings and compatibility with dynamic color

![A filled and outlined text field with M3 color mappings.](https://lh3.googleusercontent.com/z9NEsEkvpaW-WXNoSyu9z9cN_lDpl6WFYkOOXRvy6XXHLUgDomeLVOJYO0K0F9xNwX105a4xWzfCPd5k0u0b1mVKEPSRvnQQFXG5ckg5A4E=s1352)

*Text fields have new color mappings*

> 图像说明：A filled and outlined text field with M3 color mappings.

## Specs

<!-- canonical tab URL: https://m3.material.io/components/text-fields/specs -->

## Variants

Filled and outlined text fields have an expressive style with rounded corners, updated colors, and a compact design.

![Empty and populated filled and outlined expressive text fields.](https://lh3.googleusercontent.com/dpZHJq2-GDSohUsKJe-YD3mw2Td1fFHh7pKFMSgiRjfeEcuPbtu0NmUl8o_j3Fh_-HSLDDVeoso6y2DS6-tmaK_1kT2TNIlpwpeG19h8jSJN=s2048)

*Filled Outlined*

> 图像说明：Empty and populated filled and outlined expressive text fields.

## Baseline variants

Baseline filled and outlined text field variants are still available to use, but don’t have the latest visual style and shape. [See baseline text field specs](/m3/pages/text-fields/specs#2eefa57b-bf5f-4018-a0b3-68cce9b1f2be)

![Baseline variants for filled and outlined text fields.](https://lh3.googleusercontent.com/-hoi_fNi3B9IG_845dLjphgtuUBuJdf1IO1aQ2HI1_KA7SgEYX1MiOqFdxApIwKlAOJyMmIbtWlJvzaQpQJ2iYkeA7-SuzNkZeMuOdiVsqTX=s2048)

*Baseline filled text field (1) and outlined text field (2) are supported, but the new expressive text field is recommended for new designs*

> 图像说明：Baseline variants for filled and outlined text fields.

| Variant | M3 | M3 Expressive |
| --- | --- | --- |
| Filled text field | Available | Available |
| Outlined text field | Available | Available |

## Tokens & specs

Select a component variant below to see its elements, attributes, tokens, and their values. [Learn about design tokens](/m3/pages/design-tokens/overview)

_Interactive component token table (Text fields) archived as `raw/source/dsdb/TOKEN_TABLE.60990dd98dea0998.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Anatomy

![Diagram labeling the 10 parts of a filled expressive text field’s anatomy.](https://lh3.googleusercontent.com/2j_zI4l7lIIt75fobOSMM1TvUVI22v18mGoQe7RLN1a6GvhQXgSYQohhvM4fvmT4B63_8WlZg-TiO7XCEWVdUgRNWDf-U-BnTlg7W_jvDEBL=s1004)

*Container Leading icon (optional) Label text in empty field Trailing icon (optional) Supporting text (optional) Suffix (optional) Input text in populated field Caret Label text in populated field Prefix (optional)*

> 图像说明：Diagram labeling the 10 parts of a filled expressive text field’s anatomy.

![Diagram labeling the 10 parts of an outlined expressive text field’s anatomy.](https://lh3.googleusercontent.com/KFDdkCUJjJ9f75uekeQ75wEsbyd4gXmhJYSJ27ySxIbFTrNvc7Q-x7SGJLWw3Nmm6FkjAllxZ_P30YnqfF8qgGvOtM7eI77zsRIYu8sq-4Cr=s1004)

*Outline Leading icon (optional) Label text in empty field Trailing icon (optional) Supporting text (optional) Suffix (optional) Input text in populated field Caret Label text in populated field Prefix (optional)*

> 图像说明：Diagram labeling the 10 parts of an outlined expressive text field’s anatomy.

### Optional anatomy & layout

![7 different arrangements of optional anatomy and layouts for empty and populated filled text fields, expressive version.](https://lh3.googleusercontent.com/b5-Ci0kQSPtD0-rEU2Ov1g_4zu4p7IMndT6RMK29XTwdEYpl7Q79UW4j1BZMRNinBOdMs60ARKgIgwXIr0uxuvjFCEgpRRWzu-KLqpQXDUPR=s2048)

*Empty and populated filled text fields with: Supporting text Trailing icon Leading icon Leading and trailing icons Prefix Suffix Multi-line text field*

> 图像说明：7 different arrangements of optional anatomy and layouts for empty and populated filled text fields, expressive version.

## Color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview)

![Diagrams of empty and populated expressive text fields, filled and outlined variants, showing 9 color mappings in light and dark themes.](https://lh3.googleusercontent.com/7VUGC1Rt84ztCULGXNF7jwQ1P65cOuVYC84i8RyD0eq6kP7IAN-1DbieB-4tWaFl0rjdmFEQcRM19KwGiiu3I7c6hYm545Mp3L3h2Xy7yOu6=s2048)

*Filled and outlined text field color roles used for light and dark themes: Surface container On surface variant On surface variant On surface variant On surface variant On surface variant On surface Outline Primary*

> 图像说明：Diagrams of empty and populated expressive text fields, filled and outlined variants, showing 9 color mappings in light and dark themes.

## States

States are visual representations used to communicate the status of a component or interactive element. [Learn more about interaction states](/m3/pages/interaction-states/overview)

### Filled text field

![Empty and populated expressive, filled text fields showing enabled, focused, hovered, error, and disabled states.](https://lh3.googleusercontent.com/wewU2uMvz1k4eFPd-G2OrL5z8G6y0DQNIB8OWXV6LLLev-N-cUyz6Gk3wS_jVzxj7QD4LTqF0AEOSnKp6ncZlLYAwXdCqChhZW1N0i9Dn7I=s2048)

*Enabled (empty) Focused (empty) Hovered (empty) Error (empty) Disabled (empty) Enabled (populated) Focused (populated) Hovered (populated) Error (populated) Disabled (populated)*

> 图像说明：Empty and populated expressive, filled text fields showing enabled, focused, hovered, error, and disabled states.

### Outlined text field

![Empty and populated expressive, outlined text fields, showing enabled, focused, hovered, error, and disabled states.](https://lh3.googleusercontent.com/cufqvLgkAJXbQrE655ItZiqFmHoZuY4QYEkAkSRqmj9sj9XSJlzy3XmzIrsK15Ed7bd1dkfe70d-IzT-ySVVV04g5ubpPBPlFXvfr40QYtRp=s2048)

*Enabled (empty) Focused (empty) Hovered (empty) Error (empty) Disabled (empty) Enabled (populated) Focused (populated) Hovered (populated) Error (populated) Disabled (populated)*

> 图像说明：Empty and populated expressive, outlined text fields, showing enabled, focused, hovered, error, and disabled states.

## Measurements

![2 diagrams showing layout values and padding for filled and outlined expressive text fields.](https://lh3.googleusercontent.com/Hbom_BdG7iqTTMYgSTp7PVutqHcRWN6TUleotSVPJU7ejuzcBxtAdeNalA-T1zOHRSW8LKjYaFt-03J2GZVUTQSH2wrd5PmzDoE32k-UBXmzoQ=s2048)

*Padding and size measurements for filled expressive text fields Padding and size measurements for outlined expressive text fields*

> 图像说明：2 diagrams showing layout values and padding for filled and outlined expressive text fields.

### Customizing text fields

Grouping together related fields can be achieved by adjusting text field corner radius and reducing spacing between text fields.

![2 diagrams showing corner radii and spacing for standard and connected layouts for filled text fields.](https://lh3.googleusercontent.com/n8knxsXeR7ezwRh0YwNKHllL0JcF_qLcKviN7T1Lxbq9sI6DAZ4xbERLTySdBx-aMPYyjsKnmLXI2A1TqXJOY0EG10ZoU381IrwJ7TokR7M=s2048)

*Corner radius specifications and spacing for connected fields Corner radius specifications and spacing for standard fields*

> 图像说明：2 diagrams showing corner radii and spacing for standard and connected layouts for filled text fields.

## Baseline text fields

Baseline text fields provide Material's core functionality. Use expressive text fields for an updated visual style and shape. [Learn more about expressive text fields](/m3/pages/text-fields/specs#754056c9-0f97-4c82-bf13-6cc475a4c831)

### Tokens & specs

Select a token set to view in the table's menu. Baseline time picker token sets are organized into filled and outlined sets. [Learn more about design tokens](/m3/pages/design-tokens/overview)

_Interactive component token table (Text field - Outlined, Text field - Filled, Text field - Select, outlined, Text field - Select, filled, Text field - Autocomplete, filled, Text field - Autocomplete, outlined) archived as `raw/source/dsdb/TOKEN_TABLE.60990dd98dea0998.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

### Anatomy

![Diagram labeling the 9 parts of a baseline filled text field’s anatomy.](https://lh3.googleusercontent.com/ahIIkENU4Gw6Xo0Qsl_dy0aq9UMRq4AsshBR3fepGQlAmbaM0apSmjzjgsuE7e0YHjF96TR5qZa8l_aFrqiA0TivUUTVm-eIrolhwp1XHYE=s1004)

*Leading icon (optional) Label text in populated field Caret Input text in populated field Trailing icon (optional) Focused active indicator Label text in empty field Supporting text (optional) Container*

> 图像说明：Diagram labeling the 9 parts of a baseline filled text field’s anatomy.

![Diagram labeling the 9 parts of a baseline outlined text field’s anatomy.](https://lh3.googleusercontent.com/W6Nn6sdF_ar_x9k7-rQ2n98d-CkD0g1ooElo4OZhbjmgV0zhTEbolTQ_hN3QL99RmCXcL_IDsNLieu8oqvOE_llPXIl7u913NvTWMeTeGd4P=s1004)

*Leading icon (optional) Label text in populated field Caret Input text in populated field Trailing icon (optional) Focused active indicator Label text in empty field Supporting text (optional) Outline*

> 图像说明：Diagram labeling the 9 parts of a baseline outlined text field’s anatomy.

### Color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview)

![Diagrams of empty and populated baseline text fields, filled and outlined variants, showing 12 color mappings.](https://lh3.googleusercontent.com/_Zn7Ce-dfzqq_HwcT7rbrSfEJoN_Kqnk-q2t5rPmLPURD0smvdIbtnAiY0kmBr8HsLrNAZgsOshZVuC8pozb98fr8_sSmo5xtgGOSycD73dpAw=s2048)

*Surface container highest On surface variant On surface variant Primary On surface variant Primary Primary On surface On surface Primary On surface variant On surface variant*

> 图像说明：Diagrams of empty and populated baseline text fields, filled and outlined variants, showing 12 color mappings.

### States

States are visual representations used to communicate the status of a component or interactive element. [Learn more about interaction states](/m3/pages/interaction-states/overview)

#### Filled text field

![Empty and populated baseline, filled text fields showing enabled, focused, hovered, error, and disabled states.](https://lh3.googleusercontent.com/eKnxpReImSTZN46MkRo5lTcbrplG9FkRM0LB_vtMiHNgzpI6soiWPLoXS26o1HuBcDi25BtlT7eJOSWfs3kO1I97cP7Bcvw2PtqdAVMe-jcK=s2048)

*Enabled (empty) Focused (empty) Hovered (empty) Error (empty) Disabled (empty) Enabled (populated) Focused (populated) Hovered (populated) Error (populated) Disabled (populated)*

> 图像说明：Empty and populated baseline, filled text fields showing enabled, focused, hovered, error, and disabled states.

#### Outlined text field

![Empty and populated baseline, outlined text fields, showing enabled, focused, hovered, error, and disabled states.](https://lh3.googleusercontent.com/qZICPK7CIpqQv3_DwUIOCOuU3DDh_rnKxUNCGwvg-O5hqx-dzdaMaa14QjmfcOz2ICPMiJwB70sNY_ggUfLynQ1th0z5uTPQCx55NmYBCnT0=s2048)

*Enabled (empty) Focused (empty) Hovered (empty) Error (empty) Disabled (empty) Enabled (populated) Focused (populated) Hovered (populated) Error (populated) Disabled (populated)*

> 图像说明：Empty and populated baseline, outlined text fields, showing enabled, focused, hovered, error, and disabled states.

### Measurements

Compared to expressive, filled and outline variants have different text heights and padding measurements for the text field and supporting text.

![2 diagrams showing layout values and padding for filled and outlined baseline text fields.](https://lh3.googleusercontent.com/4ubk-zI2x8P3WFFglNa5Y4GtQ0L6YQbOL9EnVjoR1vMifuLXq0Wfa2T_1WY6yURFJIEV0WESZxocOQh4OBj81KJsUefKK5KGTEufSEsUp2o=s2048)

*Padding and size measurements for filled text field Padding and size measurements for outlined text field*

> 图像说明：2 diagrams showing layout values and padding for filled and outlined baseline text fields.

| Attribute | Baseline variants | Expressive variants |
| --- | --- | --- |
| Left and right padding inside text field | 12dp | 16dp |
| Supporting text inset padding | 12dp | 16dp |
| Supporting text and character counter top padding | 4dp | 2dp |
| Supporting text height | 16dp | 12dp |
| Corner radius | 4dp | 16dp |

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/text-fields/guidelines -->

![2 UIs showing forms with expressive filled text fields in connected and standard arrangements.](https://lh3.googleusercontent.com/M1-BuLhO7yej8yz-fzsBHfn2_MEhqsnScx8e70Axt3ftex0VlMvXy2Gve3WaDZzTj9WqLX90dX3T0ZA6uj_PqsZRaaqoCSSErgzw4_7XWQ3X=s2048)

*Text fields can be standalone or grouped depending on the complexity of the page*

> 图像说明：2 UIs showing forms with expressive filled text fields in connected and standard arrangements.

## Usage

Use a text field for entering text into a UI, such as contact or payment information.
Ideal text field width will vary depending on window size. They should only span full-width on compact windows. Use multiple panes on large and extra-large windows to shorten the fields.

![Mobile UI of contact form with several text fields.](https://lh3.googleusercontent.com/PRtido8nBd1SYAM31iEZkV5pt6ngjfnuljQiDJlICZ_k17mYMZeUJZVroUCP7kQaENrxfEDH5p0Le3lcp_ZEMWVFdmhZuvtgqXoIds4hiQ0=s1352)

*A text field can be used to enter personal information in a contact form*

> 图像说明：Mobile UI of contact form with several text fields.

Filled has a container fill. Outlined has no container fill.
Filled text fields should be used by default. Only use outlined text fields when filled text fields have low contrast.
Use only one kind of text field variant per form.

![Side by side view of a populated and unpopulated filled text field.](https://lh3.googleusercontent.com/6tM7qqsZwjh1sVV5LcQQdHwjwxYtzU8ktvoUFHWWsjWgdrpJcLk9Auci7cCFYBs0_SCPhDPDalt0Sfkdwtl-Fq6SP_juUSlNbiPQDz3rxmRu=s656)

*Filled text fields have a set container color*

> 图像说明：Side by side view of a populated and unpopulated filled text field.

![Side by side view of a populated and unpopulated outlined text field.](https://lh3.googleusercontent.com/yKi-QSLo6QHwsJfWxQNzEYcuLfb4929MqFl4diBidstaLihtHrYbC-yPWxfW2OEbLukKl5e9diaKS2BPFFHDXvMz-ioWNP6RfzQI-edThK43=s656)

*Outlined text fields have no fill color*

> 图像说明：Side by side view of a populated and unpopulated outlined text field.

![Filled text field with insufficient contrast with container.](https://lh3.googleusercontent.com/fqzQT4Bef2gEwUivsHYj8vrtRdBK54xRJZPAx_YjwwPthICSr1VyPS5EOdQk_hM5qbuhA8s6cXEBu4pxgwYSqEP2tH4RCb_4UYvaYi_sVVU=s656)

*Don’t use a filled text field when the background surface is too similar to the container*

> 图像说明：Filled text field with insufficient contrast with container.

![Outlined text field that gives correct contrast with container.](https://lh3.googleusercontent.com/9aQpNZhHiif3iVZc_DfPGLsDhksepRlqiuk1_H0AU1AN21lsMtBwdDdaw75a1qFyMpfKucbCUb-TBtoPsxdnpAznGuvH2-RRe_NEpFOb6qzW=s656)

*Use an outlined text field when sharper contrast is needed*

> 图像说明：Outlined text field that gives correct contrast with container.

![Filled text fields with one outlined text field on the same form.](https://lh3.googleusercontent.com/5wj9mo11t4Aqrvggs7gynl9Jx9amkY2uzh6qGASYJ83P32seztBmxokMNBFw0w6OFgdgxgchosQlsSp1l68I0tCsorKLeJdog-3P5BjYiZ8YKA=s656)

*Don’t use a mix of filled and outlined text fields in the same page*

> 图像说明：Filled text fields with one outlined text field on the same form.

## Layout

A text field can display input text in different layouts:

- **Single-line text** scrolls horizontally as text reaches the edge. Don't use when a long response is needed.
- **Multi-line text** grows vertically as text is entered. Use to keep initial layouts compact while adapting to changing size.
- **Fixed-height text** maintains an expanded vertical length. On web, use instead of multi-line fields to encourage longer responses.

[▶ 观看视频：Single-line allows the text string to continue horizontally without adding vertical length](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmwbcilzf-GM3%20-%20Text%20fields%20-%20Guidelines%2019%20-%20v1%20(1).mp4?alt=media)

> 图像说明：Text field with very long input text that scrolls sideways.

[▶ 观看视频：Multi-line adds vertical length as needed](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmwbciz64-GM3%20-%20Text%20fields%20-%20Guidelines%2020%20-%20v1.mp4?alt=media)

> 图像说明：Text field with very long input text that wraps into a second line, expanding the text field container.

[▶ 观看视频：Fixed height maintains longer vertical length, and scrolls as needed](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmwbcj9mg-GM3%20-%20Text%20fields%20-%20Guidelines%2021%20-%20v1.mp4?alt=media)

> 图像说明：Text area with enough space to allow a very long input text to wrap into a second line without the need to expand the container.

### Space for text between standard fields

Spacing between standard text fields should be consistent and balanced. The minimum space of 20dp allows for error messages and supporting text without shifting surrounding content.

![Standard text fields with 20dp spacing between each field.](https://lh3.googleusercontent.com/zfTS0mQe-hxVSH-9hZNQVsQMBq0yLCU_sLjalP-MayaV_g71-OHPjm6gUAR7oOC-H4PeNZR_IJ5sOo-XUl8fG4m5MwQylKq4JO38Jn_XSZl2=s1352)

*The 20dp space between fields leaves room for necessary text*

> 图像说明：Standard text fields with 20dp spacing between each field.

### Label text

Text fields need label text to inform people what information is requested. Don’t truncate label text or wrap it to multiple lines.
Label text should:

- Always be visible
- Align with the input text
- Be short and clear
- Sit vertically centered
- Move to the top of the container when focused or filled

[▶ 观看视频：Label text should always be visible. When the field is selected, the label text moves from the middle of the text field to the top on both filled and outlined.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmwbckf3s-GM3%20-%20Text%20fields%20-%20Guidelines%2013%20-%20v1.mp4?alt=media)

> 图像说明：Animation of 2 text fields’ label text changing position when empty and populated.

![Text field label text that’s too long to fully display inside the text field container.](https://lh3.googleusercontent.com/611mCaQ8l8wWv101rHm0u-Fuz31Yv4fZ3XXXVvopayPm3Evy6hxNhzgT1ZfM8dKSk6AHqLgz6kz-4CGNZ-l6zQPiMNga3qH8sc6ECRwnWZU=s1004)

*Don’t truncate label text. Keep it short, clear, and fully visible.*

> 图像说明：Text field label text that’s too long to fully display inside the text field container.

![Text field with very long label text split into 2 lines.](https://lh3.googleusercontent.com/jDVB7y9RTRSNPrWzQirXZYY3jZHVyObO7x8vGUVxYiO_ESYLoqvKxpXfnjFF5A2dBvMVZoM8xvoBhi9S4lAQ3mYHpAuQvhswCLugeU8vm632=s1004)

*Don’t allow label text to extend multiple lines*

> 图像说明：Text field with very long label text split into 2 lines.

### Indicating required text fields

All required fields must be clearly identified. This can be accomplished by:

- A note explaining all fields are required or optional
- "Required" or “Optional” as supporting text
- Adding an asterisk to required fields, and an explanation of the asterisk, ideally in the same color

![Mobile UI of a contact form showing supporting text below the text field, indicating an input is required.](https://lh3.googleusercontent.com/VMgi5hQH82N5kvk4avt--oBaHiZgNEL0s7Pib3rXyDrJWPgeEOs7EERHgcpJheIgeRcvyKFH5Ix4Ir7cLm3cjXDy_ftAejci2nRA3WStSQAt=s1004)

*When most text fields in a form are required, indicate optional fields using supporting text*

> 图像说明：Mobile UI of a contact form showing supporting text below the text field, indicating an input is required.

![A text field listing apartment or suite as required through use of supporting text.](https://lh3.googleusercontent.com/YyWW3oU7EkiWWBZ4rughsbbEmXMwjElZEd0YPnqvzHTc4fP9EWnSIq3OO_zlrS8jAz-5Dh_lN6QfI1Xwl1YRefUolPy-EYxxVbBCrzeXgZU=s1004)

*Supporting text can mark required fields*

> 图像说明：A text field listing apartment or suite as required through use of supporting text.

### Prefix & suffix text

Use prefix and suffix text to show entry limits and what kind of information is required. Input text can be right aligned when using a suffix.

![Text field with a currency prefix before the input text.](https://lh3.googleusercontent.com/Zjl1guzpMNPGAuzxB_3-7HWVP6XUZdVdkHtHaee4uF6qHSGE_gefEBTVR2PFIXIg9bju5BkIhJcF9E0g5xyoRvFauKv6hg1c99aOShJocQ_EkQ=s656)

*Prefix text can include icons, like a currency symbol*

> 图像说明：Text field with a currency prefix before the input text.

![Text field with a suffix after the input text indicating a maximum input of 100.](https://lh3.googleusercontent.com/E3KzadnIWYogekWxlAwubdgzEu9yJi8pCnsWBTOUQ48QYzyYdKnwbNZKjsiXQMsGI8O-lhM_Oog0xZTJfqJO0friVz7UczRaW97Xd5i_mc56_w=s656)

*Suffix text can show units of measure, like a maximum allowable amount*

> 图像说明：Text field with a suffix after the input text indicating a maximum input of 100.

![Text field with a suffix after the input text indicating an email address.](https://lh3.googleusercontent.com/VEo7JkDVF38e9ffzjMCAr9UUgSBvIKnaIkIfbah3Z22MCYr-mLalJmhR9-9yH40wcAS5WZo78ptEP9Hv1yEHIdaIR-2fMmrP2tYWavkZfa1l-Q=s656)

*Suffix text can display fixed details after input text, like an email domain*

> 图像说明：Text field with a suffix after the input text indicating an email address.

### Supporting text & counters

Supporting text should ideally be one line, but can wrap to multiple lines. It should always be visible.
Use character or word counters when text fields have length limits.

![A text field with supporting text on the leading edge and a character counter aligned on the trailing edge.](https://lh3.googleusercontent.com/4IGcshyMdIPvM04_Px40X8x7jak6WWEGKAuj1euuNJtlPhG9pkE7VIAZ5X3Sw7RdA4--HDp1ocKCMphm-2G_chqTXsDGdBCEFpR9yCDavLcn=s1352)

*Length limits should appear as character or word counters*

> 图像说明：A text field with supporting text on the leading edge and a character counter aligned on the trailing edge.

### Read-only fields

Read-only text fields display pre-filled text that can’t be edited.
Use supporting text to mark as read-only.

![Read-only filled text field.](https://lh3.googleusercontent.com/3Rq6R8_nBRLqh2Hx0cxcyUqIm-jqfT5R3ht0zzRMP929Hk_napzUubbqKcI185kugZpgmaRcqnfwvsLjvNULwpAVf0uxwxK6QLA57Wn1zUPR=s1352)

*A read-only text field can’t be altered*

> 图像说明：Read-only filled text field.

### Error text

Replace supporting text with error text when a text field is invalid. This maintains layout height without pushing content down.
When adding error text:

- If only one error is possible, error text should describe how to fix it
- If multiple errors are possible in the same field, error text should describe how to fix the most likely error

[▶ 观看视频：Error text replaces supporting text, explaining how to fix the entry](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmwbclree-GM3%20-%20Text%20fields%20-%20Guidelines%2026%20-%20v1.mp4?alt=media)

> 图像说明：Mobile UI of a sign up form indicating an invalid entry, and a hint on how to resolve appearing as supporting text below the container.

![Mobile UI of a sign up form with an invalid text field entry. The regular supporting text remains above the error message.](https://lh3.googleusercontent.com/uuL_TX46CiN7CPBYTtECJ_S_y3F3KSXo3V1dCKrybRb3fEC1qoJWKkIUNYogYfg-9nJSl-h9ZWwLTHIGoHF6z-vSu_Fi6_cT88-6KZK84YMn=s1004)

*Don't add error text in addition to supporting text, as it shifts content*

> 图像说明：Mobile UI of a sign up form with an invalid text field entry. The regular supporting text remains above the error message.

![Mobile UI of a sign up form with an invalid text field entry. The error message wraps to 2 lines.](https://lh3.googleusercontent.com/RwTJsgi0WYPWLdVEqFBC73VMJe74-2Pf1OkWJFrba8eDa04q1rJXrSbSIpghGrQloldEhcvcCQv5u0RjhqYxgemO5fAzBSYX7FQMTULmIOBp=s1004)

*Longer errors can wrap to multiple lines as long as spacing between fields adjusts automatically. Avoid very long errors.*

> 图像说明：Mobile UI of a sign up form with an invalid text field entry. The error message wraps to 2 lines.

### Error icon

Use an error icon when showing an error state. This provides an additional indicator.

![Filled text field with error message and trailing error icon.](https://lh3.googleusercontent.com/7Cjs2v2bwuswhDcBZ6fIVGAAO1onmLOZ9mUmuK8ASZrf5srEU3BCaC3uqJf69lzVacenYgH7xi0AWQakm4WbjwThzqKL0GvjUAGwoWfTTk8=s1352)

*The error icon can serve as a second visual indicator for errors*

> 图像说明：Filled text field with error message and trailing error icon.

### Icons & images

Icons, buttons, and images can be added to text fields. Common use cases:

1. **Icon button**

   Text fields can have nested icon buttons for actions like date pickers or microphone input. Make sure the button and text field both meet minimum tap targets.
2. **Success and error icons**
3. **Clear text**

   A clear icon button is part of the text field by default.
4. **Start voice input**

   A microphone icon indicates voice input is available.
5. **Dropdown arrow for a menu**

   A dropdown arrow indicates that a text field has a nested selection menu.
6. **Image**

   An image can help contextualize the required input, such as a credit card type. Images must be 24dp in height, allowing for optimal top and bottom padding within the field.

![Side by side view of text fields with different icons and images as leading and trailing elements within the container.](https://lh3.googleusercontent.com/NyHaukp6WV_o8dHgraenL-kfmZw7IiFRF4Iywpv-J9R0ZyKOg3Etqe1EFWnBuSpPyzNkt2Dm46h4UsQuPNruyInh0hz_aWOranYnFpXxjieE=s1352)

*Icon signifier Success or error icon Clear icon Voice input icon Dropdown arrow icon Image*

> 图像说明：Side by side view of text fields with different icons and images as leading and trailing elements within the container.

## Adaptive design

### Large screen layouts

Text fields shouldn’t span the full width of expanded, large, or extra-large breakpoints, as it impacts readability.
Instead, consider using columns, multi-pane layouts, or containers to limit the maximum width of the text field.

![Large breakpoint with text fields spanning the complete width of the screen.](https://lh3.googleusercontent.com/dLS05UcJwQzg3znG6nuetA2imkNxcfOgAbDwsBK5FgRDxfLRZbepNbXkizca4ID6B0LFN2ZdcQSzDvyAaSbXj0LU6Pec3YmUMasvij9aMTea=s1352)

*At expanded or larger breakpoints, avoid long, full-width text fields*

> 图像说明：Large breakpoint with text fields spanning the complete width of the screen.

![Compact UI for creating a new album with text fields spanning the entire width.](https://lh3.googleusercontent.com/lQM9mADX9ROiOMcWjbsP0YHDf5cdfVHy4g4x0GwQWIa4TWPIWaKlpU59ZB3g74b3aazXqYElxklpuv9kSe4fSWGHXzRPGqNoZLI-YvfAb3-5zQ=s1004)

*At compact breakpoints, text fields can span the full width of a window*

> 图像说明：Compact UI for creating a new album with text fields spanning the entire width.

![Larger breakpoint showing text fields bordered by image to contain width.](https://lh3.googleusercontent.com/UKkOKgmBHJcShdr9nAWrPdf5yvQ6JIvUPKKxhPS4cJZm1BYPKN5Xo4zrmRX8JCp4R0-KBCrd92Wrxc8fsnlsFhfEUz2pQvW-8FuZriHu2Ti7=s1004)

*For medium and expanded breakpoints, text fields should be bound by flexible margins, containers, or placed alongside other elements*

> 图像说明：Larger breakpoint showing text fields bordered by image to contain width.

### RTL languages

All elements of the text field, including text entry and icon placement, should be reversed in right-to-left (RTL) languages.
Only reverse icon symbols according to the [bidirectionality & RTL guidelines](/m3/pages/bidirectionality-rtl).

![A RTL text field with icon and supporting text flipped in position.](https://lh3.googleusercontent.com/6rMt3Z-99mOidGBQMq5muDkUCduFgKQXF8QX3OeFUOmFQR2bKHPhlq-JqxnF1cI8aSQ-XsH42-p3cFsblnOWP7V5SX-FzmjIq9TM62c5aZnbfQ=s1352)

*In RTL languages, text should input from the right, and icon placement should be flipped. Shown in English as an example.*

> 图像说明：A RTL text field with icon and supporting text flipped in position.

## Connected text fields

Text fields can be customized to group a small number of related text fields together, making content easier to digest.

Note: This behavior is not built into the component itself. It must be set for each use.

![2 UIs showing sign-in and account creation forms using connected text fields to group personal information.](https://lh3.googleusercontent.com/3wI0XonedUKVzjrLDvaPqQUpnteaIv9QYs9QYirlOhgfgol-32Qto-2B0SHAslhqdZK0azaZ3UkxJei1WA_-5boc7gvxUE4LYTo4soBar2Kqjg=s2048)

*Connected fields create relationships between similar kinds of content*

> 图像说明：2 UIs showing sign-in and account creation forms using connected text fields to group personal information.

Only group three text fields or fewer. If more fields are needed, use drop down fields for additional options.

![3 connected text fields with related information.](https://lh3.googleusercontent.com/sHa4-cH1Xa9Pbs6poSh6VbXmlqi0GTFJgvOuGEleZQQXCstdwPwJQAnpRmowq7qG0XxbSY4DeOHHOB2vA5SQuy8wd6KSS4ZZoxz3Ze6QlAfJoQ=s1004)

*Group three or fewer text fields together*

> 图像说明：3 connected text fields with related information.

![A contact form with 5 connected text fields.](https://lh3.googleusercontent.com/-fnaEBJrtmmdKTMPev3wQ9Uy8NzhhUk4tBIbW6E9ZpghTMPKKweBskaKI99JXYpF2Rth0ocv1qa4twl-MgRttunKakARWHddWxz-Mt3FxmbH=s1004)

*Avoid grouping more than three text fields*

> 图像说明：A contact form with 5 connected text fields.

### Don’t group error text for multiple connected fields

Error text on connected fields should appear below the impacted text field, pushing down the next connected field.

Once the error is resolved, the text fields should reconnect.

![Connected text fields with error text pushing apart two rows of fields.](https://lh3.googleusercontent.com/kkUodS0fonMG6MUNxg8344BbmpmfPiAvTAeG6FuVcGeAmkcjktQ4dibDKUuGouvKxpCN_UcRJkBVok7vEr_XQlJpzBnZAshjp5X7XSMf3bOW=s1352)

*Errors in connected fields still appear beneath each field*

> 图像说明：Connected text fields with error text pushing apart two rows of fields.

### Connected text fields only have one line of error text

Error text on connected text fields must be one line only.

If the error text looks like it may wrap to a second line, use standard text fields instead.

![Error text on a connected field incorrectly wraps to a second line.](https://lh3.googleusercontent.com/T6tZJln85jqLE8FGlra5AO6mBgAUw7qo3k24w6kf50S9-l9ilzIMj6L-0iUqOWf_XofLJ4HEnw4-0xcxEvxOlO_apww2hdHNWyouywtvyaRT=s1352)

*If a second line of error text is needed, don’t connect the text fields*

> 图像说明：Error text on a connected field incorrectly wraps to a second line.

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/text-fields/accessibility -->

## Use cases

People should be able to use assistive technology to:

- Navigate to and activate a text field
- Input information into a text field
- Receive and understand supporting text and error messages
- Navigate to and select interactive icons

## Interaction & style

An active state is shown by:

- Cursor and cancel icon appearing
- Label moving upward

![2 filled text fields both empty and populated, with label position, cancel icon, and cursor indicating active states.](https://lh3.googleusercontent.com/iKfDL22Zl-Kl7CrTVx6hD7Xyn8lN2Zrer-UGxQA9ff2JXtUYlPG7WWHFoAsnwIQ_rzh_A0EAuJ2oeuWHNLrTutvJzLifhwLyTZYkR37_VyJqRA=s1352)

*For both filled (1) and outlined (2), the label moves to the edge of the container when active*

> 图像说明：2 filled text fields both empty and populated, with label position, cancel icon, and cursor indicating active states.

Label and input text must provide at least 4:5:1 contrast with the background and container color. Icons must provide at least 3:1 contrast.

![A filled text field with label text that passes the minimum contrast of 4:5:1 for text, and 3:1 for icons.](https://lh3.googleusercontent.com/awaOucMvUbt6U-6TtJxTFF5AqvKKXc70YEqLExz1mrk0q4gcHmabGIt9SYqOVHa_CJvPMKcLwMwx89LO-o5Zi48SyWNyfiEQB-uVnG0WqRQ=s656)

*Make sure the label text has a minimum contrast of 4:5:1 with the background, and icons have a minimum contrast of 3:1*

> 图像说明：A filled text field with label text that passes the minimum contrast of 4:5:1 for text, and 3:1 for icons.

![A filled text field with label text that fails the minimum contrast of 4:5:1 for text, and 3:1 for icons.](https://lh3.googleusercontent.com/nZ9NQ02OeOuK43rfjGNPjlkLeq7vx0cz6RW3wyQR2wNgxVwOuOhzUALV7vNlY0FlxnZ4E4MaZzj-rUo0iNP1nNnXQOvXKF2sFh_f11bwcIy_=s656)

*Don't choose colors that won't pass Material's minimum contrast of 4:5:1 for label text, or 3:1 for icons*

> 图像说明：A filled text field with label text that fails the minimum contrast of 4:5:1 for text, and 3:1 for icons.

## Keyboard navigation

| Keys | Actions |
| --- | --- |
| Tab | Focus lands on leading icon button, if present, then text field. Skips focus if disabled. |

## Labeling elements

The accessibility label for a text field is the same as the text field label text. The role is **Input field**.

![The text field and accessibility label are both “email,” with “input field” as role.](https://lh3.googleusercontent.com/In90xnWwgmjcOzuQ6Y_L4x649Nva9nZe_3ha1AJOff1yPkSUsz_LLhDAMlW0ETmJbXZFg34d0kQQ0KrHntJuG00MS2kWkv6AsF02AfjkDaU9eQ=s1352)

*A text field’s label should include its UI text*

> 图像说明：The text field and accessibility label are both “email,” with “input field” as role.

### Icons & buttons

Icon button labels should explain the action, like **Show password**, or **Hide password**.

When an icon isn’t a button, label the status or intent, like **Error**.

![The trailing icon’s accessibility label is “show password.” The role is “button.”](https://lh3.googleusercontent.com/I3rDYKIn48i4W9QOHpWO7Z9m_eIBctjpWqQgH9zQCgwrH2IZS5MKacGhYDBfB5d4RRAiakc6sqw_8GeosnWVzguh41MZG1GePhp-t0UNsN8q=s1352)

*When a text field’s trailing icon acts as a button, the accessibility label should clarify its function, while the role explains the component type*

> 图像说明：The trailing icon’s accessibility label is “show password.” The role is “button.”

### Supporting text

Supporting text should be included as helper text description, like the **aria-describedby** field on web.

As a fallback, the main label can contain both label text and supporting text.

![A text field’s accessibility label reads has “contact email,” for label, “input field” for role, and “enter a company email address” for description.](https://lh3.googleusercontent.com/IrZbHU8K0Ru-Q_mUfqyEuFUzQYT-s-VJjO9xaxWu-b7aK3RdyZkzSO5zTGV5xtoB8da9DJltCrXn6aDeT-Y8C3MdlqWKPKTY_r9ApdNs7NcA2w=s1352)

*Include a text field’s supporting text in a separate accessibility label*

> 图像说明：A text field’s accessibility label reads has “contact email,” for label, “input field” for role, and “enter a company email address” for description.

### Errors

When there’s an error, the role is **Alert**, and supporting text is replaced by an error message.

![The text field accessibility label is: UI text “Enter a 5-digit zip code.” The role is “Alert.”](https://lh3.googleusercontent.com/CWPGrIBDF0g9eRr1H675fEwwJ-5U73__ecQJufNxT-4ZmkEA4iw6ft0JeTDBDuumtMAmi1trlTd0pXYwvZY82FVParH0J-rwnj8znDC_S_V-=s1352)

*Text field error messages should use an Alert role*

> 图像说明：The text field accessibility label is: UI text “Enter a 5-digit zip code.” The role is “Alert.”

### Counters

The character counter's accessibility label tells people how many characters they can enter into the text field.

![A character counter's accessibility label reads: “Character count, 148 of 200 characters entered.”](https://lh3.googleusercontent.com/z4766nXKMpuFEgBWWJOozQqhgztfFdMDrTeJsICS7UIggwwp88LBM-sLD-_rLV178IzlnFUau0rOudjiFZKqdAT4OZW0zQ7BOXCc94V2VnU=s1352)

*The character counter’s label should include current characters and total allowable characters*

> 图像说明：A character counter's accessibility label reads: “Character count, 148 of 200 characters entered.”

### Asterisks in required fields

Asterisks can be used to mark required fields.

When using an asterisk in the label text, include it in the accessibility label.

![Accessibility label reads: “Username.” The role is “input field.”](https://lh3.googleusercontent.com/Z8bmzhrMc8OAXS0kZepGlNIOqJ2CUBzqwpRKmDzaMBsVjPwlJfJII_o78_iAAO_ZK8zsuPPGS2rtW20TdZTUyVEeswIQxGU_46udmypFz5N9=s1352)

*Include an asterisk in accessibility label if it’s included in the label text*

> 图像说明：Accessibility label reads: “Username.” The role is “input field.”
