# Canonical layout examples

> 来源：https://m3.material.io/foundations/layout/canonical-examples ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

Canonical layout examples are designs for common screen layouts across all breakpoints

_Updated: 2026-07-17T04:57:22.302Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/foundations/layout/canonical-examples/overview -->

Canonical layout examples demonstrate how to implement the layout scaffold. They’re also available in code to provide a strong starting point for your product.

Each layout example considers common use cases and components to address expectations and user needs for how products adapt across breakpoints (previously window size classes).

![A messaging app on desktop mapping bar, rail, and pane regions.](https://lh3.googleusercontent.com/3UEFnxxHoxU8A-tTM5aJhduoy9zsqfc582NPHs1OunX4q7JhLQySZ5i-763Z6ojgstbdMbeWvuG1Bqu2g3th73Tcgwq2rr3g71TyLb3qMw8=s2048)

*A layout scaffold can include bar, rail, and pane regions*

> 图像说明：A messaging app on desktop mapping bar, rail, and pane regions.

## Availability & resources

| Type | Resource | Status |
| --- | --- | --- |
| Design | M3 Design Kit (Figma) | Available |
| Implementation | Jetpack Compose: Canonical layouts | Available |
| Implementation | Android Views (MDC-Android): Canonical layouts | Available |

## Examples

There are three canonical layout examples: feed, list-detail, and supporting pane. Each example has configurations for compact, medium, and expanded breakpoints.

Use these canonical examples as a starting point to create layouts for a product.

### Feed

Use a feed layout to arrange elements like cards in a configurable grid for a quick, convenient view of a large amount of content.

[More on feed layouts](/m3/pages/canonical-examples/feed/)

![A course list in a feed layout at a medium breakpoint. 8 cards in a single pane, with bar above and leading rail.](https://lh3.googleusercontent.com/oU3TkFqX0laT-araWM6IAh10B3lRjin15YuCpTgASakwnj1NdWMcN_z--7Db2eSqMIxXNAam4dSjbI4Sne20qkRurSaZLQf9mZiLoZ8kRXsNkA=s2048)

> 图像说明：A course list in a feed layout at a medium breakpoint. 8 cards in a single pane, with bar above and leading rail.

### List-detail

Use a list-detail layout to display explorable lists of items alongside each item’s details. This layout divides the window into two side-by-side panes.

[More on list-detail layouts](/m3/pages/canonical-examples/list-detail/)

![List-detail layout of a messaging app. Pane 1 lists all conversations. Pane 2 shows the selected message.](https://lh3.googleusercontent.com/uMv--tSCFpp_OXPZfYvsGX6U31_vek5cOh9iz3eOHOc2uQxjuVxY-Xezt0k7gN4etmM7XfrzL2WVgx-PT6VDHJPC-npXvQU1ZWAwbZMy_lqD=s2048)

> 图像说明：List-detail layout of a messaging app. Pane 1 lists all conversations. Pane 2 shows the selected message.

### Supporting pane

Use a supporting pane layout to organize content into primary and secondary sections:

- Primary display area: Contains the main content and occupies the majority of the window (typically about two-thirds)
- Secondary display area: Presents supporting content in a panel that takes up the remainder of the space

[More on supporting pane layouts](/m3/pages/canonical-examples/supporting-pane/)

![Supporting pane layout. The primary pane shows course details. The secondary pane lists “Lessons in this course”.](https://lh3.googleusercontent.com/lGdbS7nugtQLTMThFJJf2qTZN-uR-VklLTDc4Semazyo71Iztp7C8P29oWxGE1yejH06UqCxhYY5lNtEGKV47AovY8DiZmk--u0dnQCl2TE_=s2048)

> 图像说明：Supporting pane layout. The primary pane shows course details. The secondary pane lists “Lessons in this course”.

## Advanced custom layouts

To create a custom layout, build on top of canonical layouts or layer scaffold elements.

### Layering

Use the [levitate](/m3/pages/scaffold/panes#96bf71b8-04b8-4fff-97c7-9bc782fbf401) adaptive strategy to create a layered layout. Layering panes above other content can create a focused, task-oriented experience such as:

- Reviewing a shopping basket
- Responding to comments
- Creating a calendar event

![Custom layout. A shopping basket floats above a clothing product page.](https://lh3.googleusercontent.com/8Leh5xMcjxuEjht8FB9oqGoxJ0LQOAGW-zDNqzP-oXz2pJ_VKSqCNQjOmwmxzaw24z9pGuikDcqlfrpjt-AbSSUTSxHyQUTV5T1V58aYjv8Q=s2048)

*Layering panes helps people focus on a specific task*

> 图像说明：Custom layout. A shopping basket floats above a clothing product page.

## Feed

<!-- canonical tab URL: https://m3.material.io/foundations/layout/canonical-examples/feed -->

A feed layout uses a grid composition to enable quick content browsing and discovery. Key use cases include news, photos, and social media.

![Education app using a feed layout.](https://lh3.googleusercontent.com/dBrOwKqyd3FuQSSfoeMP0OFYYhBm2d0HcBUj8Q9cgcAqyzky9iL8ad8XpiJBiQmr_hl0AJyLwtK8dqehEkRYyCsMKNpU6JaeafeseOl-juuU=s2028)

*Feed layouts help people quickly browse and discover content*

> 图像说明：Education app using a feed layout.

## Usage

Use a feed layout to show different pieces of content through cards and lists.
Feeds support displays of almost any size as grids can adapt from single to multi-column.

![An education app has 2 columns on mobile, and 4 columns on a tablet.](https://lh3.googleusercontent.com/Rx0j_QQew4DodUlDNTaLyXCMGA2sS7Op3p5aC_UN7qsYEH2iO8se0j17CfpBe2QnoTsDUlLLy7yAHGHACuSby_kuFX5aAJqBlkZTrXNwSJwO=s2704)

*Feed layouts can adapt the number of columns across breakpoints*

> 图像说明：An education app has 2 columns on mobile, and 4 columns on a tablet.

## Dividing space

A feed composition is flexible enough to allow for content with varying proportions and sizing.

![Feed layout in a medium window with 2 panes. 1 pane has 2 columns of small cards and the other has 1 large card.](https://lh3.googleusercontent.com/bA2ezxm4sPksSXYpzDRW9HTI0vlMpEPcPNb2AY9i7Be81xaGFBupp7VsqKUuPcw2KtINoVXpvSzLoK6UBYj8OczveCm9voXV3ukssp-nPwg=s2704)

*Feeds can organize content of different sizes, like using small and large cards*

> 图像说明：Feed layout in a medium window with 2 panes. 1 pane has 2 columns of small cards and the other has 1 large card.

Use size and position to establish relationships among content elements.

Feed items should reflow when the amount of available space changes like:

- Rotating or unfolding a device
- Entering multi-window mode

The order of items is determined by their position.

[More on adaptive design for cards](/m3/pages/cards/guidelines#99e8d17d-5bde-4bb9-8784-0ca403325b10)

![Lead article image is prominent in a 2-pane news feed.](https://lh3.googleusercontent.com/LuweNgs1EN5qLi-Ny9roeU11z3X5_EpqsMrd_MTHgg-yQRf-I1kIOvzBU1ySdcImRb4yGi4ULnOkkkjfgT6EWKiVamG2TG4TAvMh78HJmg1aMQ=s2704)

*Feed items can change size to group content*

> 图像说明：Lead article image is prominent in a 2-pane news feed.

## Across breakpoints

### Compact

A feed layout should stack vertically, like a list of cards with individual items filling the width of the pane.

![Cards in 2 feed layouts, compact and expanded.](https://lh3.googleusercontent.com/5NT1VqE2X_l7n7LeEPOaICTf0gXf-mW_yos06yE1-nNnlEIAZH_rAgQiVdECdW33ksVj9b2pSwu4eFqZgJG18H8UJdHDDXtoDxs38u67lQru=s2704)

*In compact windows, the cards in a feed stack vertically, filling the full width: Compact breakpoint Expanded breakpoint*

> 图像说明：Cards in 2 feed layouts, compact and expanded.

### Medium

A feed layout can support components with different widths and be split across multiple columns.

![In a medium window, 4 equal-width columns of cards in a feed layout.](https://lh3.googleusercontent.com/2W9qh_KWzJflVRRI_obhQCmOiWxYBYlNHHs31NZO40BD2Py1CQt_OUPXuPDjjxzTj0q6prXWEOTe55dj0WgExh6tSzE8dY5MauYOqULdPHtRmw=s2704)

*Feed layouts can add columns in a medium window*

> 图像说明：In a medium window, 4 equal-width columns of cards in a feed layout.

### Expanded, large, & extra-large

A feed layout can support components with different widths and be split across multiple columns. The number of columns should usually increase at expanded breakpoints.

![Expanded window has wider columns than a compact window.](https://lh3.googleusercontent.com/GNWB7Zcv572no9Gk64fwNqWARtzxyPSzR0L_aYaLTkJgs-xl9tz6HsslbHZxN6ilmXh-tU1bNHMn3VKFhrZV1deiuXXiMu7IqHMtFCNjmY8=s0)

*Column width can increase at larger breakpoints*

> 图像说明：Expanded window has wider columns than a compact window.

## List-detail

<!-- canonical tab URL: https://m3.material.io/foundations/layout/canonical-examples/list-detail -->

Many layouts can be split into a list view and a detail view.

Key use cases for this layout include parent-child pairings of information like:

- Text message + conversation
- File browser + open folder
- Musical artist + album detail
- Settings + category detail
- Email inbox + selected email

![An email app in a list-detail layout at a medium breakpoint.](https://lh3.googleusercontent.com/XIXfyGNvsWmNqNDUU85rDPCXbXYG7JCoeFumgwNWNe-bEttLXsHrkiBiqbqSdhEJn4vHkydgBJpAeUDOZ-_1J5Ap8HC_WyCiq3vRUuZc9XBOmw=s1352)

*List Detail*

> 图像说明：An email app in a list-detail layout at a medium breakpoint.

## Usage

Use the list-detail layout for quickly accessing details of an item from a long list of content.

Examples include:

- Showing a series of conversations and a text message
- Browsing files and seeing their details
- Browsing multiple albums and seeing individual track information

![Several stacked cards make up the list area on the left pane, while the detail area is a single section on the right pane.](https://lh3.googleusercontent.com/iW574i2xoyS1QIMhST6UCB7xanUFiZjBh1LDkXXjUaVYGslaQd7ill7zRM7yeCZvxpy76DY9Y7-_uep_7n8qle9brpr0u_AIQ79L6LAu4IE=s2704)

*Simplified diagram of: List area Detail area*

> 图像说明：Several stacked cards make up the list area on the left pane, while the detail area is a single section on the right pane.

### Dividing space

![Compact windows have 1 pane, while medium and expanded windows can have 2 panes for list-detailed views.](https://lh3.googleusercontent.com/7j-cHqwTNx-6LJRF6Y8IMs5RR9pZSd2XnOklBVGOY-ZAzOJv8hNrZT2j781ELmCb_I_n8DsiwKCKswj9NPI6WCHPv1QeGb1cP_32SK1AGyCH=s0)

*The most basic list-detail views for compact, medium, and expanded layouts*

> 图像说明：Compact windows have 1 pane, while medium and expanded windows can have 2 panes for list-detailed views.

A list-detail layout uses two panes. Depending on the breakpoint, the two panes may appear together in the same layout or across separate layouts.

List-detail layouts use the same pane guidance as all single and two-pane layouts, including special behavior for foldables.

| Breakpoint (dp) | Visible panes |
| --- | --- |
| Compact (0-599) | 1 pane |
| Medium (600-839) | 1 (recommended) or 2 panes |
| Expanded (840+) | 2 panes |
| Large (1200-1599) | 2 panes |
| Extra-large (1600+) | 2 panes |

## Across breakpoints

### Compact

- Use a single-pane layout
- Only one view is visible at a time, either list or detail

![Single-pane layout on 3 devices at compact breakpoints.](https://lh3.googleusercontent.com/_vaUjE2Qjfjo6bfaK7KAzO8DJ7U3XfIXTfRUS3qVxUqKXThgrOSwEVJGcZ2jfPJq0tO8QnTwf5tQXW0p2UcH1iQafD5Fo8pvOwzyCHRawLB5=s2704)

*Phone in portrait orientation Closed foldable Tablet in split-screen mode*

> 图像说明：Single-pane layout on 3 devices at compact breakpoints.

### Medium

- Use a single-pane layout for information-dense content or deep focus

![Single-pane layout on a foldable open flat and a tablet in portrait orientation.](https://lh3.googleusercontent.com/fHslRyi8fRj2hrhwKUdIx7Qwu89JMjJSChVr4DdrMa6gZ2K5jm3YvZm0nrqgk_njZZYD1qEuCOmEvZwoHTKZ64sMu-oDNaSyxNdVem8zpmZ8tA=s2704)

*Foldable open flat Tablet in portrait orientation*

> 图像说明：Single-pane layout on a foldable open flat and a tablet in portrait orientation.

- Use a two-pane layout to browse collections and switch between items quickly
- To maximize horizontal space for two-pane layouts, use a bottom navigation bar or modal navigation rail

![2-pane layout on a foldable open flat and a tablet in portrait orientation.](https://lh3.googleusercontent.com/Ugtr5cKbjw8uTQziaG00kKtcG0Rg62-ddFsaB9tgEz3eIJb_dGRctVwiNVXdz1hgwAJUrahQUdN1wMvHeaE7_WXJFSoT2q0rdBDYGXRW3rnI=s2704)

*Foldable open flat Tablet in portrait orientation*

> 图像说明：2-pane layout on a foldable open flat and a tablet in portrait orientation.

### Expanded, large, & extra-large

- Use a two-pane layout

![2-pane layout on a phone and tablet, both in landscape orientation.](https://lh3.googleusercontent.com/Dh12cLPRB7ZbH4p-ANkveJb_bmT12jkIMvjWzsj4GDCfgSAyqPjEC1NnB0Fvwx74uEOeKlEnb-11kaZqDCUcZhk6yETjjk0NfI5KX3UIDqvWHw=s0)

*Phone in landscape orientation Tablet in landscape orientation*

> 图像说明：2-pane layout on a phone and tablet, both in landscape orientation.

## Behavior

### Single vs two-pane

- Back button: Appears in detail view only for single-pane layouts
- Selected state: Appears only in list view for two-pane layouts
- Visual focus: Use [explicit and implicit grouping](/m3/pages/grids-spacing/spacing#e7e6d1ac-031a-4757-afcf-b223f23654ea) to direct focus in two-pane layouts

![A 2-pane layout shows a selected list item. A single-pane layout uses a Back button to return to the list.](https://lh3.googleusercontent.com/sms6T-8lw8DBGqgFubVekZAjg1GhNQu8L-015DoogtUWRRiQc8deRCY2uS900nDo6ZAGKLiaAbHqL5_mFoAufkP8PovcUDe5fF8S4N5RuNeT=s2704)

*Use a selection state in two-pane layouts only Use a back button in single-pane layouts only*

> 图像说明：A 2-pane layout shows a selected list item. A single-pane layout uses a Back button to return to the list.

### Transitioning between layouts

The amount of available space is dynamic and changes based on how someone uses a device, such as rotating or unfolding it, or entering multi-window mode.

[▶ 观看视频：A two-pane layout adapts to a single-pane layout when a device rotates from an expanded to medium breakpoint](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmp53duna-lxygxf8i-Canonical_List-Detail_1.mp4?alt=media)

> 图像说明：Device rotating from landscape to portrait mode, reducing layout panes from 2 to 1.

#### No selected list item

A single-pane layout shows a list view, while a two-pane layout shows placeholder content in the detail pane.

In some cases, such as multi-select, the most recently used pane should stay visible when switching to single-pane layout.

[▶ 观看视频：If no item is selected when a foldable opens, the detail pane displays an empty state](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flxyh497r-Canonical_List-Detail_2.mp4?alt=media)

> 图像说明：No item selected on a folded device. When unfolded, the detail pane is empty.

#### Selected list item

When switching from a single- to two-pane layout, both panes should be shown and the selected item’s details are visible.

When going from a two- to single-pane layout, the view depends on the product:

- The detail pane should typically show in a single-pane layout, and an app bar appears
- If the product supports selection without deep navigation, like multi-select, the list view can show with the item selected
- Consistency is key: If a layout showed the list view previously, it should return to that view when returning to a single pane

[▶ 观看视频：If an item is selected when a foldable opens, the detail pane shows that item](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmp54burn-lxyh80t8-Canonical_List-Detail_3.mp4?alt=media)

> 图像说明：Item selected on a folded device. When unfolded, the detail view shows the item.

[▶ 观看视频：When a foldable closes with an item selected, the single pane shows the detail view](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flxyhcqmk-Canonical_List-Detail_4.mp4?alt=media)

> 图像说明：Item selected on an unfolded device. When folded, only the detail view shows.

#### Persistent states

In most cases, a state should be saved when navigating between detail views. This includes read and unread content.

[▶ 观看视频：Detail views should retain their scroll position when navigating to other items](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmp54fy4m-lxyhgczm-Canonical_List-Detail_5.mp4?alt=media)

> 图像说明：Scroll position is kept after folding or unfolding the device.

## Supporting pane

<!-- canonical tab URL: https://m3.material.io/foundations/layout/canonical-examples/supporting-pane -->

The supporting pane layout organizes content into primary and secondary areas.

The primary area contains the main content and occupies the majority of the space. The secondary area contains supporting content.

Key use cases for supporting pane layouts include:

- Productivity
- Document editing and commenting
- Content and media browsing

![A video app has the main content in the primary area and “up next” content is listed in the secondary area.](https://lh3.googleusercontent.com/YOv1GNJIu09dZs9CFvVEb1SSIRSos76MoTIZVVs6psAauZeM9XTcXzigCwRL1D26BQdLygNCwB2DgO1B_rzUmHbyuTab_SjyexU_C_ylIbM=s2704)

*Supporting pane layouts organize content into primary and secondary areas*

> 图像说明：A video app has the main content in the primary area and “up next” content is listed in the secondary area.

## Usage

Use the supporting pane layout when the secondary content is only meaningful in relation to the primary content.

For content with a parent-child relationship, use a [list-detail layout](/m3/pages/canonical-layouts/list-detail/) instead.

![The supporting pane has vertically stacked cards.](https://lh3.googleusercontent.com/PsIt92pZ66HV_KDtdUhfbTIT735908gGunmRT2kn1TL6450k5VkzdnCH2830cD0FcKSTLenFn4iAjohDQ2CyPWib1b9QAsbe28bkq_ikJrRs=s2704)

*Supporting panes provide contextual info for the primary area*

> 图像说明：The supporting pane has vertically stacked cards.

## Dividing space

The window is divided between a focus pane and a supporting pane.

Depending on the breakpoint, the supporting pane may appear below or beside the focus pane.

![The cards of a supporting pane scroll horizontally across the bottom of the screen.](https://lh3.googleusercontent.com/xaitqC50dzVY3_Luur_-ecXAwOoinD5tq_eFtxVgwTDpjcU5TDAif1NIoRgVvy64xmTFkQZ4FK1VyEoYKh-mNqHfcSVuwJPbn1oxDruYmwbn=s2704)

*Supporting panes can appear beside or below the primary area*

> 图像说明：The cards of a supporting pane scroll horizontally across the bottom of the screen.

| Supporting pane placement | Pane width | Breakpoint |
| --- | --- | --- |
| Below | Flexible | Compact or Medium |
| Leading or trailing | Fixed (360 dp) | Expanded |

## Across breakpoints

### Compact

The supporting pane should appear below the focus pane. 
A bottom sheet can be useful for keeping focus on the primary pane while providing access to supporting information.

![2 layouts showing bottom sheets at a compact breakpoint.](https://lh3.googleusercontent.com/1nuYwyhBUWYyF2pFYIwL3YVzUk9MPVto47nxoQHa2x_j0FN4WyOvTRXMeXbRcxt2OmK780X1Rhmq2WZyX9G7QWZHk_LkQhwPPLmY8Zcs_-Ga=s1352)

*Bottom sheets can provide supporting information in compact windows*

> 图像说明：2 layouts showing bottom sheets at a compact breakpoint.

### Medium

The supporting pane should appear below the focus pane.

![3 cards in a supporting pane are horizontal across the bottom of a tablet.](https://lh3.googleusercontent.com/_XqC8P-tXYkZkn660u6K_cVvsdMvv3qJzFYQ5O-mXmCsAYd90qW9tL0bue9rqOwVaXSs1Wq2pNiuck0mfEJDv39UCKgN0gscM-PF72Lo4zTpZA=s2704)

*Supporting panes appear below the focus pane in medium windows*

> 图像说明：3 cards in a supporting pane are horizontal across the bottom of a tablet.

### Expanded

The supporting pane should appear on the leading or trailing side of the focus pane.

![The supporting pane is to the right of the primary focus pane on 2 screens.](https://lh3.googleusercontent.com/OPQreifRtRMMromFzmXx7Nz94RyEwFIr5lnPFrOaX0qvax4CFHh-RdwoKc00J1geqbphNeRcJq1Hg0SmeeuCx7oXqjfmmNVWvtysAMpCNaoFRg=s2048)

*Supporting panes appear beside the focus pane in expanded windows*

> 图像说明：The supporting pane is to the right of the primary focus pane on 2 screens.
