# Divider

> 来源：https://m3.material.io/components/divider ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-12-03T16:23:15.925Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/divider/overview -->

- Make dividers visible but not bold
- Only use dividers if items can’t be grouped with open space
- Use dividers to group things, not separate individual items

![A mobile app with a list of 5 podcasts, each separated by a divider.](https://lh3.googleusercontent.com/xGQ9_E-LxSQew86FI8UyIun9erOTaEIlUJGQIP0wfC6R7_URWNW5SZ2TNAuyADWBEeJsFVn7nmAY27LszNlP5iHiG_lAufBghupTwZcFN08H=s2048)

*Dividers organize content in a list for easy scanning*

> 图像说明：A mobile app with a list of 5 podcasts, each separated by a divider.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Android / MDC | Android Views (MDC-Android) | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/Divider.md) |
| LIT_IMPLEMENTATION | Web | Available | [打开](https://github.com/material-components/material-web/blob/main/docs/components/divider.md) |
| Jetpack Compose | Jetpack Compose | Available | [打开](https://developer.android.com/develop/ui/compose/components/divider) |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |
| Flutter | Flutter | Available | [打开](https://api.flutter.dev/flutter/material/Divider-class.html) |

## Differences from M2

- Color: New color mappings and compatibility with dynamic color
- Configurations: Ability to have vertical dividers

![Inbox with 3 emails, separated by GM3 dividers.](https://lh3.googleusercontent.com/2LbyWcBlaSc-qWfOzYuoNi6jpsZ_On4eHYEqdKAbjqdDh0sBYwYReiCyz_jamYJk9QzwkUQw-9R2NPzLU3HOsvCFmzNlylXGnYKEOGbBAbYC=s1352)

*Dividers have new color mappings*

> 图像说明：Inbox with 3 emails, separated by GM3 dividers.

## Specs

<!-- canonical tab URL: https://m3.material.io/components/divider/specs -->

![Diagram of divider set on horizontal line.](https://lh3.googleusercontent.com/k2_pXpsIq4mxTltEM2T18vO8zHeqBg18nLm_EJPpUEiXhomNTsSi8liIzW2UoJg3EXzPvB1IglmYo2MVY8jPkqt4oHi-4cB6yAui4F9bqG5yXA=s2048)

*Divider*

> 图像说明：Diagram of divider set on horizontal line.

## Tokens & specs

Browse the component elements, attributes, tokens, and their values.

_Interactive component token table (component tokens) archived as `raw/source/dsdb/TOKEN_TABLE.77f7657eb270e53d.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview/825906c9-6eed-47d1-8812-450910c1356e)

![2 dividers, in light and dark themes.](https://lh3.googleusercontent.com/BWnXkozGmwrK6lT7VwHsYSNhN2INTgp0BQEDludU1wv_mF2aORXNepthvtE5k7W34DUM32qCrkyh8DDgTXIrfLMH1Paz9vEZkm7kRipnOSgvBg=s2048)

*Divider color role in light and dark themes: Outline variant*

> 图像说明：2 dividers, in light and dark themes.

## Measurements

![Measurement diagram of a divider with 1dp thickness and flexible width.](https://lh3.googleusercontent.com/87k3X63uhYPqNTsMl6o8FW4SM08RzPZGpuHxAgM6Y5Hey10xGQQWCI5mexpIbSgbCJ63tXYHj91Gc4Ff7-rRvt6Sf5uVyvkmDErKUQUYth-A=s2048)

*A divider can be any width*

> 图像说明：Measurement diagram of a divider with 1dp thickness and flexible width.

| Attribute | Value |
| --- | --- |
| Divider full width | 100% |
| Divider inset leading margin | 16dp |
| Divider inset trailing margin | 0dp |
| Divider middle-inset leading margin | 16dp |
| Divider middle-inset trailing margin | 16dp |
| Space between divider & supporting text | 4dp |
| Divider top margin | 8dp |
| Divider bottom margin | 8dp |

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/divider/guidelines -->

![Inbox app using full-width dividers to separate messages.](https://lh3.googleusercontent.com/9Cs2wakqUos7nv2bwR6LTi-Da8dQrPldCR1x1FOp3IHn1LiBDM8FX_yjKGid1XRVh1NLldU-MoCuo9EOSsmqKDKjRgP8Siv1crVwdvqDKF8B=s2048)

*Full-width dividers*

> 图像说明：Inbox app using full-width dividers to separate messages.

## Usage

Dividers are one way to visually group components and create hierarchy. They can also be used to imply nested parent and child relationships.
The divider can be used in two ways:

1. Full width
2. Inset

![Inbox app using full-width dividers to separate messages.](https://lh3.googleusercontent.com/LZlpYaABRGMz_COBFOnP_b4mDIrCjKMQF4FsFGX4TUBI3Vrt-052ggB1UWkFAec4W15F39ATed4mXYVAO9fGLsfm1MDM0RSnpa0gE19aZdU=s656)

*Full-width dividers*

> 图像说明：Inbox app using full-width dividers to separate messages.

![Music app using inset dividers to separate songs in a playlist.](https://lh3.googleusercontent.com/71YE0XJI2fYwQNAzYCy2IsOOE_eu40pb9JFyRo1VVu_IhNtQWbgJFLhHVDQ4XY3DMHwzlhwYXllgbocEVWVRrv_XrnNIOol0YV5XdR1iG_c=s656)

*Inset dividers*

> 图像说明：Music app using inset dividers to separate songs in a playlist.

## Anatomy

A divider is a simple line.

![Illustration of a divider.](https://lh3.googleusercontent.com/zLbZCx00vVuT0TnNUiXTCDcq3Ubm_i2blFnmkKZZragFaaK9nP2B-DDF9wNwM7wHlSiXvkEj03EMIxsK2vmB81TcdA7pkSwm-LjIG_uUZzfV3Q=s2048)

*Divider*

> 图像说明：Illustration of a divider.

## Full-width dividers

Use full-width dividers to separate larger sections of unrelated content. They can be used directly on a surface or inside other components like cards or lists.
Full-width dividers can also separate interactive areas from non-interactive areas. 
They are used to group visual elements together, and indicate when elements are related to each other from an interaction perspective.

![Inbox messages visually separated by full-width dividers for improved readability.](https://lh3.googleusercontent.com/cLOw1m7PqW3v9ugmk_IFMn_fdh0QOs2w0d-c8D3dBcHrfIHTzizwj7N0WUGFhuTCp6_3q82yIHJCS2KHDf776yoBKBDwRtysFk2UQ4JslEiP=s1352)

*Use full-width dividers to visually separate unrelated content*

> 图像说明：Inbox messages visually separated by full-width dividers for improved readability.

![Non-interactive information on a card and a clickable read more link separated by a full-width divider.](https://lh3.googleusercontent.com/AEg8EsID4oyfq2qBFzZov5JYownW2YIXJg2HCN7WGGPFpKKo1qfqqu7RKCVdnUf4PuQleFIN8JKcZUqBdGmL1TZw-Qo3x7H-NMo7j11bR8Jz=s1004)

*Use full-width divider lines to separate interactive and non-interactive areas of a container such as a card*

> 图像说明：Non-interactive information on a card and a clickable read more link separated by a full-width divider.

![Full-width dividers used after every piece of content on a page.](https://lh3.googleusercontent.com/y-wQ4Pw1DTXjfDAmtq4e4tCjZAajXPH-TJh2A2b7byawDWJ0GLNGgjISWHW-YUR5NHNO9I9Cjo6_Cw-JfADnPRFzMWeoKlJkrd9mb6fueKc=s1004)

*Use full-width dividers sparingly. Too many divider lines will make an interface look cluttered.*

> 图像说明：Full-width dividers used after every piece of content on a page.

## Inset dividers

Use inset dividers to separate related content within a section.
Inset dividers are equally indented from both sides of the screen by default.

![2 different content sections separated by an inset divider.](https://lh3.googleusercontent.com/rgHVTsAt9-PapRFNnUJ2ZDlIXNqIbLa4uc5SlcYt4I7z_an6TcGyPwhYqEdaJJnrLibYtefsVJgAnsOhnZTFzgafEuERKxtNBGbN1nnF0S4=s1352)

*Inset dividers separate related content, such as emails in a list. They should be used with anchoring elements such as icons or avatars, and align with the leading edge of the screen.*

> 图像说明：2 different content sections separated by an inset divider.

![3 types of related content separated by inset dividers on a mobile screen.](https://lh3.googleusercontent.com/yzpaFbqP5iZO2CwDfC3Q3YFV2pnnBQNcuY09ZS-mbL2bhJa3haxY8XGNWi4emPuK1-S6Gmqlq2ardshpD6-vhO2cK_Hv7APacBiROy7w7LCBBg=s1004)

*Inset dividers in a list of related items*

> 图像说明：3 types of related content separated by inset dividers on a mobile screen.

![Inset divider separating body text and selection chips.](https://lh3.googleusercontent.com/BAadKsCy1kNl-bdEA_CjEmPBxGDikydgNa8SaG4kz6KvQhnd3CS1lPKL4ASB02nZlAYSRtdrakC2hoJN4SuzC6QiyBe_PxFNDUYddIgMm2ybng=s1004)

*Inset dividers can be placed in the middle of a layout to separate elements such as body text from selection chips*

> 图像说明：Inset divider separating body text and selection chips.

### Using dividers both ways on the same screen

If dividers are used both ways in a UI, they must reinforce the hierarchy of information within different sections.

1. To separate a different kind of content, use a full-width divider
2. To separate nested content items, use inset dividers

![Dividers used to show content hierarchy: full-width for sections, inset for related items.](https://lh3.googleusercontent.com/WvrQL6CqbRf4yLDmDx0Uyv-IskNkS7q58okTUTS5jRy2SQLLmXjB5nNtaLczav_joZQoB83mfGjfv-lQsrMWOVbedQ2ShTVZjyD7g5HTLK22bw=s1352)

*Use a combination of inset and full-width dividers to reflect the hierarchy of information*

> 图像说明：Dividers used to show content hierarchy: full-width for sections, inset for related items.

List items with repetitive formats may not require an inset divider. Using only the margin between items is acceptable.

![List with repetitive item formats. Visual separation achieved through margins only.](https://lh3.googleusercontent.com/nDE4WU6Wu07Bd7wc2cnf_l1_xFuCpRQFO0Ssp4wJ8rQ-hpLiN6wdaWPdqNBgRFJCFSH-qrSTtRdxSTMPMQaK3seMSRB-a1zYZSKfNgC4WqMO=s1352)

*Content may not require a divider line*

> 图像说明：List with repetitive item formats. Visual separation achieved through margins only.

## Vertical divider

A vertical divider can be used to arrange content on a larger screen, such as separating paragraph text from video or imagery media.

![Image and text side-by-side, separated by a vertical divider on a large screen.](https://lh3.googleusercontent.com/9PpDPzP-L7LVKng-28gpouShJLjXlLQ5CLCz_ssmISoazyXXpdKln4WR7VrKQR83A4-xuJhc3OEt-u04cF97nk2dJXXrqJ9_JOSQp6AP_65J=s2048)

*Vertical divider in a large screen context*

> 图像说明：Image and text side-by-side, separated by a vertical divider on a large screen.

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/divider/accessibility -->

Dividers are decorative elements, which have no contrast minimums.

![Divider separating messages in an inbox that are already separated with type styles and spacing is annotated as decorative.](https://lh3.googleusercontent.com/YwSp6heluMHooFT1AJJSXbxnhi5HNpJpsoGdrcldiZPBk-uG9NjfyreEcA0BsgCggVgEvR2kKtWlD1oF433dZYM3la5MEC5-K9Alu0owiO0V=s1352)

*Decorative elements have no contrast minimums*

> 图像说明：Divider separating messages in an inbox that are already separated with type styles and spacing is annotated as decorative.
