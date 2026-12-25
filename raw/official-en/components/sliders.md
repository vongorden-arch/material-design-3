# Sliders

> 来源：https://m3.material.io/components/sliders ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-07-17T07:12:59.594Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/sliders/overview -->

- Three variants: Standard, centered, range
- Has five sizes, vertical and horizontal orientation, and an optional inset icon
- Sliders should present the full range of available values
- The slider value should take effect immediately

[▶ 观看视频：Sliders change values along a range](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm7ll9aj1-GM3_Expressive_Slider_Overview_01_IA_V01.mp4?alt=media)

> 图像说明：A vertical slider changes the brightness of bedroom lights.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Android / MDC | Android Views (MDC-Android): Expressive | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/Slider.md) |
| Android / MDC | Android Views (MDC-Android) | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/Slider.md) |
| Jetpack Compose | Jetpack Compose: Expressive | Available | [打开](https://developer.android.com/reference/kotlin/androidx/compose/material3/package-summary#Slider(androidx.compose.material3.SliderState,androidx.compose.ui.Modifier,kotlin.Boolean,androidx.compose.material3.SliderColors,androidx.compose.foundation.interaction.MutableInteractionSource,kotlin.Function1,kotlin.Function1)) |
| LIT_IMPLEMENTATION | Web: Expressive | Unavailable | — |
| LIT_IMPLEMENTATION | Web | Available | [打开](https://github.com/material-components/material-web/blob/main/docs/components/slider.md) |
| Jetpack Compose | Jetpack Compose | Available | [打开](https://developer.android.com/develop/ui/compose/components/slider) |
| Flutter | Flutter | Available | [打开](https://api.flutter.dev/flutter/material/Slider-class.html) |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |

## M3 Expressive update

**May 2025**

The slider includes expressive configurations for orientation, shape sizes, and an inset icon. [More on M3 Expressive](https://m3.material.io/blog/building-with-m3-expressive)

Updated on Android Views (MDC-Android) and Jetpack Compose.

Variants and naming:

- Changed **continuous** slider to **standard** slider
- The **discrete** slider is now the **stops** configuration

New configurations:

- Orientation: Horizontal, vertical
- Optional inset icon (standard slider only)
- Sizes: XS (existing default), S, M, L, XL

![3 M3 Expressive sliders.](https://lh3.googleusercontent.com/RAKY23ju7cMgTnMKPBP2JI0asQhlF-BuHYHbLUyen6pOuMLyEeW-hbDhU1lTa-dSNWmYIj0kf3E-wJefRwZZMzWDzQTEg3EL5iFuHuGZiYbX=s1352)

*Standard slider Centered slider Range slider*

> 图像说明：3 M3 Expressive sliders.

## Previous updates

### Visual refresh to improve non-text contrast

**Dec 2023:** Updated on Android Views (MDC-Android) and Jetpack Compose.

- **Configuration:** Added centered configuration and range selection
- **Shape:**New shape for slider tracks and handles. Slider elements change shape when selected.
- **Motion:** Slider handle adjusts width upon selection. Slider tracks adjust in shape when sliding to the edge.
- **Color:**Refreshed color mappings

![M3 visually-refreshed slider.](https://lh3.googleusercontent.com/napru8b3NkNLEB_C7NnLx5xOai1n-yPJK8Bl5CoTpjWB-OgQAx5pHaqWvD1CFG739PNk1S5zGM5oRyUj9S5kgzD1m6-mYsMiN2t0aVDfa1W2hg=s1352)

*M3 visual refresh: Sliders have a stop indicator, larger label text, and a vertical handle that narrows when pressed. Centered sliders start from the middle instead of the leading edge.*

> 图像说明：M3 visually-refreshed slider.

## Differences from M2

- **Color**: New color mappings and compatibility with dynamic color

![M2 slider.](https://lh3.googleusercontent.com/Pk0MvpOdtsXKqtGrDtdptACpoNI0G_KtuspemLmfLwN_sXtwqLzz9DyTsoAdmZdiB0atzJdgOH0Y9Xe5NQjEnasBAbFuVC9OarCsP6vvpto=s656)

*M2: Sliders have a circular handle and a small label when pressed*

> 图像说明：M2 slider.

![Original M3 slider.](https://lh3.googleusercontent.com/99dbjWSCoUdZcU7ZII6-f-cNCPHlz6icM70O07bs4vIrrIguXo_Ah4_74o4TKpbLHRlRpz9eV0-aoc2KBlpaPjdMhj78PhvWNIcR3U60e3U=s656)

*M3: Sliders have new color mappings and support dynamic color*

> 图像说明：Original M3 slider.

## Specs

<!-- canonical tab URL: https://m3.material.io/components/sliders/specs -->

## Variants

![3 variants of sliders.](https://lh3.googleusercontent.com/-UgZpnEJ6uET5STSdzpCWEydsoa9cfqtNAbzpuKX9-4jQ3d8IdU0EjRtpfgizjIX8I7XM-ETfXPEnfKi7XNZSQWJTTyKrLHjS95bsb6ZQc7smQ=s2048)

*Standard Centered Range*

> 图像说明：3 variants of sliders.

| Variant | M3 | M3 Expressive |
| --- | --- | --- |
| Standard | Available as “continuous” slider | Available |
| Centered | Available (web only) | Available |
| Range | Available | Available |
| Discrete | Available | Available as “stops” configuration |

## Configurations

![Orientation and size configurations of sliders.](https://lh3.googleusercontent.com/PUKZpvA88_wvpKTUHRmGx0XIOjDEUAFWbO14A9AMUDyX-mu0w9qTo7ywQTKCcm8ERhdQHoohHwHt3Z-Tqo29eVw4_KyVf3pn-Z-UIcsszrYc=s2048)

*Orientation: Horizontal, vertical Size: XS, S, M, L, XL*

> 图像说明：Orientation and size configurations of sliders.

![Optional anatomy configurations of sliders.](https://lh3.googleusercontent.com/QFc1hXc78XHCuqhH4no1fQLDRvSzLaW1K8El5jIW1v3K3sNXjMquxEGcaq22u48Mq5kCqGRoPSCD7m8H37sAwyP_XyI6xY4AJp2GGW3e7-hs=s2048)

*Inset icon Stops Value indicator*

> 图像说明：Optional anatomy configurations of sliders.

| Category | Configuration | M3 | M3 Expressive |
| --- | --- | --- | --- |
| Inset icon | No (default) | Available | Available |
| Inset icon | Yes | -- | Available |
| Orientation | Horizontal (default) | Available | Available |
| Orientation | Vertical | -- | Available |
| Size | XS (default) | Available | Available |
| Size | S, M, L, XL | -- | Available on Android Views (MDC-Android). Available as tokens on other platforms.* |
| Stop indicators | No (default), Yes | Available as “discrete” slider | Available |
| Value Indicator | No (default), Yes | Available | Available |

> *Configurations only available using tokens don’t have implemented presets in code. To change the size, swap the default size tokens md.comp.slider.**xsmall**.[...] with those of the desired size.

## Tokens & specs

Slider tokens are organized into a common token set, and token sets for each size. Switch token sets from the table’s menu. [Learn more about design tokens](/m3/pages/design-tokens/overview)

_Interactive component token table (component tokens) archived as `raw/source/dsdb/TOKEN_TABLE.0045edb815f2325e.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Anatomy

![6 elements of a slider.](https://lh3.googleusercontent.com/Tj-xqiQbRv2zhsiRQmk6ZkdhFwQgK6qEZx40m4TMy8W7B8ulEiPsHemm1KcY6ejMeYjYFnJF2GHGnWzVq-v8yDHTRon1k-oZGg9VuIa2C4Q=s2048)

*Value indicator (optional) Stop indicators (optional) Active track Handle Inactive track Inset icon (optional)*

> 图像说明：6 elements of a slider.

## Color

![9 color roles of a slider.](https://lh3.googleusercontent.com/CV3PfOlQdK3A_3O8RLyu_r-GjqW7NK-qgzQmKuo5M5tWBmI6eDGdNfq7p8bTvQbP1jYCpk8WaRktgSsCrKD9Lp1vbaeCtE2einRTw6e1J7dbGA=s2048)

*Slider color roles used for light and dark schemes: Inverse surface Inverse on surface Primary On primary Primary Secondary container On secondary container On secondary container On primary*

> 图像说明：9 color roles of a slider.

## States

![5 states of sliders in light and dark schemes.](https://lh3.googleusercontent.com/PgYCQrkBSJUOlzQMXu0BmIe16Fho4X9NdvdYYSOtE1tIl0aucZejoImkNIfdTpbPity3lWJxxg2WSoilrjogEOWTcVhxyGN0aYZl0sRWQuMpJA=s2048)

*Enabled Disabled Hovered Focused Pressed*

> 图像说明：5 states of sliders in light and dark schemes.

## Measurements

![Common slider padding and size measurements.](https://lh3.googleusercontent.com/WLMws1Xen6XFUKvbCJS2NM4jwTMVmQxFlh8QhTslZGI-TR2eoFPXUp-ck8i0FhO_U2cy0cW5qnNP6Qkrsu1kJ-eztl1sJ_o5lHzXSUtr4FAMPw=s2048)

*Padding and size measurements for common sliders*

> 图像说明：Common slider padding and size measurements.

![Slider padding and size measurements at each size configuration, XS to XL.](https://lh3.googleusercontent.com/FH3TsHZ1NpVLh--XKKb2ygB9rd0bgZ6ig1vGxWhQu5HOFVbk_8CXIxMAVdJnPxKj3fojh8jFh6qDqm41tD0R3YRaK0luWcktoURO5RZfBsuO=s2044)

*Padding and size measurements for XS, S, M, L, and XL sliders*

> 图像说明：Slider padding and size measurements at each size configuration, XS to XL.

| Attribute | XS | S | M | L | XL |
| --- | --- | --- | --- | --- | --- |
| Track height | 16dp | 24dp | 40dp | 56dp | 96dp |
| Label container height | 44dp | | | | |
| Label container width | 48dp | | | | |
| Handle height | 44dp | 44dp | 52dp | 68dp | 108dp |
| Handle width | 4dp | | | | |
| Track shape | 8dp | 8dp | 12dp | 16dp | 28dp |
| Inset icon size | -- | -- | 24dp | 24dp | 32dp |

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/sliders/guidelines -->

[▶ 观看视频：Sliders can adjust values in real time, such as image attributes](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm7m4gc9t-slider%20motion.mp4?alt=media)

> 图像说明：Photo editor with sliders labeled pop, sharpen, and denoise being adjusted.

## Usage

Sliders are used to select values along a track. They’re ideal for adjusting settings such as volume and brightness, or changing the intensity of image filters.
Sliders can use icons or labels to represent a numeric or relative scale.

![Sound settings screen with continuous sliders labeled call volume and alarm volume.](https://lh3.googleusercontent.com/tj_Q4BWFBSUHyS41ExlpCw7p2ffd2Hw-RxZ12ZKkurmkdxq_3C9APi2FznpuodI1BSZKBRgtB5kju8bwGnSq6IRx-Gs9XqDtjFnfcKsbKKU=s1352)

*Use sliders to pick a value from a range, like volume loudness*

> 图像说明：Sound settings screen with continuous sliders labeled call volume and alarm volume.

Changes made with sliders must take effect immediately, so people can understand the effects of their selection as they're moving the slider.

[▶ 观看视频：Selection changes are immediate](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm7llbz94-GM3_Expressive_Slider_guideline_3b_IA_V02%20.mp4?alt=media)

> 图像说明：The brightness slider changes the screen’s brightness in real time.

There are three different variants of sliders: **standard**, **centered**, and **range:**
Standard sliders select one value from a range of values. Use this when the slider should start from zero or the beginning of a sequence.

![Horizontal standard slider with an end stop indicator.](https://lh3.googleusercontent.com/VoER8tHR7Dotq-grySlUAt7Jj5NXRlwQjbT2ZeiGkBXj3PH2SfSWsVVDyB41DpEcX9dN9XhrjRKuUwCLvfJSCZr7_poPXAs-hCcFK_kZZWQs=s656)

*Horizontal standard slider*

> 图像说明：Horizontal standard slider with an end stop indicator.

![Vertical standard slider with an end stop indicator.](https://lh3.googleusercontent.com/1COiAxLQig3QJOQDLz0IodoYTl2lLwDyBm3DEG413qPy2SrdJlD0cRurOCW8Y-HUHm2tLIFrhbh-0NGAwVhW_BFQ-cXI0nV6s_lbOg1VzMo=s656)

*Vertical standard slider*

> 图像说明：Vertical standard slider with an end stop indicator.

Centered sliders select a value from a positive and negative value range. Use this when zero, or the default value, is in the middle of the range.

![Horizontal centered slider with a negative value and visible stop indicators at each end.](https://lh3.googleusercontent.com/h9Od0067udP2zqTBpGpJH8S2E2ltqyJ2dtECl5K2FEhv3ZFEG0KhyZ-iuTBgCp98bR53RjijhdWceaDpkIFWUMEozYbYCYEodFmpA1w1ssD8DQ=s656)

*Horizontal centered slider*

> 图像说明：Horizontal centered slider with a negative value and visible stop indicators at each end.

![Vertical centered slider with a negative value and visible stop indicators at each end.](https://lh3.googleusercontent.com/BODEp5u3k9zg9twjuCu7zQyQVAdIQyNZrldNqtH6Y5fXVbZqb9hagn6uEgUtkq6YiOthu4FuW32V3L0IosgriZD3SAy8cV18mexGhHdUFKJhXA=s656)

*Vertical centered slider*

> 图像说明：Vertical centered slider with a negative value and visible stop indicators at each end.

Range sliders select two values on one slider to create a range. Use this when defining a minimum and maximum value.
Avoid using range sliders vertically, as this can add too much cognitive load. People are used to most sliders being horizontal.

![Horizontal range selection slider with 2 values selected, and a stop indicator at each end.](https://lh3.googleusercontent.com/QyhONX3GJvsiubO9szbkO1BRMq0bTHcdHvolwWH6vmvOHmhl547-bpOjbSCNURlF6LFPOAikcspxTeylYhEVwrVmHsvcf94mEZjFHGE7oZ8=s656)

*Horizontal range slider*

> 图像说明：Horizontal range selection slider with 2 values selected, and a stop indicator at each end.

![Vertical range slider with 2 values selected, and a stop indicator at each end.](https://lh3.googleusercontent.com/LeTaxu098meuDMozhyYj0Fz9KP7xVM-ebczAE3mi4Hjn0Ll843VmHXnRA8ejm-SX1KY2gK_AsW7tJ0LZC377fCAo0_7abF3KKG3jfzfFw-bw7A=s656)

*Because of the additional cognitive load of a range slider, avoid using it in vertical orientation.*

> 图像说明：Vertical range slider with 2 values selected, and a stop indicator at each end.

## Anatomy

![6 elements of a slider.](https://lh3.googleusercontent.com/b72jL0uKa4-E3nKydrs0dYMCVbi2LcqHdkZC1dsojWVHxN4DFTpmFNEq9a8PwHB1cIp4GeSYQShWSsOrQs680vummsEP0VJQkyAJYdY9HKhM=s2048)

*Value indicator (optional) Stop indicators (optional) Active track Handle Inactive track Inset icon (optional)*

> 图像说明：6 elements of a slider.

### Track

The track shows the full range of values that can be selected on the slider. It has two sections: active and inactive.

- The **active**section of the track is from the minimum value to the handle. For range sliders, the active track is between the two handles.
- The **inactive** section of the track is from the handle to the maximum value, or outside the two handles of a range slider.

For left-to-right (LTR) languages, the values increase from left to right. For right-to-left (RTL) languages, this is reversed.

![Sliders for font size and display size with stop indicators along the track.](https://lh3.googleusercontent.com/yLyoU8W9eyW4D5ux7_sHKm4Nt3riRULvE9rV1y1Qmk59SnL4OygF8T7p5UrOps6ee7FDpjCekWGGzi-Joz6xrDzp2n6UYhbxHQJ21zWV-O6K=s1352)

*The track on a slider shows the available range*

> 图像说明：Sliders for font size and display size with stop indicators along the track.

### Handle

The handle can be moved along the track to choose a value.
When sliders have two handles, the handles choose the minimum and maximum values in a range.
The handle changes shape to indicate when it’s pressed.

![The handle is a vertical line on the current value of the slider. It shrinks in width when selected.](https://lh3.googleusercontent.com/QA831k0gkGrLur_MHbT0E5x0JIevjd80rBQWnLAQYx0HuwjwfphUQAwPe1KDav89YcNXXpp78r9_XtudTZY84WduOSw1PFcK1iFAQuQ_FHcY=s656)

*A handle changes shape when it's being pressed or dragged*

> 图像说明：The handle is a vertical line on the current value of the slider. It shrinks in width when selected.

![2 unselected handles on a slider with range selection.](https://lh3.googleusercontent.com/iS019tlcI-3IOA5yBSYGxHXbQYAY8S_6nLAHfyHpv1Rkt1F72iVStMbBtZhQUqUDjwbkgxi6IRgc7XqE34VWRKjdmQ9Cj5yj3zHltrpSNxpx8w=s656)

*Two handles are used for sliders with range selection*

> 图像说明：2 unselected handles on a slider with range selection.

## Configurations

### Value

The value displays the specific value that corresponds with the handle’s placement. 
A value appears when interacting with the corresponding handle. For range sliders, only one value should be shown at a time.
If the value is shown elsewhere, the indicator is not required.

![A value of 50 is above a slider handle in the middle of the track.](https://lh3.googleusercontent.com/of0MmF2c2kJOYBkQhxfnY91OGWiQgep4Nt4GKzCjCyHRzfPt9t171DGsDEgW3QX27_Pj5kBedqxr66rL1B_xYNA-Rzy000D3D_0StAzblUA=s656)

*A value can appear while the handle is being pressed or dragged*

> 图像说明：A value of 50 is above a slider handle in the middle of the track.

![A value of 75 is above the pressed range slider handle. The unselected slider doesn’t show the value.](https://lh3.googleusercontent.com/sDw_hsgblmCDHyr1m5du3pKQmAWiQujOpUt4fDWiMx-sU2FCMLVPA82Hdagww74yZm16ObIJQdnIH_3hv_hxfIEYyYFkeEVpPMveKSKswfj4=s656)

*For range sliders, the value only appears on one handle at a time*

> 图像说明：A value of 75 is above the pressed range slider handle. The unselected slider doesn’t show the value.

Instead of showing the built-in value label, a separate text input field can be added outside of the slider. If this is added, the slider and value in this text field should automatically update to match each other.

Make sure people can tab to the text field directly after the slider.

[▶ 观看视频：Use Tab to navigate to values that are shown outside the slider, like a text input field](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flx2tgm3i-GM3-Components-Sliders-3-v01.mp4?alt=media)

> 图像说明：Navigating to an adjacent text label, changing the value to 100 using arrow keys. The slider auto-updates based on input value.

### Stop indicators

Stop indicators show which predetermined values can be chosen on the slider. The slider handle snaps to the closest stop. 
Avoid having too many stop indicators on a slider, because it can become visually crowded and difficult to adjust the value.
All sliders have stops at the end of the inactive track to ensure at least a 3:1 contrast with the background. If the inactive track has this level of contrast already, the end stops can be removed.

![Stop indicators are equally spaced out on a slider.](https://lh3.googleusercontent.com/iEYSfh56kCY9qCVp8LkUlWqnRk03TZ4vbZiEzHTNwQeYTo8GFMEG2SkokZPNv05PV1BZEMN_INV7KeyuxvfclAOMwPSzXxkfg6Yh7eZQFm8=s1352)

*Stop indicators show each available value on a slider*

> 图像说明：Stop indicators are equally spaced out on a slider.

Icons or text can be added outside the slider to indicate the range of values and make the slider more accessible. This can be used instead of a stop indicator.

![Plus and minus icons on each end of the slider.](https://lh3.googleusercontent.com/2-S53xWn7oTLTBGbarp2GjntQAGHUjcoohEgTzcI5qbo5Ltwe2Lf40d5sRE2tUCYV-4TUJqL9parv6Nr9tBTFRNpnaMSN8TRgBhNC-Hemew=s1352)

*Plus and minus icons, or text, can be added to the left and right of the slider*

> 图像说明：Plus and minus icons on each end of the slider.

### Orientation

Sliders can be oriented either horizontally or vertically, depending on what is best for your use case.

![Horizontal slider.](https://lh3.googleusercontent.com/LZ3lBhJcgXgGnkew9m78ffUmaE6ZKopwVYqiOUOHWot_pRUaBLqR09bJkwyTqQevQcQJ20Qc6AKY69J0J-ui68bzYtsBb2UZZQiaaWXEWBA=s656)

*Standard slider in horizontal orientation*

> 图像说明：Horizontal slider.

![Vertical slider. Zero is at the bottom.](https://lh3.googleusercontent.com/gejUyFwK4HJbvGrACV-IOU8x2_F0l-aPFSPpU-lXFa6o807emSZnN25oDIAXJzcD65aSNJH9QiI8jSl7AbNB8eHuZQNj_vlZxTr_15Xw7zk=s656)

*Standard slider in vertical orientation*

> 图像说明：Vertical slider. Zero is at the bottom.

### Inset icon

Standard sliders that are M, L, or XL can include an icon within the track. This icon should illustrate what the slider controls. Avoid adding inset icons to XS or S sliders.
When there’s not enough space for the icon on the active track, like at a low value, the icon moves to the inactive track.
Consider swapping which icon is displayed at zero, like a volume icon becoming a mute icon.

![Inset icon on the active track when the handle is at 50%, and on the inactive track when the handle is at 0.](https://lh3.googleusercontent.com/_0HJ0hoGEUnQjznMblydTLa5KK-BmxC7j_SIpEbQivO5CuzOE-elA7e3tDtpKnZZlyT9PJQThFHNGGyWOE5VVcF1CERYuOBhZzsQugn6nqMl=s656)

*Inset icons change placement based on the handle*

> 图像说明：Inset icon on the active track when the handle is at 50%, and on the inactive track when the handle is at 0.

![An inset icon on an XS slider. The icon bounds are cut off by the slider container.](https://lh3.googleusercontent.com/5DwKyOLRSqLXrCQnILLbMnujco5UVQgtAE5SRII_gC6tbsWebkYcrETkqeKdWu6rfftR9qPi-a9AtkC607NhY0VeTWvM05UYSetYA5pIF7-ueg=s656)

*Don’t use an inset icon with sliders that have track thicknesses under 40dp*

> 图像说明：An inset icon on an XS slider. The icon bounds are cut off by the slider container.

Don’t use inset icons on centered or range sliders. It makes it unclear where the start of the slider is.

![Centered slider with an inset icon on one end, and a stop indicator on the other.](https://lh3.googleusercontent.com/Odax3aWOUvivoLCHWQilGijkyAn-ot3YpKmB4rdiz5XtiRNzeEckLlConC20CaerZ_oY22mpj-gt6t_uShOAv_QMlw-Zz9noGEiyQTwKtCtuEw=s656)

*Don’t use an inset icon on a centered slider*

> 图像说明：Centered slider with an inset icon on one end, and a stop indicator on the other.

![Range slider with an inset icon on one end, and a stop indicator on the other.](https://lh3.googleusercontent.com/sNbeJEih6Eo8GTSsm1NFoY_TLqQTzCXKHHlihPW2kec4PuZfi1iJe2v5czYXZvgheYVQ1oWCBvCG7t_gPbcMF845lRoi8q1emQWGLEdufdaP=s656)

*Don’t use an inset icon on a range slider*

> 图像说明：Range slider with an inset icon on one end, and a stop indicator on the other.

### Size

Sliders come in different sizes: XS, S, M, L, and XL. Use larger sizes to increase the targets and provide a larger visual emphasis.
The active and inactive tracks should always be the same size.

![5 sizes of sliders.](https://lh3.googleusercontent.com/b0P0WS2tnSW3UNAnd60HdxrR4G_olDp35JQhQfDXBnbvay-AR4sKsTUIVhEtiUpJWfd3UgwxlnkOCyKnV46r0L8McwOnRHcuHpragQJYREJR_g=s1352)

*XS: 16dp S: 24dp M: 40dp L: 56dp XL: 96dp*

> 图像说明：5 sizes of sliders.

XL sliders should be reserved for hero moments, where the slider itself is the most important element on the page.

![An XL slider used to adjust living room temperature on mobile. No other controls are on screen.](https://lh3.googleusercontent.com/YIPi7gMbuy2I8wl6Kktti7ctpaleCeZXs4FJMcadvhSTD27-YWTkcWPfPZKvrfJyBEx4mjH6fyooCRmqrep-u5rheLMjpkr9nPQ5rCoXJm0_=s1352)

*XL sliders should be the focus of the page*

> 图像说明：An XL slider used to adjust living room temperature on mobile. No other controls are on screen.

## Behaviors

### Select & drag

Select a value by dragging the handle.

[▶ 观看视频：Standard slider : The handle drags smoothly](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flx2tddmn-GM3-Components-Sliders-4-1-v01.mp4?alt=media)

> 图像说明：Slider handle moves smoothly. The value increases and decreases by single digits.

[▶ 观看视频：Slider with stop indicators: The handle snaps to the closest stop indicator while dragged](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flx2tdv5o-GM3-Components-Sliders-4-2-v01.mp4?alt=media)

> 图像说明：Slider handle snaps to the nearest multiple of 10 when moved.

### Select jump

Select a value by selecting part of the track.

[▶ 观看视频：Standard slider : The handle moves to the selected location](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flx2tec5h-GM3-Components-Sliders-5-1-v01.mp4?alt=media)

> 图像说明：Slider handle moves smoothly to selected value of the slider.

[▶ 观看视频：Slider with stop indicators: The handle moves to the closest stop indicator](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flx2tep43-GM3-Components-Sliders-5-2-v01.mp4?alt=media)

> 图像说明：Slider handle moves smoothly to the closest stop indicator value.

### Select & arrow

Select a value using the keyboard.
**Tab:** Focus lands on handle 
**Arrows:**Selected value increases or decreases by one value or stop indicator
**Space & arrows:** Selected value increases or decreases by a larger interval or stop indicator

[▶ 观看视频：Standard slider : The handle moves one value](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flx2tf2t6-GM3-Components-Sliders-6-1-v01.mp4?alt=media)

> 图像说明：Tab selects the slider, and arrow keys move the value by 1.

[▶ 观看视频：Slider with stop indicators: The handle moves to the next stop indicator](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flx2tffc3-GM3-Components-Sliders-6-2-v01.mp4?alt=media)

> 图像说明：Tab selects the slider, and arrow keys move the value by 10.

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/sliders/accessibility -->

## Use cases

People should be able to do the following using assistive technology:

- Navigate to a slider
- Select a range by controlling a handle along a track
- Get appropriate feedback based on input type

## Interaction & style

The slider handle shrinks in width and the value appears to provide a visual cue to the user that the handle is being pressed.

**Touch**

When tapped or dragged, the handle width shrinks to provide interaction feedback, and the value appears.

**Cursor**

When hovered, the cursor changes. When clicked and dragged, the handle width shrinks, and the value appears.

[▶ 观看视频：The slider handle changes width during interaction](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flx2tjccg-GM3-Components-accessibility-Sliders-1-v01_1.mp4?alt=media)

> 图像说明：Dragging a slider using a mouse cursor and by touch. Handle width shrinks when dragged.

### Focus and navigation

Initial focus lands directly on the handle, since it’s the primary interactive element of the slider.

The slider value can then be adjusted using the arrow keys or other keyboard navigation options.

[▶ 观看视频：Use arrow keys to change the slider value](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flx2tk5qd-GM3-Components-accessibility-Sliders-2-v01.mp4?alt=media)

> 图像说明：Using keyboard navigation on a slider. Tab to the handle, and use arrow keys to change the value.

## Color contrast

Use visual anchors so the end of the slider’s inactive track has at least 3:1 contrast with the background. The stop indicator makes the end easily visible on most backgrounds.

![The inactive track has contrast below 3:1 with the background. The stop indicator is above 3:1. Slider is accessible.](https://lh3.googleusercontent.com/qF5mHxBC6SQCKmkCushCvHSogAB3KJT7--bUpn4M2Mewt9SLjPKfUg2FmlFIYefYYiqAaGe5wkhuU5NPNm4ZneKFCpcaNiCIa1ii58uUmA8=s1352)

*A stop indicator on the inactive track makes it easier to identify the end of the slider on a low-contrast background*

> 图像说明：The inactive track has contrast below 3:1 with the background. The stop indicator is above 3:1. Slider is accessible.

Alternatively, icons or other elements that have a 3:1 contrast with the background can be used to indicate the ends of the slider’s inactive track.

![The inactive track has contrast ratio below 3:1 with the background. The icon is above 3:1. The slider is accessible.](https://lh3.googleusercontent.com/o36LIflzjo-rkh9FYUyZBfilyCqWxee3PHuc20rERBLtzixOshS48ChKk6pn69lRxmHpUslUYeumdTyIirJu8uf3bzL-a7TuVLdw9MTpvHt3=s1352)

*Icons make it easier to identify the ends of the slider on a low-contrast background*

> 图像说明：The inactive track has contrast ratio below 3:1 with the background. The icon is above 3:1. The slider is accessible.

## Keyboard navigation

| Keys | Actions |
| --- | --- |
| Tab | Moves focus to the slider handle |
| Arrows | Increase and decrease the value by one value or one stop indicator |
| Space & Arrows | Increase and decrease the value by one interval or one stop indicator |
| Home or End | Set the slider to the first and last values on the slider |

## Labeling elements

The accessibility label for a slider is typically the same as the slider's adjacent text label. It should have the **slider** role.

![Annotated aria tags of a slider.](https://lh3.googleusercontent.com/5wddVAAIrQqXhO4LAzbT_A-SDRTd2U5ONg2921c9dnx8eJ8vYfikSXfDM3cylQ1lNb4tEpYoIezyBOg6D2Sz4l5hfccfxlFr25X2xFnkqUta=s1352)

*A slider’s accessibility label should match the adjacent UI text*

> 图像说明：Annotated aria tags of a slider.

If the UI text is correctly linked to the slider, assistive tech (such as a screenreader) will read the UI text followed by the component’s role.

![Annotated aria tags of a slider with stepper icons.](https://lh3.googleusercontent.com/taTbxM9KQKnKy33S8K7RP3skwd7dfQNs2qlwtnNawDyF7lEG6hK20rS8ZZr4M4y2f9gAJ5rZWEl42CVBuz4GrotjKbVLd6g0EMexxc37fOdAIg=s1352)

*Icon buttons placed outside the slider should have the button role*

> 图像说明：Annotated aria tags of a slider with stepper icons.
