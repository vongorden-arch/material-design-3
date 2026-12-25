# Navigation bar

> 来源：https://m3.material.io/components/navigation-bar ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-08-18T05:24:51.350Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/navigation-bar/overview -->

- Use navigation bars in compact or medium breakpoints
- Can contain 3-5 destinations of equal importance
- Destinations don't change. They should be consistent across app screens.

![Two navigation bars of different widths with 4 destinations.](https://lh3.googleusercontent.com/1qEAMKJ2NEY0tWRpGTrS1It6i5lgXSJD-4qOa1Bq1aFeVIh0nwJSlHJcQFwJeUvHv16BgveaZYV2TMHTRG5lkdC5oiTaCQhc8sqgMFaUHQD3YA=s2048)

*Navigation bar for compact and medium breakpoints*

> 图像说明：Two navigation bars of different widths with 4 destinations.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Android / MDC | Android Views (MDC-Android): Expressive | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/BottomNavigation.md) |
| Android / MDC | Android Views (MDC-Android) | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/BottomNavigation.md) |
| Jetpack Compose | Jetpack Compose | Available | [打开](https://developer.android.com/develop/ui/compose/components/navigation-bar) |
| LIT_IMPLEMENTATION | Web: Expressive | Unavailable | — |
| LIT_IMPLEMENTATION | Web | Unavailable | — |
| Jetpack Compose | Jetpack Compose: Expressive | Available | [打开](https://developer.android.com/reference/kotlin/androidx/compose/material3/package-summary#NavigationBar(androidx.compose.ui.Modifier,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.unit.Dp,androidx.compose.foundation.layout.WindowInsets,kotlin.Function1)) |
| Flutter | Flutter | Available | [打开](https://api.flutter.dev/flutter/material/NavigationBar-class.html) |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |

## M3 Expressive update

**May 2025**

A new flexible navigation bar was introduced to replace the baseline navigation bar. It’s shorter and supports horizontal navigation items in medium windows. [More on M3 Expressive](https://m3.material.io/blog/building-with-m3-expressive)

Variants and naming:

- Baseline navigation bar is no longer recommended
- Added **flexible**navigation bar

  - Shorter height
  - Can be used in medium breakpoints with horizontal navigation items

Color:

- Active label changed from **on-surface-variant** to **secondary**

![Navigation bar in M3 Expressive. It’s shorter than the baseline nav bar.](https://lh3.googleusercontent.com/9lXTmm3lHcd5MVpLc_VmS1ZD5e9W4orN7B_8RsWhN4pYrXTKjG5fNPKRxK9lcL3WHWtJAQ9pqwmFCvQz0kUCXjF8KmTUX9Gq2eVKJOzGC1VD=s1352)

*The flexible navigation bar is shorter and can be used in medium windows with horizontal nav items*

> 图像说明：Navigation bar in M3 Expressive. It’s shorter than the baseline nav bar.

## Differences from M2

- Color: New color mappings and compatibility with dynamic color
- Elevation: No shadow
- Layout: Container height is taller
- States: The active destination can be indicated with a pill shape in a contrasting color
- Name: Bottom navigation has been renamed **navigation bar**

![M2 nav bar with a drop shadow and no active indicator.](https://lh3.googleusercontent.com/_FhD9Uh1bZhi-yjzURT_y-nSdx6k7R1iFzSrGUTUbtgHAPtAXZrc7c0wZD6UZkl5KaADI-29ZagElFfpFIizLJMud3Wq6l50rgmqhcY77I0=s1004)

*M2: A drop shadow indicates placement on top of content. Filled and regular weight icons indicate active states.*

> 图像说明：M2 nav bar with a drop shadow and no active indicator.

![M3 nav bar with a surface color and active indicator.](https://lh3.googleusercontent.com/deojJgFlxMDouTvKOV28rb3VJ-rHKha840Zvi8aIF_eiwQyHS_7fRsKaA7poNmMKDxUj64_GPvII14SabSRRb7J6hSY8Xqb1mTOiEYYab01sqw=s1004)

*M3: Taller and no drop shadow. Filled icons and an active indicator indicate active state.*

> 图像说明：M3 nav bar with a surface color and active indicator.

## Specs

<!-- canonical tab URL: https://m3.material.io/components/navigation-bar/specs -->

## Variants

![The recommended flexible navigation bar.](https://lh3.googleusercontent.com/UvjUYsyF9gAgVOmfiC9h3zFaS-jU0wYws-HjqFyeiABhm3ubP8ZtHn__4wPEPmw3eR3D4C4O6sUeHVmdJ_IX9zTrzi1GmuiTUcQlauA2Fs-B=s2048)

*Flexible navigation bar*

> 图像说明：The recommended flexible navigation bar.

### Baseline variants

The baseline nav bar is no longer recommended, and should be replaced by the flexible nav bar, which is shorter and supports horizontal navigation items in medium windows. [View baseline nav bar specs](/m3/pages/navigation-bar/specs#46dc2521-acf0-44e3-bbc0-78dc225b9749)

![1 baseline navigation bar.](https://lh3.googleusercontent.com/PmEPtOw84s8SQu9KJJ0EX-gTgEL5PDGneaQfz9OVdFSXWjLd7P41B6qpIiWnAOuSfGl7JnCQOqa3Lfx8hZfXRG7HzJJNam-HCDFV1lfKvLlw=s2048)

*Navigation bar (not recommended)*

> 图像说明：1 baseline navigation bar.

| Variant | M3 | M3 Expressive |
| --- | --- | --- |
| Flexible navigation bar | -- | Available |
| Navigation bar | Available | Not recommended. Use flexible navigation bar . |

## Configurations

In compact windows, navigation bars use vertical items. In medium windows, navigation bars should use horizontal items.

![Two size configurations for navigation bar and items.](https://lh3.googleusercontent.com/p7YCl5pH99g_eM4-BCFHmEgxIdJxmb5UuE-CUwR8M9OjjPkNJpYAwQPZTAxamQBoiRr25F23T4mxDVNRUG3kESL--vZihbUkQWN04W9DAFiH=s2048)

*Vertical navigation items Horizontal navigation items*

> 图像说明：Two size configurations for navigation bar and items.

| Category | Configuration | M3 | M3 Expressive |
| --- | --- | --- | --- |
| Navigation item layout | Vertical (default) | Available | Available |
| Navigation item layout | Horizontal | -- | Available |

## Tokens & specs

Use the table's menu to switch between token sets for the navigation bar and the nav items. [Learn about design tokens](/m3/pages/design-tokens/overview/)

_Interactive component token table (Nav bar - Common, Nav bar - Item - Vertical, Nav bar - Item - Horizontal) archived as `raw/source/dsdb/TOKEN_TABLE.52865380210a9b69.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Anatomy

![Seven elements of the navigation bar.](https://lh3.googleusercontent.com/NkOIeqvJB7WxPg28DI-4uEHBrBfN38qDD2CWuX-NM2tTrxYwRknjdhOMzMCD1D9d65WN-Lzfo1Zg_B3G8Zk7pjT7Os-D2EfYGXQPDxawqpA=s2048)

*Container Icon Label text Active indicator Small badge (optional) Large badge (optional) Large badge label*

> 图像说明：Seven elements of the navigation bar.

## Color

Color values are implemented through design tokens. For designers, this means working with color values that correspond with tokens; in implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview)

![Six color roles of the navigation bar.](https://lh3.googleusercontent.com/ec6ZkQGVtf5t0AOua9lhgucAZ31inD_mF4vm24sW2MeH8X2dK3xV1rpfoNuX6hlO5rU7wJVfCH0KMCt8Xqzl0qDIR668oCFEKb97YswmeuuC=s2048)

*Navigation bar color roles used for light and dark schemes: Surface container On-secondary container Secondary Secondary container On-surface variant On-surface variant*

> 图像说明：Six color roles of the navigation bar.

For badge color roles, go to [badge specs](/m3/pages/badges/specs).

## States

States are visual representations used to communicate the status of a component or an interactive element.

![Four states of the navigation bar items.](https://lh3.googleusercontent.com/FTJk0MWbkT2YuqVJl3k8F57gmzTtSUKbQCovcet18WLLqbCMFFYds_DS65Sx8fzuFpEK6G_W5lmDc55s5ZUEpvBZIGM31aOI1psEFpn7GWnk=s2048)

*Enabled Hovered (8% state layer) Focused (10% state layer) Pressed (10% state layer)*

> 图像说明：Four states of the navigation bar items.

## Measurements

The navigation bar stretches the full window width.

![Navigation bar padding and size measurements.](https://lh3.googleusercontent.com/zjuYI8XOBcjHmnNU2V9qHk9gbz3xJW9E2cEVE0Ov9Bh2fz8VI7RoISP5ykh9u5mqCXhF1nYKXT696Hfw-YIUMzX37jseGZdsA2bN_-YfErA=s2048)

*Navigation bar padding and size measurements*

> 图像说明：Navigation bar padding and size measurements.

Vertical navigation items dynamically change width to equally fit the container. Horizontal navigation items have a fixed width, so extra space is added to the ends of the navigation bar instead.

![Navigation bar and item widths.](https://lh3.googleusercontent.com/VMRrzRH_T07zMqRPwp1sLZPmkAVJVwQDqqrhuD-synkhADa-mjbbjtbh_tWZ4QZ9ael3lvNq52dhMRNCMOTZRh5aISTWk7bvSEt-vud2RGvW=s2048)

*Navigation bar width and margins for compact and medium windows. Vertical navigation item Margin from window edge Horizontal navigation item*

> 图像说明：Navigation bar and item widths.

---

## Baseline navigation bar

![7 elements of baseline navigation bar.](https://lh3.googleusercontent.com/DBrM1eLC6HN2CNBg9Gr9UjPRuBgV0C7N3JLMzR2Y3nemUs8z0I71LTJM36azNtt45cWQiwISFwjAGc2G8coCUD9vfnIi-30wBlBw7OB1rSk=s2048)

*Container Icon Label text Active indicator Small badge Large badge Large badge label*

> 图像说明：7 elements of baseline navigation bar.

### Tokens & specs

These tokens are for the baseline navigation bar.

_Interactive component token table (Navigation bar (baseline), Nav bar - Common, Nav bar - Item - Vertical, Nav bar - Item - Horizontal) archived as `raw/source/dsdb/TOKEN_TABLE.52865380210a9b69.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

### Color

Color values are implemented through design tokens. For designers, this means working with color values that correspond with tokens; in implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview)

![6 color roles of baseline navigation bar.](https://lh3.googleusercontent.com/iFtbyGfchUzulQmxsrcS-I7WwK9b3AywZsdXqs8Z1jIytViyh4uD1UC9qpNKi44ejAswfg-jDNjzVCkq8diuRU4130swhkqbtGDL508M2zU=s2048)

*Navigation bar color roles used for light and dark schemes: Surface On secondary container On surface Secondary container On surface variant On surface variant*

> 图像说明：6 color roles of baseline navigation bar.

For badge color roles, go to [badge specs](/m3/pages/badges/specs).

### States

States are visual representations used to communicate the status of a component or an interactive element.

![4 states of baseline navigation bar.](https://lh3.googleusercontent.com/Tz8X4rigXztIPIhpYB584wZpWuKYAEz4C4mIBNVQksaN4sRvl_eXy8dk9cwcWhM3iOfOJVLvlckzcDdPOScuGYJVhjvzuSAMRwpvZk2mdNOpTw=s2048)

*Navigation bar states: Enabled Hovered Focused Pressed*

> 图像说明：4 states of baseline navigation bar.

## Measurements

![Baseline navigation bar padding and size measurements.](https://lh3.googleusercontent.com/yZAR82Wh75nazTTTOrRenBXPtuOb1BG45198tsOGQMOTUk0QS_Ety_wa_9wsQRVXkBVii9TYrwCmSAiwxxlvHY95EetWd78rd4DPR-qTy3X-4Q=s2048)

*Navigation bar padding and size measurements*

> 图像说明：Baseline navigation bar padding and size measurements.

![Baseline navigation bar target size and margins.](https://lh3.googleusercontent.com/Cx_HLEfaqKx72AHNtDdP7raUEXmHCDKOWC40CCuYLkfYn6d93KRaJHBWdxVHOkoU22j4UAJJExrl3uQYnpFQ_wu895nHHKn8qNUXZVMtCwqT=s2048)

*Navigation bar target size and margins*

> 图像说明：Baseline navigation bar target size and margins.

## Configurations

![3 configurations of the baseline navigation bar.](https://lh3.googleusercontent.com/ALYNjmr0KKRFb33P4hKrUxeXha7V6L7eyz_izrbW4nGMgFfZtYjbLa7cHF3mxpWOr4TiAswFklndquusmv_dRJsruNjzu4ZSh7WgBrOCWDQ=s2048)

*3 destinations 4 destinations 5 destinations*

> 图像说明：3 configurations of the baseline navigation bar.

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/navigation-bar/guidelines -->

![A nav bar with vertical items in a compact window, and horizontal items in a medium window.](https://lh3.googleusercontent.com/Hwx2Cc4CWKr-o17cAw9TWV4VVcr7xv2PJmdKM205jrbp9ABxgLXvplFssYnMhhGTPLvAJBQtLoseSFCkOo9JW2Ax2OEqAXgaqZThc5mw_fh4=s2048)

*Navigation bars adapt to different breakpoints*

> 图像说明：A nav bar with vertical items in a compact window, and horizontal items in a medium window.

## Usage

Navigation bars provide access to three to five destinations. The nav bar is positioned at the bottom of windows for convenient access.

Each destination is represented by an icon and label text. One navigation destination is always active.

When a navigation bar icon is tapped or focused, people are taken to the navigation destination associated with that icon.

![A nav bar for a music app with 4 destinations: Home, Browse, Radio, Library, It’s in a compact window.](https://lh3.googleusercontent.com/ml7XTPark7FgzeAjKnE02yjUF_WWbFNKXgRlrfWMVClrWG8bEktMW0DcCQej_Yv75PiU7WNAC1u76yZ7h_i56BuP-lQgsKAHIU8N1tj0bTI=s1352)

*Navigation bars can have three to five destinations*

> 图像说明：A nav bar for a music app with 4 destinations: Home, Browse, Radio, Library, It’s in a compact window.

Navigation bars should be used for:

- Three to five main pages in the product
- Mobile or tablet only

Navigation bars shouldn’t be used for accessing single tasks, such as viewing one email.

![A nav bar for a music app with 4 destinations: Home, Browse, Radio, Library. It’s in a medium window.](https://lh3.googleusercontent.com/QP8hnUOX8owYgAsoD70qwfncEhTtqmg4Cv_XFiJPkH-B8dfXWj-ho3jrRml1fPvhQi2xKGpjdvY2XVC0CKmn0Inc6KEiNd6mgbQaL6UlrLKyOw=s1352)

*On mobile or tablet, navigation bars should be used for top-level destinations*

> 图像说明：A nav bar for a music app with 4 destinations: Home, Browse, Radio, Library. It’s in a medium window.

The navigation items can be **vertical** or **horizontal**.

- Use vertical items in compact windows, like mobile
- Use horizontal items in medium windows, like tablets

![A nav bar with vertical items in a compact window, and horizontal items in a medium window.](https://lh3.googleusercontent.com/JSTZAgw6ueX1JFHMCNUVZZxSQn3utill7FeIIlPKfKcQw-MH07g036jwFbnc01hWxc4cbNwtHwsUQuymDkYkhJtrV4E8d6QujvRSGoSDZKam=s1352)

*Vertical navigation items work best in compact windows. Horizontal items work best in medium windows.*

> 图像说明：A nav bar with vertical items in a compact window, and horizontal items in a medium window.

For products with more than five navigation items, don’t use a navigation bar; the elements may collide and there likely won’t be enough space for translated text.
Instead, consider using tabs to organize similar content within a page, or hide the navigation behind a menu icon using a modal expanded navigation rail.

![A nav bar with 7 items in a compact window.](https://lh3.googleusercontent.com/WsPFMkeoLyUG3jTNd1q5sL_kBOOeHtEFBvDO_oEZPcRQmuck0L0l8ZNhbcNAAnY1HUXQyx-QPHcDRbULiPP43_FHe85bAF7pEw_31dbY-EU=s1352)

*Avoid putting more than five navigation items in a navigation bar*

> 图像说明：A nav bar with 7 items in a compact window.

![A nav bar with no labels for each page item.](https://lh3.googleusercontent.com/k7NojXHezU3mjEoOQReZALDkWU41joxzUfm4sLHrgpRGNgw_0UZSqBTRjJXphvdXjYzm-tPmWd9x2znd1U2onA2ByFv-orczpOQTokEp8qT9=s1004)

*Don’t remove the labels from navigation items*

> 图像说明：A nav bar with no labels for each page item.

![A nav bar with 2 page items.](https://lh3.googleusercontent.com/RxsT8cBl9TWKrj-rkHDDu77p727uCc1LDooh1nnykU0qp_NRj8deiXEDWU1tsAojY5zO2CWabltLftNY-eA2n-QoFpTvsju8SqscAz3OhrK-=s1004)

*Don’t use a navigation bar for fewer than three destinations. Instead, use tabs.*

> 图像说明：A nav bar with 2 page items.

![A nav bar is on the Library page of a music app. Tabs at the top of the page have secondary navigation for playlists, artists, albums, and songs.](https://lh3.googleusercontent.com/udDdwOZBm7C48RFHPdSUC5bU_OS81hcRtF4KvwTfGRk7ako8KT-8dJFSK6O8Kf0aszwADyZqbTg4y_HPRx2MmJULe5ImHwtXxyt7v7uWA9fBqg=s2048)

*Use navigation for distinct pages and tabs for related content within a page*

> 图像说明：A nav bar is on the Library page of a music app. Tabs at the top of the page have secondary navigation for playlists, artists, albums, and songs.

![Nav bar using horizontal items in a compact window. The items are too wide and flow off screen.](https://lh3.googleusercontent.com/fHQAJAeqBOYu2I_8pcN2D0Py7fYd64zmYxNTZvIw5K4ixql618KjbXlTQXd7rMVuBs5I-9kZkjaE_sgDWTfaOw7CAk3mgn0W74wBRnxoqpyz=s2048)

*Navigation bar destinations have fixed positions. Don’t scroll them or modify their positions.*

> 图像说明：Nav bar using horizontal items in a compact window. The items are too wide and flow off screen.

## Anatomy

![6 elements of the nav bar.](https://lh3.googleusercontent.com/ckCSpjmoHzuUxhieccLYdCKq7UJrJCf6xQRhSqxXmq1m0Ju2zgwiTbtnrD8aiJTQxsmLnn7yaMcmYxr7YtE8d2equT4Z2KglC7A6hi3xk4bP=s2048)

*Container Icon Label text Active indicator Large badge (optional) Small badge (optional)*

> 图像说明：6 elements of the nav bar.

### Container

The container should always be placed at the bottom of the product and span the full length of the window. Navigation items are centered within the container.
The container has a color fill to provide separation from other content.

![The nav bar at the bottom of a medium window has a color fill to differentiate from the background.](https://lh3.googleusercontent.com/G3-H-bd4glYNNr6CJgRwo1Fg1D3MO2xn-j1jOKjOpPBoSPb5rIjLl5MVanbUifGd4dw9r3Kanq895rOKH4JEZr42icTJb_IgXoZp701LTL4o=s1352)

*The navigation bar container holds all elements*

> 图像说明：The nav bar at the bottom of a medium window has a color fill to differentiate from the background.

### Navigation items

Navigation items hold all elements for each destination: the icon, label text, and active indicator. They can be **vertical**, with the text below the icon and indicator, or **horizontal**, with the icon and text beside each other inside the indicator. 
Vertical items are best in compact windows, and horizontal items are best in medium windows.
Horizontal items are centered in the nav bar with outer margins.

![The nav bar in a medium window with padding on each side.](https://lh3.googleusercontent.com/uaGMrOB_lZnC9V0AtmQt0d_tr5lyn4aKzdj5s82x00twHTj5WbjXLJi5yShqQtjBbbWb0lKw4SX2iEUqBLKozuIiSgaowtuGyeZPzoeTBQ1cBw=s1352)

*The navigation bar is divided into equal-width segments with padding from the window edge*

> 图像说明：The nav bar in a medium window with padding on each side.

### Icons

Navigation rail items must use icons that symbolize the content of their page. Browse [popular icon](https://fonts.google.com/icons).
Use a filled icon for the active destination and outlined icons for inactive destinations. If an icon doesn’t have a filled version, apply **semibold** weight to the icon instead.

![An active nav item with a filled icon compared to inactive items with outlined icons.](https://lh3.googleusercontent.com/JxNEgpiGoNcamLjL67Xc_OgzCoSeQev4J5Tv1XSAw57PZPNb8alGcz9AI5ePiZYUIX9gl2fAK_Wu3aXbK4STgv2Xu_X62TbArnzlexA2LKyN-A=s656)

*Use filled icons when the navigation item is active*

> 图像说明：An active nav item with a filled icon compared to inactive items with outlined icons.

![An active nav item with a semibold icon compared to inactive items with outlined icons.](https://lh3.googleusercontent.com/utiNDGMqKy492KeJ5GuVWvNVKRcHtQd3n8Y0HYlQc0d-LNx-1wk60aeYYZspeRKWMpNC08LgurtSXk_hJVrb1Gekx_vWAnbMxoKTu_TxTo8HeQ=s656)

*If a filled version of an icon is unavailable, the icon’s weight must increase*

> 图像说明：An active nav item with a semibold icon compared to inactive items with outlined icons.

Active and inactive icons must have a minimum 3:1 contrast ratio with the container.

![4 nav items that are each different colors with low contrast with the background.](https://lh3.googleusercontent.com/RdbNKn8sf3YDjolX-e0I1aCg6dUPR0d12tAU5TI_CSl5nLJNjPES6R33X9LjUQEBR9xWeMhx4LsZCUw0sRZoaNEPPCla4FKjI4D-Ujt8d1b2=s1352)

*Don’t use multiple or low-contrast colors in a navigation bar, as they make it harder for people to distinguish the active item and navigate to other destinations*

> 图像说明：4 nav items that are each different colors with low contrast with the background.

### Active indicator

The active indicator shows which page from the nav bar is currently being displayed.

![The current page in a nav bar has an active indicator.](https://lh3.googleusercontent.com/Oads378PH6o5z47PTk88GFpt_kfHpoVkr9uLC1uPjdHu4-XB5wpshryN-0G43sghbSHfCtpD9f-09Iw6Kp4PCm4sNVey932jz4EmUX0jiHI=s656)

*Use the active indicator only for the active destination*

> 图像说明：The current page in a nav bar has an active indicator.

![All items in a nav bar have active indicators.](https://lh3.googleusercontent.com/YZWkAjkVV9vZpikgMzmbCL9TaGrrm6oJ1-Mv8-gA9va_dHNGdQrTQEBeHYwfI4ImJNV04-N46DKUfyYHTbjqiWJGfzYd8qmv9GizBZU-lsY=s656)

*Don’t use the active indicator for more than one destination at a time*

> 图像说明：All items in a nav bar have active indicators.

### Label text

The label text should be a short, meaningful description of each navigation destination and another way for people to understand an icon’s meaning.
All navigation items require a label text. It should be 1-2 words.

![A nav bar on a music app with clearly labelled destinations: home, browse, radio, library.](https://lh3.googleusercontent.com/Fb7FvbR6sgLrnxM_vm212U1de3RmbufYUozK61-3qSNmssiOMTRql8kUPxpPdhOqiBlRjj52WID9WYBn1TvGJ5FTOSlwd5tJ5aplKxMpvAX7=s1352)

*Label text must be brief and clear*

> 图像说明：A nav bar on a music app with clearly labelled destinations: home, browse, radio, library.

![A nav bar with 1-word labels for each page.](https://lh3.googleusercontent.com/lA93fFKnbINc6JeqsdCE7o-sXgo1DW6nB-2WOTCnj7NYUOyaJvATYBzKzvK8qngJE3ym8PtWhF8CnPMk28s95CnJV5LmM9rZEpONOxQwG8_C=s656)

*Use brief text labels to identify the purpose of a destination*

> 图像说明：A nav bar with 1-word labels for each page.

![A nav bar with “Music catalog” for a label. The label is truncated.](https://lh3.googleusercontent.com/ZrJvLrBQqxt-SE94Ze9nY45Qm3MRQlje3DSPPoQDCmSIaqbueiAW7_UlqzegGPdlxbuNofg4AjD4_Y5mptous4Mj-MfqNbAsEc-pCEyKxodY=s656)

*Don’t wrap or truncate text as it can make the label hard to understand*

> 图像说明：A nav bar with “Music catalog” for a label. The label is truncated.

![A nav bar with “Music catalog” for a label. The label is a smaller size to make the text fit.](https://lh3.googleusercontent.com/LR1S4k8jI5NAqYqZP-5r9llIBtiCuZVRKXh9w45xIsxwVuCpCETm4caEFaDMfaFH_s4To4MB7Rt9ouqRg1XywQsx8aZ9BpkXJJ9rcF_6J0mE=s656)

*Don’t shrink longer text to fit on a single line*

> 图像说明：A nav bar with “Music catalog” for a label. The label is a smaller size to make the text fit.

### Badges (optional)

Navigation bars can display badges in the upper right corners of the destination icon.
Badges can contain dynamic information, such as the number of new messages.

![A nav bar with a destination called “Go” with a small badge and one called “Saved” with a large badge saying “3.”](https://lh3.googleusercontent.com/tf3cLRdU3l_88KqTEZrh-JSfhhqqRzE2tg2KwjNy_9LySv-kYGiUQqE20xIf_-4T5UpFGPBQhGfJd-ZWlTikFmYBfeQ3ul_zhSGh6ocRG-57=s656)

*Use a small badge to indicate an update, and a large badge to show the amount of updates*

> 图像说明：A nav bar with a destination called “Go” with a small badge and one called “Saved” with a large badge saying “3.”

![Horizontal nav items with the badges in the same place of the icon as vertical nav items.](https://lh3.googleusercontent.com/r2zHSz-37ZTefN-vA6WBkLUgkgvLLae9JSt07nJkTXJcYMeVnYM4okOZCekoSRlQhmNf-T1MmVQHwgky56118E2OsQc6xewwWbLoj_h1DCk=s656)

*Badges overlap the icon in both vertical and horizontal navigation items*

> 图像说明：Horizontal nav items with the badges in the same place of the icon as vertical nav items.

## Placement

The floating action button (FAB) is placed above the navigation bar. Nav bars are always placed at the bottom of the window.

![The FAB should be right-aligned above the navigation bar](https://lh3.googleusercontent.com/yev3t0jNBduro4hrl9NPBsj_tI67tJQtm5HH4WvrColVfbU8iTZhW9_bfLqiCBiIEiVvzGW--Y3ZCegCqaquli2P04i0JQ8OiGMsi09yB46X=s656)

*The FAB should be right-aligned above the navigation bar*

![A mobile page with a FAB overlapping a nav bar.](https://lh3.googleusercontent.com/6yEc8azKnM_LZcEz39WZh6eH_NhczQHGVO79DcRZP2cq5LLL83inhL2UR4p73__Hsr20SL5JtqXLRNu2ouzpxxHrFZuhuIVnvvPRdB_wT96I=s656)

*Don’t cover the navigation bar with a FAB*

> 图像说明：A mobile page with a FAB overlapping a nav bar.

Navigation bars can be temporarily covered by dialogs, bottom sheets, navigation drawers, the on-screen keyboard, or other elements needed to complete a flow. They should not be permanently obstructed on any screen.

[▶ 观看视频：The search feature of the screen triggers the on-screen keyboard, temporarily covering the bottom navigation bar until the search flow is completed](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmalo9ujs-GM3_Expressive_NavBar_Guidelines_26_IA_v01.mp4?alt=media)

> 图像说明：The navigation bar being covered by a bottom sheet when users take an action on screen.

## Adaptive design

Adaptive design allows an interface to respond or change based on context, such as the user, device, and usage. More on [adaptive design](/m3/pages/layout-overview/adaptive-design)

### Resizing

Only use navigation bars for compact and medium breakpoints.

**Compact**: For narrow windows, use a navigation bar or modal navigation rail.

**Medium**: Use a navigation bar or navigation rail. Decide based on whether horizontal or vertical space is more important.

**Expanded and extra-large**: Use a navigation rail instead. Decide based on available window space and the number of navigation destinations.

[▶ 观看视频：Navigation bars are best suited for compact and medium breakpoints](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmalo6njn-GM3-Expressive_NavBar_Guidelines_Responsive%20Layout_27_IA_v04.mp4?alt=media)

> 图像说明：A music app with a nav bar adapting to larger screens, where it changes to horizontal items, and then into a nav rail.

The navigation bar container spans 100% of the window width.

![Navigation bar spanning the full width of a compact window.](https://lh3.googleusercontent.com/5R-sT3CX_s0eLnjJot_LQoi_J8f60XkBzRAoOfiH6fwZYWiHXy_xlZjfsmIRnaXlBn8x1e5dVkSDEqU9tnBtq2QfQ4ZlFPqFeqPyRHXsuTU=s1352)

*Navigation bars use 100% of the screen width*

> 图像说明：Navigation bar spanning the full width of a compact window.

The navigation bar is used on smaller devices. It’s not intended for desktop.

![Navigation bar spanning the full width of an expanded window size.](https://lh3.googleusercontent.com/v_O17ITcT8Am9K5hAr2KXprpldvQ-T0XDYjFekm03oXNKV2ikfHTk7L2oQnlpi-qKpOKKJgqxqc5KpKj7uRAA3Q6NocPLyzPsjQc_xZjUSY=s1352)

*Don’t use navigation bars for desktop layouts. Instead, use a navigation rail or tabs.*

> 图像说明：Navigation bar spanning the full width of an expanded window size.

### Presentation

In medium breakpoints, use horizontal nav items to better use available space.

Horizontal nav items should remain centered with the same padding at each breakpoint.

![Horizontal nav items have the same width in medium and expanded windows. Only the padding changes.](https://lh3.googleusercontent.com/ti6P0cSoO53TQ6bpxNfkjt4KKio23bl_AWz062s2wWOkma82TMl46-DtjpufSbRgw8_z4dyjlieh-p21MCoBne_oT5O7PDY3foTV-mfLaeOS=s1352)

*A navigation bar in horizontal orientation keeps the same spacing between destinations*

> 图像说明：Horizontal nav items have the same width in medium and expanded windows. Only the padding changes.

## Behavior

### Navigation

When selecting a navigation bar item not currently selected, the product navigates to that destination’s screen using a [top level](/m3/pages/motion-transitions/transition-patterns#f852afd2-396f-49fd-a265-5f6d96680e16) transition pattern. It can either remember where you left off, or reset to the default view.

1. **Preserve state**: If someone has interacted with this destination, it returns to their scroll position, current tab, and in-line search status.
2. **Reset state**: Any prior user interactions are reset, including scroll position, tab selection, and in-line search.

Choose the behavior that best suits the product and user needs. For example, an app that requires frequent switching between sections should preserve each section’s state.

[▶ 观看视频：After selecting an item on the bottom navigation bar, the app navigates to that destination’s screen](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0fpu2iy-C%20-%20Switch%20Destination%20-%20RENDER%202x_240821.mp4?alt=media)

Re-selecting the currently active destination should reset the scroll position to the top of the page.

**Don't swipe between destinations**
Swiping across the screen does not navigate between destinations, and is not supported by the navigation bar. Swipe behavior should be reserved for related items, such as cards in a carousel, or actions such as archiving a list item.

[▶ 观看视频：Selecting the already selected navigation item scrolls to the top of the screen](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmalod84x-GM3_Expressive_Nav-Bar_Guidelines_Behavior_Scrolling_32_IA_V04.mp4?alt=media)

> 图像说明：Selecting the currently active nav item scrolls the page content back to the top.

### Scrolling

Upon scroll, the navigation bar can appear or disappear.

Don’t hide the navigation bar on scroll when a [screen reader](https://m3.material.io/foundations/overview/assistive-technology#ec6f3e84-a51c-4dc0-a353-6844f5bde698) is active.

[▶ 观看视频：Scrolling downward can hide the navigation bar; scrolling upward reveals it](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmaloebec-GM3_Expressive_Nav-Bar_Guidelines_Behavior_Scrolling_33_IA_V04.mp4?alt=media)

> 图像说明：When scrolling on the page, the nav bar scrolls the opposite direction off screen.

### Selection

The icon becomes filled and the active indicator expands from the center of the icon when switching between destinations.
The active indicator animation should only apply on one axis to better represent a flat, shared plane.

[▶ 观看视频：An active indicator appears when the item is selected.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmalof0yh-GM3-Expressive_NavBar_Guidelines_34_IA_v01.mp4?alt=media)

> 图像说明：The active indicator expands from the target when a destination is selected

When a destination is tapped, the destination screens use a [top level](/m3/pages/motion-transitions/transition-patterns#f852afd2-396f-49fd-a265-5f6d96680e16) transition pattern. In addition, the icon becomes filled and the active indicator expands from the center of the icon.

[▶ 观看视频：Tapping a destination uses a top level transition pattern](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0fq2m3b-G%20-%20CU%20Destination%20Change%20-%20RENDER%202x_240821.mp4?alt=media)

> 图像说明：Selecting the home item changes the entire page contents.

## XR

<!-- canonical tab URL: https://m3.material.io/components/navigation-bar/xr -->

> Note: star Note: This is a rapidly changing space. Guidelines are primarily intended for designers at this time. Find what’s implemented in code in the design kit .

Extended reality (XR) interfaces have special design requirements, like showing apps in 3D space. Material has an XR-specific navigation bar with custom specs and guidance. See [XR developer documentation](http://developer.android.com/design/ui/xr/guides/foundations) for more details.

## Anatomy

![Diagram of navigation bar orbiter identifying 7 internal elements of the component.](https://lh3.googleusercontent.com/NW9kaqkcTarsiort-BDPnf0QKIkvHB7lo6Mbbh8SZUvS-c-EB3LLLFQrfeJMXk7uRlDFbNtkCWBCSRYRe00HwvDagwyWESwwQbf9Vpkiz-nKqw=s2048)

*Container Icon Active indicator Small badge (optional) Large badge (optional) Large badge label (optional) Label text*

> 图像说明：Diagram of navigation bar orbiter identifying 7 internal elements of the component.

## Color & elevation

On XR, color is used to highlight elevated UI elements and orbiters. With [spatial elevation](https://developer.android.com/design/ui/xr/guides/spatial-ui#spatial-elevation), the navigation bar displays above the spatial panel, on the Z-axis. Color communicates elevation on UI elements and orbiters. Elevated nav bars can use any of these color options:

![4 versions of elevation color strategy.](https://lh3.googleusercontent.com/EYtK3dWA1t7RZze6HZnobQWRtKQiC_cuLBnJ_ceCPtbTbbqbc0E1LXNz2qCjRKTlibK7HZk1ks2RuQC1UWfAoSsRwrvlbySXSPEUSz8or2QO=s2048)

*Surface container Surface container high Surface container highest Tertiary container*

> 图像说明：4 versions of elevation color strategy.

## Measurements

![Measurements and padding for navigation bar orbiter.](https://lh3.googleusercontent.com/sHMs2ZBzr0w6PdPaUdjH4C-qlDH0Otnv-tBwkRLU3cO6-8MyE9Kkrjupxd5Y9oLtniqIjoeTHjjkN4aojalS0--hvHAYjrufQQMw7tiIPfGOjg=s2048)

*Navigation bar orbiter padding and measurements*

> 图像说明：Measurements and padding for navigation bar orbiter.

## Usage

In full space, a navigation bar can appear in an orbiter for a more immersive experience. Currently, spatial capabilities, such as orbiters, are only available in full space. In home space, use a regular navigation bar on the same plane as the body content to mimic a 2D experience.

[▶ 观看视频：Navigation bar behavior and placement changing when going from a 2D to a 3D experience](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fm3%2Fimages%2Fm4cjn15p-navbar_01.mp4?alt=media)

> 图像说明：Interface showcasing navigation bar behavior and placement when transitioning from a 2D to 3D experience.

## Behavior

### Global context

When placed in global context, the navigation bar orbiter is centered at the bottom of the app it controls. It stays anchored to the app during layout or content changes. This ensures navigation elements are easy to find and use.

[▶ 观看视频：A navigation bar orbiter centered and anchored to the bottom of the app](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fma4aab35-XR_Nav-Bar_Behavior_01_V02.mp4?alt=media)

> 图像说明：A navigation bar orbiter placed in global context.

### Local context

When placed in local context, the navigation bar orbiter is centered at the bottom of the spatial panel it controls. It repositions in response to layout or content changes.

[▶ 观看视频：Use caution before placing a navigation bar in local context. If it contains navigation elements that affect the overall app, a navigation bar orbiter should be placed in global context.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fma4aas8k-XR_Nav-Bar_Behavior_02_V02.mp4?alt=media)

> 图像说明：A navigation bar orbiter placed in local context.

## Placement

### Navigation context

The position of the navigation bar orbiter should communicate its navigational context:

- Use **offset positioning** for global actions that affect the overall app experience
- Use **inset positioning** for local actions that are specific to a spatial panel

A navigation bar orbiter can either overlap or be positioned adjacent to spatial panels with a 20dp margin for visual separation.

[▶ 观看视频：Position the navigation bar orbiter to reflect context: offset for global actions, inset for spatial panel-specific actions](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm4cjc36g-navbar_02.mp4?alt=media)

> 图像说明：Navigation bar orbiter offset and inset positioning.

### Inset positioning

Don’t obstruct content. To ensure a balanced and uncluttered layout, a navigation bar orbiter should overlap spatial panels by 12dp and no more than half their height.

[▶ 观看视频：Avoid overlapping an inset a navigation bar orbiter by more than half its height](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm4cjdjqh-navbar_04.mp4?alt=media)

> 图像说明：Navigation bar orbiter inset positioning beyond the 12dp recommendation.

### Horizontal alignment

The navigation bar orbiter placement shouldn't exceed the width of adjacent spatial panels.

[▶ 观看视频：The navigation bar orbiter shouldn’t exceed the width of the spatial panel](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm4cjfzpt-navbar_05.mp4?alt=media)

> 图像说明：Nav bar orbiter placement that exceeds the width of its spatial panel.

### Spatial panel alignment

A navigation bar orbiter should always be placed at the bottom of a spatial panel and within the immediate field of view (FOV). Follow common usability practices to make the experience easy to use and consistent across platforms.
Avoid placing the navigation bar orbiter at the top of a spatial panel, as this area is typically reserved for app bar orbiters or other critical UI elements.

[▶ 观看视频：Don't position a navigation bar orbiter at the top of a spatial panel. Position it at the bottom in the field of view to maintain usability and minimize interaction effort.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm4cjhfb6-navbar_06.mp4?alt=media)

> 图像说明：Nav bar orbiter incorrectly placed above a spatial panel.

## Accessibility considerations

[XR accessibility](https://developer.android.com/design/ui/xr/guides/get-started#make-app) guidelines are still evolving. XR navigation bars should follow applicable Material [nav bar accessibility standards](/m3/pages/navigation-bar/accessibility).

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/navigation-bar/accessibility -->

## Use cases

People should be able to do the following using the assistive technology:

- Move between navigation destinations
- Select a particular navigation destination from a set
- Get appropriate feedback based on input type

## Interaction & style

**Touch**

- When a navigation item is tapped, the active indicator appears in place, providing feedback that it’s selected
- A touch ripple passes through the indicator
- The icon switches from outlined to filled
- The icon changes color

[▶ 观看视频：Touch: Tap](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm7paivnz-GM3-Accessibility_Expressive_NavBar_a11y_01_V03.mp4?alt=media)

> 图像说明：On a navigation bar, when the Home and Explore icons are tapped, an active indicator is displayed as interaction feedback.

**Cursor**

- When hovered, the active indicator appears in a reduced state providing a visual cue that the destination is interactive
- When clicked (in both active and inactive states), a ripple passes through the indicator
- The icon switches from outlined to filled
- The icon changes color, becoming darker

[▶ 观看视频：Cursor: Hover, Click](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm7paj7kh-GM3_Expressive_Accessibility_NavBar_a11y_02_V04.mp4?alt=media)

> 图像说明：On a navigation bar, the hover and click interactions on the Home and Explore icons have different interaction feedback.

### Text scaling and truncation

When someone sets their device to show a larger text size, the navigation bar should grow vertically to accommodate larger labels while retaining the default padding. It’s okay for scaled text to wrap in navigation items.

To remain accessible, ensure the full label is always visible on-screen at up to 2x text sizing. Beyond this size, text can truncate.

![Nav bar with text scaled to 1.5x size. Some labels are on two lines, others are on one line.](https://lh3.googleusercontent.com/ETbAYnGbywawMUlOVSvI1Ev6U4jucfXmetwjJCR0ZyZM_aOIWe0jOxP_vrDue6bqsAhABOehymjlPUijwJUGlmX0nCMmpmwkkqdfJHv2fr_U=s656)

*Text scaled to 1.5 size*

> 图像说明：Nav bar with text scaled to 1.5x size. Some labels are on two lines, others are on one line.

![Nav bar with text scaled to 2x size. Some labels wrap to two lines.](https://lh3.googleusercontent.com/vzPJUanwMfvpx605xNSWKFU74t9vIl2hKYiPptA74zZN5d380iFaniUhkFCYpSV_Teg4ciXD7avWfEk0R_ebbzlYFRO2VZukSgyF2i_OLemo=s656)

*Text scaled to 2x size*

> 图像说明：Nav bar with text scaled to 2x size. Some labels wrap to two lines.

## Initial focus

Initial focus lands directly on the first navigation item, since that is the first interactive element of the component.

![Focus order and keyboard navigation of a nav bar.](https://lh3.googleusercontent.com/TI44wvVOiVUE3NOZfIA88Nb9zKnLa7LA_zweouAtzRx9XhqKmNcw6fGp-Ge1Peg5orneYmrlyV0-5Jz9stsmWu5jMRkgtTZGCQFS4x0GpS2YHw=s656)

*Focus lands on first navigation item*

> 图像说明：Focus order and keyboard navigation of a nav bar.

![Activating a nav item with space on a keyboard.](https://lh3.googleusercontent.com/qbc9UoNIB3mA40631N5WlB6QGuUQULOEvIS9R5lu9a2-7gvnQu39Bak-DYUKBq8Ya1gXCuCRMpwEaKNrZy7b6ULcxYDMjgCBjnhWBAmWCUEh=s656)

*The navigation item is selected with Space/Enter*

> 图像说明：Activating a nav item with space on a keyboard.

## Visual indicators

Use a filled icon with a bold label for selected destinations. For unselected destinations use an outlined icon with a medium label.
If an icon doesn’t have a filled style, use a thicker or heavier version of the icon instead.

![A nav bar with a filled icon for the selected nav item.](https://lh3.googleusercontent.com/BOPMZs69r2h4ZiYqgraZWwl4U8tB5uKHMczjshgq1s8erD3DCjXRI1Jt5kIKPWvEMxFjck6FhwWmy4XZ5Rn8VfQ6900dvM4DpZ9h8QdvN_83=s656)

*Use a filled icon for the selected navigation destination to differentiate from the other destinations*

> 图像说明：A nav bar with a filled icon for the selected nav item.

![A nav bar with an outlined icon for the selected nav item.](https://lh3.googleusercontent.com/t8mj9KVRh6znF5SinmuhLC-m3okaSMlbLBH8MhRxqhC_PDxwlSMp2oT8209Nv5MzFDiYcZYu7uJVGreMmmXurx5hRv1UDAmq5I6RMmv4B7k=s656)

*Don’t use outlined icons on selected nav items*

> 图像说明：A nav bar with an outlined icon for the selected nav item.

![2 nav items, one selected, one unselected.](https://lh3.googleusercontent.com/ko1lOxiP2FjA1XLt9kLmrbqHWAk6F0sPzVEn35KG_vZsLHiBT4cDclAjCuM-LWUV9K-NvSQg0Mhwj5aEakhgrBRIWO2nrE2S3AbsXgCj8c2e=s1352)

*When selected, the icon fills, darkens, and is backed by an active indicator shape*

> 图像说明：2 nav items, one selected, one unselected.

## Keyboard navigation

| Keys | Actions |
| --- | --- |
| Tab | Move between navigation items |
| Space / Enter | Selects the focused navigation item |

## Labeling elements

The accessibility label for a navigation item is typically the same as the destination name.

![Accessibility label and role defined for a Home icon on a navigation bar.](https://lh3.googleusercontent.com/jDhGEKFOF76aE9Y1jiCsOtYBngA7FXFZxcyknatmPuqI0yJ6jvjZ06Q2WfSVZcuNPvuYiEHM1FoWKeXhXrHkQ5D06w0wF0gkb5tAhPx26pXI=s1352)

*A navigation bar’s accessibility label can incorporate its adjacent UI text*

> 图像说明：Accessibility label and role defined for a Home icon on a navigation bar.

When the visible UI text is ambiguous, accessibility labels need to be more descriptive. For example, a navigation destination visibly labeled **Library**would benefit from additional information in its accessibility label to clarify the destination’s intent.
Note: On Android Views (MDC-Android), a more descriptive accessibility label is not available and the role is not announced.

![Accessibility labels of a navigation bar.](https://lh3.googleusercontent.com/3e8oG0xBEbs4YBexLbIyCEKShfhPHRI6KkO8FlimZYUyUPmVjjiryepeKtb4t593QSqSKjazNmvqEQ0yQ2QTcssPd0xJkAiZvgqEIKIDcEmE=s1352)

*While the visible label text reads Library , the accessibility label for this destination clarifies its function: Music library*

> 图像说明：Accessibility labels of a navigation bar.
