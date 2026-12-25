# Search

> 来源：https://m3.material.io/components/search ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-12-14T10:24:23.906Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/search/overview -->

- Use search for navigating a product with queries
- A search bar can include a leading search icon, hinted search text, and optional trailing icons
- Search can display suggested keywords or phrases as a person types
- A search bar displays search suggestions or results in a list
- Use a search app bar to provide an emphasized, global entry-point

[▶ 观看视频：When inputting text, search suggestions or results appear below the search bar](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlb0x4f4-GM3%20-%20Search%20Bar%20-%20Overview%2001%20-v2.mp4?alt=media)

> 图像说明：Mobile UI shows a person typing into an email search bar. It expands to show a list of results.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Android / MDC | Android Views (MDC-Android): Expressive | Unavailable | — |
| Android / MDC | Android Views (MDC-Android) | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/Search.md) |
| Flutter | Flutter | Available | [打开](https://api.flutter.dev/flutter/material/SearchBar-class.html) |
| Jetpack Compose | Jetpack Compose: Expressive | Available | [打开](https://developer.android.com/reference/kotlin/androidx/compose/material3/package-summary#SearchBar(androidx.compose.material3.SearchBarState,kotlin.Function0,androidx.compose.ui.Modifier,androidx.compose.ui.graphics.Shape,androidx.compose.material3.SearchBarColors,androidx.compose.ui.unit.Dp,androidx.compose.ui.unit.Dp)) |
| LIT_IMPLEMENTATION | Web: Expressive | Unavailable | — |
| Jetpack Compose | Jetpack Compose | Available | [打开](https://developer.android.com/develop/ui/compose/components/search-bar) |
| LIT_IMPLEMENTATION | Web | Unavailable | — |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |

## M3 Expressive update

Search has a new visual style, motion, and more flexibility for trailing icons. [More on M3 Expressive](https://m3.material.io/blog/building-with-m3-expressive)

**February 2025**

Naming

- Search bar and search view are now collectively named **search**

Configurations

- Styles: Search can be contained (recommended) or divided
- Gaps can separate results into groups

Motion

- The search bar grows wider when focused

Supported platforms:

- [Jetpack Compose](https://developer.android.com/reference/kotlin/androidx/compose/material3/package-summary#SearchBar(androidx.compose.material3.SearchBarState,kotlin.Function0,androidx.compose.ui.Modifier,androidx.compose.ui.graphics.Shape,androidx.compose.material3.SearchBarColors,androidx.compose.ui.unit.Dp,androidx.compose.ui.unit.Dp))

[▶ 观看视频：The contained search style features a persistent, filled search container](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlb19j2i-GM3%20-%20Search%20Bar%20-%20Overview%2002%20-v2.mp4?alt=media)

> 图像说明：A recipe search with “Search recipes” hinted text, “Mexican dishes” is entered, then results appear in a list.

## Differences from M2 to M3 baseline

- Color: New color mappings and compatibility with dynamic color
- Elevation: Lower elevation and no shadow by default
- Name: Search was formerly known as open search bar
- Variants: Two official variants of search components: search bar and search view

![M2 open search bar.](https://lh3.googleusercontent.com/L6h5g4w2Ctpat1W1xyhGHL1Pg3eCtdAz_Nk3r84-A-4rbnRI14IPavSYl8tv-8KViwASlz6_UM2w89IY5ha5ixYPQiqwzWnJzNg0Mmkh8scb=s1004)

*M2 open search bars were square and elevated*

> 图像说明：M2 open search bar.

![M3 search bar.](https://lh3.googleusercontent.com/ZT-xzMgx9jDtEkbMj_1K5bJiEG4zGyJ-ZwgAYzAZ4w9Pu6jkJPZ4mGycccK8DZGKHjiG26wGz8ReiGGVl9mcbYJhL2OWwy8EGyag-ZClNSEZ=s1004)

*M3 search bars are rounded, use tonal surface, and support dynamic color*

> 图像说明：M3 search bar.

## Specs

<!-- canonical tab URL: https://m3.material.io/components/search/specs -->

## Variants

[▶ 观看视频：When a person executes a search , results appear in a list below the search bar](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fm3%2Fimages%2Fmm28azl5-GM3%20-%20Search%20Bar%20-%20Specs%2001%20-%203P%20-%20v02.mp4?alt=media)

> 图像说明：Typing “Ping” into a search bar reveals a list of email results.

| Variant | M3 | M3 Expressive |
| --- | --- | --- |
| Search | Available | Available |

## Configurations

### Style

Search comes in two styles:

- Contained: Has an expressive look and feel. It uses a filled container to separate a search bar from a list of suggestions or results
- Divided (baseline): Doesn’t have the latest visual style, motion, or flexibility

![An email inbox search bar in a contained style.](https://lh3.googleusercontent.com/mZviJwGIZh_IpUNqJc4qSUDOLFrmDTpbjX_bufkF90qso_IE6fyfgB1e2VmG5N_E6Picjiw05l7vRqKShb46NyHV0Od2WHuqcVP4my2v5YBZ=s1004)

*The contained style has a persistent, filled container, expressive motion, and rounded shape*

> 图像说明：An email inbox search bar in a contained style.

![An email inbox search bar in a divided style.](https://lh3.googleusercontent.com/sA1JTXVXpg8LWSsXFxuxTShN08cJnxWigVkMDRzrHVQT6XnlvmPuvbVrmmeMZ7ZgDpNyRgv6T-zOjMh798bEXeoj0QjURzBE5oSimBCuYgSq4w=s1004)

*The divided (baseline) style uses a divider to separate the search bar from suggestions and results*

> 图像说明：An email inbox search bar in a divided style.

### Layout

Search suggestions and results appear in customizable lists, with two layout options: full-screen and docked. [More on search layouts](/m3/pages/search/guidelines#4f6c921c-795f-4e06-9b12-27ae7d502adb)

![Full-screen search results with a search bar in the contained style.](https://lh3.googleusercontent.com/UN8OMCnrmxaASc6CRHtAONOcdeZf71JD03xLHV9sDt8-A6pMWEWH2DxRbjhxM7M8_IE2H7_w8mtdqqE56eamgN0CzGxQ-qpBH7UXsaOKE0c9-g=s1004)

*Full-screen layout in the contained style*

> 图像说明：Full-screen search results with a search bar in the contained style.

![Docked search results with a search bar in the contained style.](https://lh3.googleusercontent.com/SlF8qBuCFFB-x7eQOBSJ6O2BgEmepkVWMQvU1b0gtBUdISdyG2QJbz0MeS6HPrO49nL_AZQaOil5-Rw8_SpIGMGHqioZRMJVOnwocdxXQQiamg=s1004)

*Docked layout in the contained style*

> 图像说明：Docked search results with a search bar in the contained style.

![Full-screen search results with a search bar in the divided style.](https://lh3.googleusercontent.com/xcvU3lGYJQELKKllc3w1uW68diJE9YJPeiCtbZM8tC9Gzg0qg5TBBzjEiFkl8hYOWcik2XUQfgqpeXvX6hXmHX_oA5_PSHLKNeRZJT3i2NU=s1004)

*Full-screen layout in the divided style*

> 图像说明：Full-screen search results with a search bar in the divided style.

![Docked search results with a search bar in the divided style.](https://lh3.googleusercontent.com/4FjOzW97D9JP3Mvu2GyfQ-PQhbAvpQRPjPjsqj3iM_125CTJgfv8X_u-qeSu4ti3i7ytSIZf4Crkoz5drPm10WS22uGld5GwXbFUhPKPLb1n=s1004)

*Docked layout in the divided style*

> 图像说明：Docked search results with a search bar in the divided style.

| Category | Configuration | M3 | M3 Expressive |
| --- | --- | --- | --- |
| Style | Contained | -- | Available |
| | Divided | Available | Not recommended. Use contained. |
| Layout | Docked, full-screen | Available | Available |

## Tokens & specs

Use the table's menu to select a token set. The **search bar** set only contains tokens for the unfocused search bar. The **search view** set contains all other tokens when interacting with search, including all styles and layouts. [Learn more about design tokens](/m3/pages/design-tokens/overview)

_Interactive component token table (component tokens) archived as `raw/source/dsdb/TOKEN_TABLE.07341534518f78d0.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Anatomy

Search includes a search bar and a container for suggestions and results. The container is empty by default. Use the list component to add content. In the divided (baseline) style, a divider separates the search bar and results.

![6 elements of search.](https://lh3.googleusercontent.com/nfgJlo7RsO4mElkJBSEo5E2yo1OPaLlu6o9PxA4lLhre5XuuiXAOj1LsjVPDk01MysoC5dasvtMXqSDJHFc1w6tycmubcpzPTA9uqm9hi-_z=s2048)

*Search bar container Leading icon Supporting text Trailing icon and avatar (optional) Input text Container for search suggestions or results*

> 图像说明：6 elements of search.

### Examples

1. With avatar
2. With one trailing icon button
3. With two trailing icon buttons
4. With trailing icon button and avatar

![4 search bars with different trailing elements.](https://lh3.googleusercontent.com/4DOSj_PCy0dVTh_Mwwa-JmNfmmABObXarzG6mlKcjL7V1kdeh9_yrI9kQM5t1UhpsVOtc4bIq7mUwNYh2F50RDyInwgspspdrk-OHnd3lg=s1352)

> 图像说明：4 search bars with different trailing elements.

## Color

Color values are implemented through design tokens. For designers, this means working with color values that correspond with tokens. In implementation, a color value will be a token that references a value.

### Full-screen layout

![6 full-screen search color roles in light and dark themes.](https://lh3.googleusercontent.com/GAGCWflTpnmoM0DwwKy1v0DdcEY5uW2zCwZpY8CaR61iuDKk3E7JY7yVPwx3ukkfq4B7qyOQOLInW7c7dRgKHXbbovgH_1bU5kc7pTZHwihLkg=s2048)

*Full-screen search color roles used in light and dark themes: Surface container low On surface variant On surface variant Surface container high On surface variant On surface*

> 图像说明：6 full-screen search color roles in light and dark themes.

### Docked layout

![6 docked search color roles in light and dark themes.](https://lh3.googleusercontent.com/nq53ckQlKsYuKPXvcEYzyrhQ7Fevp-zkK7TzePU0X7GjTIveyJLPIHzZrZ3ejyWOGKASNBS7Ir8_si6O61ubAWXRj8r_zYZNHNNpFK5JLTpGWQ=s2048)

*Docked search color roles used in light and dark themes: Surface container high On surface variant On surface variant Surface container high On surface variant On surface*

> 图像说明：6 docked search color roles in light and dark themes.

## States

States are visual representations used to communicate the status of a component or an interactive element. In [focused search](/m3/pages/search/guidelines#a9b2df31-8561-4326-82cd-41ed6532b765), individual elements maintain their own interaction states. [Learn more about interaction states](/m3/pages/interaction-states/overview)

### Search bar

![4 search bar states in light and dark mode.](https://lh3.googleusercontent.com/YhREfAtX7rK4eHN7NEAdJA3S1VPgesRkPzepAVAMJWT7aA0MSV9dxw8A248GG0PwSTS8FjyLqzorX8U4wiSSaFgvjC3mwqVRAW48XjyvexXNnA=s2050)

*Enabled Hovered Focused Pressed (ripple)*

> 图像说明：4 search bar states in light and dark mode.

### Search suggestions & results

Search includes a container for suggestions and results. The container is empty by default. Use the list component to add content.

![4 search result states in light and dark mode.](https://lh3.googleusercontent.com/r1ddmkgjt_KkZZC-S8XGOaYfxyTvkqH_xLNf6MgWq89lOToWeBm5mEo8Kz2QhMxh3H_FOF_EjatnziEymAHu_ieaLrNcWfVEHkaM3AtgfOvZGQ=s2050)

*Enabled Hovered Focused Pressed (ripple)*

> 图像说明：4 search result states in light and dark mode.

## Measurements

### Search bar

![Search bar with leading and trailing icon size and padding measurements.](https://lh3.googleusercontent.com/mGptx_4JUwLVcbHz93O72eFnZN6uaFTxfpTyUe7VfjOxvJQn0kew6pVVDeiAeV4S5rWjZ0xQR-RsZMNC_1ZPJIYVvSeqIh18hIMxI9NpJQ4=s1004)

*Unfocused search bar with leading and trailing icon measurements*

> 图像说明：Search bar with leading and trailing icon size and padding measurements.

![Search bar with trailing avatar size and padding measurements.](https://lh3.googleusercontent.com/dURHAt9JC2YGWnXNGRK34cv-wK4xrn9GhPUNnWdQ3ZcgzjMRuwGi5KNwpFaWn19j7Nls-mp9PTDF79hTW8gbm_201W-ZYWlQ1nrpTHCtT6kG=s1004)

*Unfocused search bar with avatar measurements*

> 图像说明：Search bar with trailing avatar size and padding measurements.

In M3 Expressive, the search bar expands when focused. The margins change from 24dp to 12dp.

![Unfocused search bar margins of 24dp.](https://lh3.googleusercontent.com/OfNDMCVyfuBJXmI9HLNp26jlV-aQMKAawCfhfzbzlt-wYn0lR4BxkbXOVbiEP6I2tgz0HFbjC2SY5qvbZ3flpPLc4Ad6I8VdNoZbdvc2rZQ=s1004)

*Unfocused search bar margin measurements*

> 图像说明：Unfocused search bar margins of 24dp.

![Focused search bar margins of 12dp.](https://lh3.googleusercontent.com/R4k1-IGNQH3zamzgc2laHGU70E3SDajTXtksf4eWJIQO7gmrwoj9PCGHzqhrOju-IKtpdeoOCRi7WqJ5_xLvnUgtneP1ve8Wdj-lFQ5O74An=s1004)

*Focused search bar margin measurements*

> 图像说明：Focused search bar margins of 12dp.

| Element | Attribute | Value |
| --- | --- | --- |
| Container | Width | Min: 360dp, max: 720dp |
| Container | Height | 56dp |
| | Label alignment | Start-aligned |
| | Leading padding | Unfocused: 24dp, focused: 12dp |
| | Trailing padding | Unfocused: 24dp, focused: 12dp |
| | Leading icon and label padding (from tap target) | 4dp |
| | Label and trailing icon padding (from tap target) | 4dp |
| Avatar | Size | 30dp |

### Focused search

#### Contained style

![Full-screen layout size and padding measurements in contained style.](https://lh3.googleusercontent.com/b0xykJB3s1NEcZz6gQP37YfP-r6S3fbfqNKJaY-XbWy2AyoWViOPlmHhW6Lq6b4IbhmcDYAQJHonH59HvnDeIUdeXeMjIUdoWKNxbjQpN6xk=s1004)

*Full-screen search padding and size measurements for contained style*

> 图像说明：Full-screen layout size and padding measurements in contained style.

![Docked layout size and padding measurements in contained style.](https://lh3.googleusercontent.com/5Hst6KPsjyxhxQTptCBbkRahderHldeKa_33ucNVW9xZ9svHkx9eBhbhDKYR656D5DkvhdfdMIPhs5L9gWqq2yfEjn_AQvTQQg5Q2Y5WHhJ1=s1004)

*Docked search padding and size measurements for contained style*

> 图像说明：Docked layout size and padding measurements in contained style.

| Element | Attribute | Value |
| --- | --- | --- |
| Full-screen container | Width | Full width |
| Full-screen container | Height | Full height |
| Docked container | Width | Min: 360dp, max: 720dp |
| Docked container | Height | Min: 240dp, max: 2/3 of screen height |
| Search bar container | Height | 56dp |
| Search bar container | Label alignment | Start-aligned |
| | Leading padding | 16dp |
| | Trailing padding | 16dp |
| | Leading icon and label padding (from tap target) | 4dp |
| | Leading icon and label padding (from tap target) | 4dp |

#### Divided style

![Full-screen layout size and padding measurements in divided style.](https://lh3.googleusercontent.com/RhpQaBUaokljf6Qv0Pb6sUHofotzoGbLGs7O74snG2B9yjauRk1iv6JFhmSRsHNdUu3nacOIuEmi0RoGtRGrjv8cs9IT5uFzr30IZDU7kge9vw=s1004)

*Full-screen search padding and size measurements for divided style*

> 图像说明：Full-screen layout size and padding measurements in divided style.

![Docked layout size and padding measurements in divided style.](https://lh3.googleusercontent.com/52yDW7vsdT_ythER_zFPD7eAyH2K5BvU_V9fB4COC5khSNA81CffErRCuS1kxNZkIfPYCWceEYxrnu07HijSkwnq5sIb-oMGHk_PUOu88t4=s1004)

*Docked search padding and size measurements for divided style*

> 图像说明：Docked layout size and padding measurements in divided style.

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/search/guidelines -->

[▶ 观看视频：When focused, a search bar can show a list of search suggestions. As text is entered, search results appear.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlfkefwf-GM3%20-%20Search%20Bar%20-%20Guidelines%2001%20-%20v02.mp4?alt=media)

> 图像说明：A mobile UI search with hinted text “Search recipes”, “Mexican dishes” is entered, and a list of recipe results appear.

## Usage

Search helps people find information quickly.
Use search for products with many items to manage, such as files or messages.

![Mobile UI shows a search bar at the top of a message inbox.](https://lh3.googleusercontent.com/57E0DDdnKzRyF6OGX_5WzENV9KzYOf5xEmPMWvFYFz1GzODhqCDEasjGZgllGjU0xmjgZCYA_TQiDb7INidVAUsXmgUzw7MK6vyn1ycpFBBc=s1352)

*Search helps people find information in large inboxes like messages or emails*

> 图像说明：Mobile UI shows a search bar at the top of a message inbox.

### Different ways to search

The search entry point is dependent on a product’s needs, and should be easy to find:

- Search bar: Use to search contents in a specific view, like **Search your messages**
- Search app bar: Use this app bar variant when search is the primary, global function
- Search icon button: Use when search is a secondary action or not the main focus

![A mobile app with a search bar below the page title.](https://lh3.googleusercontent.com/XXAiZzuSbPBpLVf3KU_xsAxp87e5dEo6cFWTTW4rEFExRZnIkz2_7yeU9xYzLlOkeu2B2Tl2wh-Pjpu308ctg1FoQcz8UzlCKVWVn8BgRdBN=s656)

*Add a search bar below a title to search specific content*

> 图像说明：A mobile app with a search bar below the page title.

![A mobile app with a search app bar.](https://lh3.googleusercontent.com/KbSPCglW7OYoWUweBx1xhPMCroaNFtLsl-YPCiQjos2oED8NVGY4xdYpG4TIf_cmwjirF-rIfF8jbo4xptuQSWreHIl36yubb25Vm4d6wkz0=s656)

*For global search, use a persistent search app bar , integrated into an app bar*

> 图像说明：A mobile app with a search app bar.

![A mobile app with a magnifying glass icon on the leading side of the app bar.](https://lh3.googleusercontent.com/2jEWmUe-_hEfeEQ_XiLhPCT8YxSfCBZoomdN5U3lqcnP7zFWBWQhZNzBlkx8_kQEElHK2ufvHB_LG6KJqmRC75bU5q5u_rWZYtQ2BoR_iuON=s656)

*Use a search icon button when search is a secondary action*

> 图像说明：A mobile app with a magnifying glass icon on the leading side of the app bar.

### Focused search

When a search entry point is selected, it opens focused search.

- Search suggestions can appear before text is entered
- Search results can show as someone is typing or after a search is executed
- Individual elements maintain their own interaction states when search is focused

[More on search states](/m3/pages/search/specs#65c58b10-4569-43d6-9c11-64a5b02f3099)

![Focused search with a list of suggestions on a mobile screen.](https://lh3.googleusercontent.com/_u4ul7FyEPQcIDmy79t6lC22F5m5PxlwffWeZrbyC6g1y3CaHQq0ud9-73zTUzlpWCs7kwNI1xxDqziPluB5YiZTLPTjTKpFcbr1dNDzIvL1=s1352)

*When focused, a search bar expands to show search suggestions or results in a list*

> 图像说明：Focused search with a list of suggestions on a mobile screen.

If search is the primary action, focused search can be a standalone destination reached from a navigation bar.

![Focused search on a mobile screen with a list of suggested contacts.](https://lh3.googleusercontent.com/ycZje08H8c5VRC3yU5sp6jU4ol0t7bNYC8Ic1d1yFp0r4OgI78J79nErMsTCRWOWjPkzjfiOMV1iXegc1KKbOky4veW68gocNqY1aT-E0Us_=s1352)

*Focused search can be a standalone destination, reached by selecting an item in a navigation bar*

> 图像说明：Focused search on a mobile screen with a list of suggested contacts.

### Search suggestions & results

Search suggestions and results both appear in a list component by default.
To help people find information quickly, consider adding variety and context, such as:

- Leading icons related to suggestions
- Category labels, like **Recent**, **Contacts**, or **Suggestions**
- Avatars or other high-priority items
- Filter chips to narrow down results

![Search with suggestions organized in a column, ending with a row of 5 contact avatars with names.](https://lh3.googleusercontent.com/R5YO3NjyqxxGsLpkKdU8X5Y9ChxTxApHqDSB9bRojVPeOEBsvbJ2Vm5gV0hDwsH0h2EDEejdtIhgAYhgO3dX2Sdd75eHXsrrr7bWZ97H-nyvOg=s1352)

*Include high-priority items like avatars in search suggestions or results*

> 图像说明：Search with suggestions organized in a column, ending with a row of 5 contact avatars with names.

### Gaps

Use gaps to separate a list of suggestions or results into groups.
[More on using gaps in lists](/m3/pages/lists/guidelines#9e96fd72-5bf3-49df-9baf-e025dcca344d)

![A gap separates the location and calendar list items from people and pets avatars.](https://lh3.googleusercontent.com/ClIUuRwazQvPeNM2j2AmSpYjb7Q7SEBVjXVfqXNlW4Mw421mNLSC06bNEzdDR2XovUHZQFzqV80wkiJxFniQ0KuK_Jzk9D-viiqPlPm8IcawvA=s1352)

*To separate list items into distinct groups, use a gap*

> 图像说明：A gap separates the location and calendar list items from people and pets avatars.

## Placement

A search bar is typically placed at the top of a screen to remain prominent and accessible. Its location depends on whether search is the primary focus of a product or a secondary action.

![Mobile UI with a search bar directly below a Settings headline.](https://lh3.googleusercontent.com/EREX9zSwJ0Qbo8eczDt2OnFF0lTClQUQvcmeC_il7MMT90DYpVFVmoKSLA6Xcf6omzIuvT98QgFhxjw0CZVj2TCkXL5YCQdkbN0eb9b54qY5=s656)

*A search bar can be the primary focus of a page*

> 图像说明：Mobile UI with a search bar directly below a Settings headline.

![Mobile UI with a search bar centered at the top of the screen, above a row of Favorites avatars.](https://lh3.googleusercontent.com/R6eeERg_GmyqQ5Gc1jEaVn0Ki91rrxnHEoM8F-f6gCFx5FEOF9VawfG0XbBHmordHmI5t_3uXhrFz9BrHfB-BrC-Xqi20L-52VBZRRSNhO4=s656)

*Search bars should usually be placed at the top of the content*

> 图像说明：Mobile UI with a search bar centered at the top of the screen, above a row of Favorites avatars.

![A photos app with a search icon.](https://lh3.googleusercontent.com/w90RG3zpLkhnw8Ips0LYqPhy8VIM4xAixK23pDePoLHM1zRSfJV7ntBshkUE0PfY9S_ZiXm5vR4ITdiM-4qE_06s6ilWau7MobWPt-OnKg=s656)

*Search can be a secondary action*

> 图像说明：A photos app with a search icon.

### Focused search layouts

When focused, search suggestions and results appear in a list below the search bar.  
There are two layout options:

- **Docked** opens a list below the search bar, with a scrim covering main content
- **Full-screen** expands to fill the screen

[More on adaptive design](/m3/pages/search/guidelines#eb45ccc4-d1b5-4ea1-bee5-ea1c3d1c5436)

![Tablet UI shows a list of search results docked below the search bar.](https://lh3.googleusercontent.com/WDRMCzQxQGNIxsr8XcYzbmY4NX-OdnUohGGkb1Wlly0sZmGpBi1xDk2jj4cg_KeBC-YaKavQDRgaGVZn52eHx8t8bSNI40Y1dKBsIfzgU0LD=s1312)

*Docked layout on a tablet*

> 图像说明：Tablet UI shows a list of search results docked below the search bar.

![Mobile UI shows a list of search results filling the screen.](https://lh3.googleusercontent.com/440x6wFvsgfv-Ehqu_0TXtuQQP5p1idxyIMigMg03CV5eiCz5jqidkswe1NxOhmZRpesvN9M9sgQhiGByfiA-F_4IHFy1tfUMpN54ghpikg=s1312)

*Full-screen layout on mobile*

> 图像说明：Mobile UI shows a list of search results filling the screen.

## Anatomy

![6 elements of search.](https://lh3.googleusercontent.com/yelnbdHclb0iDGrVtSGoLUTfM-zm9cSjsow3MiTd8TNZGlymS9uEdrLlZyccvGl4bjJbViXaUbFcF2BeLg2G-tCGS8OoyQVfiaXKRZPbxHg=s2048)

*Search bar container Leading icon Supporting text Avatar or trailing icon (optional) Input text Container for search suggestions or results*

> 图像说明：6 elements of search.

### Search bar container

In the contained style, the search bar container remains the same shape in both the unfocused and focused states. Avoid changing the container behavior.
The container’s margins should be:

- Unfocused: 24dp
- Focused: 12dp

In the divided (baseline) style, a divider separates the search bar and results.

![Side-by-side comparison of a search container in unfocused and focused states.](https://lh3.googleusercontent.com/p4PQ8LOsR-970YbMx340DfGiNRu69_w1_wCollMtFnJMARk6PWidP9CWqWqgfxJWAZcx2hDXUySS2Q8CC_4o9yrL_YpXupJeYVYBIaa4taBR=s1352)

*Search bar containers have persistent, rounded corners*

> 图像说明：Side-by-side comparison of a search container in unfocused and focused states.

#### Container color

Search bars use the **surface container high** color role. This role applies when the screen background is white or a tonal **surface** color, ensuring the container has clear contrast.

![2 mobile UIs show search bars on white and tonal backgrounds.](https://lh3.googleusercontent.com/x7wPqwMBAOoP10zFzuFp_R2Jjaq5Y2n3dJ_W-cWg1ouiTa9_fJ5ErrzJZxqrNWVZ0cf-34omXcDz2X_juUrBSHf4HgGEuW_YxqGv42Jg1R5r=s1352)

*Search bars use surface container high to provide clear contrast*

> 图像说明：2 mobile UIs show search bars on white and tonal backgrounds.

Avoid using a **surface container high** color on a **surface container** background. This can cause the search bar to blend in, making it difficult for people to find.
To ensure proper contrast, use surface container roles that are more than one step apart.

![A “surface container high” search bar on a “surface container” background.](https://lh3.googleusercontent.com/Zx2mmkyCsBV3e_entQlmQqXzHIDbnAjq_uT97kTmxtx3m46B8xqkxLgWmR0uV-JxZMxVihzSUhuKzbhPAZ6zYkuJN5iMpLrYsIT05lleUCaKHQ=s1352)

*Using a surface container high color on a surface container background reduces contrast and may affect accessibility*

> 图像说明：A “surface container high” search bar on a “surface container” background.

### Icons & icon buttons

#### Leading icons

The leading side of a search bar should include either:

- A navigational icon button, such as a menu or arrow
- A non-functional search icon

![A search bar on a tablet screen contains a non-functional search icon and a trailing avatar.](https://lh3.googleusercontent.com/qsvaZcPf-ODWpEB8wWCk9Qxfr3sGmLnNDgMapYU4iEwltv6imvqN-hy73CEoy0yO0KzAs-53l_i6NZA2iwKlXHZSipdnH2t_PNWKTjZWZG1k=s1352)

*A search bar can contain a non-functional search icon*

> 图像说明：A search bar on a tablet screen contains a non-functional search icon and a trailing avatar.

#### Trailing icons

A search bar should have one or two trailing icons or icon buttons.
Trailing actions can include:

- Additional modes of searching like voice search
- A separate high-level action such as current location or profile
- An overflow menu
- A decorative search icon

![A search bar with 2 trailing icon buttons: a microphone and an overflow menu.](https://lh3.googleusercontent.com/7Uo6tEOVktk9GDh-6DrX-No1_wGyoCNmKnARlAixJ9B_ucYim9MWyjp_129k7rxUgyHXsMCIZ9kSh_sJTuJOWyCSW_vxUZVLsgb_CCZ5WQu4=s1352)

*Use a maximum of two trailing icons*

> 图像说明：A search bar with 2 trailing icon buttons: a microphone and an overflow menu.

![A search bar with a trailing microphone icon and avatar.](https://lh3.googleusercontent.com/VWf46_KdUDMx3BDZvBTMZvkUkewtXYSjBrBliKkryuiX24aRugIjHt-C_pL1WnykbiRWOc4PUzFF4ylWtM1eHs-TuQSWHMjd7B7I4AZD9PY5RA=s1004)

*Combine an avatar with up to one other trailing icon button*

> 图像说明：A search bar with a trailing microphone icon and avatar.

![Focused search with a trailing x icon to clear input text.](https://lh3.googleusercontent.com/liCfYmadEj0PpUoE9ws45Fr69Q1NI7D-gDJr17klO_wdro7_p-i8WmAjEw3SvBIeUKrQvTzV0NoPKsTBX4n33DlD3FB74jxyWgkIiWwg3j0F=s1004)

*Focused search can show an optional clear icon to remove input text*

> 图像说明：Focused search with a trailing x icon to clear input text.

### Text

#### Hinted search text

Provide a short description of the information people can search, like **Search replies** or **Search your messages**.

#### Input text

When a person starts typing, the hinted text is replaced with the input text.

[▶ 观看视频：Hinted search text is replaced when a search query is entered](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlfngra0-GM3%20-%20Search%20Bar%20-%20Guidelines%2020%20-%20v02.mp4?alt=media)

> 图像说明：A search bar labeled “Search replies”. “Peanut is entered and “Quick results” appear.

## Adaptive design

The search bar position and alignment should scale with the layout, and stay close to the searchable content.
In most cases, a search bar should:

- Stay in its pane and scale in width accordingly
- Internal elements anchor to the left and right as the parent container scales

[More on applying layout](/m3/pages/layout-overview/)

[▶ 观看视频：Keep the search bar close to the content a person can search](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlfnplfk-GM3%20-%20Search%20Bar%20-%20Guidelines%2024%20-%20v01.mp4?alt=media)

> 图像说明：A search bar keeps its layout region and scales with different window sizes and layouts.

### Focused search

When focused, search can switch between showing suggestions or results in a:

- **Docked layout**: Best for medium and expanded windows
- **Full-screen layout**: Default for compact breakpoints

[More on search layouts](/m3/pages/search/specs#fc12e839-f356-4f48-9bd5-0ed210565bfe)

![Search suggestions in docked and full screen layouts.](https://lh3.googleusercontent.com/msckyLf1E5Le6d2jn6_t1fxP-CzK5DXI-VwNPs1Tm-Oqf14nYibPtqS7CRrk99f3RRweJOkuS1L8d3j_-6kiGyB5kRHEpgmTnW-nMEBkxu-heQ=s2048)

*A docked layout on a large screen A full-screen layout, the default for compact screens*

> 图像说明：Search suggestions in docked and full screen layouts.

Search suggestions or results should swap from full-screen in compact windows to docked in larger breakpoints.

[▶ 观看视频：Search suggestions and results should adapt to fit different breakpoints](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlfo0cyf-GM3%20-%20Search%20Bar%20-%20Guidelines%2026%20-%20v02.mp4?alt=media)

> 图像说明：Animation shows search suggestions adapting from full-screen on mobile to a docked layout as the window size increases.

## Behavior

### Focused search

When a search bar is selected, search becomes focused and can:

- Show historical suggestions before typing
- Show suggestions or results as someone is typing
- Wait to show suggestions or results until a search is queried

The **back** icon releases focus, dismisses any suggestions or results, and returns the search bar to its original state.

[▶ 观看视频：When focused, a list of search suggestions can appear](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlgr7r58-GM3%20-%20Search%20Bar%20-%20Guidelines%2027%20-%20v02.mp4?alt=media)

> 图像说明：When a search bar is tapped, it becomes focused, and suggestions appear in a list.

[▶ 观看视频：Focus is released when the back icon is selected](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlgr95m2-GM3%20-%20Search%20Bar%20-%20Guidelines%2030%20-%20v01.mp4?alt=media)

> 图像说明：A person searches a photo app. The back icon returns the search bar to its original state.

### Scroll

Depending on needs, a search bar can:

- Scroll away with content, then reappear when a person begins scrolling up
- Remain fixed at the top of the screen

[▶ 观看视频：A search bar can scroll up with content, then reappear when a person scrolls down](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlgrahif-GM3%20-%20Search%20Bar%20-%20Guidelines%2029%20-%20v01.mp4?alt=media)

> 图像说明：Scrolling up hides the search bar. It reappears when scrolling down.

### Search results

To execute a search, a person can:

- Type a query and press **Enter**
- Select a suggestion or result without querying a search

Search results appear in a list below the bar, and scroll beneath the bar.   
For accessibility, focused search needs a clear status indicator that it’s searching content, like a search icon or **Results** label. [More on search accessibility](/m3/pages/search/accessibility/)

![“Peanut” is the entered search query and the first suggestion in the list.](https://lh3.googleusercontent.com/2BFMwGVoQAR8D5ILA6gfP17PsqZDqkY3nrPj_2LneaTeuRHlOJq4WakCvVJ_QSjsP5kUJDYv6BkGWMPAXDp1tzeT2prQhrF-zY25-nSPAfvU=s1352)

*Show search results in a compact, organized list, with an indicator like Quick results*

> 图像说明：“Peanut” is the entered search query and the first suggestion in the list.

When search results are queried, the input text should remain visible, but not in focus.

[▶ 观看视频：Search suggestions and results display in a list, and the input text remains visible](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlgrdhl9-GM3%20-%20Search%20Bar%20-%20Guidelines%2033%20-%20v02.mp4?alt=media)

> 图像说明：“Pla” is entered into the search bar, “Plants” is suggested and selected.

### Predictive back

On Android, [predictive back](https://github.com/material-components/material-components-android/blob/master/docs/foundations/PredictiveBack.md) allows a person to swipe left or right on search.

- Search detaches from the screen edge to signal the full-screen layout will minimize
- The previous screen is revealed in a preview

[More predictive back design guidance](https://developer.android.com/guide/navigation/custom-back/predictive-back-gesture)

[▶ 观看视频：The search surface and content scale back in the direction of the gesture](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlgrejsr-GM3%20-%20Search%20Bar%20-%20Guidelines%2034%20-%20v02.mp4?alt=media)

> 图像说明：Swiping left on search causes the Android screen to scale left.

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/search/accessibility -->

## Use cases

People should be able to use assistive technology to:

- Navigate to and focus on a search bar
- View the hinted search text or persistent label
- Input text and complete a search
- Interact with a list of search suggestions and results
- Clear the input text

## Interaction & style

### Autosuggest

When search suggestions and results appear, the screen reader must announce the change. This lets people know list items are available for selection.

![Hinted search text and autocomplete results on a mobile screen.](https://lh3.googleusercontent.com/tInsGN_YGh2XwhiKhjOEbDgyFK6Kr8xRjJum1tF1QJ_kxOVuigHuNEy_D-eZIeeX9z7GPHSWfpyucAUwF5AvJIQbBL3IywEgvu5c7XFWXy3p=s1352)

*Autocomplete results should be announced by the screen reader*

> 图像说明：Hinted search text and autocomplete results on a mobile screen.

## Initial focus

Initial focus lands on the first interactive element. This is often a leading icon button or text field. A leading icon button usually activates search directly or opens a navigation component.

![Search bar with a focused leading icon.](https://lh3.googleusercontent.com/oBPNlWTSXGe9m1m5qFo1h8nQJbi7y81MzOeN26uJIZREHhfM1V8MSsfAnsX7sxh2CMem0c76-63B5BY4u2177tpaI80pNYHW6RtPmBPdOs2b=s656)

*Initial focus can land on a leading icon*

> 图像说明：Search bar with a focused leading icon.

![Search bar with no leading icon. The text field is focused.](https://lh3.googleusercontent.com/-e3yWXNZAXNcqf8Tmkg2yKRVcG6M0xdR2_d5A51r--AD2eRaJ8xyAtZxm9OjAJyNKuffguKH6Vs8yUjTDqLw1HbYjqdi6G2BpeMWlttKe8KA=s656)

*If there’s no leading icon, focus lands on the text field*

> 图像说明：Search bar with no leading icon. The text field is focused.

## Keyboard navigation

| Keys | Actions |
| --- | --- |
| Tab or Shift + Tab | Navigate between interactive elements |
| Space or Enter | Activate the search text field for input |
| Arrows | Navigate between search result items |

## Labeling elements

The hinted search text should be used as the accessibility label describing the search bar.  
The role for the input field should be:

- Android: **Text field**
- iOS: **Search field**

![Search bar with “Label: Search messages” and “Role: Text field”.](https://lh3.googleusercontent.com/Fl0AWlqSRbwi-kez3PLqnpcZPUuwhrqakER3DtDYT-tD5WS19O8inW4uXZ-nJe7zqJQ9b90T2m-ugBi84ZNJQvpgLqmtzylAUI-QTnpsQ6E=s1352)

*The accessibility label should match the hinted search text*

> 图像说明：Search bar with “Label: Search messages” and “Role: Text field”.

Leading and trailing icon buttons should be labeled according to their [accessibility guidance](/m3/pages/icon-buttons/accessibility).

![A search bar with accessibility labels for its leading icon button and trailing avatar.](https://lh3.googleusercontent.com/YVelbNwXVlYWgNuArfFICo0dJ-ZDgZcPk3YFyKPTwz3vsI3wlEBKmGshQ2vj4G4vDMMREmU8xHIxIuqS4oJUN5IUKDXFRbVaz-Clw93eX5IOUg=s1352)

*Use icon labels for icon buttons*

> 图像说明：A search bar with accessibility labels for its leading icon button and trailing avatar.

Search suggestions and results use the list component. Screen readers automatically announce the results as a list.
For accessibility labels, follow the [list accessibility guidelines](/m3/pages/lists/accessibility).

![A search bar on mobile, showing search results in a list.](https://lh3.googleusercontent.com/nHmEvxs1zEfwawIeyBIrv5PGNBA1RTWqdeupGkD046A6Tk_Y5cay52BHxDGQvI64MM65cUmslycjoJqvJNj3okxuLivrdSEtJne3dTz8Dec=s1352)

*Search suggestions and results are created using lists*

> 图像说明：A search bar on mobile, showing search results in a list.
