# Side sheets

> 来源：https://m3.material.io/components/side-sheets ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-07-28T07:57:43.329Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/side-sheets/overview -->

- Use side sheets to provide optional content and actions without interrupting the main content
- Two variants: standard and modal
- People can navigate to another region within the sheet
- Side sheets can contain a back icon for navigation

![The 2 variants of side sheets.](https://lh3.googleusercontent.com/5DQn6-h3w6BIR9DoXAncCck22WNg-86e7uh4meG22SsqcvVMb966220Fp-Ooiwui3eekiqk8p_Uq9BpNZ4wUYSQFPwovt6b_fOdpiU008vQ0Lw=s2048)

*Standard side sheet Modal side sheet*

> 图像说明：The 2 variants of side sheets.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Android / MDC | Android Views (MDC-Android) | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/SideSheet.md) |
| FIGMA | Design Kit (Figma) | Available | [打开](http://goo.gle/m3-design-kit) |
| LIT_IMPLEMENTATION | Web | Unavailable | — |
| Jetpack Compose | Jetpack Compose | Unavailable | — |
| Flutter | Flutter | Unavailable | — |

## Differences from M2

- Right-to-left (RTL) language support with left side sheet
- Color: New color mappings and compatibility with dynamic color
- Shape: Modal side sheets have a 16dp corner radius

![A modal side sheet showing the 16dp corner radius.](https://lh3.googleusercontent.com/NcjJRXvRM56DuF0hrulvw3eixw8QXtodshjuhM6OgLXuC54E06Ov7JGxPSynfQiwGnaQspHgMps2all60Y81-oRaznUym7yDF1bg53VC-so8ag=s1352)

*Side sheets have new color mappings to support dynamic color*

> 图像说明：A modal side sheet showing the 16dp corner radius.

## Specs

<!-- canonical tab URL: https://m3.material.io/components/side-sheets/specs -->

## Tokens & specs

Browse the component elements, attributes, tokens, and their values. [Learn more about design tokens](/m3/pages/design-tokens/overview)

_Interactive component token table (component tokens) archived as `raw/source/dsdb/TOKEN_TABLE.06c2c925cf96adca.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Standard side sheet

![4 elements of a standard side sheet.](https://lh3.googleusercontent.com/lg2svhv9DuP5FMVqxsmnsLS5m2S1aSqU4fcUuQacBh9lHSy2DiPpaUpGpphS0iiVcuOJvSHp95mF9Z55dmy9F9KeGE5I-_-OOsgSuKRp_feW=s2048)

*Divider (optional) Headline Container Close icon button*

> 图像说明：4 elements of a standard side sheet.

### Standard side sheet color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview/)

![4 color roles applied to a side sheet in light and dark themes.](https://lh3.googleusercontent.com/LqFhUoIZJCxI-xrg-swaOn2vwlyswPNvs2JQfS2oNHhVms4yvkJE1tCBaFLUxKH_B-NWUoZ9Wo5QF2x437thBA0uzYeoBxeJ2NMWg2jmqbgL=s2048)

*Side sheet color roles used for light and dark themes: Outline variant On surface variant Surface On surface variant*

> 图像说明：4 color roles applied to a side sheet in light and dark themes.

### Standard side sheet measurements

![Standard side sheet padding and size measurements.](https://lh3.googleusercontent.com/2LAblBbcF_ZBcupC3Q2aXZlYse3imp3Y1ePIVfC3DY5iefsYPzFRDPu20wDJmkgcAxlpprO9NpnBwJdHjBTiA32q7BduBlHaREVzxLLbrKkDwA=s2048)

*Side sheet padding and size measurements*

> 图像说明：Standard side sheet padding and size measurements.

| Attribute | Value |
| --- | --- |
| Start/end padding | 24dp |
| Padding between top elements | 12dp |
| Bottom actions height | 72dp |
| Bottom actions top padding | 16dp |
| Bottom actions bottom padding | 24dp |
| Bottom actions alignment (horizontal) | Left |
| Max-width | 400dp |
| Margins (when detached) | 16dp |

## Modal side sheet

![7 elements of a modal side sheet.](https://lh3.googleusercontent.com/mCkCbKeP2EQNehrmAoIhTh8csAxLh6TS5YKqEtZWs-p6OhXjXK3OQ-8GxAiPRoDu7tQQ_qh6pdkkvtk5LLT2ACRvlqzzCn6QkW5TORe1go6W=s2048)

*Back icon button (optional) Headline Container Close icon button Divider (optional) Action buttons (optional) Scrim*

> 图像说明：7 elements of a modal side sheet.

### Modal side sheet color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview/).

![4 color roles applied to a modal side sheet in light and dark themes.](https://lh3.googleusercontent.com/MCbwK4pOf-VBkCt3qXBvBVReNnD3TzDuwLJdajh_CvxUT_TN3_5Ho5v3QyV0SHhv5IHbZP0V5UbCSy8rXaQFJ79cocKme0PSXGWzZT5HUvU=s2048)

*Side sheet color roles used for light and dark themes: On surface variant On surface variant Surface container low On surface variant*

> 图像说明：4 color roles applied to a modal side sheet in light and dark themes.

### Modal side sheet measurements

![Modal side sheet padding and size measurements](https://lh3.googleusercontent.com/ggmDZsvw6x0ei4ktaEtZbG_D-SvR-dKw59udjcKCr7KdED37SNpjgIxFdBL6ySJrdglC7AeXbchojJM7pgxlhcVmcXVp26aCBCmnQ1utyjDL=s2048)

*Modal side sheet padding and size measurements*

| Attribute | Value |
| --- | --- |
| Start/end padding | 24dp |
| Start padding with icon | 16dp |
| Padding between top elements | 12dp |
| Bottom actions height | 72dp |
| Bottom actions top padding | 16dp |
| Bottom actions bottom padding | 24dp |
| Bottom actions alignment (horizontal) | Left |
| Max-width | 400dp |
| Margins (when detached) | 16dp |

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/side-sheets/guidelines -->

![Side by side comparison of a standard and a modal side sheet.](https://lh3.googleusercontent.com/VcZ96mFYmVmFv-9VVQc7rS83Ddg7OfEPG20R6Un36rYCOetixIIxwWMGcDl48qv_Dt-u5SB0Cn25FXkd7HBwQryUPmF5LQ4pPbo98A5i1Wykwg=s2048)

*Standard side sheet Modal side sheet*

> 图像说明：Side by side comparison of a standard and a modal side sheet.

## Usage

Standard side sheets are supplementary surfaces used mostly in medium to expanded breakpoints, like tablet and desktop. They provide a consistent and predictable surface for contextual actions and information.
Standard side sheets display content that complements the screen’s primary content. They remain visible while people interact with primary content.

Common uses include:

- Displaying a list of actions that affect the screen’s primary content, such as filters
- Displaying supplemental content and features

![Standard side sheet showing supplementary information about a photo.](https://lh3.googleusercontent.com/a3lMZJwfENHY4SxoppahR01A-Fi1vtAVcEJOZAszgMrUc1vA19nCuHrcOEey8XhMnZ8SLoseD71zXD2PjtmQh_dnDlYxK1okLtYCffFIRqE=s1352)

*Information about a photo in a standard side sheet*

> 图像说明：Standard side sheet showing supplementary information about a photo.

Modal side sheets are preferred in compact breakpoints, like mobile, due to limited screen size.

They can display the same kinds of content as standard side sheets, but must be dismissed in order to interact with the underlying content.

![Modal side sheet showing filter controls.](https://lh3.googleusercontent.com/u9hIZGONJqfRlom-C3BgRbdysfgaaIu7kuquAL4mjw7k4vgIC1aAqTgLgMsZxU3hhbslFMiFkptC3xekW4H0nW8teBBR-BL3zNZlurKQx2A=s1352)

*Modal side sheet with filter controls*

> 图像说明：Modal side sheet showing filter controls.

Side sheets have a fixed width and typically span the height of the screen.

Their dimensions depend on how the app’s layout is subdivided into UI regions.

![A modal sheet at the right of a screen, with the correct inset.](https://lh3.googleusercontent.com/DirON1uwA38WcJVOr1629NGt5j9hW8o5fXScLSkHPL4P3I-o4WZFvA986AvcepPcJmxsyZVoAQhlLXLO7kqqR7S2UBsx3c1B80R3cpeefP_sRw=s656)

*Place side sheets along the edge of the screen, usually on the right side to avoid interference with any navigational components on the left edge. They can be slightly inset by 16dp.*

> 图像说明：A modal sheet at the right of a screen, with the correct inset.

![A modal side sheet at the right of the screen with the wrong inset.](https://lh3.googleusercontent.com/RlgKVXfmCNm30zWPile8_tOl2q_8YzmsQD4w8sVhR-CkflllAJKY-5dKc8cxNUSIW8EDj98gzuk4rZ_okaLizUW8dPicmhib29E5sIwp_1qV=s656)

*Don’t inset a side sheet from the screen edges far beyond the recommended margin. This makes the sheet’s position and scroll behavior unclear, while obscuring primary content.*

> 图像说明：A modal side sheet at the right of the screen with the wrong inset.

## Anatomy

![4 elements of a standard side sheet.](https://lh3.googleusercontent.com/dSAAwKs-Mav9d7JjapcHwp72Bz6SdsPspFOX6gr5NpbxC69ZElZb3TlzDvQHxeax_eSeMIxmZXHEJ4ONRyOcOdN0kSPcXTnzhGE0RM7-e0cFtA=s2048)

*Divider (optional) Headline Container Close icon button*

> 图像说明：4 elements of a standard side sheet.

![7 elements of a modal side sheet.](https://lh3.googleusercontent.com/-0sLgsJggDW3HjfBuVICoH7sKYA0YMJhle3Kbh1etusNK_3EigVL-VjbWGq-dmMDyVl84yc0i-3-HdxE14E3ts1mfRjVkdsMWSjhNVO4QliOkA=s2048)

*Back icon button (optional) Headline Container Close icon button Divider (optional) Action buttons (optional) Scrim*

> 图像说明：7 elements of a modal side sheet.

### Container

Side sheet containers hold all side sheet elements. Their size is determined by the space those elements occupy.

The container is the only required element of a side sheet.

![A modal side sheet’s container.](https://lh3.googleusercontent.com/0PBbsrLRXGRJgbsaXpyBrAS376As_JdAKXSJ5kft8Rcphf_-5hwhRyNGzQZ76fY3KELJjvWLvQ3Tq1rsXnNZzGz8XR7-3BIOsoXWvpYmL9jN=s1352)

*Container*

> 图像说明：A modal side sheet’s container.

### Back icon button (optional)

Icon buttons can provide ways to exit a side sheet or move to a different experience.
Because the primary content behind or beside a side sheet is always visible, it’s important to provide affordances for leaving a side sheet and returning to the primary content.

![Back icon button on the upper left of a modal side sheet.](https://lh3.googleusercontent.com/nKDKsJEq8EmJ1a0nlne2cv1SDa9U6rugRYJn_9BK6Q-PIPHyvAI1D_MoyqzKHFgsG3PtHi8P7XdOlaS55dwc7V1Zo1WOmkdRvIP8i-JX9Ls=s1352)

*Back icon button*

> 图像说明：Back icon button on the upper left of a modal side sheet.

### Close icon button (optional)

A close affordance provides a consistent method for dismissing a side sheet.

A close icon button is highly recommended, increases accessibility, and makes focused side sheets easier to close.

![Close icon button on the upper right of a modal side sheet.](https://lh3.googleusercontent.com/3DJxTzPD1FaLBxI3AUKYCv8LT82w3rFEioR9JDSG4KqypIy0e1RKreNkhqSidlU5-JStb-7XeapsS0M6fX1NDmUao_1AfHSoKwngAsLY1Bld=s1352)

*Close icon button*

> 图像说明：Close icon button on the upper right of a modal side sheet.

### Action buttons (optional)

Buttons represent actions available from a side sheet. Examples: **Save**, **Edit**, **Download**

Use elevation, fill, and tone to call attention to specific actions.

![Save and cancel buttons at the bottom of a modal side sheet.](https://lh3.googleusercontent.com/dNaOPFIbw5Nfuchkg4zJOp3YPe6DbNcUN8gOhSVCrEIO8087VlGGLVzFVQdL9WmKVpTYlC7GFFbYc0mSZN3NAorl2y7cICMbuXg_DC4JLLZ_=s1352)

*Action buttons*

> 图像说明：Save and cancel buttons at the bottom of a modal side sheet.

### Divider (optional)

Dividers can separate different kinds of content and create distinct regions in a side sheet.

Use a divider to separate:

- Action buttons from content
- User-generated content from system-generated content

![Horizontal divider on a modal side sheet.](https://lh3.googleusercontent.com/BB_4FceLqVS9tp-RIqHc3v67z64g9htViM_9UIvx8hIrogcRF4xG9jqa7qAmcm9FxVAMVQlqTiNju299Y8J5Kce_Gb12ujshWpnxbBBPBVU=s1352)

*Divider*

> 图像说明：Horizontal divider on a modal side sheet.

### Content (optional)

Side sheets can display a wide variety of content and layouts, ranging from a list of actions to supplemental content in a tabular layout.

![2 side sheets with different content displayed side by side.](https://lh3.googleusercontent.com/p928Dtbc8AN-3DANqMDA4R3vX1Scu--0TGSiJ3MFuF0e_P9OXEiYamlr_Fr2z5s1oNKI68NlWclAVZ1xPKu2pfI0csuv9qZCmIRPhp-LOMP0=s1352)

*Form controls shown in a side sheet for app settings*

> 图像说明：2 side sheets with different content displayed side by side.

[▶ 观看视频：Modal side sheets on smaller screens can transition to standard side sheets at larger screen sizes](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flw8ytzch-GM3-Components-SideSheets-Guidelines-1-v01.mp4?alt=media)

> 图像说明：As a small screen changes to a larger size the modal side sheet transitions to a standard side sheet.

## Adaptive design

Side sheets have a default width, but can be resized depending on the needs of the layout. 
When a standard side sheet opens, the body area shrinks to accommodate the sheet’s width while maintaining a margin on the body’s trailing edge.

[▶ 观看视频：Entrance of standard side sheets will cause the body area to adjust and accommodate the new content](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flw8yw08l-GM3-Components-SideSheets-Guidelines-2-v01.mp4?alt=media)

> 图像说明：Body area of a screen adjusts to accommodate entrance and exit of side sheet.

### RTL language support

In right-to-left (RTL) languages, side sheets should appear on the left edge of the window with all elements reversed.

![Side sheet along the left edge of a screen. All buttons and icons are reversed.](https://lh3.googleusercontent.com/uy04-vScLKxDBJyH5n4MfsluiN2fF8q0Cnas8jzPION5FSqeXIjqnrEEZwKJrFIjx3FettYNYoNMYtkCY-rvGX6PMY17h8u7ELO_9yZj5sDI=s1352)

*Side sheet elements are reversed in RTL languages*

> 图像说明：Side sheet along the left edge of a screen. All buttons and icons are reversed.

## Behavior

Side sheets can vertically scroll independent of the rest of the UI.

This allows their scroll position and content to persist while the page is scrolled, and vice versa.
Side sheets cannot scroll horizontally.

[▶ 观看视频：Side sheets can vertically scroll internally when their content exceeds the screen height](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flw8yz6fq-GM3-Components-SideSheets-Guidelines-3-v01.mp4?alt=media)

> 图像说明：Animation showing a side sheet being scrolled vertically to view all the options.

![A side sheet appears to scroll horizontally.](https://lh3.googleusercontent.com/FBZM3MeDjmaG7Y9TVBuR8-UoHmZmSy4Zz4WINddR7nAw209mn4KADQSTYol41bENPvPu97EFCTYTwoPCsYylr3dqvsfKdk01Kb2LOKZRxymW=s656)

*Don’t allow horizontal scrolling or lay out the side sheet in a way that suggests horizontal scrolling. A side sheet’s narrow width leaves limited space to fully view items.*

> 图像说明：A side sheet appears to scroll horizontally.

### Predictive back

On Android, a gesture called [predictive back](https://github.com/material-components/material-components-android/blob/master/docs/foundations/PredictiveBack.md) allows a person to swipe left or right on the side sheet.

When predictive back is used:

- The side sheet detaches from the top and bottom edges of the screen to signal it will close
- The previous screen is revealed in a preview
- The side sheet and its content always scales in the direction of the gesture

[Find a list of compatible components](/m3/pages/gestures#22462fb2-fbe8-4e0c-b3e7-9278bd18ea0d)

[▶ 观看视频：Preview of the result of the gestures: release to commit, fling to commit, and cancel](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flw8z7v0k-GM3-Components-SideSheets-Guidelines-4-v02.mp4?alt=media)

> 图像说明：Swiping to go back shows a preview of the previous screen.

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/side-sheets/accessibility -->

## Use cases

People should be able to dismiss the side sheet using assistive technology.

## Interaction & style

Material requires that a close affordance, such as a close icon button, is always present within a side sheet.

![Side sheet correctly designed with close icon in upper right corner.](https://lh3.googleusercontent.com/0LSf0hnC19HAyDDf88fqzUUo62971bFb2XWjHguURc3jJbZpy8ejGuIyFR-2MSFM27gLA3LjupVjSj8E5kEuDJG7IqeHD17NaXUOXKsEHdP8=s656)

*A close icon button makes the side sheet easy to dismiss*

> 图像说明：Side sheet correctly designed with close icon in upper right corner.

![Side sheet incorrectly designed with no close icon button.](https://lh3.googleusercontent.com/bGugN52A6j4bvI4smHp21cQzZbZv4qaF9YBYdKZDD51XL6yAkHSY_KVtpUF7HkL6G04T2w61MQeJo-E8SqmPJx6OuO9YMeBqpjP7AOhc_yNi=s656)

*Without a close icon button, people can’t predict the opening and closing flow of side sheets, or know if the sheet is transient or permanent*

> 图像说明：Side sheet incorrectly designed with no close icon button.

## Initial focus

Actions within a side sheet can be focused by tab order using a keyboard or switch control.

![Side sheet diagram showing the focus order of headline, close, save, cancel.](https://lh3.googleusercontent.com/MuS9aCeC3P_ukbbopUpL7M9rV8VhBbirg3UofV-_SA7g-v4ABLSE8zgMWQOlHo7WP5XEd7s-KyR15aPB360mGPFofc_F3uKb1Sy7iQ8iOZ0dGA=s1352)

*Visible focus shown on the available actions within a side sheet: Headline Close Cancel Save*

> 图像说明：Side sheet diagram showing the focus order of headline, close, save, cancel.

## Keyboard navigation

| Keys | Actions |
| --- | --- |
| Tab | Focus lands on (non-disabled) icon button |
| Space or Enter | Activates the (non-disabled) icon button |

## Labeling

The accessibility role for a side sheet is **Dialog**.

![Side sheet showing the accessibility role as dialog.](https://lh3.googleusercontent.com/ogti7RlWzhZNIER0PGHxR2hM--wMncqBhexq_aLUiY6OPM1C5NeuaWV29SOOqi5gjdr7dGbCFrlPMnQ2hX5pgrWhVUrQVhUmESeeg09ZQhdB=s1352)

*The role for side sheets is Dialog*

> 图像说明：Side sheet showing the accessibility role as dialog.
