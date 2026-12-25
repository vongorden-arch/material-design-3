# Cards

> 来源：https://m3.material.io/components/cards ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-07-24T06:14:05.288Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/cards/overview -->

- Use cards to contain related elements
- Three variants: elevated, filled, outlined
- Contents can include anything from images to headlines, supporting text, buttons, and lists
- Can also contain other components
- Cards have flexible layouts and dimensions based on their contents

![3 variants of cards](https://lh3.googleusercontent.com/82X15DbNDk6VyEx4Z_Jp3nPFk1RQsd2VgMkkjjSqL0ba-V8rSxlkD5ZztMASnCJWOGrD2fwwEB6PTfjcLh2J5TkZ9qkICYADph3XNL3aUxhoCw=s2048)

*Elevated card Filled card Outlined card*

> 图像说明：3 variants of cards

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Flutter | Flutter | Available | [打开](https://api.flutter.dev/flutter/material/Card-class.html) |
| Android / MDC | Android Views (MDC-Android) | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/Card.md) |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |
| LIT_IMPLEMENTATION | Web | Unavailable | — |
| Jetpack Compose | Jetpack Compose | Available | [打开](https://developer.android.com/develop/ui/compose/components/card) |

## Differences from M2

- Color: New color mappings and compatibility with dynamic color
- Elevation: Lower elevation and no shadow by default
- Variants: Three official card variants – elevated, filled, and outlined

![M3-style card](https://lh3.googleusercontent.com/uJxH5OPQ8PqhJ28BHJK4-sHp0y5NEaVT_iZNTkpobRUKgWZMSza-Z-TFrGvxp-cU-YPAfyA2445FW7ElFAlvTmWWjnePAT1u_88pdziv4Dc=s1352)

*Cards have updated colors, elevation, and variants*

> 图像说明：M3-style card

## Specs

<!-- canonical tab URL: https://m3.material.io/components/cards/specs -->

## Tokens & specs

Select a component variant below to see its elements, attributes, tokens, and their values.

_Interactive component token table (Card - Elevated, Card - Filled, Card - Outlined) archived as `raw/source/dsdb/TOKEN_TABLE.100ebfb4332adab1.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Elevated card

![Diagram indicating elevated card container.](https://lh3.googleusercontent.com/E3Vi9qZnejfvkANGxN7TTmb5Utn3gzxXo8tbngvR9A83WXhpvV-mK_p9erAn4wBXMFmFRXpw2SmD7N-mIEq_5nOkXuKc8LOzoFXj6Oa8G1lv=s2048)

*Container*

> 图像说明：Diagram indicating elevated card container.

Default values (enabled state)

| Element | Design attribute | Role | Token |
| --- | --- | --- | --- |
| 1. Container | Color | Surface container low | md.sys.color.surface-container-low |
| 1. Container | Shadow color | Shadow | md.sys.color.shadow |
| | Elevation | Level 1 | md.sys.elevation.level1 |

### Elevated card color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview/)

![Color diagram indicating elevated card surface color.](https://lh3.googleusercontent.com/gOvzxWalOCyRSRq6I8AqYgS6Y-XJlhBZ7VW82pxtb3dFUccU5LHnNcaccQ4BVnHcQflh6KOXqswxajoIj-v_9S6huJlw4kvNscb4UZN6Zb0=s2048)

*Elevated card color roles used for light and dark themes: Surface container low*

> 图像说明：Color diagram indicating elevated card surface color.

### Elevated card states

States are visual representations used to communicate the status of a component or interactive element. [Learn more about interaction states](/m3/pages/interaction-states)

![Diagram of 5 elevated card states.](https://lh3.googleusercontent.com/8OD9zWeF6hOtcHP-XQEqSVrCYSmtOFcwnb19h4zkqIDtpszCMXho0opgebc5B_ukqbsOiK-Q_iMQoDf1Iz94KTS5kg3zH3qXyF8Ki9kZAo0_=s2048)

*Elevated card states: Hovered Focused Pressed Dragged Disabled*

> 图像说明：Diagram of 5 elevated card states.

## Filled card

![Diagram indicating filled card container.](https://lh3.googleusercontent.com/RbaHdHqyYyeHjx_eq4Kbjc4e3WWtYoHRrwqEg2mnQUhLVLjtwyp3KtjjaHrV6kdyFRPu5O26lbeXiQwSA3kQSGeiiggAit3rHjrWhadLuwCU=s2048)

*Container*

> 图像说明：Diagram indicating filled card container.

### Filled card color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview/)

![Color diagram indicating filled card surface color.](https://lh3.googleusercontent.com/28sRV5HrMfndGdrvcX_VHMHcm9rf_kk7W_LC3Jom8_R9rtsrEJAMjjPVT552KXBmxiaMKszeZ5QenLT1ejk3anom5NgsKHr-02mDyG4VEuzl=s2048)

*Filled card color roles used for light and dark themes: Surface container highest*

> 图像说明：Color diagram indicating filled card surface color.

### Filled card states

States are visual representations used to communicate the status of a component or interactive element. [Learn more about interaction states](/m3/pages/interaction-states)

![Diagram of 5 filled card states.](https://lh3.googleusercontent.com/dyvw6FZH2BO4dAPsybP7VtJyu3dvPM_SK6YtHcXcFOSbUXx2KFiOganJcT29S4R85p3ZNem11PKaAFjRQLg4nGHjca0CLE2MF2N4t9vUn0E=s2048)

*Filled card states: Hovered Focused Pressed Dragged Disabled*

> 图像说明：Diagram of 5 filled card states.

## Outlined card

![Diagram indicating outlined card container and outline.](https://lh3.googleusercontent.com/mwuwAzgNXs1xArEeUNQ5ayKXGbsLGzverYdD2EPiqL9Nk2EoZb5LEVop_RyeltCreY-py6o6B5Ry1lndyG6bQ-7p8AvUYtNNmlu1D10dwqSU=s2048)

*Container Outline*

> 图像说明：Diagram indicating outlined card container and outline.

### Outlined card color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview/)

![Outlined card color roles in light and dark themes.](https://lh3.googleusercontent.com/X8jbeHzsvv736FiatKGB2IOlsdiGVljvmrVCHUTgi0Au8RPx_aVvF1UMhbbjcAu--WnKD3LAWI4hLZiLmW9Q4oO0BkuSR4HpsAmpqleifMA=s2048)

*Outlined card color roles used for light and dark themes: Surface Outline variant*

> 图像说明：Outlined card color roles in light and dark themes.

### Outlined card states

States are visual representations used to communicate the status of a component or interactive element. [Learn more about interaction states](/m3/pages/interaction-states)

![Diagram of 5 outlined card states.](https://lh3.googleusercontent.com/knnDmfc6SIH-85gkuLOhQRHJhvHpPRGu_OzMgaQMMtDnloC-fCR1jJl1PGG0AP72kt6sqmBKlZgIbQ80HKeubSnxa5_zUOYcA0-Ip1hiQV4=s2048)

*Outlined card states: Hovered Focused Pressed Dragged Disabled*

> 图像说明：Diagram of 5 outlined card states.

## Measurements

![Diagram with card layout measurements.](https://lh3.googleusercontent.com/el_YhKWDFNMsVV51gm6oChPgPeNh4NiZU7_jdajUv38w5rT3nVlzDXfArepuPH38d1er7SCslFJyrf-KaBtIap102w7_CFnOj_BVu43S-ds=s2048)

*Card padding and size measurements*

> 图像说明：Diagram with card layout measurements.

| Attribute | Value |
| --- | --- |
| Shape | 12dp corner radius |
| Left/right padding | 16dp |
| Padding between cards | 8dp max |
| Label text alignment | Start-aligned |

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/cards/guidelines -->

![3 variants of cards: elevated, filled, and outlined.](https://lh3.googleusercontent.com/3HhAu8KztXii_Oh2aWYJhlDhCLHtxKSCppgG6XnelBGnbBfM6gL0AR7QnKTKeV4UouPgb_WFFllCjp0VzZLGG3cRDJ9O9FAZrsFoJYhs8lhR=s2048)

> 图像说明：3 variants of cards: elevated, filled, and outlined.

## Usage

Use a card to display content and actions on a single topic.

Cards should be easy to scan for relevant and actionable information.

Elements like text and images should be placed on cards in a way that clearly indicates hierarchy.

![Example card containing an image, title, text, and button.](https://lh3.googleusercontent.com/gqiBEZ9KC7Rb6GpnTxyn3pV5vGPVRWMiy3XyIAsjvNhQOEBnQtiLhX-8AzLrIuEDEaXKVnN3WFHNADx4nFsimQKF9AvLGvvyChm3Sf5FBJj-=s1352)

*Cards can display content and actions on a single topic*

> 图像说明：Example card containing an image, title, text, and button.

Cards can serve as entry points into deeper levels of detail or navigation, such as a music album or details on an upcoming vacation.

![Example world tour card.](https://lh3.googleusercontent.com/BKHZ8tulNOKVeZdpyR6oiYvISoXRTH1R7o53U5u6x7UqKA92L50pyazrdzbeQd7uguqtORywip28qgQgKw-SMNPRrQvuWJBa6xXBWNg1Cb-i=s656)

*Card text and image show a clear hierarchy*

> 图像说明：Example world tour card.

![Card displaying connected details about a world tour.](https://lh3.googleusercontent.com/6POoB4SlrqIGP8gMtyivxnc340ZCyJZ5o9OtuKnu4zkb1fPEUr4KPbp4F45vyIzyz9uBY_eFCScgMnwg8fJ9LTS-lyUmMKEpCtK9KwfegzQ=s656)

*Use cards to display related information on a single subject*

> 图像说明：Card displaying connected details about a world tour.

Cards can be displayed together in a grid, vertical list, or carousel.

![4 cards together in a grid layout.](https://lh3.googleusercontent.com/ouYK68Um9H3F00ImhO8RbYCmwL0g0M3w4nwp9rPaClnMab3naYRJreBwbuvt8XHNPZ348Yu_dhb5PfLmlurQIGu-q7T_0pKLSO_OfPu-p1RLZw=s656)

*Cards can be shown together*

> 图像说明：4 cards together in a grid layout.

![5 albums in a vertical list of cards.](https://lh3.googleusercontent.com/VhLq8CrK59sufccXAOkxZyrt5Hm6HQm7Y8EtmXaapoUTT876aHotU6t6pHh6rAgEmtyCzlJHaR5Pbw1eDzVdLICWtI2Ea2quK0Zv6ge5n0XS=s656)

*Don't force content into cards when spacing, headlines, or dividers would create a simpler visual hierarchy*

> 图像说明：5 albums in a vertical list of cards.

There are three card variants:

- Elevated
- Filled
- Outlined

Each provides the same legibility and functionality, so the variant you use depends on style alone.

![3 variants of cards.](https://lh3.googleusercontent.com/Yq-M7hw8Gkep-L5_ojdJQWlwPzRv6UpUaIBRQH-UZ4WYrzf139V5dpbgcArDmUgKH0beUxHaeOz-XvGLr4Q2S9Fkm86itktI1PMVNcTYQc2H=s1352)

*Elevated card Filled card Outlined card*

> 图像说明：3 variants of cards.

![Example elevated card.](https://lh3.googleusercontent.com/ONgVB5I0TlpP03j3Qk2vUdDqqXIDnW0YiZixzb9ZMp9KdHjcomHf8GqqFMU7mpKcAsYGuKhZF3Dn9YQuc5hqDRCfwtH-aqiL1Ls3HqVZtR4=s656)

*Elevated cards have a drop shadow, providing more separation from the background than filled cards, but less than outlined cards*

> 图像说明：Example elevated card.

![Example filled card.](https://lh3.googleusercontent.com/Lf_MwrLNlnkuzzwRrc_pe_KPJ4LYI6sm_-ADncbbN3nij4_-ffrhngOo-MLBmpWPl9j1IlXKUY2BYtRFWj2goED7PeN3PlVblIjgeVXlhBFeLg=s656)

*Filled cards provide subtle separation from the background. This has less emphasis than elevated or outlined cards.*

> 图像说明：Example filled card.

![Example outlined card.](https://lh3.googleusercontent.com/AtPeOgeFeP7JA3EazylN8kIvCL0eAIV9N6oLQjBTgqkceAuT54tkbHy9AN5FTrqb1glB-H-w41CkFRl5LKkCScMdxVVfs_XDjguwBqYNBFY=s656)

*Outlined cards have a visual boundary around the container. This can provide greater emphasis than the other variants.*

> 图像说明：Example outlined card.

## Anatomy

The card container is the only required element in a card. Card layouts can vary to support the kinds of content they contain. Below is a common configuration of elements.

![Diagram labeling the 6 parts of card anatomy.](https://lh3.googleusercontent.com/-eiTnWJl-s5HUIjPs1tfHU9HJp4izquC1-CiHPmdGA3Eq1YAw82dWNDHWYoQN1aUiXKSQm1jkq8uHW8i2aR_xg8kUxVMmHW-tyV93R8gmc0=s2048)

*Container Image Button Supporting text Subhead Headline*

> 图像说明：Diagram labeling the 6 parts of card anatomy.

### Container

Card containers hold all card elements. Their size is determined by the space those elements occupy. Card elevation is expressed by the container.

The card container is the only required element of a card. All other elements are optional.

![3 card containers with various elements: 1 with all elements except a button. 1 with a container, headline, supporting text, button. 1 with a container, headline, supporting text, 2 buttons.](https://lh3.googleusercontent.com/SAP94b-F0kTX_l2cts_k8B6geRYTg68p3S2I6E6Qd1pez8St_VE1qXwRiswAv3HVAqsz-KloMlytJ_b5qVRsg7X0dmSIdtKl40E3R2cOlrMzmg=s1352)

*Card size is determined by the elements it contains*

> 图像说明：3 card containers with various elements: 1 with all elements except a button. 1 with a container, headline, supporting text, button. 1 with a container, headline, supporting text, 2 buttons.

### Content blocks

Card contents are grouped into blocks. Content can have different levels of visual emphasis depending on importance.

Card layouts vary to support the kinds of content they contain.

![Diagram of card content blocks.](https://lh3.googleusercontent.com/fRkMzzO3sRagyLGvRpl8m2MIqKiQLGtkm6JLeeIwCDIaGx1bDWX_klVuuJD7nQwBwOj7ryWeKKAHZswl_qxoeOnoQBqnb7gP-fZYFitjybNz=s1352)

*Cards can contain a headline, subhead, supporting text, media, and actions*

> 图像说明：Diagram of card content blocks.

### Dividers

[Dividers](/m3/pages/divider/specs) can separate regions in cards or indicate areas of a card that can expand.

![A divider running the entire width of the card.](https://lh3.googleusercontent.com/9xKZFXSARZEYhTIDLntvRqoTpZQc3BdnoqehRDp0lQEctZCeO3kNZ4yHS60nwZn6-k8arY8L9Xa8446x_hgTe7eiudzosHZUlu5Ewl1DtqBM=s656)

*1. Use full-width dividers for content that can be expanded*

> 图像说明：A divider running the entire width of the card.

![An inset divider indented from the edge of card.](https://lh3.googleusercontent.com/rTiwnmLOgG6sULMWbIHsJnYfvB6voR4hwqCyfnHiZsGyoIKt9O2ExfFjzGXeb-7GCm5XiFhHXEVD7q1YhxZkv4a2np6MbONY9Eo1hasiRIP7=s656)

*1. Use inset dividers, which don’t run the full width of a card, to separate related content*

> 图像说明：An inset divider indented from the edge of card.

### Media

**Thumbnail**
Cards can include thumbnails for an avatar or logo.

**Image**
Cards can include photos, illustrations, and other graphics, such as weather icons.

**Video**
Cards can include video.

![A mobile chat app with: 5 cards with images, 1 card with a thumbnail avatar, and 1 card with a video.](https://lh3.googleusercontent.com/brjp0kEsDqvAYaemPvTk73Qd8m91xilRoFkW_WVFDlJax-ihZLkG5qooKjTJYuy64TP7lU6zVyC_pZBbRw3KDAIKikSruNcrWCHarpfxHwV9=s1352)

*Cards can contain thumbnails, images, and video*

> 图像说明：A mobile chat app with: 5 cards with images, 1 card with a thumbnail avatar, and 1 card with a video.

### Text

**Headline**
Headline text often communicates the subject of the card, such as the name of a photo album or article.

**Subhead**
Subheads are smaller text elements, such as an article byline or a tagged location.

**Supporting text**
Supporting text includes body content, such as an article summary or a restaurant description.

![card container with several elementsA tablet email app with an email summary card with multiple text elements.](https://lh3.googleusercontent.com/QbRXl81NqqWEogtPZKfqO_t7RWLA7Tj6sxjLTNq8LcQ6tYtGHstD9Bnle8-L7BvNnsv7JqQCb8aNYtDd8FW5bmHMYQ_X4-vl4cUaKfT7olsV=s1352)

*Headline, subhead, and supporting text in a card*

> 图像说明：card container with several elementsA tablet email app with an email summary card with multiple text elements.

#### Layering text, icons, and images

It isn’t recommended to place text or icons on images. If it’s necessary, ensure the background image provides sufficient contrast for the text to meet accessibility standards.

Add a translucent scrim or bounding shape beneath the text or icon to help ensure proper contrast.

![Layered text contrasts with the background image.](https://lh3.googleusercontent.com/Tuf_sbMtqz2_cJHyzx9LcquF43_sHFUknywYzBhJfnXvazTdJB3Y_k5f2HE0yiWImAJz0BCS-_GxU1JTdcJ1b8SSkVkqpt0uSIqvrW79KANX=s656)

*Ensure that text on images meets accessible contrast standards*

> 图像说明：Layered text contrasts with the background image.

![Icon within a bounding shape, placed on an image.](https://lh3.googleusercontent.com/FPtLX1q2vRQDCRFdGLayMauWDj9HfZKt_sqpJMo2B-siJHRkJ5nKns1X3_eKKiKX_MHiTn_3_LcLiEmPC8VT_grKpK8kawKT1u-ATrN1vibE=s656)

*When placing text or icons on images, consider using a bounding shape to ensure proper contrast*

> 图像说明：Icon within a bounding shape, placed on an image.

### Actions

#### **Primary action area**

Cards can be one large touch target triggering an expanded detail screen.

![The action area of a card contains rich media and supporting text.](https://lh3.googleusercontent.com/K9cCi-NfhV8tIUCCHfXP-IrUb06wqhDyvFwSkYpYFztkXnuo6VlS3_MShzxBCALmNb9yjgQJAHUkpjdEPehgDxkIb-Fg1ZCOOTJ5YdEc-R4=s1352)

*Cards can include a primary action area that expands into a full-screen view*

> 图像说明：The action area of a card contains rich media and supporting text.

**Buttons**
Cards can include buttons for actions such as **Learn more** or **Add to cart**.

**Icon buttons**
Cards can include icon buttons for actions such as **Save**, **Heart**, or **Leave a 4-star review**.

**Selection controls**
Cards can also include chips, sliders, checkboxes, and other selection controls.

**Linked text**
There can be a link in the supporting text on a card.

![Supplemental text and actions at the top and bottom of the card.](https://lh3.googleusercontent.com/7CAaZFZIK_jaqG_k5erBJqz0GLrqlWFrwR6KQaSQ_952EbcTkoQZLCCtVTY94sihBYLlgwg5iSCswwdPxPZMySj4PRY4fV3c7TsWJKr8UYN9=s1352)

*Cards can include multiple action areas containing buttons, links, and other controls*

> 图像说明：Supplemental text and actions at the top and bottom of the card.

![Album card with an option to give a star rating.](https://lh3.googleusercontent.com/2VKkMcxqsmIHsj7yRCIoFIEKhAxDv3dVhM_mWltsNgHg7YzjtmTpVOtQQIGLe6LJxfJCH09UACPN1imwogvl4TLVw2pH2INfUqcChrVNHVNv=s656)

*Cards can contain icon buttons like stars to rate content*

> 图像说明：Album card with an option to give a star rating.

![Card to purchase tickets with choice chips for 3 event times.](https://lh3.googleusercontent.com/DXQ9Cht_fIvWFJnC6HeuP3ymlr_wQ3s_G23Dq1ZYBui52I0ymnmq1GL4-83ThiP0ye27HbUCTwre9FYpNCnkThF7PCjxyuCr7or-tqxcE0Qi=s656)

*Cards can contain choice chips in the action area*

> 图像说明：Card to purchase tickets with choice chips for 3 event times.

![Card with slider to control a song’s volume.](https://lh3.googleusercontent.com/sgIaMeSX7uONIX0l6uVZV6xQ3XtmKpBSvs-foNldJbbBOwW60-dkvF4ndGjvghHe6aUsi0BeC0_qHMnWSBTPVeEGJLnN_xWvkJbVaiDg2hxg=s656)

*Cards can contain a slider control in the action area*

> 图像说明：Card with slider to control a song’s volume.

**Overflow menu**
Overflow menus contain related actions. They are typically placed in the upper-right or lower-right corner of a card.

![2 cards: 1 with an overflow menu in the upper-right corner, the other with it in the lower right.](https://lh3.googleusercontent.com/Wj0H8bDIiMiQLloPhggIwNE1bcI5YUSwAqKCQ8pcHc5n4PuoDXaJK-hzV5_IbDunaWFbf2TNTcWLkoWlnqCf3eOlm_CsxkcUO_JurBooFQY=s1352)

*Overflow menus are usually located in the upper-right or lower-right corner of a card*

> 图像说明：2 cards: 1 with an overflow menu in the upper-right corner, the other with it in the lower right.

## Cards in a collection

Multiple cards can be grouped together into collections displayed in a grid, list, or carousel.

By default, cards in a collection are coplanar. They share the same resting elevation unless they're picked up or dragged.

![9 cards in a grid layout.](https://lh3.googleusercontent.com/ejmgrCYIIXWtJu_2Wi9GQd7MxqSmnms4GM5w8STe3YQst6N1zBbLnhj8lL9D-iENRquXGU2GhWjgjClDeConh8KRE1f-Q49nAqjbeEHjFpg=s1352)

*Multiple cards can be grouped into collections with a shared resting elevation*

> 图像说明：9 cards in a grid layout.

#### Filtering and sorting

Card collections can be filtered in a variety of ways, including by date or alphabetical order. If a collection can be filtered, the filter must apply to each card in the collection.

Filter or sorting options should be placed outside of the card collection.

![A sort-by-date option placed above a card collection.](https://lh3.googleusercontent.com/pxMkcNE717YDbzCssoxzGv9gnRZABLU9lv-ATx91pApxRJzbpmNj2NDGcoNV5iqhjer_UAeNH2JXm3i80seLLvrzqDfdt40G6ZDQ6GYmfFbCnw=s1352)

*Card collections can be filtered in a variety of ways, including by date: 1. A sort-by-date option is placed outside of the card collection*

> 图像说明：A sort-by-date option placed above a card collection.

Organize card collections so that they'e easy to use. Their layout affects how they are perceived.

![A template for an 8-card collection layout.](https://lh3.googleusercontent.com/dKJUqxxkq-EKX--GM7AywSyRZlu-timVUhvMSsK6nbcaHaG2qacycoQHsvkmcvkrx5bZuOHkg-3moyDSpaG_GscJ6Qx30NnnoUlyzglIHsw=s1352)

*Place cards in a collection in a straightforward, easy-to-use manner*

> 图像说明：A template for an 8-card collection layout.

### Grid

Cards can be displayed together in a grid.

[▶ 观看视频：Cards displayed in a grid](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwumleea-GM3-Components-Cards-Guidelines-1-v01.mp4?alt=media)

> 图像说明：A set of 4 cards in a grid.

The default grid can be customized in code to show cards in staggered or mosaic grids.

![5 menu item cards in a mosaic grid.](https://lh3.googleusercontent.com/3V3XITj1ChfnLCf_ToXM_YxhT3O7jcHbSlR-5ALb7pS9BFkw79ndca1eXPYPNthUbSJcn5wKpULEQqOLLvl6xXIcNpFDGAwKI3xnBZKdq8xabQ=s656)

*Custom mosaic grid*

> 图像说明：5 menu item cards in a mosaic grid.

![4 menu item cards in a staggered grid.](https://lh3.googleusercontent.com/Yr_74Ll3IXY_66RDkT_Qr20C5MfPMijnJftHKoee9IKXD_f2yLUDIlOOCT1qgiZM5Seo7og9qVyPYBmf4qzwZ13YDOHOifUzI5RiMO16dq0=s656)

*Custom staggered grid*

> 图像说明：4 menu item cards in a staggered grid.

### Vertical list

Cards can be displayed together in a vertical list.

[▶ 观看视频：Cards can be shown in a vertical list](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwummhcq-GM3-Components-Cards-Guidelines-2-v01.mp4?alt=media)

> 图像说明：3 cards in vertical list.

### Carousel

Cards can be displayed together in a horizontal row or carousel.

[▶ 观看视频：Cards displayed together in a horizontal row or carousel](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwumodmh-GM3-Components-Cards-Guidelines-3-v01.mp4?alt=media)

> 图像说明：3 event reservation cards in a horizontal row.

## Adaptive design

As cards scale to adapt to different [breakpoints](/m3/pages/breakpoints), their position and alignment can also change.

Cards and their elements can align left, right, or center as the layout scales.

![2 cards on a mobile screen row expand to 4 cards on a tablet screen row.](https://lh3.googleusercontent.com/9r12M4e-7jI5rPk5OzRDXlGfDZa9CRYr9CN4f6J75Wr1bF6HsVJow6H7dkGcouXe_i4eBTHkCVqZzdDRXt7McIXQtFwzKfiVHjI1vMWRIgCO=s1352)

*Card position and alignment changes as the screen size changes*

> 图像说明：2 cards on a mobile screen row expand to 4 cards on a tablet screen row.

### Ergonomics

Adjust the layout of cards to meet the ergonomic needs of large screens. 
For example, a horizontally-oriented card in a compact breakpoint may become a larger, vertically-oriented card in an expanded breakpoint, with more space for images and text on the larger screen.

![Card sizes change from mobile to tablet, with larger images in the tablet layout.](https://lh3.googleusercontent.com/XxZMBwpNW7iEPgfzoieYzw8P1NYh2RHMuXLQk3rn5t52oxb0bmp2LnRjBIclqcGUKrmFnG_q4vvz3iZv4rc0Tb_oefFm_V3YP9x3od8f4KE=s1352)

*Adjust the card layout so content remains the main focus on large screens*

> 图像说明：Card sizes change from mobile to tablet, with larger images in the tablet layout.

### Visual presentation

To adjust the presentation of content-focused components, begin with spacing.

Allow components like lists, cards, and images to optimize space while filling the region of a screen that suits a device breakpoint’s ergonomic needs.

![2 cards with optimized space: 1 narrow rectangle, 1 wide square.](https://lh3.googleusercontent.com/QU2givFJ503hUW0yu0RHHK4zBK74KspdSpSKxhhE6iLV_FxgFKz5JlJFf-BitKK6IKRoqCsa_hcgzFCx38VjxT3Lj_1Rg-KjmprqeyDce-g=s1352)

*Spacing adjusts for components such as cards, lists, and images*

> 图像说明：2 cards with optimized space: 1 narrow rectangle, 1 wide square.

![2 examples of the same card: 1 vertical with an image at the top, 1 horizontal with an image on the left.](https://lh3.googleusercontent.com/UQFqirsIdOYCLHk3fJThnJyw00EYchEJdGTpqbg9AhUGdXTOHZf56x5w4eLZtfun4sBBIEi6NYQzsq3YM40lWYEoW7pBVRaDp5kqRM81_mEL=s2048)

*Example of the same card with two different orientations and element positioning*

> 图像说明：2 examples of the same card: 1 vertical with an image at the top, 1 horizontal with an image on the left.

### Column-based layouts

In mobile layouts, components such as lists or cards are stretched to fit the full width of the screen without compromising visual quality or user experience. When designing for large screens with an expanded breakpoint, use multiple columns to display content.

Avoid extending UI elements across the screen when possible. On larger screens, rearrange groups of related cards into horizontal rows or carousels, to allow for better content organization.

![3 related cards in a carousel.](https://lh3.googleusercontent.com/rLwB19d4fFM5d7w5PBHfTw0rHjjFilFam5QOgB7CE8Ec61BKaCsaQn-1MqFjOZB8gs3Sjd38lB-poACTW8ypuZgcayaMgiWFi8V8_hvRegGVDg=s1352)

*When designing for large screens, use multiple columns to display content*

> 图像说明：3 related cards in a carousel.

### Small screens

On smaller screens with the compact breakpoint, consider swapping cards for lists, which can display images and text in a more compact form.

Make sure that controls, actions, and other component-specific elements are maintained.

[▶ 观看视频：Certain devices or user contexts require different components to meet platform expectations](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwumrs3a-GM3-Components-Cards-Guidelines-4-v01.mp4?alt=media)

> 图像说明：Cards on a large screen adapt to a list on a small mobile screen.

## Behavior

### Expanding

Cards can use a [container transform](/m3/pages/motion-transitions/transition-patterns#b67cba74-6240-4663-a423-d537b6d21187) transition pattern to reveal additional content. Reserve this pattern for hero moments that are meant to be expressive.

[▶ 观看视频：A card expands to fill the full screen using a parent-child transition](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwunn86t-GM3-Components-Cards-Guidelines-6-v01.mp4?alt=media)

> 图像说明：An album card expands to fill the screen and shows additional related content.

[▶ 观看视频：Expand a card to reveal information](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwumvwvk-GM3-Components-Cards-Guidelines-7-1-v01.mp4?alt=media)

> 图像说明：A card expands, showing all content at once.

[▶ 观看视频：Don’t scroll within a card to reveal information](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwumwjkp-GM3-Components-Cards-Guidelines-7-2-v01.mp4?alt=media)

> 图像说明：A card expands, internally scrolling to only show some information.

### Navigation

Cards can use a [forward and backward](/m3/pages/motion-transitions/transition-patterns#df9c7d76-1454-47f3-ad1c-268a31f58bad) transition pattern to navigate between screens at consecutive levels of hierarchy. This pattern has a simpler motion style compared to container transform, which makes it suitable for common navigation transitions.

[▶ 观看视频：Cards can use a forward and backward transition pattern to navigate between screens](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwumxklj-GM3-Components-Cards-Guidelines-8-v01.mp4?alt=media)

> 图像说明：Card interaction transitioning to full screen.

### Gestures

#### Swipe

A swipe gesture can be performed on a single card at a time, anywhere on that card.

It can be used to:

- Dismiss a card
- Change the state of a card, such as flagging or archiving it

[▶ 观看视频：A card should only have one swipe action assigned to it](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwumypwh-GM3-Components-Cards-Guidelines-9-1-v01.mp4?alt=media)

> 图像说明：A card with 1 assigned swipe: to heart the entire card.

[▶ 观看视频：Cards shouldn’t contain content that can be swiped, such as an image carousel or pagination. Also, swipe gestures shouldn’t cause portions of cards to detach upon swiping.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwumzbld-GM3-Components-Cards-Guidelines-9-2-v01.mp4?alt=media)

> 图像说明：A card with an image carousel and a swipe motion to heart only the bottom text on the card.

#### Pick up & move

The pick-up-and-move gesture allows users to move and reorder cards in a collection.

[▶ 观看视频：When moving a card, increase its elevation](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwun0601-GM3-Components-Cards-Guidelines-10-1-v01.mp4?alt=media)

> 图像说明：A card is elevated above all other cards when moved.

[▶ 观看视频：Don’t let cards bump other elements out of the way. When a card is picked up, it appears in front of all elements, except app bars and navigation.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwun0v03-GM3-Components-Cards-Guidelines-10-2-v01.mp4?alt=media)

> 图像说明：A moved card bumps other cards around, and isn’t elevated above them.

#### Scrolling

Card content that’s taller than the maximum card height is truncated and doesn’t scroll, but can be displayed by expanding the height of a card.  
A card can expand beyond the maximum height of the screen, in which case the card scrolls within the screen.

[▶ 观看视频：On a mobile device, cards can expand to reveal more content, scrolling within the screen. Content within cards doesn’t scroll.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwun21j4-GM3-Components-Cards-Guidelines-11-1-v01.mp4?alt=media)

> 图像说明：Scrolling a page with an expanded card.

[▶ 观看视频：On a mobile device, cards can't internally scroll, as it could cause two scroll bars to be displayed](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwun2kqe-GM3-Components-Cards-Guidelines-11-2-v01.mp4?alt=media)

> 图像说明：Expanded card on mobile with internal scrolling.

#### Scrolling on desktop

On a desktop device, card content can expand and scroll within a card.

[▶ 观看视频：On a desktop, content can expand and scroll within a card](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwun3hn1-GM3-Components-Cards-Guidelines-12-v01.mp4?alt=media)

> 图像说明：Expanded card on desktop with internal scrolling.

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/cards/accessibility -->

## Use cases

People should be able to do the following using assistive technology:

- Navigate to a card and the elements within a card
- Get appropriate feedback based on input type documented under [Interaction & style](/m3/pages/cards/accessibility#ce764d54-6b59-42db-807f-b3cb370eecdb)

## Interaction & style

A card can be a non-actionable container that holds actions like buttons and links, or it can be directly actionable without any buttons or links. This is to avoid stacking actionable elements. An action shouldn’t be placed on an actionable surface.

![2 possible card interaction behaviors.](https://lh3.googleusercontent.com/cHX3G7WwVKCj1cDtlx5wJjxIqxEFQ1jrz0EHAZ4_5reKwCNlbxoewKui97XW_zu2Av-3jeA81e-URSNl0b4BUMFtd94PC5WrokP3Dt2getFlRg=s2048)

*Non-actionable card with buttons Directly actionable card with no buttons*

> 图像说明：2 possible card interaction behaviors.

### Touch

When a user taps on a directly actionable card, a touch ripple appears across the card, indicating feedback.

Non-actionable cards don’t ripple.

[▶ 观看视频：Touch: Tap](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwuonrmp-GM3-Components-Cards-Accessibility-1-v01%203.21.14%E2%80%AFPM.mp4?alt=media)

> 图像说明：Ripple effect created when tapping on a card.

### Dragging and dismissing

To meet Material's accessibility standards, any dragging and swiping interactions need a single-pointer alternative, like selecting the same actions from a menu.
For example, tapping a card, or pressing and holding, should open a menu to change its position in a list. That menu could also contain an action to delete the card.

[▶ 观看视频：Use containers like bottom sheets or menus to show single-pointer options](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fm3%2Fimages%2Fm6gok77f-Components-Cards-Accessibility-1-v01%20(1).mp4?alt=media)

> 图像说明：A list of cards has its order reshuffled using a single-pointer option.

It isn’t recommended to place menus on top of the card on the draggable state. If doing so is necessary, ensure that the interaction can be completed.

![A menu over a card that doesn't totally obscure the card.](https://lh3.googleusercontent.com/UtnmXzj_hGKzI5R_xHaZroWQFz8QVFP84FZQS0iNVQIeJqE0-5q6CQGAszShyOylV59mHPIT3kyfXHFxAmJ34OD3CcE0yO1anFh0UoEwXXo=s1352)

*Ensure that the menu doesn't cover the card*

> 图像说明：A menu over a card that doesn't totally obscure the card.

### Cursor

When a directly actionable card is hovered, the hover state provides a visual cue to the person that the element is interactive. Non-actionable cards don’t have a hover state.

When a directly actionable card is clicked, a ripple appears, providing feedback.

[▶ 观看视频：Cursor: Hover, Click](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwuoolew-GM3-Components-Cards-Accessibility-2-v01%203.24.03%E2%80%AFPM.mp4?alt=media)

> 图像说明：Hover state and touch ripple effect of a card.

### Keyboard

A focus indicator appears around actionable elements when tabbing through cards. This provides a visual cue to a person that the destination is now focused and an action can be taken.

A person can **Tab** to navigate between actionable elements of the cards. If the cards are non-actionable, **Tab** navigates directly to the actionable buttons or links within the cards.

When engaging with a focused actionable card or element using the **Space** or **Enter** key, an action is performed or a secondary action is available, such as a menu.

Within the menu, a person is able to **Arrow** through the menu items, **Space** or **Enter** to select an item, or **Tab** to exit.

[▶ 观看视频：Keyboard: Tab, Arrows](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwuop9fg-GM3-Components-Cards-Accessibility-3-v01.mp4?alt=media)

> 图像说明：Navigating cards with a keyboard.

## Focus

All interactive elements of cards need a tab stop so they can be focused. Directly actionable cards are tab stops.

For non-actionable cards, the card itself is not a tab stop. However, every actionable element in the card is a tab stop so they’re all visited before focus navigates to the next card.

![The focus areas of a card with interactive elements.](https://lh3.googleusercontent.com/CFGPi3BzGG5LL3fvO49WkI6jxMatrNbExKrPRpDhAYhrt06Zd9TU0awRw47dS2On07a4c3GyeO0npDmZoqGMmUdoMqrW_0zMT2D5AyAapzIgsA=s1352)

*Use T ab to navigate through all buttons in a card*

> 图像说明：The focus areas of a card with interactive elements.

![Cards forming a list on mobile and cards forming a gallery on tablet.](https://lh3.googleusercontent.com/m4uNL4vgNMe34dGBJlJvEkFtfM_rFFrHrtlU4-OjzOgNc5LBTNPZIxRMaMTRFkwqrfZNLU42OVwNfSs5YHD0LnseCqmnJ5FUIs7r1loqH5sM=s1352)

*Card layouts can change on different devices*

> 图像说明：Cards forming a list on mobile and cards forming a gallery on tablet.

## Keyboard navigation

| Keys | Actions |
| --- | --- |
| Tab | Move to the next actionable element Directly actionable cards: Move to next card container Non-actionable cards with actionable elements: Move to next actionable element |
| Space or Enter | Confirm action |

## Labeling elements

The informative contents of a card are verbalized when navigating to them using a screen reader. If an image in a card is purely decorative, hide it from screen readers. All actionable elements must receive both screen reader and keyboard focus.

Directly actionable cards can have the **button** or **link** role, depending on how they’re used.

Non-actionable cards are purely containers, so they don’t need a role.

![Card elements annotated in the order that a screen reader tabs through them.](https://lh3.googleusercontent.com/kRZc33v7W2dec-MuK-hHKuYiBNxg2bd94Nl5lLgVpvf6JgZqUcU41USNzujmZqRUy3FjNddyFflMj37GqpyDMartw2BuUumFsfwjSxepog_T=s1352)

*Non-actionable card elements are navigable, focused in order, and verbalized when in focus. In this example, the order is: Heading Image Body text Primary button Secondary button*

> 图像说明：Card elements annotated in the order that a screen reader tabs through them.

## Resources
