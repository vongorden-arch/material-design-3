# Loading indicator

> 来源：https://m3.material.io/components/loading-indicator ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-07-29T13:35:03.854Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/loading-indicator/overview -->

- Recommended as a replacement for indeterminate circular progress indicators
- Always reflect an ongoing process and are never simply decorative
- Used for pull-to-refresh interactions
- Not used for processes that transition from indeterminate to determinate
- Capture attention through motion

[▶ 观看视频：Loading indicator Contained loading indicator](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0fcl84h-Loading-Indicator-Overview-A-Sync.mp4?alt=media)

> 图像说明：A looping sequence of morphs between 7 different shapes in a darker color, sitting on a circular background container in lighter color.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Android / MDC | Android Views (MDC-Android): Expressive | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/LoadingIndicator.md) |
| LIT_IMPLEMENTATION | Web: Expressive | Unavailable | — |
| Jetpack Compose | Jetpack Compose: Expressive | Available | [打开](https://developer.android.com/reference/kotlin/androidx/compose/material3/package-summary#LoadingIndicator(androidx.compose.ui.Modifier,androidx.compose.ui.graphics.Color,kotlin.collections.List)) |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |

## M3 Expressive update

**May 2025**

The loading indicator is designed to show progress that loads in under five seconds. It should replace most uses of the indeterminate circular progress indicator. [More on M3 Expressive](https://m3.material.io/blog/building-with-m3-expressive)

New component added to catalog.

Loading indicators:

- Are used in pull-to-refresh functionality
- Can be contained or uncontained
- Use shape and motion to capture attention
- Can scale in size

[▶ 观看视频：Loading indicators are used in the pull-to-refresh behavior](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0fcq8u9-Loading-Indicator-Overview-B.mp4?alt=media)

> 图像说明：Loading indicator in news app with pull-to-refresh.

## Specs

<!-- canonical tab URL: https://m3.material.io/components/loading-indicator/specs -->

## Variants

![2 elements of a loading indicator.](https://lh3.googleusercontent.com/S67BxQ4QnYuKbYkLGmjsAX8gn1nTYNayufiu-mDSMxsT73giCJ_t_8P1G4A2t8JTcDOho15zfr2hw7T8eiM24ABq5tu18f2ndgQpcUYN22lo=s2048)

*Loading indicator*

> 图像说明：2 elements of a loading indicator.

| Variant | M3 | M3 Expressive |
| --- | --- | --- |
| Loading indicator | -- | Available |

## Configurations

![2 configurations of loading indicators.](https://lh3.googleusercontent.com/ymEEU7ii6n5M1aJlvEK-YdTlpbtGoMaALgiyMHTJwgl6wqdPQOiBLyCeSZV9C032V24-ctzx396weJRmrfuP3SG3_PbnMnHuJCJDJn0l6XTf_g=s2048)

*Default Contained*

> 图像说明：2 configurations of loading indicators.

| Category | Configuration | M3 | M3 Expressive |
| --- | --- | --- | --- |
| Containment | Default | -- | Available |
| Containment | Contained | -- | Available |

## Tokens & specs

Loading indicators have a single token set.

_Interactive component token table (component tokens) archived as `raw/source/dsdb/TOKEN_TABLE.68895be451a51c31.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Anatomy

![2 elements of a loading indicator.](https://lh3.googleusercontent.com/LnXFKWQjx1upNdSL52LpDEe6n6-9Wj_WQoZalB2nwnCKeNjhZ2p0tsq1q-LsV9gaDEcCVwuRicHGTVaTAa7DWv_rJ_iH2PORJmFxrZlCLphp=s2048)

*Active indicator Container*

> 图像说明：2 elements of a loading indicator.

## Color

### Default

Color values are implemented through design tokens. For designers, this means working with color values that correspond with tokens; in implementation, a color value will be a token that references a value.

![2 color roles of a loading progress indicator in light and dark themes.: the active indicator is primary and the container is secondary container.](https://lh3.googleusercontent.com/kHiYDI_rJi33eQIGCCvJY8rB8T0KnCrajoGZaedLVM70FSKqCIMxwGTFc8j4A-DWWGTVgXQ2pWZqxjL5X4ZtHD3MQNWY4XZasIvw1NJrh4PE=s2048)

*Loading indicator color roles used for light and dark schemes: Primary*

> 图像说明：2 color roles of a loading progress indicator in light and dark themes.: the active indicator is primary and the container is secondary container.

### Contained

![2 color roles of a loading progress indicator in light and dark themes. The active indicator is primary and the container is secondary container.](https://lh3.googleusercontent.com/wCgczdkIgvjvmJLlIlHuSP8ND2z0Xtw8K6oBWnYfaw0z39kFlhxprzY4LQSis0abslHlp69jMprJZtQoEuG06Mij-XVqGvcUtQTVuVWId5WL=s2048)

*Contained loading indicator color roles used for light and dark schemes: On primary container Primary container*

> 图像说明：2 color roles of a loading progress indicator in light and dark themes. The active indicator is primary and the container is secondary container.

## Measurements

![Loading progress indicator measurements.](https://lh3.googleusercontent.com/wXvvKvCbB0kpP7qvp_XSbnQ2y_ulUlpCVLZ7wbz7FUvxiAsnXyH-AZBHnf5pKvC3JldNmmgC2GpNfr5YWXwNShPUkoATkaH2zAm53DnQ4O4Ozw=s2048)

*To ensure sufficient margins, the size is 48dp while the shape container is 38dp*

> 图像说明：Loading progress indicator measurements.

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/loading-indicator/guidelines -->

[▶ 观看视频：Loading indicators are best for indicating a short, indeterminate wait time](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm41ke7ak-Loading_Indicator-A2.mp4?alt=media)

> 图像说明：Loading indicator on media player.

## Usage

Loading indicators use animation to grab attention, mitigate perceived latency, and indicate that an activity is in progress.
They should be used when progress isn’t detectable, or when it’s not necessary to indicate how long an activity will take.
While similar in function to circular progress indicators, loading indicators are a better alternative for short processes between 200ms and 5s.

[▶ 观看视频：Use a loading indicator when a background process is running](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0fd0ml7-Loading_Indicator-B.mp4?alt=media)

> 图像说明：Loading indicator in loading state with “Getting your device ready...”.

Choose a loading or progress indicator that corresponds to the expected wait time and type of process. 
If the wait is very long, consider allowing users to navigate away from the page while the process finishes up.

| Expected wait time | Recommendation |
| --- | --- |
| Instant (under 200ms) | No indicator |
| Short (between 200ms and 5s) | Loading indicator |
| Long (Over 5s) | Progress indicator |

[▶ 观看视频：Instant (under 200ms): Display the content immediately](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0fd16y4-Loading_Indicator-C.mp4?alt=media)

> 图像说明：Content appearing on a screen quickly without a loading indicator.

[▶ 观看视频：Short (between 200ms and 5s): Use a loading indicator](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0fd1o64-Loading_Indicator-D.mp4?alt=media)

> 图像说明：Content appearing on a screen with a slight lag and a loading indicator.

[▶ 观看视频：Long (over 5s): Use a progress indicator](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0fd27h6-Loading-Indicator-E.mp4?alt=media)

> 图像说明：Content appearing on a screen with a long lag and a progress indicator.

When a process can transition from indeterminate (unknown progress) to determinate (known remaining progress), transition between the corresponding progress indicators. 
Don’t transition a loading indicator into a progress indicator.

[▶ 观看视频：Transition from an indeterminate progress indicator to a determinate progress indicator](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm5l84tah-Loading-Indicator-F3.mp4?alt=media)

> 图像说明：A screen transitioning from an indeterminate progress indicator to a determinate progress indicator.

[▶ 观看视频：Avoid transitioning from a loading indicator to a determinate progress indicator](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm5l855gf-Loading-Indicator-G2.mp4?alt=media)

> 图像说明：A screen transitioning from a loading indicator to a determinate progress indicator.

## Anatomy

![2 parts of an active indicator.](https://lh3.googleusercontent.com/XX5DuUwOHX2dd-KOK3DYpjykiz5FqGkVzaUY8FhLGL_BV__g5BFObARkjwIbDyL1Qb0svYNdCowZ6GUeMyvwAKAUqY4XVlbV8LlMNvu100qK=s2048)

*Active indicator Container (optional)*

> 图像说明：2 parts of an active indicator.

### Active indicator

The active indicator is a looping shape morph sequence composed of seven unique Material 3 shapes.
[More about the Material shape library](/m3/pages/shape/overview-principles#579dd4ba-39f3-4e60-bd9b-1d97ed6ef1bf)

![Active indicator with shape morph.](https://lh3.googleusercontent.com/_l3EaPGpR-Bs1ql8Beo030KzP2xB-6ZXwih5FYMSWYj8q8ZsJKFZMRYvINwdGgnjgSIhwhxo7x-Jiar2h7W9nTyxJDIEVCeFHSeoKyCm_E6D=s1352)

*The active indicator morphs shape to capture attention*

> 图像说明：Active indicator with shape morph.

### Container (optional)

When the container is visible, the active indicator should change color from **primary** to **on-primary-container**.
The container should be visible when the loading indicator is placed over other content. This helps it stand out better by giving it a stronger contrast. It’s not needed when the loading indicator is placed directly on a surface.
The container should be used with pull-to-refresh behavior.

![Active indicator with container.](https://lh3.googleusercontent.com/3fm2DyDdtcMlXprGhsZqQRRghmNv4arcx5pJKUscssN1SwLfyNbee2En9Cv_HMcZkUvQoJHUcHVDfp8GpazBNsqfOQJqoTZLvYfKDfe-G3ac=s1352)

*The container is a circle that provides extra contrast from body content*

> 图像说明：Active indicator with container.

## Placement

While loading a page or container, the loading indicator should be centered on the element.

[▶ 观看视频：Center the loading indicator in the middle of the page or container](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm41keuij-Loading-Indicator-H2.mp4?alt=media)

> 图像说明：Active indicator with shape morph centered on a screen.

When loading more items on a page with existing content, place the loading indicator in the empty space where the new content will appear. Avoid overlapping existing content.

[▶ 观看视频：Center the loading indicator in the empty space where content will appear](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0fd4yi5-Loading-Indicator-I.mp4?alt=media)

> 图像说明：Loading indicator with shape morph underneath photos in a photo app.

Loading indicators can be placed within other components, such as buttons, to indicate that the action is ongoing, such as validating a form or checking for updates.

[▶ 观看视频：Loading indicators can be placed in buttons that take a few seconds to take effect](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0fd5yv7-Loading-Indicator-J.mp4?alt=media)

> 图像说明：Loading indicator in a button.

[▶ 观看视频：Use loading indicators to show progress without taking up much space](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0fd65dd-Loading-Indicator-K.mp4?alt=media)

> 图像说明：Loading indicator as the icon in a tab.

## Responsive layout

Loading indicators default to 48dp, but the size is flexible. It should be between 24dp to 240dp, depending on the placement and the breakpoint. Avoid exceeding the minimum and maximum sizes.
The ratio between the container and the active indicator stays the same when resizing the loading indicator. 
Reserve very large progress indicators for large and extra-large windows, like desktop.

![Loading indicators can range from 24dps to 240dps.](https://lh3.googleusercontent.com/wWFjyQoiBOF6X6UV3C8iA7wZpigq7GOH4B97GYvO8iyKQ3PZrlDOps-636SBRxsXFoN3qQ1_3vnyA-YWJjBAENlEQHhmV7Oom3_sXZwY6CU=s1352)

*Loading indicators can range in size from 24–240dp*

> 图像说明：Loading indicators can range from 24dps to 240dps.

### Larger windows

As the pane or window size grows, consider scaling the loading indicator as well, so it remains proportional in size to the empty space around it. The loading indicator shouldn’t exceed 240dp.

[▶ 观看视频：The loading indicator’s default size is ideal for mobile and other compact windows. The loading indicator should scale up in larger windows.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmbf4z7li-GM3_Expressive_Loading-Indicator_Guidelines_16_IA_v01.mp4?alt=media)

> 图像说明：Loading indicator on mobile and tablet screens.

## Behavior

### Pull-to-refresh

The loading indicator is used in [pull-to-refresh](https://developer.android.com/develop/ui/compose/components/pull-to-refresh) on Jetpack Compose only.
Pull-to-refresh is an Android system feature that manually refreshes screen content with an action or gesture. It’s used at the beginning of lists, grid lists, and card collections where the most recent content appears.
It’s best to use pull-to-refresh with dynamic content that can have frequent updates, where people have a high chance of seeing new content after refreshing.

[▶ 观看视频：The loading indicator for pull-to-refresh can appear on top of the content or adjacent to it](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0fdewmr-Loading-Indicator-M.mp4?alt=media)

> 图像说明：A loading indicator can appear above content in pull-to-refresh.

### Threshold requirements

To ensure intentional usage of the pull-to-refresh gesture, the loading indicator must pass a threshold before the app will refresh.

[▶ 观看视频：After passing the threshold, completing the gesture initiates a refresh](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0fdfatx-Loading-Indicator-N.mp4?alt=media)

> 图像说明：Loading indicator with screen refresh after threshold time has passed.

[▶ 观看视频：Reversing the gesture past the threshold will cancel the refresh action](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0fdfhyq-Loading-Indicator-O.mp4?alt=media)

> 图像说明：Loading indicator reversed can cancel refresh action.

The loading indicator remains visible until the refresh activity completes and any new content is visible, or someone navigates away from the refreshing content.

[▶ 观看视频：Keep the loading indicator in view until the activity is completed to provide status of the refresh activity](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0fdfwxf-Loading-Indicator-P.mp4?alt=media)

> 图像说明：A loading indicator at the top of a screen, which appears until content loads.

[▶ 观看视频：Don’t scroll the loading indicator off-screen, as it hides the status of the refresh activity. It could imply that the refresh activity is associated with a specific component, such as a card, instead of the entire screen.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0fdg3wa-Loading-Indicator-Q.mp4?alt=media)

> 图像说明：A loading indicator that scrolls off screen.

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/loading-indicator/accessibility -->

## Use cases

People should be able to do the following with assistive technology:

- Navigate to the loading indicator
- Understand what progress the indicator is communicating
- Initiate a content refresh without relying on a gesture

## Interaction & style

The active indicator, which displays progress, provides visual contrast of at least 3:1 against most container and surface colors.
The indicator itself must have 3:1 contrast with the background, but the container does not.

![Loading indicator with 3:1 color contrast.](https://lh3.googleusercontent.com/rm5kUx_Xj_RH_SF_qZHWpBU62j3awlgHNQ6xk2AYLEZ1nbFhyW4EzKgkZ286e795KiUg92OXrveoPUzNz6huR9MYzbOQ_SoyteDvjIdFyBuE1w=s1352)

*The loading indicator provides visual contrast of at least 3:1 against most background colors*

> 图像说明：Loading indicator with 3:1 color contrast.

When integrated into another component, such as a button, make sure that the active indicator provides a visual contrast of at least 3:1 against the other component.

![Loading indicator with correct color contrast.](https://lh3.googleusercontent.com/x2qOQplnYbfh827NCe2IhAL2_hZp7i8fIPM_dyw0Z-TmQ8OQvEPQoI2HkYSU0do5hr1TQ-sW0OcdBgBhYIIwiKM1CZRR5_o5RCuLnV8o512z=s656)

*Ensure at least 3:1 contrast between the indicator and the surface it's on*

> 图像说明：Loading indicator with correct color contrast.

![Loading indicator with incorrect color contrast.](https://lh3.googleusercontent.com/Z_FFFvxXyVGX4VADoobrl8ezo5klfI9TV2-1Or-qxCs-s8I71HeXDCfm9rSDTaUIZTUSNr5oZvZtwF0SJGgtLlQ8_A1Iakn3pP0-Op9BlSo=s656)

*Avoid using when the contrast is under 3:1*

> 图像说明：Loading indicator with incorrect color contrast.

Pull-to-refresh interactions can’t be accessible by just swiping. Provide an alternate way to refresh the content with a single pointer, such as placing a refresh button in a menu or directly alongside the content.

[▶ 观看视频：The refresh action can be in an app bar](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmbf509tn-GM3_Expressive_Loading-Indicator_Accesibility_16_04_v01.mp4?alt=media)

> 图像说明：Refreshing content initiated by an app bar action.

## Labeling elements

Since the loading indicator is a visual cue, it needs an accessibility label to assist people who can't rely on visuals.
It should use the **progress bar** accessibility role. Write a label describing the purpose of the loading indicator, such as **loading news article** or **refreshing page**.

![Loading indicator accessibility label and role.](https://lh3.googleusercontent.com/rGWQw09Jqr0T3tdmAPYYbLRO4_oQZm7rvisuoqAI0aGcuAwR_nEDfRROl-tIvvlIx9evggARVrckIj37TxXhh_Y6vFYMrvO_ot1L1u84YTufVw=s1352)

*Loading indicator labels should explain which items are loading*

> 图像说明：Loading indicator accessibility label and role.
