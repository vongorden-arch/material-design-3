# Navigation drawer

> 来源：https://m3.material.io/components/navigation-drawer ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-07-30T07:35:20.442Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/navigation-drawer/overview -->

> Note: star Note: The navigation drawer is no longer recommended in the Material 3 Expressive update. For those who have updated, use an expanded navigation rail , which has mostly the same functionality of the navigation drawer and adapts better across breakpoints.

- Use standard navigation drawers in expanded, large, and extra-large breakpoints
- Use modal navigation drawers in compact and medium breakpoints
- Can be open or closed by default
- Two variants: standard and modal
- Put the most frequent destinations at the top and group related destinations together

![2 variants of navigation drawers: standard and modal.](https://lh3.googleusercontent.com/FqhZaP5J3t-9m3GrtJCKMtL4CMIJcs0ciMVyUrpneQ-g-LMsWSaNe-NyuGWfZrd573CfZXQWjiIdap_zZS8E0ZXv3VzJT-8QPzuieJ6wLeoS=s2048)

*Standard navigation drawer Modal navigation drawer*

> 图像说明：2 variants of navigation drawers: standard and modal.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Android / MDC | Android Views (MDC-Android) | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/NavigationDrawer.md) |
| LIT_IMPLEMENTATION | Web | Unavailable | — |
| Jetpack Compose | Jetpack Compose | Available | [打开](https://developer.android.com/develop/ui/compose/components/drawer) |
| Flutter | Flutter | Available | [打开](https://api.flutter.dev/flutter/material/NavigationDrawer-class.html) |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |

## M3 Expressive update

**May 2025**

The navigation drawer is no longer recommended. Use the expanded navigation rail instead. [More on M3 Expressive](https://m3.material.io/blog/building-with-m3-expressive)

## Differences from M2

- Color: New color mappings and compatibility with dynamic color
- Variants: Distinguishes two separate variants of navigation drawer: Standard and modal
- Shape: Rounded corners at the ending edge of the drawer
- States: Updated color and shape for indicating selected state

![M2 navigation drawer with 4 destinations in a mail app. The active destination “Inbox” is rectangular.](https://lh3.googleusercontent.com/PHEpSLYpOGPsAu3gRL3tACMgIEjy-2ANfs-iD3EBqIc4iBTvpDiqGC50UvHG2ywfoLcuE4ryOIOTaPwBXO-l83HBvHzqboj34BWjIH3q9TY6=s1004)

*M2: Navigation drawer had square corners and a rectangular shape indicating the active destination*

> 图像说明：M2 navigation drawer with 4 destinations in a mail app. The active destination “Inbox” is rectangular.

![M3 navigation drawer with 4 destinations in a mail app. The active destination “Inbox” has rounded corners.](https://lh3.googleusercontent.com/YKcKXswcqrdPWIpCQMupvVPyljOmMzkbCeH1Gt-3jXZQoU7IT0E0qCMIQ3UtkNp0VzlTJX4jZMOxMhgRD6nGiy469leu5vFQKIQpg8aemTIn=s1004)

*M3: Navigation drawer has rounded corners, new color mappings, and an updated style for indicating the active destination*

> 图像说明：M3 navigation drawer with 4 destinations in a mail app. The active destination “Inbox” has rounded corners.

## Specs

<!-- canonical tab URL: https://m3.material.io/components/navigation-drawer/specs -->

> Note: star Note: The navigation drawer is no longer recommended in the Material 3 Expressive update. For those who have updated, use an expanded navigation rail , which has mostly the same functionality of the navigation drawer and adapts better across breakpoints.

![Navigation drawer diagram numbering 7 elements](https://lh3.googleusercontent.com/wzWoGqZcYHmlxmZaJ6h1mIIrnKAN6-ORvn-bAgZGnzVfSFw35XvFKnVMZ6aKAqVtw5sMblQfd0dN7cb5sOnknAbXZ47WMZnh8unDUHPqQQ6DfQ=s2048)

*Container Headline Label text Active indicator Badge label text Scrim Icon*

> 图像说明：Navigation drawer diagram numbering 7 elements

## Tokens & specs

The navigation drawer has one token set. [Learn about design tokens](/m3/pages/design-tokens/overview/)

_Interactive component token table (component tokens) archived as `raw/source/dsdb/TOKEN_TABLE.376969f91547be8e.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview)

![Navigation drawer diagram numbering 9 color roles.](https://lh3.googleusercontent.com/EFOoVjwBffIgl-Gs07m2W5WiNu8brQ2paefKx_U_eQexLGySjgLV_C9FYD7wkTs0o7j3_RvrcTcqh6oUAKyyrkRsYKsU3A6n-KFtlCBp1sKv=s1352)

*Navigation drawer color roles used for light and dark schemes: Surface container low On surface variant On secondary container On secondary container Secondary container On secondary container On surface variant On surface variant Scrim*

> 图像说明：Navigation drawer diagram numbering 9 color roles.

For divider color roles, go to [divider specs](/m3/pages/divider/specs).

## States

States are visual representations used to communicate the status of a component or interactive element. [Learn more about interaction states](/m3/pages/interaction-states/overview)

![4 navigation drawers illustrating enabled, hovered, focused, and pressed states.](https://lh3.googleusercontent.com/xCUslUMH4a9wLA0cXIbv622e8KMYHe0R5TPMmzjG0lFKP2hX6vjQcnKVFwxI9HIdk1z3y6BR65wFxvpsx4LcCDTCkHk0J52aaChbC8h3YEZy=s2048)

*Navigation drawer states: Enabled Hovered Focused Pressed*

> 图像说明：4 navigation drawers illustrating enabled, hovered, focused, and pressed states.

[State specs are in the tokens module above](/m3/pages/navigation-drawer/specs#6207b00f-a259-41d2-8146-b6efc6380976)

## Measurements

### Standard navigation drawer

![Standard navigation drawer with measurements shown for various elements.](https://lh3.googleusercontent.com/bHQAcDd4Vluh3tirhRwnej1hWyUij6O-bjAclp-H5fmSqLHDanyQZsk-RQCLJtCnVYQhYeN1DM4GQG4I2F_Lbk401GH877nVSeKUr3wvgiAv_w=s1004)

*Element size measurements*

> 图像说明：Standard navigation drawer with measurements shown for various elements.

![Standard navigation drawer with measurements shown for padding and margins.](https://lh3.googleusercontent.com/0b273CFdNyDt3yEDRLSSICnKHb8rktNAiXmruD2EO82_S9iBxGsq08CPpYTupKoj0SRnuaNR0fo8dICOcrrev88RLidMbVhYvVgiudX80RJ4=s1004)

*Padding and margins*

> 图像说明：Standard navigation drawer with measurements shown for padding and margins.

| Attribute | Value |
| --- | --- |
| Container height | 100% |
| Container width | 360dp |
| Container shape | 0,16,16,0dp corner radii |
| Icon size | 24dp |
| Active indicator height | 56dp |
| Active indicator shape | 28dp |
| Active indicator width | 336dp |
| Horizontal label alignment | Start-aligned |
| Left padding | 28dp |
| Right padding | 28dp |
| Active indicator padding | 12dp |
| Padding between elements | 0dp |

### Modal navigation drawer

![Modal navigation drawer with measurements shown for various elements.](https://lh3.googleusercontent.com/invVA4iDTyiHnbFHAMhycwQRAZds3tEMmOOPGaiv1HnriGnDeAV4MSXpQ9gOcnALm0eQcxgml_hzP-tTo1gWH4DQMu-ZM0iPuy1OgHvjULc_=s1004)

*Element size measurements*

> 图像说明：Modal navigation drawer with measurements shown for various elements.

![Modal navigation drawer with measurements shown for padding and margins.](https://lh3.googleusercontent.com/2T9NqmBF4mES5SgaRMeuXBm0CXnjDhysHSNKT1lr_iIEUZKCbKtRtIXvzyFbVR8RnSZ17O4sK483ySXplBOwNiw0N_DoqjM0npsQ6uA6c9nnYA=s1004)

*Padding and margins*

> 图像说明：Modal navigation drawer with measurements shown for padding and margins.

| Attribute | Value |
| --- | --- |
| Container height | 100% |
| Container width | 360dp |
| Icon size | 24dp |
| Active indicator height | 56dp |
| Active indicator shape | 28dp |
| Active indicator width | 336dp |
| Horizontal label alignment | Start-aligned |
| Left padding | 28dp |
| Right padding | 28dp |
| Active indicator padding | 12dp |
| Padding between elements | 0dp |

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/navigation-drawer/guidelines -->

> Note: star Note: The navigation drawer is no longer recommended in the Material 3 Expressive update. For those who have updated, use an expanded navigation rail , which has mostly the same functionality of the navigation drawer and adapts better across breakpoints.

![Navigation drawer with 4 primary destinations](https://lh3.googleusercontent.com/cOZZIrSNmtXcXB5i2-kFNcU3QxGXC6SQ3eMzw8ruKVQ1X7y67KhX7fcwTIMkgcUIuMW0hQUMzNvFhdz-NoZ8GL5qJIwe9tQtf0MBdk8r0Gw=s2048)

> 图像说明：Navigation drawer with 4 primary destinations

## Usage

Navigation drawers provide access to destinations and app functionality, such as switching accounts. They can either be permanently on-screen or opened and closed by a navigation menu icon. One navigation destination is always active.

Navigation drawers are recommended for:

- Apps with 5 or more top-level destinations
- Apps with 2 or more levels of navigation hierarchy
- Quick navigation between unrelated destinations
- Replacing the navigation rail or navigation bar on large screens

![Navigation drawer with multiple destinations in a mail app.](https://lh3.googleusercontent.com/GVhVqKYFI-y1uRJWUPup6FB2VOXm2Fih8_EQ9O4i7znsEnUb4qG1MJhrOYPD-uhGUm5-0lQ4xIzdsV4jOIB4r4FpH6x3Se5lmE2S797XKJI=s1352)

*Use a navigation drawer for 5 or more primary destinations, or more than 1 level of navigation hierarchy*

> 图像说明：Navigation drawer with multiple destinations in a mail app.

Avoid using a navigation drawer with other primary navigation components, such as a navigation bar.

Instead, choose a single navigation component based on product requirements and breakpoints:

- Navigation bars for compact breakpoints
- Navigation rails for medium and expanded breakpoints
- Standard navigation drawers for expanded, large and extra-large breakpoints

![Standard navigation drawer and navigation bar used together.](https://lh3.googleusercontent.com/3bP5X1fNN4Tuj8J3b88RoEjG5mUHLa7BpvU0P1p4FHGLcAix7BzDX61fV62G9SQVeyhlceK41OaVIT7gPaszUz2exyCJR6F185JjnNIswFXN=s1352)

*Avoid using two navigation components on the same screen*

> 图像说明：Standard navigation drawer and navigation bar used together.

There are two variants of navigation drawers:

1. Standard navigation drawer
2. Modal navigation drawer

![Standard navigation drawer with destinations in mail app.](https://lh3.googleusercontent.com/-RBNEfj9vy9EBKCE-ZZNlXLxeSM7RkHE55Qf9fQKzCxft0E0qCmm2uXzWI6nnXlFJArqNI7CYb4NxcgmC6GK289iGR-NNyLK0Uyhrk9vu--C=s656)

*Standard navigation drawer*

> 图像说明：Standard navigation drawer with destinations in mail app.

![Modal navigation drawer with destinations and scrim.](https://lh3.googleusercontent.com/x1wDS-iVYMOn7KD0gqc2TzeHcl47OfD_loEzD4nxJdGNJsf3Ul58G8aEKoQw6KpwQZUKymXduFpSacx4qHQoInArIztDPcpzPtWB6O7jsuZA=s656)

*Modal navigation drawer*

> 图像说明：Modal navigation drawer with destinations and scrim.

### Standard navigation drawer

Standard navigation drawers provide access to drawer destinations and app content for layouts in expanded, large, and extra-large breakpoints.

Standard drawers can be permanently visible (best for frequently switching destinations) or opened and closed by tapping a menu icon (best for focusing more on screen content).

In medium and compact breakpoints, use modal drawers instead.

![Standard navigation drawer in a mail app with active destination “Inbox” next to app content.](https://lh3.googleusercontent.com/tkIiFiLk1YEKhMo1uiTyaqL_ThjiLGHvtb9r9FNfHkp5B-pandhjfN7KTEkvFQnN_ijGvInbaUf9gMLOIZY6-RSMakkf1qCglA7DwcgS-0In=s1352)

*Standard navigation drawer providing access to drawer destinations next to app content*

> 图像说明：Standard navigation drawer in a mail app with active destination “Inbox” next to app content.

### Modal navigation drawer

Modal navigation drawers use a scrim to block interaction with the rest of an app’s content, and don’t affect the screen’s layout grid.

Modal navigation drawers can be used in any breakpoint, but are primarily used in compact and medium sizes where space is limited or prioritized for app content.

They can be swapped with standard drawers on expanded, large, and extra-large breakpoints.

![Modal navigation drawer with 1 active destination and scrim.](https://lh3.googleusercontent.com/lPOeeApBrN2HLrs8lqumEBFSFbrfmN-hdONt5OLNGVP6SYL1FFEkMNyJuTGolQ2rfO1SYyh7zJ4JBPB7YSbVLl0ZG2bWnRHHHMwjt7ILmsw=s1352)

*Modal navigation drawer using a scrim to block interaction with the rest of an app’s content*

> 图像说明：Modal navigation drawer with 1 active destination and scrim.

Modal navigation drawers are always opened by an action outside of the drawer, such as clicking a navigation menu icon in a navigation rail.

Modal drawers can be dismissed by:

- Selecting a drawer item
- Tapping the scrim
- Swiping toward the drawer’s anchoring edge (for example, swiping right-to-left for a left-aligned navigation drawer)

![Diagram noting a navigation menu icon in a navigation rail.](https://lh3.googleusercontent.com/LeJmJYtnporgBeUwry9OJKgR0UcvBjCt17F9YS5es7gB3iO9I5edfb2g3Jueig3jqPMCWjeHzzG_dBizs0y7RbhdDSR5kz9vkEZk_TybmqDK=s1352)

*A modal drawer opened by an action such as clicking a navigation menu icon (1)*

> 图像说明：Diagram noting a navigation menu icon in a navigation rail.

Modal drawers can be dismissed by tapping the scrim or swiping the drawer toward its anchoring screen edge.

![2 modal navigations illustrating tapping the scrim or swiping to dismiss a modal drawer](https://lh3.googleusercontent.com/KCAajnXPJjc24qK8nyMpkL3Ds2WQqnUA2QEdyFoUmAL2GbKjgSg4rt5DPdpdt6Y46-G9ooZYneiSc3eBFPdAwaO9gsa2F6TlVSGj4v_mKag=s1352)

*1. Dismiss by tapping the scrim 2. Dismiss by swiping the drawer*

> 图像说明：2 modal navigations illustrating tapping the scrim or swiping to dismiss a modal drawer

## Anatomy

Navigation drawers are essentially a list contained within a side sheet. They can also include headers, subheads, and dividers to organize longer lists.

![Navigation drawer diagram numbering 8 elements.](https://lh3.googleusercontent.com/lb46E6y3FVzL-j-TW7--HjO-aZ-X9LCzOSJSjc-RHmd0B-xyR_Hqi6JsS3TlqsAGpuIndsFcq2pMqNr6iEKxGUQS0nMk4y0UieMSD0_JFiU5=s2048)

*Navigation drawers can include headers, subheads, and dividers to organize longer lists Active Indicator Icon Label Badge label Sheet Divider Section label (optional) Scrim*

> 图像说明：Navigation drawer diagram numbering 8 elements.

### Sheet

A sheet holds all navigation drawer elements. Side sheets are used as the container for standard and modal navigation drawers.

Navigation drawers that open from the side are always placed on the start edge of the screen, on the left for left-to-right (LTR) languages, and on the right for right-to-left (RTL) languages.

![Modal navigation drawer opening from left side of screen.](https://lh3.googleusercontent.com/dtQ-9BvE-5HHuVEJXAkMJEQmy9F-oJ6Hiag19IWXKoNMZ1V6Nkk5nI2l75DqgfeB2chsXa5N1yLg3wz_--8VIIsp6JoH62u2BipKcu_F5ruzdg=s1352)

*A navigation drawer opens from the left side of the screen for left-to-right languages*

> 图像说明：Modal navigation drawer opening from left side of screen.

### Divider (optional)

Dividers can be used to separate groups of destinations within the navigation drawer.

![Navigation drawer using horizontal dividers to separate a group of destinations](https://lh3.googleusercontent.com/y_8IxqUQ04ba_J5iCG-8WwibMWXJuEOIJsVX3U_pSkmTUSBijZncBVJYJQmPCw1Z3-twbHyvELHHGLTnOr2R8qYlL60ageZW8zGL3AnUFGC-=s656)

*Use full-width dividers (1) to separate groups of destinations*

> 图像说明：Navigation drawer using horizontal dividers to separate a group of destinations

![Navigation drawer using horizontal dividers to separate individual destinations](https://lh3.googleusercontent.com/jWgk5FJjS-fjKPOa9PSTBJfUIX-ike0aAFm6frqMHUO0e1rIBJkXuB4qTwkeWFZNzv9yke5i1V6UGkwv-n7jeUoY8-wIpRMGIck5BcYA9KQ=s656)

*Don’t use dividers to separate individual destinations*

> 图像说明：Navigation drawer using horizontal dividers to separate individual destinations

### Active indicator

The active indicator is a background shape communicating which destination of the navigation drawer is currently being displayed.

![Navigation drawer diagram numbering 1 element.](https://lh3.googleusercontent.com/8hbkStaph8SdgTtjP7Uy0DrlR8YAHb9m-PBd4G24Fsn2LbVFR0mt27tB81q6xzI7PegLfd3hfAXlME4bsgqpPlUFq0grcs6Y5uwsLznd3Qdf=s1352)

*The active indicator (1) is a background shape communicating which destination of the navigation drawer is currently being displayed*

> 图像说明：Navigation drawer diagram numbering 1 element.

### Label text and icons

Destinations in a navigation drawer take the form of actionable list items. Each item describes its destination using label text and an optional icon.

![Navigation drawer diagram numbering 2 elements.](https://lh3.googleusercontent.com/iJEJ0tftGcl1xIDn7lVbjg3BHkuGjqWuXWTr9Ft6Cph9bEIQSug_erOdOMO6uZhnKY0t50VxUgHjDzTRa2Cj29aa3vs8FVHJPsJCpHFMvS9L=s1352)

*Actionable list items in a navigation drawer describe each destination using (1) an optional icon and (2) required label text*

> 图像说明：Navigation drawer diagram numbering 2 elements.

Label text should be clear and short enough that it isn’t cut off by the sheet.

![Navigation drawer using only label text for 4 destinations. Label text “Inbox” in active destination.](https://lh3.googleusercontent.com/cFhBUcz9AXjgmqJpjJZLi2AGO77_GmHyLAZzvwS3wMHRmnojJl6i8UbeE7jnjbH7Kg1ANjQMbhGLt2FYjT5L9que_rXbRpL88qKr2LkfinQ=s1352)

*Navigation drawers can use text labels without icons*

> 图像说明：Navigation drawer using only label text for 4 destinations. Label text “Inbox” in active destination.

![Navigation drawer with 1 truncated text label.](https://lh3.googleusercontent.com/jlMfslqzQI4AQdv-WVxLTwKm-zPBTQzd4czr-qV6sPdkJdxkRXjP5M5vWnokEMfzgLXD-JXida84ft8KAVJ9nmLcPke4Bm3o2faawB1A-R3Z=s656)

*Keep text labels concise, but truncate them if they extend beyond the container width*

> 图像说明：Navigation drawer with 1 truncated text label.

![Navigation drawer with 1 text label with wrapped label text.](https://lh3.googleusercontent.com/ygDh0MEGm-Wj_APFKaB-WJk8V1yq2p_Rn310H1y8ud8ObYEjVbY4AGBC48b9XcARLKbYpMNm2yYVpbFCM8cEEIzJa7jAe3a1q-dlWsnDeFEMSQ=s656)

*Don’t wrap label text*

> 图像说明：Navigation drawer with 1 text label with wrapped label text.

![Navigation drawer with 1 text label featuring smaller text.](https://lh3.googleusercontent.com/rsRW_590lzQtunHltvu8RDLi28camV1H4oALxj4q6OPSFQxlZyy-kfUfhLbKrVkIN5InhQVUvhxq2mHRqoTsqIykfJ0c1uFkIBiCUiFwBpvY=s656)

*Don’t shrink text size in order to fit a text label on a single line*

> 图像说明：Navigation drawer with 1 text label featuring smaller text.

Icons can supplement labels as indicators of a destination. When used, they should always be placed before text. Other app components and content should reference these icons.

![Navigation drawer with active destination “Inbox” featuring recognizable icon.](https://lh3.googleusercontent.com/D1qKydJFA0TkaHjiFMJGHstwFh7o1mkQaNDt7XZANK3P0RmYRHM4g_Xu0Y71EONEg-w4KY1SLcjwCDxWn8cMYSJkVarmjEA_lR43z5CmYfZE=s656)

*Use recognizable icons when conventions exist*

> 图像说明：Navigation drawer with active destination “Inbox” featuring recognizable icon.

![Navigation drawer with 4 destinations, 2 with text label and icon, 2 with only text label.](https://lh3.googleusercontent.com/seYdVZtvlaP7WEBpcZs3-mmq2gg_D8lFNRC4G0sVQCjkuK78HwN0IqRvSIUaT6S29GLUXnRxRpfkxdjm0NldENv0OkIGEMsnfHuJTghx48UQ=s656)

*Don’t apply icons to some destinations and not others. Icons should be used for all destinations, or none.*

> 图像说明：Navigation drawer with 4 destinations, 2 with text label and icon, 2 with only text label.

### Section label (optional)

Short subhead section labels can help group related destinations in the navigation drawer.

![Navigation drawer showing subhead section labels.](https://lh3.googleusercontent.com/9KTCYg_6wo6MT9UF9cl5DDUhQlEIPu4AVMSqA-1THR8Uux5kG0SRgK90ft94QYFWXaHvB6CYgDOiAJ5DQC-wViOEdyLNssRPM9B17nyBN2s=s1352)

*Related destinations can be grouped using short subhead section labels in the navigation drawer*

> 图像说明：Navigation drawer showing subhead section labels.

### Scrim (modal only)

Modal navigation drawers use a scrim to block interaction with the rest of the app. The scrim is placed directly behind the drawer’s sheet and can be tapped or clicked to dismiss the drawer.

![Modal navigation drawer with scrim placed behind.](https://lh3.googleusercontent.com/3qt-bqDjg9DUqe3cWJOEjSIf5W-Tid8MzODCWSVvbgqsaWwQrbqPq3v8SDpxly58USfdpXxepqLkhEBKqX5PZeZfmbdvDhHm_HGVK3KcmHRB=s1352)

*Scrim applied behind a modal navigation drawer*

> 图像说明：Modal navigation drawer with scrim placed behind.

## Responsive layout

A product’s navigation component should change to suit the breakpoint and form factor of the screen.

Modal navigation drawers can be used at any breakpoint but are most common in compact and medium breakpoints.

Standard navigation drawers are best for expanded, large, and extra-large breakpoints.

Use a transition when swapping components. For example, when switching from a portrait to landscape layout, the navigation rail should transform into a navigation drawer.

![Navigation rail changing to navigation. drawer on a larger screen](https://lh3.googleusercontent.com/lq8aXVXyiYdPwfZOR4AD8iYFADiZZd1a3iqldxsqBsSTzsdtbxQQuogyHXq_52n40NsvVKPk75fqvhuystgDJ4gRgyABjZuvGcyKICra1iYhCQ=s1352)

*Standard navigation drawers change size to suit the device’s screen*

> 图像说明：Navigation rail changing to navigation. drawer on a larger screen

### Compact breakpoint

Use modal navigation drawers in compact breakpoints. Or swap the drawer for a navigation bar.

On web, when the screen size is smaller than 320 CSS pixels, swap the navigation drawer for a navigation bar to ensure accessibility.

![Modal navigation drawer with 1 active destination.](https://lh3.googleusercontent.com/TG6v63tINjeJ4JW_SVQxspvzyg4SSkrJ1GwnEAcJCNI8Oyo8LHxUr8PCt0fJYh4ZHjXKGf7_xDEuvMqPgaTAljuLv53nPeztZS_HMUMcZHxEMg=s1352)

*Use a modal navigation drawer on mobile screens*

> 图像说明：Modal navigation drawer with 1 active destination.

### Medium & expanded breakpoints

Use a modal navigation drawer alone or with a navigation rail on medium and expanded breakpoints.

When a navigation rail and modal navigation drawer are used together, the drawer can repeat destinations in the navigation rail as long as the drawer offers enough visual separation between levels of the navigation hierarchy.

A standard navigation drawer can be used in [single pane layouts](/m3/pages/understanding-layout/parts-of-layout) in expanded breakpoints.

[▶ 观看视频：Use a navigation rail on tablet screens, or also allow a drawer to open and close via a menu icon](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwoqh0d1-GM3-Components-NavDrawer-Guidelines-1-v01.mp4?alt=media)

> 图像说明：Navigation drawer on tablet with 1 active destination.

### Large and extra-large breakpoints

For web experiences on laptop and desktop devices, use either a standard navigation drawer, or a navigation rail that transitions into a modal navigation drawer.

![Navigation drawer showing 1 active destination.](https://lh3.googleusercontent.com/R4NZOEsd6lMUsxswLqSyQ8EfSju9mV2BcnRjY0LsyfGMXotWdVw9T0DuNjZzksQ-gD2T0PWIhmF2Vg2T7rtMimD47bwHVnq1a-1Hsf_FDeT8=s1352)

*Use a standard navigation drawer on large and desktop screens*

> 图像说明：Navigation drawer showing 1 active destination.

## Behavior

### Scrolling

Navigation drawers can be vertically scrolled, independent of the rest of the screen’s content and UI. If the list of navigation destinations is longer than the height of the drawer, the drawer’s contents can be scrolled within the drawer.

[▶ 观看视频：When a navigation drawer is scrolled, the body content should remain stationary](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwoqihhy-GM3-Components-NavDrawer-Guidelines-2-v01.mp4?alt=media)

> 图像说明：A navigation drawer on the left region of an email app is scrolled vertically without disturbing the rest of the content.

### Visibility

**Dismissible standard drawers** can be used for layouts that prioritize content (such as a photo gallery) or for apps where users are unlikely to switch destinations often. They should use a visible navigation menu icon to open and close the drawer.

![Side-by-side standard navigation drawer opened and then closed after tapping menu bar.](https://lh3.googleusercontent.com/80ih8W99nlRGpXpy8zn3SVasFY2E6516NWOmE4AqL7J5oLlWR_jBZ9TWefForkSVgXA8tLppg3k2fe8DUr5G2aKCti8Ie2njDH0sz3eKARmYrw=s1352)

*A standard dismissible navigation drawer is opened and closed by tapping the navigation menu icon in the app bar (1), and remains open until the menu icon is tapped again (2)*

> 图像说明：Side-by-side standard navigation drawer opened and then closed after tapping menu bar.

**Permanently visible standard drawers** allow quick navigation between unrelated destinations. They can’t be closed or dismissed by the user.

![Standard navigation drawer moving between destinations.](https://lh3.googleusercontent.com/-XAPCLewawpimI5PzHlMeBbkikxp5u5K7eNIuNZZTO7OLQRFlcf733HbT3WY9OPDGjEVTN1FNM-tHMVCCZHlmGvxordIf5377OhVoWd6yoJU=s1352)

*A permanently-visible standard navigation drawer on desktop*

> 图像说明：Standard navigation drawer moving between destinations.

### Appearing

When a navigation drawer animates on screen, it uses an [enter and exit](/m3/pages/motion-transitions) transition pattern.

[▶ 观看视频：A navigation drawer animating on screen](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwoqk3j4-GM3-Components-NavDrawer-Guidelines-3-v01.mp4?alt=media)

> 图像说明：In an email app, navigation drawer opens on menu icon click, and closes on outside click.

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/navigation-drawer/accessibility -->

> Note: star Note: The navigation drawer is no longer recommended in the Material 3 Expressive update. For those who have updated, use an expanded navigation rail , which has mostly the same functionality of the navigation drawer and adapts better across window size classes.

## Use cases

Users should be able to:

- Move between navigation destinations with assistive technology
- Select a particular navigation destination from a set
- Get appropriate feedback based on input type

## Interaction & style

**Touch**

- When a navigation item is tapped, the active indicator appears in place, providing feedback to the user that it is selected
- A touch ripple passes through the indicator
- The icon switches from outlined to filled
- The icon changes color, becoming darker

[▶ 观看视频：Touch: Tap](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwoqqvsf-GM3-Components-NavDrawer-Accessibility-1-v01.mp4?alt=media)

> 图像说明：Active indicator and other visual cues appear when nav drawers are tapped.

**Cursor**

- When hovered, the hover indicator appears providing a visual cue that the destination is interactive
- When clicked, a ripple passes through the indicator
- The icon switches from outlined to filled
- The icon changes color, becoming darker in light theme and lighter in dark theme, to increase the contrast

[▶ 观看视频：Cursor: Hover, Click](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwoqr8nd-GM3-Components-NavDrawer-Accessibility-2-v01.mp4?alt=media)

> 图像说明：When a cursor goes over a navigation drawer, a hover indicator appears. When tapped, the active indicator appears.

## Initial focus

Initial focus lands directly on the first navigation item, since that is the first interactive element of the component.

![1. Tab lands on the first navigation item, Inbox. 2. Down arrow to get to the second navigation item, Outbox.](https://lh3.googleusercontent.com/PACgt0FQCRHlVdngzPjkYvpzg1dKZ5vwKVU6_02taIVLJjSf6LuGo4WLzdONv1RUHY2a-Esp9HJAdCazYkPVMLnJr0kPDA15_oxJUCN7fVLIVA=s1352)

*Focus lands on first navigation item*

> 图像说明：1. Tab lands on the first navigation item, Inbox. 2. Down arrow to get to the second navigation item, Outbox.

## Closing

The modal navigation drawer can be dismissed by selecting the scrim that covers the rest of the screen.

![A navigation drawer with a scrim covering the body content. A touch target is selecting the scrim.](https://lh3.googleusercontent.com/4nTMgeF5ikAn1qOyFlo9_JHooYzINTBWTq8riv7cZl1cmG7JtRJry3mMGFNtokz8YwVALo9qA6n-5EiRggI0Sth1Pn0YatagiR24tYrOLu3a=s1352)

*Select the scrim to close the navigation drawer*

> 图像说明：A navigation drawer with a scrim covering the body content. A touch target is selecting the scrim.

## Visual indicators

Icons are the primary focus of the navigation and such give the dominant cue of its state. Use a filled icon for the selected destination to differentiate from the outlined icons of non-selected destinations.

![Space + enter is used to select the navigation item inbox.](https://lh3.googleusercontent.com/tF6qf45dVuGHV-vazu4LfjVyAwP2qD0FxFHAINvbUKFgmLYGBmJREG45bDQN_5K6Ts-OY9AeU_XZYYR7d_cQIf2x52P335uPk3D-OmJM11cH=s1352)

*The navigation item is selected via Space / Enter*

> 图像说明：Space + enter is used to select the navigation item inbox.

![A navigation drawer with the home destination using a filled icon.](https://lh3.googleusercontent.com/pnHYgRUNYrRuEg_b8WemLUZHsUVUDyym0RQCIzrSrEfw0fEG1udWqknZJIMKTuXbm7RJuba5JI9E5qQAOcqzEmEQmRQyRPF9olF1514TVat8=s656)

*Use a filled icon for the selected navigation destination to differentiate from the other destinations*

> 图像说明：A navigation drawer with the home destination using a filled icon.

![A navigation drawer with the home destination using an outlined icon.](https://lh3.googleusercontent.com/xoYzlgrmzpAKnCRDrjVpL-s-wHLBY7OsNQWF6-sfgloyCme4hFcSGnODrAlWROcHxeaIn976-9rPq1gl-uQ5yhwXkVDx9lv7uDakU937dKk=s656)

*Avoid keeping the icon style for the selected navigation destination the same as unselected destination's icons. This removes an important visual indicator of which destination is active.*

> 图像说明：A navigation drawer with the home destination using an outlined icon.

![A selected home icon using a filled icon and active indicator and a unselected home icon using an outlined icon.](https://lh3.googleusercontent.com/LzdAP6PRlSseffEsihgrGAtV04xoFUlfRcVkVCpnNUNRDua_LgdmxQWv-5OtvvVzD8plKZcet-1AT_Y-7022yZAVk-uG28O4_n1tbF4qS6Q=s1352)

*When selected, the icon fills, darkens in light theme (or lightens in dark theme), and is backed by an active indicator shape*

> 图像说明：A selected home icon using a filled icon and active indicator and a unselected home icon using an outlined icon.

## Keyboard navigation

| Keys | Actions |
| --- | --- |
| Tab | Focus lands on the first navigation destination |
| Space or Enter | Selects the focused navigation destination, and focus moves to the newly opened section (if applicable) |
| Arrow | Navigate between destinations within the navigation drawer |

## Labeling elements

The accessibility label for a navigation item is typically the same as the destination name.
If the UI text is correctly linked, assistive tech (such as a screenreader) will read the UI text followed by the component’s role.
For Android Views (MDC-Android), a more descriptive accessibility label is not available to be set and the role is not announced.

![A navigation drawer item’s label text and accessibility label both read “photos.” The role is “tab.”](https://lh3.googleusercontent.com/St8NYM_aef3JX-aThFAXDIeyzzfEWHH0L3nw791W-zq5VWj60bqWNW5lLJDdGhMMn5XpwyPlNTl2uNDhcKjVbjYAmo_EYYwmtImOE2MeGsjC=s1352)

*A navigation drawer’s accessibility label can incorporate its adjacent UI text*

> 图像说明：A navigation drawer item’s label text and accessibility label both read “photos.” The role is “tab.”

When the visible UI text is ambiguous, accessibility labels need to be more descriptive. For example, a navigation destination visibly labeled **Recents** would benefit from additional information in its accessibility label to clarify the destination’s intent.

![A navigation drawer item’s label text is “recents”, the accessibility label is “recent images.” The role is “tab.”](https://lh3.googleusercontent.com/tNV-s_nJeJZjOqjIaTkQ6v7CcNpFdpDbChu2K0bhHNvjo3-y4HyZfhQ6X4dlzys3xqNi3vaDbv9YMD3Lw2tOeC396kK9txxZyv4mv5xgDaLTqA=s1352)

*While the visible label text reads Recents, the accessibility label for this destination clarifies its function: Recent images*

> 图像说明：A navigation drawer item’s label text is “recents”, the accessibility label is “recent images.” The role is “tab.”
