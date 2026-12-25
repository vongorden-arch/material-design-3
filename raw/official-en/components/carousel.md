# Carousel

> 来源：https://m3.material.io/components/carousel ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-11-23T18:36:53.462Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/carousel/overview -->

- Contain visual items like images or video, along with optional label text
- Six layouts: Multi-browse, uncontained, uncontained multi-aspect ratio, hero, center-aligned hero and full-screen
- Layouts can be start-aligned or center-aligned
- Item visuals have a parallax effect when scrolled
- Items change size as they move through the carousel

[▶ 观看视频：Carousels can show items of various sizes](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwuthdnj-GM3-Components-Carousel-Overview-1-v01.mp4?alt=media)

> 图像说明：A carousel being scrolled horizontally. Each carousel item changes shape as it scrolls.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Android / MDC | Android Views (MDC-Android) | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/Carousel.md) |
| Flutter | Flutter | Available | [打开](https://api.flutter.dev/flutter/material/CarouselView-class.html) |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |
| Jetpack Compose | Jetpack Compose | Available | [打开](https://developer.android.com/develop/ui/compose/components/carousel) |
| LIT_IMPLEMENTATION | Web | Unavailable | — |

## Updates

**November 2025**

New carousel layout:

- Uncontained multi-aspect ratio

**2023**

Additional layouts and configurations:

- Uncontained
- Full-screen
- Centered carousels
- Hero carousel layout
- Multi-browse layout

![Items of different widths in an uncontained multi-aspect ratio layout.](https://lh3.googleusercontent.com/fVj4DyPx6HxKN7gxkVrxReCeNppE22Favi2407XaDtWc5AiUxr-xvwqelWFXfRaQ2AayTCiBEwL06duEvTEptd1dEt1FWREyAV1d_2kMAf-MHQ=s1352)

*New carousel layout: uncontained multi-aspect ratio*

> 图像说明：Items of different widths in an uncontained multi-aspect ratio layout.

## Differences from M2

This component is new in Material 3.

- **Shape**: Dynamic carousel items change shape when scrolled
- **Motion**: Carousel items move at a different speed than their content, creating a parallax effect
- **Interaction**: When scrolled, carousel items snap into place to maintain the same layout. Hero carousels swipe through one item at a time. Multi-browse carousels scroll through many items at once.

![Carousel in a contained layout with a large item and a small item.](https://lh3.googleusercontent.com/EL2SYnr9ar80KBR0OhIM-AwXm-uq3qtbqUDn1464-5h_0NsXexW6pS_yRg5El282HmI7y7mYvq9Id0bIkP99VqmVXoFNzn4mKaq9BIDBn2mn=s1352)

*Hero carousels scroll through one large item at a time*

> 图像说明：Carousel in a contained layout with a large item and a small item.

## Research

The Material Research Team conducted two studies (quantitative and qualitative) with over 200 participants to understand their perspectives of five different carousel designs. The studies measured their understanding of how to interact with each carousel, their expectations of the number of items in each design, and how they expected carousels to be used.

**Summary of findings:**

- Participants thought carousels were a good way to explore many different kinds of content
- A previewed or squished item strongly indicated that there was more content to swipe through
- Participants expected around 10 items in a carousel that scrolled multiple items at once
- While some contexts were considered better for some carousel designs, all designs were considered similarly usable

## Specs

<!-- canonical tab URL: https://m3.material.io/components/carousel/specs -->

![4 elements of a carousel.](https://lh3.googleusercontent.com/Bfe7F5i-YHBu3MctH6XdfsSYD1VNZVWrAC2hTpG-vOuHgn1-npiiivwifJe1ddHkbRZxlXtKJuq0GV9ScQUHvelSAEkjsMkWnAUznOdSjSPG=s2048)

*Container Large carousel item Medium carousel item Small carousel item*

> 图像说明：4 elements of a carousel.

## Tokens & specs

Browse the component elements, attributes, tokens, and their values.

_Interactive component token table (component tokens) archived as `raw/source/dsdb/TOKEN_TABLE.43a124d2adc8a2ef.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview/)

![2 color roles of a carousel.](https://lh3.googleusercontent.com/Mzrpy7os0Evw3KGIkxaFfkon8IgFJgpyqGgYD2DIMMbywuPHponDXt8yaG9F6u0lJAhluoYHtJE1Sv2KYym2NJiXYSBSqOT6pMFsQMCdXZF77w=s2048)

*Carousel color roles used for light and dark schemes: Container Surface*

> 图像说明：2 color roles of a carousel.

## States

States are visual representations used to communicate the status of a component or interactive element. [Learn more about interaction states](/m3/pages/interaction-states/overview)

![5 states of a carousel in light and dark schemes.](https://lh3.googleusercontent.com/D7QutV1hQsVv50Nbn-UkT_BAJ4JRYAHLcohN50l4y2t5BDjn0pSq5jHk29phmxHU4H-UZszf7UaQoCPDkjWvVki1t4vlhxzzHfBL9vabMqo=s2048)

*Enabled Hovered Focused Pressed Disabled*

> 图像说明：5 states of a carousel in light and dark schemes.

## Carousel item dynamic widths

All kinds of carousel items dynamically adapt to the width of the container.

Large items have a customizable maximum width that's used to optimally fit carousel items into the available space.

Small carousel items have a minimum width of 40dp and a maximum width of 56dp.

Items change size as they move through the carousel layout.

![Measurements for a small carousel item.](https://lh3.googleusercontent.com/l_O_4sY-OWT2K7Ot5jY_yhXxSErGV6Cu33URxwXPnt8D6oTDXh3oWlg5utAL2Iw0afdYNvkjpYZzLlsXjeONHtFJIqbO4dCEZO2xTzUvChjV=s1352)

*Small carousel items have a minimum and maximum width*

> 图像说明：Measurements for a small carousel item.

## Multi-browse

The multi-browse layout shows at least one large, medium, and small carousel item.

![4 elements of a multi-browse carousel layout.](https://lh3.googleusercontent.com/evx3sPQvpKArdG4MTkQQCOFPM387eGsABK9x_Ecv_LeJy23RGxJyVZU50_GThcTacMUgP5tuLoPOXRwk3s0QZgpKmJpiEj8pG_kZaAgertAC=s2048)

*Container Large carousel item Medium carousel item Small carousel item*

> 图像说明：4 elements of a multi-browse carousel layout.

### Measurements

![Measurements of a multi-browse carousel layout.](https://lh3.googleusercontent.com/Py7GKPNbLAGSs7Zx0w19v21_MWZgZSX5ztGYvSQ8bDM4DeZ-ilsU5Ra3bR2_24qAgkiEn8j7dTfdKO7YGmz8Jfd-cFR80M3rtWzzDt3nwUHtaQ=s2048)

*Multi-browse carousels have padding on both sides of the container*

> 图像说明：Measurements of a multi-browse carousel layout.

| Attribute | Value |
| --- | --- |
| Alignment | Vertically centered |
| Leading/trailing padding | 16dp |
| Top/bottom padding | 8dp |
| Padding between elements | 8dp |
| Large item width | Dynamic, or user-set |
| Medium item width | Dynamic |
| Small item width | 40–56dp, dynamic |
| Item corner radius | 28dp |

## Uncontained

The uncontained layout shows items that scroll to the edge of the container.

![4 elements of an uncontained carousel layout.](https://lh3.googleusercontent.com/p9Q_QbNpwi3QeDBOCZ64MWO3Vm83NIV7SFc6IqJ7BPGlsGidp5FJdTOq4yVq6zCZkqkSf03SLJ2pSEU4vrj7udhaxrBi10bGrtfAWev8AZWU=s2048)

*Container Large carousel item*

> 图像说明：4 elements of an uncontained carousel layout.

### Measurements

![Measurements of an uncontained carousel layout.](https://lh3.googleusercontent.com/kHmHj0O9aT5Nlb2KyOQq6CWd8sRWmGjzg3TMKEzoHQLd9OG08KSdrH7g3vUxMkGebXOb17s3kAT6fh16dVWyzKDJrBkuFIedIZpi3H1rGBmtbg=s2048)

*Uncontained carousel items bleed over the padding on each side when scrolling*

> 图像说明：Measurements of an uncontained carousel layout.

| Attribute | Value |
| --- | --- |
| Alignment | Vertically centered |
| Leading padding | 16dp |
| Top/bottom padding | 8dp |
| Padding between elements | 8dp |
| Item corner radius | 28dp |

## Uncontained mutli-aspect ratio

The uncontained multi-aspect ratio layout shows carousel items of various widths.

![4 elements of an uncontained carousel layout](https://lh3.googleusercontent.com/FM3l_rU4tOFqCVj-gmDwOG9zyWk279AI0tz5aHQa5hRW5v3P4cS3ydvtXKwZMy_ClxODMX76POePAuI9k_ZsvZfZt3yxWISoKWkbSQhmw1M=s2048)

*Container Carousel item (16:9) Carousel item (9:16) Carousel item (1:1) Carousel item (3:4)*

> 图像说明：4 elements of an uncontained carousel layout

### Measurements

![Uncontained multi-aspect ratio carousels only have leading padding, with 8dp of padding between items.](https://lh3.googleusercontent.com/1SazYXoMFnNnFpmqXCe7pchjco1F_R03ws6GfweuJDv4cgafUAQ0l0P_8ELNDh-l8UEyycEhodtkGYJgG_s6Zn0GLzQ6IP4UwcSpCUW9O0N-=s2048)

*Uncontained multi-aspect ratio carousels only have leading padding, with 8dp of padding between items.*

| Attribute | Value |
| --- | --- |
| Alignment | Vertically centered |
| Leading padding | 16dp |
| Top/bottom padding | 8dp |
| Padding between elements | 8dp |
| Item corner radius | 28dp |

## Hero

The hero layout shows at least one large item and one small item.

![3 elements of a hero carousel layout.](https://lh3.googleusercontent.com/I9ALEx4jwdluVMjRmR2zhTCFVHo3N05uccMHUOXxA1pAD-XMUdr9GNHJPfOT9mkNz862VyWH2ItNhseEOpdJsWv1RI-o6-sxxPuV4UG6coQdDg=s2048)

*Container Large carousel item Small carousel item*

> 图像说明：3 elements of a hero carousel layout.

### Measurements

![Measurements of a hero carousel layout.](https://lh3.googleusercontent.com/LOm-yrGl6Hmuxn-eQ995_1ZlFqkd90so8hX-xPss8PWGCyXWDJECAupl-paVut_4taB6DVA7OENO39mxBfDAgXcPC_kZXCNlPTdnCQxBYZ4=s2048)

*Hero carousels have padding on both sides of the container*

> 图像说明：Measurements of a hero carousel layout.

| Attribute | Value |
| --- | --- |
| Alignment | Vertically centered |
| Leading/Trailing padding | 16dp |
| Top/bottom padding | 8dp |
| Padding between elements | 8dp |
| Large item width | Dynamic |
| Small item width | 40-56dp, dynamic |
| Item corner radius | 28dp |

## Center-aligned hero

The center-aligned hero layout shows at least one large item and two small items.

![3 elements of a center-aligned hero carousel layout.](https://lh3.googleusercontent.com/4LmjbjezXxY7ctWR2bmLAa35m3No8ErHZO31L0jTLxRBc3ivUMC_DA5rDEEZRILu8VlJLE__deFfvXQxuvJ0hjhAuD4-MLc1D3RVqUF-7g=s2048)

*Container Large carousel item Small carousel item*

> 图像说明：3 elements of a center-aligned hero carousel layout.

### Measurements

![Measurements of a center-aligned hero carousel layout.](https://lh3.googleusercontent.com/SuFPyTcmkMVHYU4NubWqAMrraBaL0OAFzvUcuXPWlkmIsASj8fOjlwGNfNpl4LP9revB2iU8dc-oFBOXNlX3tfcFfD7ny6W2MrubF9hcGqH1=s2048)

*Center-aligned hero carousels have padding on both sides of the container*

> 图像说明：Measurements of a center-aligned hero carousel layout.

| Attribute | Value |
| --- | --- |
| Alignment | Vertically centered |
| Leading/Trailing padding | 16dp |
| Top/bottom padding | 8dp |
| Padding between elements | 8dp |
| Large item width | Dynamic |
| Small item width | 40-56dp, dynamic |
| Item corner radius | 28dp |

## Full-screen

The full-screen layout shows one edge-to-edge large item.

![2 elements of a full-screen carousel layout.](https://lh3.googleusercontent.com/bn-epGZhbTWJijBRurEco_OYDKB-s-DEYMJgCwj7OSBbLJMEm34yEZY1AaKy2gEKjnMCT--UTHHqR0IOGlwj2p8aaPNPW3zdAENXMy5BwpT0SA=s2048)

*Container Large carousel item*

> 图像说明：2 elements of a full-screen carousel layout.

### Measurements

![Measurements of a full-screen carousel layout.](https://lh3.googleusercontent.com/qo38AJlGFDaPzNKJX24tQG5PrvIQ_PRl0ZEmeh-7YE8FvikHGuh96N5ggGpDoOStYSzbhUAg0-36VmHVC9QmpqGifut7G4QG3G1RCtu13UKO=s2048)

*Full-screen carousels fill the window edge-to-edge*

> 图像说明：Measurements of a full-screen carousel layout.

| Attribute | Value |
| --- | --- |
| Alignment | Centered |
| Leading/Trailing padding | 0dp |
| Top/bottom padding | 0dp |
| Padding between elements | 16dp |

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/carousel/guidelines -->

![Carousel items adapting dynamically to device size by shrinking and reducing in number.](https://lh3.googleusercontent.com/Vx5hOwR4L6vBTQb0G9I7BkFhdp_2TUeOR13F57qE_yo8RdWRCfiNWP4xQo4kjJRn4CpinwJLJnkjshihZzEUVhX3vpedaDeRtftEsEaCKgXT=s2048)

*Carousel items adapt dynamically based on breakpoint*

> 图像说明：Carousel items adapting dynamically to device size by shrinking and reducing in number.

## Usage

Carousels display a scrollable list of items. Carousel items emphasize visuals, but can also contain brief text that adapts to the item size.

There are four carousel layouts:

- Multi-browse
- Uncontained
- Hero
- Full-screen

All of these layouts can be centered, though center-aligned hero is the most common centered carousel.

Carousels can scroll in two ways:

- **Default**: Standard scrolling. Recommended for uncontained layouts.
- **Snap-scrolling**: Scrolled items snap to the carousel's layout. Recommended for multi-browse, hero, and full-screen layouts

![Contained carousel with a large, medium, and small item. Text is hidden on the small item.](https://lh3.googleusercontent.com/IBvB6bUWqrvb23x7JNVc-4hprilr79n-6sLtEKoj8d4iJ3pHgfLSbmdEQY_77m5BZmJFJ_fKy5sI8ZVnxviGxvoy0exacM60YSqpj6vDT9c=s1352)

*A carousel can contain different sized items*

> 图像说明：Contained carousel with a large, medium, and small item. Text is hidden on the small item.

Choose the best carousel layout for your product. Some layouts are more visual-focused, while others are more customizable.

| Layout | Best used for |
| --- | --- |
| Multi-browse | Browsing many visual items at once (like photos), dynamic designs |
| Uncontained | Highly-customized or text-heavy carousels, stacked imaged and text, traditional carousel behavior |
| Hero | Spotlighting very large visual items (like a movie or featured app) |
| Center-aligned hero | Centered, large visual items |
| Full-screen | Vertically-scrolling video or image feeds, immersive experiences |

Carousel items must be fully visible on-screen (except for the uncontained layout). When scrolled, items automatically change size and snap into place to maintain the same layout.

![Multi-browse carousel with all images and text easily legible.](https://lh3.googleusercontent.com/jLfgnRoNZWWr8pCvNAPmIz1LkiGv2AWhv9AkPpkLOPZ4peUzfx08dL43oIxV4zVbSWUeXDlrqIO9Yg4-paDo6yJr-noIHfagsAD0SbhE56Gz=s656)

*Set the large carousel item size to ensure the images and text are easy to read and recognize*

> 图像说明：Multi-browse carousel with all images and text easily legible.

![Multi-browse carousel with a very thin small item, making the image unrecognizable.](https://lh3.googleusercontent.com/X0a_1ACvP3gXvM2nBS1vZrx2yo0kqzwtkS6flnDRnbdplnSgEdQCcndXXd-AOtdublKS2b600pd4oE6--ck6Z1N3W3HuSpLQ9G0IXoGhNMg6=s656)

*Avoid setting carousel items so small that the image isn't recognizable*

> 图像说明：Multi-browse carousel with a very thin small item, making the image unrecognizable.

### Accessibility requirements on scrolling pages

On vertically-scrolling pages, carousels require an accessible way to view all the items without horizontally scrolling. (This requirement doesn't apply to full-screen carousels.)

Material recommends adding a **Show all** button below the carousel, which opens a dedicated vertically-scrolling page of all carousel items.

If the carousel has a header, you can use an arrow icon button instead.

View the [accessibility tab](/m3/pages/carousel/accessibility) for more details and alternate solutions.

[▶ 观看视频：Make sure users can scroll vertically through all carousel items](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwutlc75-GM3-Components-Carousel-Guidelines-1-v01.mp4?alt=media)

> 图像说明：Carousel on mobile has a "show all" button that opens a page with all carousel items.

### Multi-browse

The multi-browse layout is best for browsing many items at once, like photos or event feeds. Snap-scrolling is recommended to ensure items are recognizable and consistently sized.

On larger screens, more large and medium items are visible in this layout.

Avoid using this layout if the carousel items need lots of text or have complicated imagery.

[▶ 观看视频：A multi-browse layout has different sized items within the carousel](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwutm3x8-GM3-Components-Carousel-Guidelines-2-v01.mp4?alt=media)

> 图像说明：Swiping a multi-browse carousel with snap-scrolling. Items adjust size to fit the layout.

At compact breakpoints, only show up to three carousel items if they have text.

If you need to show more than three items, make sure the images and content are easy to understand and recognize.

![Carousel on a phone. 2 large, 1 medium, and 1 small item are fully visible but thin. The items don't have text.](https://lh3.googleusercontent.com/KqufUu4Mfwps-sKh2XnhK71rQcw1Kx9rrRDl6YiHyjYXXrRmcn0CW-DyHxLwqYjRlXm9mugjTt2kxnmBBQMnsVJOFPuuZfksQgG2UjjDMKFm=s1352)

*At compact breakpoints, only show more than three items if the items are easy to understand and recognize*

> 图像说明：Carousel on a phone. 2 large, 1 medium, and 1 small item are fully visible but thin. The items don't have text.

### Uncontained

The uncontained layout is most similar to a traditional carousel, where items are a single size and flow past the edge of the screen.

Both default scrolling and snap-scrolling work well with this layout.

Since items don't change size, this layout can be customized to show more text or other UI above or below each item without the text being masked or cropped.

[▶ 观看视频：Carousel items are all the same size in an uncontained layout](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwutpwf6-GM3-Components-Carousel-Guidelines-3-v01.mp4?alt=media)

> 图像说明：Swiping an uncontained carousel with default scrolling. Items scroll to the edge and can stop anywhere.

### Uncontained multi-aspect ratio

The uncontained multi-aspect ratio carousel has the same layout as the uncontained carousel but contains items of various sizes.

Item widths can range anywhere between 9:16 for min width size to 16:9 for max width.

Only use this carousel layout if the items have various widths.

[▶ 观看视频：Carousel items are of various sizes in an uncontained multi-aspect ratio layout](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmgtvndn1-GM3_Expressive_Carousel_Guidelines%2008_IA_v02.mp4?alt=media)

> 图像说明：Swiping an uncontained carousel with default scrolling. Items scroll to the edge and can stop anywhere.

### Hero

The hero layout is best for spotlighting content that needs more attention, like movie, shows, or other media thumbnails. It highlights one large image to focus on, while providing a sneak peek of what’s next.

On larger screens, more large items are visible.

Use snap-scrolling so users can easily cycle through items one at a time.

[▶ 观看视频：A hero carousel at a compact breakpoint should show one large item and one small item](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwutqti0-GM3-Components-Carousel-Guidelines-4-v01.mp4?alt=media)

> 图像说明：Swiping a hero carousel with snap-scrolling. Items adjust size to fit the layout.

### Center-aligned hero

When the hero layout is center-aligned, it adds an additional previewed item on the leading edge, making the large carousel item centered.

[▶ 观看视频：A centered hero carousel has two small carousel items, with a large item centered](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwuts7ja-GM3-Components-Carousel-Guidelines-5-v01.mp4?alt=media)

> 图像说明：Swiping a center-aligned hero carousel with snap-scrolling. Items adjust size to fit the layout.

### Full-screen

The full-screen layout is best used for immersive experiences like video articles, featured headlines, or items that are visually rich. It can contain text and other UI elements on top of the image.

This layout works best with content that is taller than it is wide, and scrolls vertically. It only works in portrait orientation in compact and medium breakpoints. Don't use this layout in landscape orientation.

Use snap-scrolling for full-screen layouts. Don't use default scrolling.

[▶ 观看视频：Full-screen carousels fill the entire content area of the screen](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwutt19y-GM3-Components-Carousel-Guidelines-6-v01.mp4?alt=media)

> 图像说明：Vertically swiping a full-screen carousel with snap-scrolling. Items fit edge-to-edge.

## Anatomy

![4 elements of a carousel.](https://lh3.googleusercontent.com/XQacZygFiNa1kF53m_tEWqht-WPLXFlrCoeappvOJbWDIHegSKr03fuk3fKzHsWNi7e7hwALH1U0uSaUBE8tAjgNxalLYxynkAuwnZdbBDY=s2048)

*Multi-browse carousel (left) and hero carousel (right): Container Large carousel item Medium carousel item Small carousel item*

> 图像说明：4 elements of a carousel.

### Container

The carousel container holds all carousel items. The number of carousel items visible in the container can change based on the carousel layout and breakpoint.

![An empty rectangle representing a carousel container.](https://lh3.googleusercontent.com/j011lxnF5rtRkdzsrf35tGnWMYxhy408gkl6Bz88a9UcBm7hhNJcqt9au8s95cxm8pkqubufzI9WcUXvZRej4ROp5S0D5-sxi8jmAAN7I2k=s1352)

*The carousel container is a rectangle. It can be used in many ways and stretched to any size.*

> 图像说明：An empty rectangle representing a carousel container.

### Carousel items

Carousel items hold content. A carousel item has no fixed width; it changes width depending on the breakpoint or its position in the carousel's layout. There are three dynamic widths an item can be: **large**, **medium**, and **small**.

![3 sizes of carousel items.](https://lh3.googleusercontent.com/KfYUX_5uFYJP4tOfLUWBm3f4ZZorCdtyjafFuCo3RdQSFWRxAtCkLTC1JVA54Nb5nrDZFHj4iIeoE-lK_PNPBrTTR1k-LwE9FzLP21d5GckiMA=s1352)

*Large carousel item Medium carousel item Small carousel item*

> 图像说明：3 sizes of carousel items.

Large items have a max width that can be adjusted. This changes how all other large, medium, and small carousel items fit on screen. Large items must remain big enough to be easy to understand and recognize.

Medium items adjust width dynamically to the carousel size and available space.

Small items have a width range of 40–56dp.

![2 sizes of carousel items for hero layouts.](https://lh3.googleusercontent.com/bEzB5jTJrVQSKJkKHdPUcrZv4gbyFQvOpGBsRw1_L6vj-2tHmWyEE0cRh3n4I0Ml4LScXgW9zRjoWVBcUPLfu3K56_agiLnfdduUkF0GZRQ=s1352)

*Large item Small item*

> 图像说明：2 sizes of carousel items for hero layouts.

When the large item's max width is narrow enough, more items can be shown on screen at once. At compact breakpoints, this is only recommended for carousels with simple imagery.

![3 sizes of carousel items for multi-browse layouts. 2 large items are visible.](https://lh3.googleusercontent.com/gbD4MOm_6KGBedZesDGwN0q2v_zxlwOSvC_wU81pmd2-MSP2VqqbyUJfmmJvnSOCZCnamMWJxPbG_GNyOyeZEoNY8iCsr4V4QMWVRfHBvS0W=s1352)

*Large item Medium item Small item*

> 图像说明：3 sizes of carousel items for multi-browse layouts. 2 large items are visible.

### Item text (optional)

Carousel items are primarily visual. Item text is optional and should be brief.

If your carousel items require a lot of text, consider using the **uncontained layout**, which can show more information, or use a series of cards instead.

![Contained carousel items with 5 lines of content: a title, a description, and a label.](https://lh3.googleusercontent.com/6JzR7QaGwJR63e5M2i4e8K2DSa_k29UwcZg-WFNYNdMzYvKqnd8QFoJBr76bMuZZoCEczHasP6SlZPrECVUcE_xeH-xhDiKYtN4GIKsdldA=s1352)

*Avoid exceeding two lines of text in carousel items at compact breakpoints unless the background is simple, like a single color*

> 图像说明：Contained carousel items with 5 lines of content: a title, a description, and a label.

Content within a carousel item can adapt dynamically based on the container and breakpoint.

Text should always be understandable at each size. Consider adapting the text to use brief labels on smaller carousel items.

![A carousel item at 3 different sizes to show how text changes at each size.](https://lh3.googleusercontent.com/q1aa07yB2SXL9hNN78DoPAE19dzQiWu4hnZe28bHcwHmpEDeQo5p-xaRouPnR0UjTp-Ph9mTAEyYKmxVebXpT0_A8r4v-Q2L91VcFgQWhifd=s1352)

*Large carousel item with the full title and label text Medium carousel item hiding the title text Small carousel item abbreviating the label text*

> 图像说明：A carousel item at 3 different sizes to show how text changes at each size.

## Adaptive design

As the carousel container size increases, so do the number of carousel items visible at a time.

At compact breakpoints, carousels can comfortably show up to three carousel items at once.

At larger breakpoints, more carousel items are added and scale in size.

Full-screen carousels only ever show one item at once.

![8 carousel items visible at once on a tablet in landscape orientation.](https://lh3.googleusercontent.com/pjJyynoP1SY9mI235Q5zSGYA8mT6_gmxelKmrdtxEG5irO7X8u7_fcSCpQtS1ZUQsq2OusC02ZqWIqCzu-AmsHE5jWpQO-vJeWVC38FYOL0IWg=s1352)

*Carousels can show more items at once on larger screens*

> 图像说明：8 carousel items visible at once on a tablet in landscape orientation.

## Behavior

### Scrolling

Carousel items have a parallax effect when they're scrolled.

The **default** scrolling behavior doesn't snap items to a layout grid. They can stop anywhere in the container. Only use this for the uncontained layout.

The **snap-scrolling** behavior aligns carousel items to the layout grid after they're scrolled. Items snap to the grid when released. Use this for multi-browse, hero, and full-screen layouts.

[▶ 观看视频：Carousel items with snap-scrolling maintain the same layout when released](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwutupr4-GM3-Components-Carousel-Guidelines-7-v01.mp4?alt=media)

> 图像说明：Multi-browse carousel with snap-scrolling. Items slot into the layout once scrolled.

In full-screen layouts, make sure the carousel items snap to the edges of the carousel container. Avoid letting them scroll freely or stop halfway.

Full-screen layouts must use snap-scrolling.

![Full-screen carousel with items stopping halfway off screen once scrolled.](https://lh3.googleusercontent.com/fkIO29gKdLA0Fm1zsudqu0F0ni_gtOY1UOGgkgUDb8tFcz_tvaYfJOjFO6eY9kVLfpimLUBgHLLpy4MqewBTi0JVgiQZNTUfy01Hf9dAfNzx=s1352)

*Avoid scrolling freely on full-screen carousels*

> 图像说明：Full-screen carousel with items stopping halfway off screen once scrolled.

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/carousel/accessibility -->

## Use cases

Users should be able to do the following with assistive technology:

- Navigate to the carousel container
- Navigate between different carousel items
- Activate a carousel item
- Skip over the carousel items

## Requirements on scrolling pages

On vertically-scrolling pages, carousels require an accessible way to view all the items without horizontally scrolling. (This requirement doesn't apply to full-screen carousels.)

Material recommends adding a **Show all** button below the carousel, which opens a dedicated vertically-scrolling page of all carousel items.

[▶ 观看视频：Carousels without headers should use a Show all button to view all carousel items](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwutxg2r-GM3-Components-Carousel-Accesibility-1-v01.mp4?alt=media)

> 图像说明：Carousel on mobile has a "show all" button that opens a page with all carousel items.

![Measurements of a "show all" button added below a carousel.](https://lh3.googleusercontent.com/SGJ-TCPqosL7R0D0WbzjL5lfA-8MJ9QCQaFfF5ZhgwPpkpwJhh-iECfMZRZUBXHTfvxqpwLyzPcmZtCXHmRmDowkYaXqo1V7asbyCPtIxK15=s2048)

*The Show all button should have a padding of 4dp*

> 图像说明：Measurements of a "show all" button added below a carousel.

If the carousel has a header, you can use an arrow icon button instead. Place the arrow icon directly next to the header or in the same row.

Make sure the header is also displayed on the page of all carousel items.

[▶ 观看视频：Carousels with headers should use an arrow to view all carousel items](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwutykt0-GM3-Components-Carousel-Accesibility-2-v01.mp4?alt=media)

> 图像说明：Carousels in a list on mobile with headers have an arrow icon that opens a page with all carousel items.

![Measurements of an arrow icon button added next to a carousel header.](https://lh3.googleusercontent.com/Xhd7os_X70vVWeb1HFUFGxCyLa2RIjULgpm9VGRusDF7zTedtqXMFShO-5PFN6IG38XS33h8jRvKnl6cgHzcxBUvvPl7b0zXZFj1QXwRcLszKw=s2048)

*Headers should align with the leading edge, and the arrow icon should have a size of 48dp*

> 图像说明：Measurements of an arrow icon button added next to a carousel header.

Avoid customizing the accessibility solution when possible. However, if your product needs an alternative solution, consider adding a **Show all** button in nearby navigation, or add alternative control buttons close to the carousel.

Avoid adding UI elements, like arrows or other icons, within or beside the carousel.

![Arrow icons on the left and right of the carousel, reducing container width.](https://lh3.googleusercontent.com/Uqd6ZOb0d3bBz5mIKfYvpy-Df5gqGAntHehCnt7FFw65unmCjGpWBym94ZjedvnNSLhdJH9hktaLcyE_cODICwlXKwH00OIutsw9bYFJRXk=s656)

*Avoid adding buttons into the carousel container or beside it. Place any buttons above or below the carousel.*

> 图像说明：Arrow icons on the left and right of the carousel, reducing container width.

![Arrow icons floating on top of the carousel edge, concealing items.](https://lh3.googleusercontent.com/T7nNO--LchwnETsZWApWV_veoHCbQ5PKq8cwHGQEJiUIwZjyiBxUAG5L_gEn49Jipu3gdpMFVL_ny4kFeqPxoMdPVHhK47PfhTqNnnkxjqk=s656)

*Don't cover the carousel with buttons or other UI*

> 图像说明：Arrow icons floating on top of the carousel edge, concealing items.

## Interaction & style

### Touch

Tapping on a carousel item changes the shape slightly, and creates a touch ripple for interaction feedback.

[▶ 观看视频：Touch: Tap](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwuu2jae-GM3-Components-Carousel-Accesibility-3-v01.mp4?alt=media)

> 图像说明：Carousel providing a ripple feedback when being tapped.

### Cursor

The hover state provides a visual cue that the carousel item is interactive.

When the carousel item is clicked (in both active and inactive states), a ripple appears for interaction feedback.

[▶ 观看视频：Cursor: Hover, click](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwuu32xk-GM3-Components-Carousel-Accesibility-4-v02.mp4?alt=media)

> 图像说明：Carousel changing state when hovered.

### Initial focus

When navigating to a carousel using assistive technology, use **Tab** to place initial focus on the first carousel item. Then, use **Tab** or the arrow keys to navigate the carousel items.

Use the up and down arrow keys to leave the carousel and focus on the next element on the page, like the **Show all** button.

![Diagram of how to navigate a carousel using assistive technology.](https://lh3.googleusercontent.com/97iYIKsf24OT7Wgghg_xKrAB-r2nUcuTIrGouoaIAARjsZ3PVGzVJxcvuIelcIbQvjT5K7Ya8OCzbg0jBaD-qKbKiY6RyNN8I96pVCmnqUyn=s1352)

*Set initial focus on the first carousel item, and use arrows to navigate items*

> 图像说明：Diagram of how to navigate a carousel using assistive technology.

![Diagram of how not to navigate a carousel using assistive technology.](https://lh3.googleusercontent.com/g8MxqDIiSYyGnaRJhpDL6hIgjUMuH8JNQon8bjBmQz69ptRaHf3I-XuTJ0SO_2o8iMZyrFknfuJTcEHLTmKBUPwPOdEkfrkjUAvlzuzKUZU=s1352)

*Avoid focusing on the carousel container*

> 图像说明：Diagram of how not to navigate a carousel using assistive technology.

## Keyboard navigation

| Keys | Actions |
| --- | --- |
| Tab or Arrows | Moves to the previous or next carousel item |
| Space or Enter | Activates the focused carousel item |

## Labeling elements

The carousel container has the **container** role.

![Accessibility labels of a carousel.](https://lh3.googleusercontent.com/P-9muUew9kmoOfH9x3IT7EPLeHp9ZRxjV0GJBKH29UuNT7im6zsv0c93l6HJLIL2xHQQsRtIy4nXy7AYvnXIo2F_OL3dk2uxRvrScuMyCFeW=s1352)

*The carousel container is labelled appropriately and has the container role*

> 图像说明：Accessibility labels of a carousel.

Each carousel may have a different number of items, so the label reads out the total amount of items and the current item in focus.

![Accessibility labels of a carousel item.](https://lh3.googleusercontent.com/vO4cwJPUhY-Yj-WJVylXiNwadpJmPnqMkr3pL_docpfcB4wNL0u4a47Pw6fehynlsnTmQd5h90b1rSrnT2vqpj4Z_4GevRscVlpvfK3NHcR2pA=s1352)

*The carousel item label indicates the current item in focus and the total number of items*

> 图像说明：Accessibility labels of a carousel item.

## Reduced motion

When reduced motion settings are turned on, the parallax effect should be removed and carousel items should no longer expand as they come into view. All items are the same size.

Make sure carousels with reduced motion reach the edges of the window to avoid clipping visuals.

[▶ 观看视频：Default carousel for multi-scroll Carousel with reduced motion settings turned on](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwuu4mjv-GM3-Components-Carousel-Accesibility-5-v01.mp4?alt=media)

> 图像说明：Comparison of a multi-browse carousel with the reduced motion setting off and on.

For hero carousels with reduced motion, the small carousel item is only partially shown on screen.

[▶ 观看视频：Default carousel for single-scroll Carousel with reduced motion settings turned on](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwuu5ddb-GM3-Components-Carousel-Accesibility-6-v01.mp4?alt=media)

> 图像说明：Comparison of a hero carousel with the reduced motion setting off and on.
