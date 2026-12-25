# Progress indicators

> 来源：https://m3.material.io/components/progress-indicators ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-07-29T13:37:47.883Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/progress-indicators/overview -->

- Two variants: linear and circular
- Use the same configuration for all instances of a process (like loading)
- They capture attention through motion
- Option to apply a wave to the active track for use cases that would benefit from increased expressiveness

![8 progress indicators configured to show different thickness and shape.](https://lh3.googleusercontent.com/iDlO-T3oRRbtfF455dz_RBEoT_F1wAypNz-WyiNUEegXYAbBX4Udb4bz4Id9bWxa7pKdrqiQDGTr_RPMdKbvG4SeHuNqDqHBJhx7Y9RSu1TWzw=s2048)

*Linear and circular progress indicators have visual configurations for shape and thickness*

> 图像说明：8 progress indicators configured to show different thickness and shape.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Android / MDC | Android Views (MDC-Android): Expressive | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/ProgressIndicator.md) |
| Android / MDC | Android Views (MDC-Android) | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/ProgressIndicator.md) |
| Jetpack Compose | Jetpack Compose: Expressive | Available | [打开](https://developer.android.com/reference/kotlin/androidx/compose/material3/package-summary#LinearWavyProgressIndicator(androidx.compose.ui.Modifier,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.drawscope.Stroke,androidx.compose.ui.graphics.drawscope.Stroke,androidx.compose.ui.unit.Dp,kotlin.Float,androidx.compose.ui.unit.Dp,androidx.compose.ui.unit.Dp)) |
| LIT_IMPLEMENTATION | Web: Expressive | Unavailable | — |
| LIT_IMPLEMENTATION | Web | Available | [打开](https://github.com/material-components/material-web/blob/main/docs/components/progress.md) |
| Jetpack Compose | Jetpack Compose | Available | [打开](https://developer.android.com/develop/ui/compose/components/progress) |
| Flutter | Flutter | Available | [打开](https://api.flutter.dev/flutter/material/ThemeData/useMaterial3.html) |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |

## M3 Expressive update

**Aug 2024**

The progress indicators have configurations for height and wavy shape. Choose the visual style that best fits your product. [More on M3 Expressive](https://m3.material.io/blog/building-with-m3-expressive)

- Track height: Configurable
- Shape: Wavy

[▶ 观看视频：Progress indicators have a new rounded, colorful style, and more configurations to choose from, including a wavy shape and variable track height](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0qvxgu6-Progress-Indicator-Overview.mp4?alt=media)

> 图像说明：Progress indicators used when loading a page and for processing a payment.

## Previous updates

**Dec 2023: Non-text contrast (NTC)**

- Anatomy: Added an end stop indicator to improve accessibility
- Contrast: Higher contrast between track and active indicator to enhance the perception of progress
- Motion: New motion behavior
- Shape: Rounded corners

![GM3 linear and circular progress indicators](https://lh3.googleusercontent.com/CZyMPuWTDWW9fWSwuM7MKfGgRjgs8w89rvMQpQBGGQmFxNmzPSLiIhW_n319WrTr0cI1fE-IRNLFVCKCvuAVoaW_velop8ETrR65Xve1kKBf6w=s1352)

*Progress indicators have a new rounded, colorful style*

> 图像说明：GM3 linear and circular progress indicators

## Differences from M2

**July 2022: Added to Material 3**

- **Color:** New color mappings and compatibility with dynamic color

![M2 linear and circular progress indicators.](https://lh3.googleusercontent.com/cCag8Pj7KwfOGEcMHr_VWYKSgOTVNrJLmHoL57Kbf2sQrLpkRq83smPYlBFETPbRVfAVqDVuKtuhC8AtKgoDrxlV_xseHy_2fV9XGyZeaY8=s1004)

*M2: Progress indicators have a boxier, neutral style*

> 图像说明：M2 linear and circular progress indicators.

![M3 linear and circular progress indicators.](https://lh3.googleusercontent.com/SOGhrUpUAfRggqEOkbIbWOFrtGx5M9N1okQmd3s3hKux-4PxS4YZ4IDSqLxf3C_NzE18_1eR7mbNyCneaKZB8pCcaPPUcTTL4fWQlf4Fmo0m=s1004)

*M3: Progress indicators are compatible with dynamic color*

> 图像说明：M3 linear and circular progress indicators.

## Specs

<!-- canonical tab URL: https://m3.material.io/components/progress-indicators/specs -->

## Variants

![2 variant of progress indicators.](https://lh3.googleusercontent.com/fLmSSW0vCAz72TSdfqeo9FQY5YlgLT7ktKAZkxs-FEetsANoory1UPDxRd3-jESQSkUeq6xuwEtp1NcR52Mih2QQQiprYecoJ-XI0SDBaL1T=s2048)

*Linear progress indicator Circular progress indicator*

> 图像说明：2 variant of progress indicators.

| Variant | M3 | M3 Expressive |
| --- | --- | --- |
| Linear progress indicator | Available | Available |
| Circular progress indicator | Available | Available |

## Configurations

![4 configurations of the linear determinate progress indicator.](https://lh3.googleusercontent.com/Cf6AdPUEQffL-k5D1on9M3H1oyAGh20uJyfa7sbOwip6oRPvmqv7u2MSLKrH70PpyL0bCJdy2fGRNg_13JG9imoQdIMm8935YUMQXQxATKeocA=s2048)

*Behavior: Determinate and indeterminate Thickness: Default (4dp) and variable Shape: Flat and wavy*

> 图像说明：4 configurations of the linear determinate progress indicator.

| Category | Configuration | M3 | M3 Expressive |
| --- | --- | --- | --- |
| Behavior | Determinate (default), Indeterminate | Available | Available |
| Track thickness | Fixed (4dp) | Available | Available |
| Track thickness | Configurable | -- | Available |
| Shape | Flat (default) | Available | Available |
| Shape | Wavy | -- | Available |

## Tokens & specs

Browse the component elements, attributes, tokens, and their values. [View baseline tokens](/m3/pages/progress-indicators/specs#c6f484b0-2bc6-4d37-bd75-f859a35a3594)

_Interactive component token table (Progress Indicator - Common, Progress indicator - Linear, Progress indicator - Circular) archived as `raw/source/dsdb/TOKEN_TABLE.6f51f7ab7775a392.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Anatomy

![3 elements of a progress indicator.](https://lh3.googleusercontent.com/d1mWcS4gytQf_XcgwvUqsNTf47P5BT9PUo-Ivi-7Ld1_Vc_HAtLGPARxwbqUcN7gdc-JH4iXM0nRH1374g23CnABP7i8eP9CnGq6UNpAnJ4=s2048)

*Active indicator Track Stop indicator*

> 图像说明：3 elements of a progress indicator.

## Color

![2 color roles of a linear progress indicator in light and dark themes: the active indicator and stop indicator are primary and the track is secondary container.](https://lh3.googleusercontent.com/CrzKce-9x2GrD2SOdyYCmDhdK37XcZoiMv9mT6N0NjUybL1GwXLN52_LbXb1AKfzmLUna1jMew5x0skKpMBEHrBJ82d-tJRr5DvoaUeR_J4=s2048)

*Progress indicator color roles used for light and dark schemes: Primary Secondary container*

> 图像说明：2 color roles of a linear progress indicator in light and dark themes: the active indicator and stop indicator are primary and the track is secondary container.

## Measurements

Wavy indicators use **amplitude** and **wavelength** to determine the shape of the wave. The height is the overall container height.

![Definitions of wave measurements for height and amplitude.](https://lh3.googleusercontent.com/Aii3LLGqfr5jLHSdMLKx4rMUceBixyyXu77IqvYcUoMGwV8MxqqZgcB0XU6nx7GpVeU7_sqdq6ScJE4eic6v4dP1Abaq4TtF3MSZNxB2HifI=s1004)

*Amplitude measures from the center of the resting position to the center of the peak*

> 图像说明：Definitions of wave measurements for height and amplitude.

![Definitions of wave measurements for wavelength.](https://lh3.googleusercontent.com/hYbEOpy3GfIuFxLUfMLU_r3VijC9KNldOlFhXM3oEYputn_p6YvzArLiC3dZWgzuuzVOfrsX2LUhP6BQP57NF_RD265PRui1VtLzxURvCDzMOg=s1004)

*Wavelength measures the distance between two adjacent peaks*

> 图像说明：Definitions of wave measurements for wavelength.

![Linear progress indicator measurements.](https://lh3.googleusercontent.com/M-64WwKIqgmV6lWqTh7Ar7vJuUsvjqLTnOJcMLrFPbW4nxRmYITD4GbXXEGCjwK2eJLUBGlfD1rtb86saREi68enxN3Galq9ZUPa-pgFIm-QlA=s2048)

*Size measurements for linear progress indicators. The thicker variants are provided as sample measurement for makers to adjust the default version based on their use cases.*

> 图像说明：Linear progress indicator measurements.

![Circular progress indicator measurements.](https://lh3.googleusercontent.com/8oX70XRFeRqxFH1vBkx8z4hy6nKrvShQvQsQuR8emIWoXRKU8OWnK5pdFx-Q8ZwF0d4w8qDLi5NqPYAqxekWoHy9ytjz-lz7Leo9TFNlWU8s=s2048)

*Size measurements for circular progress indicators. The thicker variants are provided as sample measurement for makers to adjust the default version based on their use cases.*

> 图像说明：Circular progress indicator measurements.

![4dp padding on the left and right of the linear progress indicator.](https://lh3.googleusercontent.com/6_sdBcuvKe2j9XDUC70bzaxi8QsZW1507V6pQ9ZQstst3B_Y8w26_5Yuz504uIxL_GcrMfNhJFvNiQotKPPEPlRgCczoR5ys0e8wM7Lv6L19=s2048)

*The linear progress indicator is inset from the edge of the screen by 4dp*

> 图像说明：4dp padding on the left and right of the linear progress indicator.

## Baseline tokens

The circular and linear progress indicator had separate token sets. These are no longer recommended.

_Interactive component token table ([Deprecated] Progress indicator - Circular, [Deprecated] Progress indicator - Linear) archived as `raw/source/dsdb/TOKEN_TABLE.6f51f7ab7775a392.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/progress-indicators/guidelines -->

[▶ 观看视频：Progress indicators communicate the status of an ongoing process](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm37ri5xn-Progress-Indicator-A_1.mp4?alt=media)

> 图像说明：Primary colored horizontal line fills a contrasting track from left to right and reaches the end when the app is loaded.

## Usage

Use progress indicators to show the status of ongoing processes, such as loading an app, submitting a form, or saving updates.

When multiple items are loading, use a single progress indicator to show progress for the group. Don’t add progress indicators to every activity.

[▶ 观看视频：Indicate overall progress of a group of items](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0h3mssg-Progress-Indicator-B.mp4?alt=media)

> 图像说明：One progress indicator showing the loading progress for a page of podcasts.

[▶ 观看视频：Don’t show the progress of each activity in a group](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0h3n5x5-Progress-Indicator-C.mp4?alt=media)

> 图像说明：Two progress indicators showing the loading progress of two podcasts.

Choose a loading or progress indicator that corresponds to the expected wait time and kind of process.

If the wait is very long, consider allowing people to navigate away from the page while the process finishes up.

| Expected wait time | Recommendation |
| --- | --- |
| Instant (under 200ms) | No indicator |
| Short (between 200ms and 5s) | Loading indicator |
| Long (Over 5s) | Progress indicator |

[▶ 观看视频：Instant (under 200ms): Display the content immediately](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0h3nu79-Progress_Indicator-C.mp4?alt=media)

> 图像说明：Screen without latency without progress indicator.

[▶ 观看视频：Short (between 200ms and 5s): Use a loading indicator](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0h3o5um-Progress_Indicator-D.mp4?alt=media)

> 图像说明：Screen with slight lag with loading indicator.

[▶ 观看视频：Long (over 5s): Use a progress indicator](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm37rcxcs-Loading-Indicator-E_2.mp4?alt=media)

> 图像说明：Screen with long lag and progress indicator.

There are two variants of progress indicators:

1. Linear
2. Circular

**Linear** indicators are best when placed on the edge of a container.

**Circular** indicators are best when centered in an element.

A process should be represented by the same variant of progress indicator throughout the product. For example, if refreshing uses a circular indicator in one place, it should use circular indicators everywhere.

![1. A primary colored horizontal line fills a contrasting track from left to right. 2. A circle appears from 0 to 360 degrees.](https://lh3.googleusercontent.com/2BFKeV_v-JXYfQGrJ7EnlzDHqWdXnkslfcEOzdPOVw06MWzWjSqQAl8dzfYfflW2qJKgACtxjIihQbehoT22S6DF6hFO_KfNPw9tPE8H32IB=s1352)

*Linear indicator Circular indicator*

> 图像说明：1. A primary colored horizontal line fills a contrasting track from left to right. 2. A circle appears from 0 to 360 degrees.

Progress indicators behave differently based on the time of progress being tracked:

- **Determinate**: Known progress and wait time
- **Indeterminate**: Unknown progress and wait time

When using a **determinate** indicator, the indicator must accurately represent the progress of what it's measuring.

Use **indeterminate** indicators to show that a process is happening, but the wait time is unknown.

[▶ 观看视频：Determinate progress indicators fill from 0% to 100% Indeterminate progress indicators move along a fixed track, growing and shrinking in size](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0qw0hzu-Progress-Indicator-G.mp4?alt=media)

> 图像说明：Linear and circular progress indicators show both determinate and indeterminate progress.

As more information about a process becomes available, a progress indicator should change from **indeterminate** to **determinate**.

[▶ 观看视频：A linear progress indicator changes from indeterminate to determinate while loading a screen](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0qw2h3o-Progress-Indicator-K.mp4?alt=media)

> 图像说明：On a track, a contrasting primary-colored horizontal line grows and shrinks, then fills it from left to right as app loads.

## Anatomy

[▶ 观看视频：Active indicator Track Stop indicator](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0qw333o-Progress-Indicator-H.mp4?alt=media)

> 图像说明：1. The track is a horizontal line. 2. A primary colored line over the contrasting colored track is the progress indicator.

### Active indicator

The active indicator shows the progress that has been made so far.

In indeterminate processes, it grows and shrinks along the track repeatedly.

[▶ 观看视频：Linear indicators animate from the leading to the trailing edge along the track. Circular indicators animate from the top of the track, clockwise by default.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0qw3uto-Progress-Indicator-I.mp4?alt=media)

> 图像说明：A primary colored horizontal line fills a contrasting line from left to right.

The active indicator appears as soon as progress begins. At low percentages where space is limited, this should appear as a dot to help people understand that there’s progress underway.

![A linear and circular progress indicator at 1% progress, where the active indicator has only just appeared.](https://lh3.googleusercontent.com/UpTB2bIfAJHvY0cL6fSxkPQQHfkohSdIz0Xi5oxWz-WtmQFvft2L0Br5xrtAONWtwfgfWv5plrtQ_mE2Bs4SWA8lqJ-14IMUPQl4aLCKA2mv=s1352)

*When progress first begins, the active indicator appears as a dot*

> 图像说明：A linear and circular progress indicator at 1% progress, where the active indicator has only just appeared.

The active indicator has two shape options: **flat** and **wavy**. Use the shape that best fits the product’s tone.

The wavy shape can make longer processes feel less static and is best used when a more expressive style is appropriate.

When using the wavy shape, the overall height of the component changes. At very small sizes, the wavy shape may not be as visible.

[▶ 观看视频：Wavy linear indicators increase the height of the overall container](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0qw4l6g-Progress-Indicator-J.mp4?alt=media)

> 图像说明：Examples of flat and wavy active indicator.

### Stop indicator

The stop indicator is a 4dp circle that marks the end of a linear determinate progress indicator to meet Material's accessibility standards.

It's not used for indeterminate or circular progress indicators.

The stop indicator is required if the track has a contrast below 3:1 with its container or the surface behind the container.

![A primary colored horizontal line fills a contrasting line from left to right.](https://lh3.googleusercontent.com/b_LKinQRNaLogCs9VyU0B-z9atv0_ZBsVk4BMmwDBuSYL2IffPnE8XL-2VsCozilR-9F40ezzA1qx9ssW4Xfrcwnhv0065jBZrXm37DiCIyi=s1312)

*Use a stop indicator when placing the progress indicator inside a container with low contrast*

> 图像说明：A primary colored horizontal line fills a contrasting line from left to right.

![An invisible circular track fills with color from 0 to 360 degrees.](https://lh3.googleusercontent.com/o5FHjeOfPCm4QX_ZJs_-Cu4fS_CyjwtK1Ta4BA_koT4jUN4I0VHNhAcSpbqH1UbE6N0T5XsPOPwn6tLZFESz3lBM17F1_a7SvRHyk57EZrf8=s1312)

*Only remove the end stop indicator if there's a visual contrast of at least 3:1 with surrounding surfaces*

> 图像说明：An invisible circular track fills with color from 0 to 360 degrees.

## Placement

Place a linear progress indicator along the edge of a container that’s loading. If the container changes shape, place it on the edge that animates. It can also be placed in the middle of a container.

Use a single progress indicator at the top of a page to show progress of the whole group. Don’t add one for every element unless they’re activated independently.

[▶ 观看视频：When at the top of a screen, a progress indicator shows that all of the page content is loading](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0qw57zf-Progress-Indicator-L.mp4?alt=media)

> 图像说明：Progress indicator at top of screen, indicating page content is loading.

[▶ 观看视频：When attached to a card, a progress indicator shows that just the card content is loading](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0qw6vq0-Progress-Indicator-M.mp4?alt=media)

> 图像说明：Progress indicator on a card, indicating that the card's content is loading.

[▶ 观看视频：A progress indicator on the expanding edge of a card shows that the edge may expand to show the loaded content](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm37rivp2-Progress-Indicator-N_1.mp4?alt=media)

> 图像说明：Linear indicator shows the loading progress of a selected news article in a list.

Circular progress indicators should be centered directly on the container or page that's loading, such as a button or card.

When loading more items on a page, place the circular progress indicator in the empty space where the new content will appear, not overlapping existing content.

However, if the content does not take long to load, consider using a loading indicator instead.

[▶ 观看视频：A circular progress indicator can show that the page is loading](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0qw7zgb-Progress-Indicator-O.mp4?alt=media)

> 图像说明：As content loads, the screen is blank except for a circular progress indicator.

[▶ 观看视频：A circular progress indicator can show where new items will appear on a page. A loading indicator also works well in this space.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0qw8fla-Progress-Indicator-P.mp4?alt=media)

> 图像说明：As container content loads, the container is blank except for a circular progress indicator.

### Progress indicators in buttons

A circular indicator can be placed in a button to show that the button’s action is currently in progress.

In very small buttons, use the flat shape since the wavy shape is not as visible at that size.

To ensure a minimum 3:1 contrast ratio, change the active indicator color to be the same color as the button’s icon or label text, and remove the track.

[▶ 观看视频：Use circular indicators for short, indeterminate activities under 5 seconds](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0qwbhkm-Progress-Indicator-Q.mp4?alt=media)

> 图像说明：Determinate circular indicator active for 2 seconds after download button is selected, reflecting download progress.

[▶ 观看视频：Avoid applying progress indicators to every button in a list](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0qwbvqt-Progress-Indicator-R.mp4?alt=media)

> 图像说明：Shows idea of indeterminate circular indicators active on multiple buttons as cluttered and confusing.

## Responsive layout

### Right-to-left languages

Linear progress indicators should be mirrored horizontally for products using right-to-left (RTL) languages.

Circular progress indicators don’t need to be mirrored.

![Mirrored right-to-left progress indicator.](https://lh3.googleusercontent.com/IcJEi8UReJVsmrBfMYGVHbknhRilkX1Gwxl7ObdP86Hj_rENnBtNy7mbZaOu-R0zIRqfoxvP6EOa-GFg56SkBR87LvefJXRJiX-2fzpr1fPa=s1352)

*Linear progress indicators can flow from right to left in right-to-left (RTL) languages*

> 图像说明：Mirrored right-to-left progress indicator.

### Large screens

Circular progress indicators have flexible sizes. They can range from 24dp to 240dp, depending on the placement and the breakpoint. Avoid exceeding the minimum and maximum sizes.

Reserve very large progress indicators for large and extra-large windows, such as desktop.

![Circular progress indicators can range in size from 24dps to 240dps.](https://lh3.googleusercontent.com/mFhUa_e-KopC8C4P6WxieoQqoonTOPCApZyj0coZcKT6RRnBkYHVIRhXaMGwN3a03rq5DxdiIRV-my1jHF0pkk2H1lEYx2N1RSw8fFT3XqmR=s1352)

*The waveform should scale with the size so the proportions look the same across sizes*

> 图像说明：Circular progress indicators can range in size from 24dps to 240dps.

Linear progress indicators dynamically adjust to fit the width of the window or element they’re placed within, such as a card. They shouldn’t be used in any elements smaller than 40dp.

The padding on each end should be 4dp minimum, but can be modified.

![Linear progress indicators can dynamically adjust to any width.](https://lh3.googleusercontent.com/AFkvDPMcILMUgwunwLpn4bzDR_muujcbTapbK7qVWqzYjiW8MhhzKpkGBKPoaMh4xSJV4jZ9WNqsI9s0YnxFq7y8grCEkUkvhjMoAvkHhb9H=s1352)

*The linear progress indicator should always span the width of the UI element it’s placed within*

> 图像说明：Linear progress indicators can dynamically adjust to any width.

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/progress-indicators/accessibility -->

## Use cases

People should be able to do the following using the assistive technology:

- Navigate to the progress indicator
- Understand what progress the indicator is communicating

## Interaction & style

The active indicator, which displays progress, provides visual contrast of at least 3:1 against most background colors.

![Dark line of progress indicator stands out against the lighter colored track.](https://lh3.googleusercontent.com/lCuSrQCKa-KYmzwBDRhKUG7sOq_LyVsnICLcynoOpW1w4J0oczt188CnGWQKz1Tuy1o72Lv6GpNpoOZ2L-NaVrVaUkUQifRIgbbCTyGqCEJz=s1352)

*The progress indicator and stop indicator provide visual contrast of at least 3:1 against most background colors*

> 图像说明：Dark line of progress indicator stands out against the lighter colored track.

When integrated into another component, such as a button, make sure that the active indicator provides visual contrast of at least 3:1 against the other component.

For the active indicator, use the same color as the label text or icon. The track should be removed.

![Circular indicator on button passes 3 to 1 contrast test.](https://lh3.googleusercontent.com/l76nmqZi9E6qOe-hKvdkxvtvMStcj5LAr7_ouwEBLYwFnvuKd0Tf8oFHeuSOTNRSY34a1hmZ_D3lRhbQxeAH1nJDy7ia8zuPyerWluKS99Pd=s656)

*Ensure the indicator’s color provides at least 3:1 contrast against the surface it's on*

> 图像说明：Circular indicator on button passes 3 to 1 contrast test.

![Circular indicator on button fails 3 to 1 contrast test.](https://lh3.googleusercontent.com/q7Bm-KW4twtxKXqk3lDh-iokXJ0oJvbALL38IdzJc_mfq_lvHdFsGlheZXpi8chDuOEB9KegdcLL06slbTicpCeXk4OFPJ1wx0jm4umcODIYxQ=s656)

*Avoid using a color below 3:1 contrast*

> 图像说明：Circular indicator on button fails 3 to 1 contrast test.

For linear progress indicators, the stop indicator is required if the track has a contrast below 3:1 with its container or the surface behind the container.

Essentially, the end of the track must be easy to identify.

![Bright container holding the progress bar is on a dark surface, passing the 3:1 color contrast.](https://lh3.googleusercontent.com/fxes50o_spbRwP5VbLEwJVfBmKaZCrcMbdq3_-g6xyPTGTN5hs6KeHUHbzBFRg-LtO6WUQTydkUNxCZJVaWrM29Q9W5NhSC71k6L5IS_jr0=s656)

*Only remove the stop indicator when the linear progress indicator has at least a 3:1 color contrast with surrounding containers and surfaces*

> 图像说明：Bright container holding the progress bar is on a dark surface, passing the 3:1 color contrast.

![Bright container holding progress indicator is on a bright surface, failing the 3:1 color contrast.](https://lh3.googleusercontent.com/uL0mPZ6GA76zb1ZNynj6zlTA3SIkJbRiwbz3JaA8qmDlS1jNWmVqYwGAaxM7BiRVpkzXnjW7fI7G8KvgOg27qkfwtce4gyuC9IaEaF3rbjIc=s656)

*Avoid removing the stop indicator if any adjacent containers or surfaces are below the 3:1 color contrast*

> 图像说明：Bright container holding progress indicator is on a bright surface, failing the 3:1 color contrast.

## Labeling elements

Since the progress indicator is a visual cue, it needs an accessibility label to describe the kind and amount of progress made.

Use the **progress bar**accessibility role, and write an accessibility label that describes the purpose of the progress indicator. The label should include the process, such as "loading,” and the affected content, such as a page, article, or episode. For example: "Loading news article" or "Refreshing page."

![Determinate linear progress indicator has an accessibility label of “loading news article” and role of “progressbar”.](https://lh3.googleusercontent.com/ZTImQM8AkJvzpYIAQXZcxW9-FUVG0KkFWxi5FQ1dpGnPuQPSg3TMHvY6DQx9A-LUEpocDEvZMgyNbFslS6HE3UPcG3URE9cgs5xEfIZLvas=s1352)

*Progress indicator labels should explain which items are loading*

> 图像说明：Determinate linear progress indicator has an accessibility label of “loading news article” and role of “progressbar”.

![Indeterminate linear progress indicator has an accessibility label of “loading my episodes” and role of “progressbar.”](https://lh3.googleusercontent.com/etG2mXFf9EuqTgSwVgwwgekxq_6TQWLvhV-nr0AVkl9jbjN934ZEXpmgYYCHtiPspQvbyXmxhFYQ6F_AlIeiMTVBx1X7heYDb7G050XcLfA=s1352)

*A label on an intedeterminate progress indicator on a screen which is loading a set of podcast episodes*

> 图像说明：Indeterminate linear progress indicator has an accessibility label of “loading my episodes” and role of “progressbar.”
