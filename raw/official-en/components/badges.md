# Badges

> 来源：https://m3.material.io/components/badges ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-07-17T06:58:33.953Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/badges/overview -->

- Can contain labels or numbers
- Two variants: small and large
- Anchor badges inside the icon bounding box, at the upper trailing edge of the icon
- Limit content to four characters, including a **+**
- Keep the default color mapping

![3 icons with badges. 1 is a small dot. 2 is a larger circle with a 1 digit number. 3 is an oval with a 4 digit number.](https://lh3.googleusercontent.com/YPLc3Imxhz_i6A1CvoPe4mmTpX-DmLoZISZVFbvSjeX58Yo1kXi1_vnqdFUacrE2L1cOEenPTLmfkghyxFkYlRAd0w8yA58Yc7z5qhv-Q31v-w=s2048)

*Small badge on a navigation item Large badge on a navigation item Large badge with max characters on a navigation item*

> 图像说明：3 icons with badges. 1 is a small dot. 2 is a larger circle with a 1 digit number. 3 is an oval with a 4 digit number.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Android / MDC | Android Views (MDC-Android) | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/BadgeDrawable.md) |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |
| LIT_IMPLEMENTATION | Web | Unavailable | — |
| Jetpack Compose | Jetpack Compose | Available | [打开](https://developer.android.com/develop/ui/compose/components/badges) |
| Flutter | Flutter | Available | [打开](https://api.flutter.dev/flutter/material/Badge-class.html) |

## Differences from M2

- Color: New color mappings and compatibility with dynamic color

![Navigation bar showing 4 icons with different badge variants in a bright red color.](https://lh3.googleusercontent.com/3jU_Obz6sggQMa2nvtvQOvrSgoJYOPsj4Q9xYfgQzQMVqo5M8GircHRCTpiitkMqD3NOKQglegz3SQtQGVEed0YYejQgNR0hqwbyGqT7s44=s1352)

*Badges have new color mappings*

> 图像说明：Navigation bar showing 4 icons with different badge variants in a bright red color.

## Specs

<!-- canonical tab URL: https://m3.material.io/components/badges/specs -->

![5 aspects of badge anatomy on a navigation bar.](https://lh3.googleusercontent.com/1c2wjkW2_C9l1HmNkRT8GpeQ7WqSDcJdMKdNym4xk_wPBfFSgVP3NhSXBwBV52vI3L-Z7CAmnY7c-1WM1I9xfyj4EfI_ucXRgOhWSRvfLy5E=s1004)

*Navigation bar Small badge Large badge container Large badge label Large badge maximum character count container Large badge maximum character count label*

> 图像说明：5 aspects of badge anatomy on a navigation bar.

![5 aspects of badge anatomy on a navigation rail.](https://lh3.googleusercontent.com/9yjKmecr7ZJh2Tm71DBDcwftLy2cMEpCW2yl73CCr7kUctUtmKaW78yFdO-0ZUSBXShJh9CDLZtQhcOyVt9CmdNhywVGvneguYneZMeui26j=s1004)

*Navigation rail Small badge Large badge container Large badge label Large badge maximum character count container Large badge maximum character count label*

> 图像说明：5 aspects of badge anatomy on a navigation rail.

## Tokens & specs

Browse the component elements, attributes, tokens, and their values.

_Interactive component token table (component tokens) archived as `raw/source/dsdb/TOKEN_TABLE.59a1b3a9a90ca8b3.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview)

![5 applications of badge color on light and dark theme navigation bars.](https://lh3.googleusercontent.com/GXqQAaWohBPLwvJAZUGaxFwy8CI_R4BLcAXPDq-e4P67CObmbEHL-GzwJbo6hBOmuqFuoV8QrPMXhmL2Zfca9_o5bTyMbxGhVxeM1Fwf7KU=s1004)

*Badge color roles used for light and dark schemes in navigation bar: Error Error On error On error Error*

> 图像说明：5 applications of badge color on light and dark theme navigation bars.

![5 applications of badge color on light and dark theme navigation rails.](https://lh3.googleusercontent.com/8-bcqHO-CggN9L5OTiWVxPDT-wPzcurO0xXI7dZeo5htfXRjDwMnoMl_Qco9Z8NGG9CE2_5qrO2QdLV-nmieRVopeqNZeeHavE0GJqJpLRA=s1004)

*Badge color roles used for light and dark schemes in navigation rail: Error On error Error On error Error*

> 图像说明：5 applications of badge color on light and dark theme navigation rails.

## Measurements

![Annotation of badge sizes, padding, and measurements from the corner of the icon to the badge opposite corner.](https://lh3.googleusercontent.com/_9tsQOYHX4YH6bQJJwi1ylkI-nu2RJBNb84ivjXE8ksTqqpuE4w-riSO17Sh2gclSOMxjzlDHS_B2zKmb7uBo3Y1ZBPiLWi6UoHlHOAK9Zw=s2048)

*Badge padding and size measurements*

> 图像说明：Annotation of badge sizes, padding, and measurements from the corner of the icon to the badge opposite corner.

| Attribute | Value |
| --- | --- |
| Small badge shape | 3dp corner radius |
| Small badge size (HxW) | 6dp |
| Large badge shape | 8dp corner radius |
| Large badge one digit size (HxW) | 16dp |
| Large badge max character count size (HxW) | 16x34dp |
| Small badge: distance from top trailing icon corner to bottom leading badge corner (HxW) | 6x6dp |
| Large badge: distance from top trailing icon corner to bottom leading badge corner (HxW) | 14x12dp |
| Large badge padding between badge and text container | 4dp |

## Configuration

Different badges are shown on navigation destinations in various states.

![Diagram of 3 badge variations shown on navigation destinations in various states.](https://lh3.googleusercontent.com/dmnjAmE1Ol38Ijd8REgLVSvLNv733cEX_WngU88yFKfiKjSdwanYmhHnCGueyMQAzJRxRMrvdgtC2KPaNzyG_B4Rn3ptMP-22440icqyFFKmFA=s2048)

> 图像说明：Diagram of 3 badge variations shown on navigation destinations in various states.

1. Inactive with label - small badge
2. Inactive with label - large badge
3. Inactive with label - large badge max character count
4. Inactive - small badge
5. Inactive - large badge
6. Inactive - large badge max character count
7. Active with label - small badge
8. Active with label - large badge
9. Active with label - large badge max character count
10. Active nav bar no label - small badge
11. Active nav bar no label - large badge
12. Active nav bar no label - large badge max character count
13. Active nav rail no label - small badge
14. Active nav rail no label - large badge
15. Active nav rail no label - large badge max character count

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/badges/guidelines -->

![Diagram of 4 badges in different configurations on a navigation bar's destination icons.](https://lh3.googleusercontent.com/WW4kAmCmXnoqToY5MvQUrslPdDEQ8SITTt-blLzy8AFHHLNnmnapwUHreoDqmIJ3jtkQiu9XfWGDad2cXIEIeRjsaJEXdeUi9k8k0KSz4mU8=s2048)

*Large badges and a small badge in a navigation bar*

> 图像说明：Diagram of 4 badges in different configurations on a navigation bar's destination icons.

## Usage

Badges are used to indicate a notification, item count, or other information relating to a navigation destination. They are placed on the ending edge of icons, typically within other components.

There are two variants:

1. Small badge
2. Large badge

![Diagram of 4 badges in different configurations on a navigation bar's destination icons.](https://lh3.googleusercontent.com/uFqVZke6aHAUkolY_18lyq9-5L8L2X5LQND0RYYbI1RYfRSspzhILD4cWiiqW5f4TTzFUAlUt84SMD77WgOXNhk-lxBn2Aa9TNMaBcXPkXM=s1352)

*Navigation bar with four badges*

> 图像说明：Diagram of 4 badges in different configurations on a navigation bar's destination icons.

A **small badge** is a simple circle, used to indicate an unread notification.

A **large badge** contains label text communicating item count information.

![A small badge is a circle with no characters.](https://lh3.googleusercontent.com/Xnibw8kAnTzaV0TmLVU5oOfL5xZTO6E8gxqFFo843YlClRZ3TI3eTR7cGtDL76c7_3oQ6xVKU3l7NV0PxnLeYgRw3ATNSz91ytruFjCWBNSIhw=s656)

*Small badge*

> 图像说明：A small badge is a circle with no characters.

![A large badge holds 4 characters and expands its container's width but not height.](https://lh3.googleusercontent.com/UiES3FVbu4QTgh3y8L-WfQz6q2u2ao86ZpjIGDu6CxAIgDLxmu7zM-RC33uLQPuDaUJtgI1qqck8tM_bdeOfiZYNPg-PBiIsJD-7QV6gyc3a=s656)

*Large badge*

> 图像说明：A large badge holds 4 characters and expands its container's width but not height.

### With other components

Badges are most commonly used within other components, such as navigation bar, navigation rail, app bars, and tabs.

![Navigation bar with 3 icon buttons. 2 icons buttons have badges and 1 doesn't.](https://lh3.googleusercontent.com/7x0-FOU4WLOjNlCsermSolyS9RteXAPPoT42fkHBN8opUNVmKr4gn6NMX1miSSBanUnlNtkLW1DvQ7c1GyN92Pwy6cVCacsiXVFGVRK7MiOU=s1352)

*In navigation bars, hide the badge once the destination has been selected*

> 图像说明：Navigation bar with 3 icon buttons. 2 icons buttons have badges and 1 doesn't.

## Anatomy

![Small and large badges on 2 icon buttons.](https://lh3.googleusercontent.com/GGM9tKJ0B3vCsUFfXvx3xucVFQfz-NBOlIfAT101EMioshLVLccAgFedEPfKn57nR1wLtMYNdm-IY4rd6ayfdc9jVVZgrfFX3QypzCF2uv6i=s2048)

*Small badge Large badge container Large badge label*

> 图像说明：Small and large badges on 2 icon buttons.

## Container

There are two container options for the badge:

- Small badge with no text
- Large badge with text

![A small badge on a navigation item.](https://lh3.googleusercontent.com/MnQW5omvUABLKCkH0wvhCn5wy_AZMs15Xs-B4olPqxg5ysnchxS_puZ1FNS3IwUPtZB9UfOIMuQ1JaRDnNngoTXyapUkFyQTyQeWD3a3G6U=s656)

*A small badge uses only shape to indicate a status change or new notification*

> 图像说明：A small badge on a navigation item.

![Number 10 displayed within large badge on a navigation item.](https://lh3.googleusercontent.com/yTROt6clWvQuiSpINL19T3GxO9mRhJq3PnchrDX2DKjajMsXFVMRbXVOjMSdxDp5EyBgaBh6Oy2EoyEqOD_9b10aqn1T9Ao-477-a1KSIhuR=s656)

*A large badge displays a number within a container to indicate a quantifiable status change related to a destination*

> 图像说明：Number 10 displayed within large badge on a navigation item.

Badge containers are anchored inside the icon bounding box. As the number count increases for large badges, their width expands, but keeps the same placement.

Badges use a color intended to stand out against labels, icons, and navigation elements. Use the default color mapping to avoid color conflict issues.

![Small and large badges on the left side of 2 navigation items in a right-to-left language.](https://lh3.googleusercontent.com/0pb1ShWIh0NlsR90FD3DhZTlw_WLTm3g1IzsMgL3OFnQ6L0WtBAOY3u96IduLyZHaxTkNIZlBHZMD-qswd7tf6iPCYiIRbsDDgLocst4fyTM=s656)

*Change the position of the badge for right-to-left languages*

> 图像说明：Small and large badges on the left side of 2 navigation items in a right-to-left language.

![Small and large badges at random positions on 3 icon buttons on a navigation rail.](https://lh3.googleusercontent.com/gFySn915FI3W3nZDFr4Xq8071dizo-GQHaXLRuchuHgK4hIyUOIlaLY2MzUGSZlqVRnqjcDav9JqcBTeQZ5sEWGtlmVYlDkckh9RLoMG2PE=s656)

*Badges have fixed positions. Don’t change the position of the badge arbitrarily or place the badge over the icon.*

> 图像说明：Small and large badges at random positions on 3 icon buttons on a navigation rail.

![Small and large badges in default red color on 3 navigation items.](https://lh3.googleusercontent.com/V2PhBHEyNO26yjJjKF12Y9nCoAV3RA7tiqy_7gKw7ii54q0OMlXZXVYlX9T8-TD4TW7eznOAvSZ6yGbBPEg4npgNeKHVj7EA5fNSH0trbMU=s1004)

*Use the default badge color*

> 图像说明：Small and large badges in default red color on 3 navigation items.

![Small and large badges in custom colors on 3 navigation items.](https://lh3.googleusercontent.com/KVQt8UOG5GNyTKn_VIBFqdS6oWetG4yuQ5yz-DLD__H_e4E8qa3NEDHqRx5RsnK7y5HzLi1HcHBSAj3mhlHJE6XWV2d5oIIzU8AaG6QzQzUlxg=s1004)

*Avoid using custom color roles for the badge container and label text. If custom roles are necessary, make sure they have contrast of at least 3:1.*

> 图像说明：Small and large badges in custom colors on 3 navigation items.

### Label text

Label large badges with counts or a status. The maximum number of characters within large badge label text is four, including a + to indicate more.

![4 icons with increasing number badges. The badges represent quantities, using a "+" symbol for quantities over 999.](https://lh3.googleusercontent.com/nv1FZ20NCIhw_EZE1-GVgXIQZBgb2qT-sN6lT_Gaf9rVTpJZxanhu3r2BNS5QF0VvuEeuTlapZxKGixzORo3GqEH9PRi_4FO4rOi1yA7ppItmw=s1352)

*Large badges with one to four characters*

> 图像说明：4 icons with increasing number badges. The badges represent quantities, using a "+" symbol for quantities over 999.

Use the recommended maximum character count to ensure labels don’t extend beyond the badge container.

![4-digit numbers condensed to a 3-digit badge with "+" to fit the badge container's width.](https://lh3.googleusercontent.com/JlkyUbszD_Omxchtyz9nUjJnngKqgIO4GFVfgd58LrMZyrSK2cXpv5rPd4I6naGj_FDHgFeAtvGf7UQVoOcV1sxRPRc0zt-2Ot3EFbByZaW8jQ=s656)

*Truncate badge labels as needed*

> 图像说明：4-digit numbers condensed to a 3-digit badge with "+" to fit the badge container's width.

![4-digit and 5-digit number badges on navigation items exceed the badge container's width and get cut off at the edge.](https://lh3.googleusercontent.com/VeCFijcq9clq9rs-jcdfV5yjbO2YqhQussgz896LwJE1J9G76Elsb6bvS5E_roRG9mfT_XcjOqbhjOB9Ph9Eq3-o_vQHXf67BaHlmCJX_hw=s656)

*Don’t let the badge get cut off or collide with another element*

> 图像说明：4-digit and 5-digit number badges on navigation items exceed the badge container's width and get cut off at the edge.

## Placement

![Large badge to the right of a navigation rail item.](https://lh3.googleusercontent.com/_hL3jKWJ6VmU7MY1KURTraC_8hCIQ9xhHuRk61o1ljbS9dAhH114Gl2UczjSJdmpd_CyvAFY9xJkY7sqXO5bNRyCgZUqqHYw3l9ci9zBgILV9g=s1004)

*Use a large badge to show count information when visual collisions aren’t an issue, such as in a navigation rail*

> 图像说明：Large badge to the right of a navigation rail item.

![Small badge on an icon button in an app bar.](https://lh3.googleusercontent.com/LquPcPGXii2Er-Slb9CTr9vxPZUNbrm8TbYxdrDDq4wOP7iJ7dFQGuOKM3njaTCQag3SV9RA7Pg6i7XSVgD_I41EpTMGFfT6H-Dy1pISb-El=s1004)

*Use a small badge when spaces are tightly constrained, such as app bars. Small badges won’t run into the edge of the screen.*

> 图像说明：Small badge on an icon button in an app bar.

![Large badge placed at the end of a tab.](https://lh3.googleusercontent.com/9FlA-dHu3Jh_JpHJEWKerkjs5-K4ZqbLejOfQ6fYtBSvmDN3DI_1vdsZeJ3vJBdI5l46g52oNFSi2eHTVqoX8_1YmpT0LcT08qwAhucoel2I=s1004)

*When an icon with a badge is followed by text or another element, place a large badge at the trailing edge*

> 图像说明：Large badge placed at the end of a tab.

![Large badge overlapping the icon and text in a tab.](https://lh3.googleusercontent.com/XRt3txTb5plWBHfsiTgj6PdjTQAVYcID5WRL-vOd0xs8dfF12lCev6rZ_jwYmXEgbAyGN-JCs06nV4wZbemcCaEXCkoBqDom4BvXcvmdqzsA=s1004)

*Avoid using a large badge when it might overlap with a trailing element. Either place it at the trailing edge or use a small badge instead.*

> 图像说明：Large badge overlapping the icon and text in a tab.

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/badges/accessibility -->

## Use cases

People should be able to use assistive technology to:

- Understand the dynamic information conveyed in badges, such as counts or labels
- Address badge announcements by selecting corresponding navigation destinations

## Interaction & style

Badges are most commonly used within other components, such as navigation bar, navigation rail, app bars, and tabs.
When a badge is used to indicate an unread notification, the badge gets hidden once it's selected.

[▶ 观看视频：An animation of a badge disappearing once it's tapped.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flvp03lg1-GM3-Components-Badges-Accessibility-1-v01.mp4?alt=media)

## Visual indicators

Badges use a color intended to stand out against labels, icons, and navigation elements. Use the default color mapping to avoid color conflict issues.

![Diagram of large and small badges showing that they need to pass 3 to 1 contrast.](https://lh3.googleusercontent.com/2OUy17SH8vaaJMVV5u_lm7kQjYtPesz8ZkpHIKRmJCUw9RJaxxf1XFn57XrNAHJJdVMKU5W9qhZo_MBLugfs3v0vT_3k12zAwv-eB1XH7Fwhjg=s656)

*Badges must use default color with at least 3:1 contrast*

> 图像说明：Diagram of large and small badges showing that they need to pass 3 to 1 contrast.

![Diagram of large and small badges not passing 3 to 1 contrast.](https://lh3.googleusercontent.com/KW3ozuP3UpgF3bkJcHzQ8DqGxuByU7bZYPjntzsfOjloisTeOKh0f9i5M_o-Xr6Mt3_UHyhRR5gscLAKaOcStIZP4sIWhmNTLHX9lNVO95Zd=s656)

*Avoid using custom color roles for the badge container and label text. If custom roles are necessary, make sure they have contrast of at least 3:1.*

> 图像说明：Diagram of large and small badges not passing 3 to 1 contrast.

## Labeling elements

The accessibility label for a badge item will be read after its navigation destination. Any numerical badges will have their number read, while non-counting badges will simply announce **New notification**.

![Navigation bar highlighting numerical badge.](https://lh3.googleusercontent.com/sYgK1pVmgYU1CJ9J8NixonVLtQ8Dab-D_icL6LEinTDZNjQiqPvpMWiBRdDaS6xRMuGnLTqQ1kYDHYm7HiCPnPXZFE7t8jXjlSmmYHk3XcNs=s1352)

*Numerical badges will have their number read*

> 图像说明：Navigation bar highlighting numerical badge.

![Navigation bar highlighting non-counting badge.](https://lh3.googleusercontent.com/R_x9_eLuBoCpUL7SBxj0W-xPGNHECeCiB0ckwUQqjM45q4gLaZdG1sY0chs71AGqwvWkK-IbVzo001kIh_yTMyRa42d5qbHK_v5x9Xc4RrA6=s1352)

*Non-counting badges will simply announce New notification*

> 图像说明：Navigation bar highlighting non-counting badge.
