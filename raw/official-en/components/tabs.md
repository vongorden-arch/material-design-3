# Tabs

> 来源：https://m3.material.io/components/tabs ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-12-02T21:09:34.091Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/tabs/overview -->

- Use tabs to group content into helpful categories
- Two variants: primary and secondary
- Tabs can horizontally scroll, so a UI can have as many tabs as needed
- Place tabs next to each other as peers

![A bar of primary tabs with destinations labeled Flights, Trips, and Explore. And a bar of secondary tabs with destinations labeled Overview and Specifications.](https://lh3.googleusercontent.com/OnIFsh2l3_MhnttH8G62oDaczSeKScqhCg5cHVJNsR6xK-5mSYMQM9hxrCjpdRviCOl_2LZV1v_YpTUlhITESXPGOKZRo7tT0ZfP7284xLs4=s2048)

*Primary tabs Secondary tabs*

> 图像说明：A bar of primary tabs with destinations labeled Flights, Trips, and Explore. And a bar of secondary tabs with destinations labeled Overview and Specifications.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Android / MDC | Android Views (MDC-Android) | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/Tabs.md) |
| Jetpack Compose | Jetpack Compose | Available | [打开](https://developer.android.com/develop/ui/compose/components/tabs) |
| Flutter | Flutter | Available | [打开](https://api.flutter.dev/flutter/material/TabBar-class.html) |
| LIT_IMPLEMENTATION | Web | Available | [打开](https://github.com/material-components/material-web/blob/main/docs/components/tabs.md) |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |

## Differences from M2

- Color: New color mappings and compatibility with dynamic color
- Layout: Icons and labels are now vertically centered within the container

![Bar of primary tabs with destinations labeled Flights, Trips, and Explore](https://lh3.googleusercontent.com/h7Y_JgS3cBUhx6Ie9QdRudIIvUQtgl3jq4YZ5iwnBOM0yVXl4hzRtVIF8l4NO_cXPehg0LPNlQLfjCM5VO8bkPyT0ow-tJGo4GbgOWlsh5lw=s1352)

*Tab icons and labels are positioned in the vertical center of the container*

> 图像说明：Bar of primary tabs with destinations labeled Flights, Trips, and Explore

## Specs

<!-- canonical tab URL: https://m3.material.io/components/tabs/specs -->

## Tokens & specs

Select a component variant below to see its elements, attributes, tokens, and their values.

_Interactive component token table (Tabs - Primary navigation, Tabs - Secondary navigation) archived as `raw/source/dsdb/TOKEN_TABLE.6039f0080a95df1e.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Primary tabs

![6 elements of primary tabs.](https://lh3.googleusercontent.com/BywljmyWaPG7YRvFhq7wsd5ca3BLxj9gU4xWsJI1LH8UYHLoIk2BaUha8PVCV9e9dDxHcgVnfpGU4J4piwm_gw6geHnkKIdt5j8C6-upZ3Ep8g=s2048)

*Container Badge (optional) Icon (optional) Label Divider Active indicator*

> 图像说明：6 elements of primary tabs.

### Primary tabs color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview)

![7 color roles applied to primary tabs.](https://lh3.googleusercontent.com/v55oZdrYF9FvAljVD4nSR5n1L7SMtEEJKYOuecuVAhUdgQU-8Jg_ZBCO3alKPLQlfja7TtUirxKmIP1a139k86zkeAVaiLVyiU9Tv_msI7v5=s2048)

*Primary tab color roles used for light and dark themes: Surface Primary Primary On surface variant On surface variant Outline variant Primary*

> 图像说明：7 color roles applied to primary tabs.

### Primary tabs states

![Diagram of all primary tab states in both light and dark mode.](https://lh3.googleusercontent.com/GfsKJbHwKDI16XxksEV70bskoQnKcU7pybkbN1TTFGrmdlA9oVqf0bjIcaEci1GOi2FAwsnopSLb0Kbb3AwUEJd7ZpJVhqCJvVPXskeuIhHV=s2048)

*Enabled (active destination) Hover (active destination) Focused (active destination) Pressed (active destination) Enabled (inactive destination) Hover (inactive destination) Focused (inactive destination) Pressed (inactive destination)*

> 图像说明：Diagram of all primary tab states in both light and dark mode.

## Secondary tabs

![5 elements of secondary tabs.](https://lh3.googleusercontent.com/Lj9VbOe6YNm1Nqq-k5CTk6gLN4okHtvAQ5Rr6q-0Wyaumvk6ZV18L12vOZzKRQmpTD7aEJmtTJ3l8D4ja-_5I2WQw0t51iuLVt-zRyAJTKlQ=s2048)

*Container Badge (optional) Label Divider Active indicator*

> 图像说明：5 elements of secondary tabs.

### Secondary tabs color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview)

![5 color roles applied to secondary tabs in light and dark themes.](https://lh3.googleusercontent.com/vC164VSZDc7aP9A_rmZ-NPXgkxubuX5Hk1Be7hdW3OE-klv8mpU60RXCZrzQtkwQi0tIIxy3UBY7rORrlp5exD1NAzvVb47xWmOuoQK2gg8l=s2048)

*Secondary tab color roles used for light and dark themes: Surface On surface On surface variant Outline variant Primary*

> 图像说明：5 color roles applied to secondary tabs in light and dark themes.

### Secondary tabs states

![Diagram of all secondary tab states in both light and dark mode.](https://lh3.googleusercontent.com/AVz-0j475TErnIVha9Xz3D9eVLwlvnG2TuBIBzTNPZFUM0ZP_1-TYcpE0Kox0WkRuGL-ubS5Az2jaeUuJW57lZ6sQV98QkwjGSAxvccPKbk=s2048)

*Enabled (active destination) Hover (active destination) Focused (active destination) Pressed (active destination) Enabled (inactive destination) Hover (inactive destination) Focused (inactive destination) Pressed (inactive destination)*

> 图像说明：Diagram of all secondary tab states in both light and dark mode.

## Measurements

![Diagram of measurements for 4 and 2 tabs per container, including icon and label placement.](https://lh3.googleusercontent.com/qxrzvtD4Mfk0CGK1C4MrSmcGiwez2jVl0v6FhGJGHrWAq-gDGyj-CK7L5PMpqm5d_yWiFk_hqK7c7T4bv_BZ50tTL1QwG8hgUGwiywk5iiDm=s2048)

*Tabs are divided into equal sections, with labels and icons positioned vertically centered. The divider is included in the height, placed inside the container.*

> 图像说明：Diagram of measurements for 4 and 2 tabs per container, including icon and label placement.

![Diagram of Primary tab active indicator measurements.](https://lh3.googleusercontent.com/-8kQHxrafbc-L73XBfypgW8x-PXeG9o9RiSE-kAJV2qvYsKVHvg6c7knvD1v2lK8KQFcyh7vCz_wnYBGUXDUKinDIfhA-0JT7-3fqf3PK9zbTQ=s2048)

*Primary tab active indicators are inset 2dp on each side, have a fully rounded corner radius, and a minimum length of 24dp*

> 图像说明：Diagram of Primary tab active indicator measurements.

| Attribute | Value |
| --- | --- |
| Container height (label text only) | 47dp |
| Container height (icon and label text) | 63dp |
| Icon size | 24dp |
| Divider height | 1dp |
| Primary active indicator height | 3dp |
| Secondary active indicator height | 2dp |
| Active indicator shape | 3, 3, 0, 0 |
| Active indicator minimum length | 24dp |
| Padding between inline icon and text | 8dp |
| Padding between inline text and badge | 4dp |
| Overlap of badge on stacked icon | 6dp |

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/tabs/guidelines -->

## Usage

Tabs organize groups of related content that are at the same level of hierarchy.

![Mobile screen with 3 tabs: video, photos and audio. Each tab has an an icon and text.](https://lh3.googleusercontent.com/y4GtI3BxSraHOmbkA15oWRyeNTl1OQ_ANqzEZJ8L9Hbca8X6Okfcn3FT4SC8jyZgQjkO8qUnzebs-O1odPuaP2WvammXokSDH6DiT3e8f9Y7=s1352)

*Tab labels can include icons and text. Text labels should be short.*

> 图像说明：Mobile screen with 3 tabs: video, photos and audio. Each tab has an an icon and text.

There are two variants of tabs:

1. Primary tabs
2. Secondary tabs

Primary tabs are placed at the top of the content pane under app bars. They display the main content destinations.
Secondary tabs are used within a content area to further separate related content and establish hierarchy.

![3 primary tabs above 3 secondary tabs.](https://lh3.googleusercontent.com/xtZGurqqNR157p89G2OVeRlBAXe6atW0trZF0rZ6t93UBJGwz1GftO6zExOyc1lbmBoARwcmovHgUH_IVfzaEbv75xRCxpTrEcf4Yxk4fmE=s1352)

*Primary tabs Secondary tabs*

> 图像说明：3 primary tabs above 3 secondary tabs.

### Related content

Use tabs to group related content, not *sequential* content.

![Scrolling up and down through content, then swiping left through tabs.](https://lh3.googleusercontent.com/pUcbqDfcVJ16pzjLla-hPRjJYWINuSMBoSzmV1QvHYi_z_c8fH2ReSHiNiJyf_k2giD0Ih_JmI_J3Am4-XcQ4OPoCXOiInIxnwVi5gAVoQQ_=s656)

*Utilize tabs to categorize related groups of content into clearly defined sets*

> 图像说明：Scrolling up and down through content, then swiping left through tabs.

![Mobile screen with scrollable tabs of sequential content: Chapter 1, Chapter 2, Chapter 3 and Chapter 4.](https://lh3.googleusercontent.com/JAugrL71h0uNLmLAah_arMNOadE5aCpdbQJPH8aCeGPVQGX-Dgerha7xZjOyYx66VlWvDoN8pET9rJwZCsju9F8_bmDaUUrGzl3mv6kuInQM=s656)

*Don’t use tabs to move through sequential content that needs to be read in a particular order. Instead, create hierarchy within the content using techniques like typography style and open space.*

> 图像说明：Mobile screen with scrollable tabs of sequential content: Chapter 1, Chapter 2, Chapter 3 and Chapter 4.

## Anatomy

![6 components of tabs.](https://lh3.googleusercontent.com/ue4yjnfhxBDs_X63Wrp6H4fxwP60dhgU3BjKYPEcBRNTwNo6uzEOsdkndeKQDkf-MXfruoGe5BTrIzA2KzdG4Hs_UfG3vjrpKRofaRpUtTiX=s2048)

*Container Icon (optional) Badge (optional) Label Divider Active indicator*

> 图像说明：6 components of tabs.

### Container

The container holds multiple tabs. Its contents can be fixed or scrollable.

It should always extend the full width of the window, with each tab equal in size.

The container is defined by a divider on the bottom edge to separate it from the content below. Content may scroll under the container.

![Mobile screen with fixed tabs with a dotted border to illustrate the container area.](https://lh3.googleusercontent.com/QaNWK_nr3YLCc9uTGnAZZ5Wiz8lKYzpJ2yw_r3GtEf21VREpaUyrDraOJlntlYgaVFt4H4Wib1MqIZ80IwcdOd4Mjw4KPiIevyjDU477GPU=s1352)

*The container should span the full width of the window*

> 图像说明：Mobile screen with fixed tabs with a dotted border to illustrate the container area.

### Icon (optional)

Icons communicate the kind of content within a tab. Icons should be simple and recognizable.

![Media screen with primary tabs with icons and labels.](https://lh3.googleusercontent.com/xxYoep2DXRisS_77niK7r5yUSpQBaOAlTZ9OTHjIhPSOUr8RBmbaJCDq425HdfhN5RKLFll5tdf3ZyWkpJVzdsX88Wn5Qq5E15IBObNCG3GD_A=s1352)

*Tabs can use a combination of labels and icons*

> 图像说明：Media screen with primary tabs with icons and labels.

Icons alone aren’t as effective as text labels at communicating complex content.

Use caution when representing tab content with icons alone, as an icon’s meaning may not be clear.

![Mobile screen with tabs represented by icons for “wishlist” and “location”.](https://lh3.googleusercontent.com/HE6RoXaYj8HrHvKIs_u-JZA0Det6ItB9URjeJbKswMwj3GSxS0TUjKzD-IZDKhkGF6Px6S_k3437m7RqoHa1JXDdrXaOsNp0oITugndWXBhm=s656)

*Use icons that are globally recognized when using icons alone*

> 图像说明：Mobile screen with tabs represented by icons for “wishlist” and “location”.

![Mobile screen with 1 tab labeled “Wishlist” and a second tab labeled “Orders” with an icon.](https://lh3.googleusercontent.com/l3RXJw1BYqZMrhfvk7sA0NbQudNPmIDnuNb7xbbW4Cc7XBzWUslM9moUMrRYjkPz68YHHfgvZoECCI5QaXzmzuYC8HtMXR49KejKHk2Tp6aSeA=s656)

*Don’t use tabs with both icons and text labels on only some tabs, but not others*

> 图像说明：Mobile screen with 1 tab labeled “Wishlist” and a second tab labeled “Orders” with an icon.

### Label

Text labels should clearly and succinctly describe the content within the tab.

Tab labels appear in a single row. Labels can use a second line if needed, with truncated text. Alternatively, scrollable tabs can allow room for longer titles.

![A mobile app with the header “Fungi types” and primary tabs listing types of fungus.](https://lh3.googleusercontent.com/u-TisJaGI2pP55GWke-1nlfzAtDlR6lnPd7GMcx6QMGMTDxLqCC70AWaVRPn0wNODsfamo7Dta9Y-Pe69KAWGWAyf5Zd-izoyrT5OAthCgY=s1352)

*Tab labels should be short and succinct. There should be a clear relationship to the title above.*

> 图像说明：A mobile app with the header “Fungi types” and primary tabs listing types of fungus.

When using scrollable tabs, the first visible tab should be offset by 52dp from the left side of the device for both web and mobile. The width of each tab is defined by the length of its text label.

Avoid using inconsistent padding on each tab.

![Screen with scrollable tabs offset from the leading edge by 52dp.](https://lh3.googleusercontent.com/eGqvsueNpyzMTNJMHzHeLvoRHsq_emQkZ4EW9Zl4Zu_IzecZZwzFYqXgO9KWYTigaEPi5LaahU9uWY5epAzidi7Ayn8RjZ5I_SzqwgtPG9nLpg=s656)

*Offset the first scrollable tab 52dp from the leading edge so it's clear that more content is available*

> 图像说明：Screen with scrollable tabs offset from the leading edge by 52dp.

![Screen with scrollable tabs, with labels truncated with ellipsis.](https://lh3.googleusercontent.com/-D_3GKdaWHolQthhtnnXEDJH9OVKAXMocy9G7fs5JbDO7pzZd5qeSmfdyhy9qS8lA67VKf0be_g3QjsbfboEu06CETlx4xJpAp3qwfGdkWk=s656)

*Don’t truncate labels unless required, as truncated text can impede comprehension*

> 图像说明：Screen with scrollable tabs, with labels truncated with ellipsis.

### Badge (optional)

Badges can be used on primary or secondary tabs to show notifications or updates related to a specific tab. Limit badge content to four characters, including a "+".

Once the user views the relevant content in the tab, the badge value should update or the badge should disappear entirely.

Small and large badges can both be used with tabs. Read the [badge guidance](/m3/pages/badges/overview) for more details.

![Media app with 3 tabs labeled “Video”, “Photos”, and “Audio”. “Photos” is badged with “999+”.](https://lh3.googleusercontent.com/BqYk7N4SphM1x5rJ-nwCFYBI5EaSitAExJkAgZTCBr11sEFU3fA7EyIPCQXrcYuLt2gTASMgS-C70yXzCS45zaRZpImg4zPclGqg5hFX_nMl=s1352)

*Badges are used to highlight notifications related to tab specific content*

> 图像说明：Media app with 3 tabs labeled “Video”, “Photos”, and “Audio”. “Photos” is badged with “999+”.

### Active indicator

To differentiate an active tab from an inactive tab, apply an underline and color change to the active tab’s text and icon.

[▶ 观看视频：An underline and color change differentiate an active tab from the inactive ones](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlanxmxd-GM3%20-%20Tabs%20-%20Guidelines%2014%20-%20DG%20-%20v01.mp4?alt=media)

> 图像说明：Screen showing the changing selection of a active tab.

## Choosing the tab variant

Primary tabs should be used when just one set of tabs is needed.
Secondary tabs are necessary when a screen requires more than one level of tabs. These tabs use a simpler style of indicator, but their function is identical to primary tabs.

![Mobile screen with primary tabs near the top of the screen.](https://lh3.googleusercontent.com/pHCUjOm6-hnMS02O6KYkNnEoVkgrPak18SsmCbv6IsBPzIICPLXmEWMM1UDYxPao16Tj7gsONF4lcJ_rmyFRTxpBi-HNekkTq6qSZ96W17uY=s1352)

*Tabs can be joined with components like app bars, embedded in a specific UI region, or nested into components like cards and sheets. Tabs control the UI region displayed below them.*

> 图像说明：Mobile screen with primary tabs near the top of the screen.

## Placement

Tabs are displayed in a single row, with each tab connected to the content it represents. As a set, all tabs are unified by a shared topic.
Secondary tabs should always be placed below primary tabs.

![Mobile screen with secondary tabs below the primary tabs.](https://lh3.googleusercontent.com/x-GKOk8jXHrTgcwijylifN056VlXLsZUEFkEBb9RFjKh5WxWy0IlTBhWJGORGXrlOv84jJhcNMiMf26R9Rdxu2BvKrfYLc1XE8Nlzpfyc1af=s1352)

*Secondary tabs are found within other content to assist users with greater detail*

> 图像说明：Mobile screen with secondary tabs below the primary tabs.

## Adaptive design

### Compact

For fixed tabs, the maximum width for each tab should be determined by the width of the widest tab. The group of tabs should use a fluid margin and align to the center or leading edge of the body region.

Avoid using more than four tabs at once. At five or more tabs, the container becomes cramped.

![4 fixed tabs spaced to match one another.](https://lh3.googleusercontent.com/oF7UkUuHRnynpX6fXdZfo-mb5Wib59lEJA-2Zx3pnxR117-eZpK_RAJMKlRFR2hrcJo-gWgcWyMvR_chmQcvhwIxKAlWuVOS1Ck9mGfuUBtF=s1352)

*Tabs can grow in width in relation to the number of items contained within*

> 图像说明：4 fixed tabs spaced to match one another.

## Behavior

### States

By default, tabs inherit enabled states with one active state.

The inactive and active states of a tab can inherit a hover, focus, and pressed state.

![4 states of an active tab.](https://lh3.googleusercontent.com/k2D_KWwwZ9B1fbee8c2JZq5R6KYQ8z5SefnBIDlkzmKlQ5jSt4Re5RcRcnzzTilaUieeX9e4hSveetoq6JzHvvy87Ip2cIIWQUMUZN_5YH4P=s1352)

*Enabled, hovered, focused, and pressed states for an active tab*

> 图像说明：4 states of an active tab.

### Fixed tabs

Fixed tabs display all tabs in a set simultaneously. They are best for switching between related content quickly, such as between transportation methods in a map. To navigate between fixed tabs, tap an individual tab, or swipe left or right in the content area.

[▶ 观看视频：Fixed tabs allow users to see all possible kinds of content available](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlao7yb9-GM3%20-%20Tabs%20-%20Guidelines%2019%20-%20DG%20-%20v01.mp4?alt=media)

> 图像说明：Mobile screen with fixed tabs, text only.

### Tap a tab

Tapping a tab selects it.

[▶ 观看视频：Tapping on a tab directly](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlao9y9w-GM3%20-%20Tabs%20-%20Guidelines%2020%20-%20DG%20-%20v01.mp4?alt=media)

> 图像说明：Tapping a tab selects it.

### Swipe within the content area

To navigate between tabs, users can swipe left or right within the content area.

[▶ 观看视频：Users can swipe between fixed tabs to see related content quickly](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlaob2bc-GM3%20-%20Tabs%20-%20Guidelines%2021%20-%20DG%20-%20v01.mp4?alt=media)

> 图像说明：Swiping left or right on the content area moves the focus between fixed tabs.

Use caution when placing other swipeable content (such as interactive maps or list items) in the content area.

[▶ 观看视频：Use different gesture directions when using tabs](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlaoeoc5-GM3%20-%20Tabs%20-%20Guidelines%2022%20-%20DG%20-%20v01.mp4?alt=media)

> 图像说明：Scrolling up and down through content, then swiping left through tabs.

[▶ 观看视频：Avoid placing swipeable items in the content area of a UI that has tabs, as the user may mistakenly swipe the wrong component](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlaosxdw-GM3%20-%20Tabs%20-%20Guidelines%2023%20-%20DG%20-%20v01.mp4?alt=media)

> 图像说明：When scrolling up through content, tabs scroll behind the top app bar then reappear when scrolling back down.

### Scrollable tabs

When a set of tabs can't fit on screen, use scrollable tabs. Scrollable tabs can use longer text labels and a larger number of tabs. They are best used for browsing on touch interfaces.

[▶ 观看视频：Padding should remain the same when using scrolllable tabs and long labels](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlaomg2j-GM3%20-%20Tab%20-%20Guidelines%2024%20-%20IA%20-%20v01%20(1).mp4?alt=media)

> 图像说明：Scrolling left and right on scrollable tabs.

### Scrolling content

When a screen scrolls up and down through content, tabs can either be fixed to the top of the screen, or scroll off the screen. If they scroll off the screen, they will return when the user scrolls upward.

[▶ 观看视频：Tabs can be used to create elevation](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlaooj30-GM3%20-%20Tabs%20-%20Guidelines%2025%20-%20DG%20-%20v01.mp4?alt=media)

> 图像说明：A music app with fixed tabs at top of the screen, and cards scroll beneath the tabs.

[▶ 观看视频：Tabs can scroll offscreen on scroll, and reappear when the page is scrolled up](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlaoqcl6-GM3%20-%20Tabs%20-%20Guidelines%2026%20-%20DG%20-%20v01.mp4?alt=media)

> 图像说明：When scrolling up through content, tabs scroll off screen, then reappear when scrolling back down.

[▶ 观看视频：Don’t scroll tabs behind app bars. When tabs are attached to a component, they should appear and move as a single unit.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlaou87b-GM3_Tab_Guidelines_27_IA_v01.mp4?alt=media)

> 图像说明：Tabs hidden behind an app bar while scrolling.

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/tabs/accessibility -->

## Use cases

People should be able to use assistive tech to:

- Undertake actions or invoke navigation to a new destination
- Select an action or destination from an off-screen tab
- Maintain access to primary actions when the content is in a scrolled state

## Interaction & style

### Touch

- When a user taps on an icon button, a touch ripple appears, indicating interaction feedback
- The selected indicator becomes active and shifts into position once the touch has been engaged

[▶ 观看视频：Touch: Tap](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlaoxwho-GM3%20-%20Tabs%20-%20Accessibility%2001%20-%20DG%20-%20v01.mp4?alt=media)

> 图像说明：The ripple effect resulting from tapping on an action item.

### Scrollable

- When a set of tabs cannot fit on screen, scrollable tabs are used. They are best used for browsing on touch interfaces.
- To navigate between scrollable tabs, users swipe the set left or right. Users can also use arrow/tab to navigate through.
- It's **not recommended** to loop a tab set where it scrolls infinitely. This can trap users who are navigating linearly with a screen reader.
- To select an individual tab, users tap or press space/enter.
- Horizontal scrolling tabs meet accessibility requirements because they need to increase in width to respond to label text without affecting the layout, and horizontal scrolling is necessary to view those labels.

[▶ 观看视频：Scrollable tabs](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlap071k-GM3%20-%20Tabs%20-%20Accessibility%2002%20-%20DG%20-%20v01.mp4?alt=media)

> 图像说明：Swiping right and left scrolls through tabs when scrolling is enabled.

### Cursor

- When hovered, the hover state appears, providing a visual cue that the icon button is interactive. When clicked (in both active and inactive states), a ripple appears and the indicator shifts into position, showing the user feedback.

[▶ 观看视频：Cursor: Hover, Click](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlap1lwx-GM3%20-%20Tabs%20-%20Accessibility%2003%20-%20DG%20-%20v01.mp4?alt=media)

> 图像说明：Hover state appears when hovering over tabs, clicking on them changes the state to active.

### Keyboard & switch

- When tabbed, a focus indicator appears, providing a visual cue to the user that the destination is now selected
- When the user engages with the selected tab via **Space** or **Enter** in active states, the user is taken to a new destination
- Within the tab menu, the user is able to arrow/tab through the menu items, **Space** or **Enter** to select an item, or tab to exit the active state

[▶ 观看视频：Keyboard/Switch: Tab , Space or Enter , Arrow](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlap54g2-GM3%20-%20Tabs%20-%20Accessibility%2004%20-%20DG%20-%20v01.mp4?alt=media)

> 图像说明：Tabbing through navigation items. The focus indicator appears when an item is selected.

### Avoid applying density by default

Don't apply density to tabs by default — this lowers their targets below our best practice of 48x48 CSS pixels. Instead, give people a way to choose a higher density, like selecting a denser layout or changing the theme.

To ensure that this density setting can be easily reverted when it's active, keep all the targets to change it at minimum 48x48 CSS pixels each.

## Initial focus

On arrow/tab in a tab menu, the active indicator appears on the first interactive element, providing feedback to the user that it is selected. The user is then able to tab to additional interactive elements until all available items are complete within the tab menu.

[▶ 观看视频：Use Arrow/Tab to navigate through items](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlap7wxi-GM3%20-%20Tabs%20-%20Accessibility%2005%20-%20DG%20-%20v01.mp4?alt=media)

> 图像说明：Arrow or Tab being used to navigate through a tab menu.

[▶ 观看视频：Don't use Space/Enter for navigating tabs. Space/Enter is only used for completing actions.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlap9ese-GM3%20-%20Tabs%20-%20Accessibility%2006%20-%20DG%20-%20v01.mp4?alt=media)

> 图像说明：Space or Enter being used to navigate through a tab menu.

## Keyboard navigation

| Keys | Actions |
| --- | --- |
| Arrow | Focus lands on the next available navigation destination |
| Space or Enter | Activates the focused navigation destination |
| Arrow | Allows navigation through menu items |

## Labeling elements

When the visible UI text is ambiguous, or there is no visible UI text, accessibility labels need to be more descriptive. For example, an icon button that visually represents a video camera requires additional information in its accessibility label to clarify the icon’s intent.

![Small device screen with the tab highlighted and the label and role illustrated.](https://lh3.googleusercontent.com/909nPcdnx_TqBg070CSrqRQr8qBIygqAqIJQlJf34BR5ygQ4RaEmt9ombUaXx4G0clc4RLNfuR2V7-I_yJolU2llq4q_OdnkFjAOCQU7vQ-D3Q=s1352)

*While the icon visually represents a video camera, the accessibility label for this tab clarifies its function: Video format media content*

> 图像说明：Small device screen with the tab highlighted and the label and role illustrated.
