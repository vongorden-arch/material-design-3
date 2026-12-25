# Elevation

> 来源：https://m3.material.io/styles/elevation ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

Elevation is the distance between two surfaces on the z-axis

_Updated: 2026-12-01T21:06:02.547Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/styles/elevation/overview -->

- Elevation is applied to all surfaces and components
- Tokens codify the distance on the z-axis to ensure components appear consistently relative to each other
- Tokens have no shadows or color; each platform determines the specific shadows and values to use at each elevation level
- Elevation can be shown as tonal surface colors or shadows
- Avoid changing the default elevation of Material 3 components
- Stick to using a small amount of elevation levels

Elevation is measured as the distance between components along the z-axis in density-independent pixels (dps).

![1 diagram shows a light purple square and a darker purple square. A second one shows a side view of the squares in elevation, showing that the light square is lower in elevation than the dark square.](https://lh3.googleusercontent.com/wVpOCYurY_58XPS2ATFwMmyYRwifmdsb3_Oq8vjBO7uD1_Jcwms_EE3-Q5vuyE6drQq62UiPgK5kFVi18-0tAMtnvA6vVF7SIJnW2nTxMfU=s2048)

*Elevation represents the distance between elements. The product applies color to represent elevation. One surface at 1dp elevation and another surface at 8dp elevation, as viewed from the front The difference in elevation between the two surfaces is 7dp, as viewed from the side*

> 图像说明：1 diagram shows a light purple square and a darker purple square. A second one shows a side view of the squares in elevation, showing that the light square is lower in elevation than the dark square.

## Availability & resources

| | Resource | Status |
| --- | --- | --- |
| Design | Design Kit (Figma) | Available |
| Implementation | Flutter | Available |
| Implementation | Jetpack Compose | Available |
| | MDC - Android | Available |
| | MWC - Web | Available |

## Differences from M2

- Shadows: Instead of applying shadows by default to all levels, use shadows only when required to create additional protection against a background or to encourage interaction
- Color: New color mappings and compatibility with dynamic color
- Levels: Elevation is now described in terms of levels

![Diagram of 2 concentric squares. The inner square is at 12dp and has a larger shadow than the outer square, which is at 3dp.](https://lh3.googleusercontent.com/QxaDHUic8Axc21-MhjsxoctOnNcuq_HEsndH-dEGxIHmFmXRklW-1durVuqcTX_4F2CmCXWzyALoV1Ye4b6guSOeXOVeoRCeHSUZ4lmvd4w2QQ=s656)

*M2: Shadows applied at all levels*

> 图像说明：Diagram of 2 concentric squares. The inner square is at 12dp and has a larger shadow than the outer square, which is at 3dp.

![Diagram of 2 concentric squares without shadows. Instead, the inner square is at level and tonally darker than the outer square, which is at level 2.](https://lh3.googleusercontent.com/ALILIaHq-rFKpokcaK1va4QJgs_s5mJRI0JFc4TkUrMbcn6AMac1yOuZitc3TJ1ZhqnpmA_Zp6OgN0VsDGWIaY8i_f7KtdbDx5I-Wa4B7Aet=s656)

*M3: Using color instead of shadows to communicate elevation*

> 图像说明：Diagram of 2 concentric squares without shadows. Instead, the inner square is at level and tonally darker than the outer square, which is at level 2.

## All surfaces & components have elevation values

Surfaces at different elevations do the following:

1. Allow surfaces to move in front of and behind other surfaces, such as content scrolling behind app bars
2. Reflect spatial relationships, such as how a FAB's shadow indicates it's separate from a card collection
3. Focus attention on the highest elevation, such as a dialog temporarily appearing in front of other surfaces

[▶ 观看视频：Elevation can be depicted using shadows or other visual cues, such as surface fills with a tone difference](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwykjf69-GM3-Styles-Elevation-Overview-1-v01.mp4?alt=media)

> 图像说明：2 screens showing surfaces moving in front of and behind other surfaces, the shadow of a FAB, and a dialog appearing at the highest elevation.

### Resting elevation (default)

All components have a default resting elevation. Avoid changing the default elevation of Material components.

![A floating action button with a shadow.](https://lh3.googleusercontent.com/q5Zjx_92JaQEeErZjWVN9jCOiDJSzza0F6LpDJ65YbJHElXDzEIo0XjamJqQYegjyS4PPUQRoiq69Zbb7vuWKSXQGthC2gDj7OWefPFhL8s=s1352)

*All components have a default elevation which should be used*

> 图像说明：A floating action button with a shadow.

### Changing elevation

Components should change elevation in response to system events or user interaction, like hovering. This elevation change should be consistent across all similar elements.

For example, hovering a FAB temporarily increases the elevation by 1 level, from level 3 to level 4. All Material buttons increase elevation by 1 level when hovered.

[▶ 观看视频：Hovering over a button increases its elevation to show user interaction](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwykkk4p-GM3-Styles-Elevation-Overview-2-v01.mp4?alt=media)

> 图像说明：FAB elevation from the top and side showing the button elevation changing from 5dp to 8dp on hover.

## Applying elevation

<!-- canonical tab URL: https://m3.material.io/styles/elevation/applying-elevation -->

Material 3’s elevation system is deliberately limited to just a handful of levels. This creative constraint means you need to make thoughtful decisions about your UI’s elevation story.

![Diagram showing the 5 elevation levels and their respective dp values.](https://lh3.googleusercontent.com/ODecWcQQfNmNsnd_XorZnkCwISwrFNtmZH0XAGSsNtdqPQPE3Xg1RGY0iFGybWTHQcasphUswYr6rTvt5DvY7PE01SwK5HaMTiGAPHu0kNBstg=s2048)

*Material uses six levels of elevation, each with a corresponding dp value. These values are named for their relative distance above the UI’s surface: 0, +1, +2, +3, +4, and +5. An element’s resting state can be on levels 0 to +3, while levels +4 and +5 are reserved for user-interacted states such as hover and dragged.*

> 图像说明：Diagram showing the 5 elevation levels and their respective dp values.

## Depicting elevation

Elevation can be depicted using shadows or other visual cues, such as surface fills with a tone difference or scrims.

To successfully depict elevation, a surface must show:

- Surface edges, contrasting the surface from its surroundings
- Overlap with other surfaces, either at rest or in motion
- Distance from other surfaces

![3 images. The first shows a violet square overlapping a white square. The second shows 2 overlapping squares with the same color, but with shadows beneath the top square. The third shows a violet square overlapping a dark gray square.](https://lh3.googleusercontent.com/TfYwnjnrmXYv7Rv2KIZcVbzcqXasOOc6OWVvPCEydWGLr1QBQAnXOX05ZzZRLP3lOAb7ra7uQiHSH8O2Db6vJpgzxwuFMH-HrLV8OvDHKBFQ=s1352)

*Two overlapping surfaces with distinct tonal values Two overlapping surfaces with the same tonal values separated via shadow Two overlapping surfaces with the same tonal values separated via scrim*

> 图像说明：3 images. The first shows a violet square overlapping a white square. The second shows 2 overlapping squares with the same color, but with shadows beneath the top square. The third shows a violet square overlapping a dark gray square.

### Tonal difference

Tonal difference between surfaces helps to express the tactile quality of Material surfaces. It shows where one surface ends and another begins by separating different parts of a UI into identifiable components. For example, the edges of an app bar show that it's separate from a list, communicating to a person that the list scrolls independently of the app bar.

By default, Material 3's surfaces use tonal difference to indicate separation. Other methods can be used to indicate edges, such as:

- Giving surfaces a drop shadow
- Placing a scrim behind a surface

![Elevation, scrim, and tonal differences used to indicate separation.](https://lh3.googleusercontent.com/w6XRZlIoyNN9cICBgPxlIEZ65ZpDSOl6-b8NT03LduBi3mpAxKgv6ZJPWBB0E1p7tWEwp9YqJNfqgvYz-tdZuEgMMlpzryg1uH-k7a8dJIPC=s2048)

*A FAB's elevation helps separate it from body content A scrim appears below a modal to communicate importance Tonal differences between a navigation bar and body content indicate separate surfaces*

> 图像说明：Elevation, scrim, and tonal differences used to indicate separation.

For interactive components, edges must create sufficient contrast between surfaces (by meeting or exceeding accessible contrast ratios) for them to be seen as separate from one another.

![FAB separated from the surface beneath it using a shadow.](https://lh3.googleusercontent.com/X-MBNyUoVwFMDcOeLmT_1fsLwQ9XkRnLX1corx0CZX4tn0bgoJilxs4f8xGNlDLAYfCx_x7Wa5BfCszEtmknw-JRFtD96kHRT3Q3uqNSpDQg=s656)

*Ensure floating elements have sufficient contrast with surfaces beneath*

> 图像说明：FAB separated from the surface beneath it using a shadow.

![FAB without shadows, insufficiently separated from the surface beneath it.](https://lh3.googleusercontent.com/z2DubCgkMkiS0ubkW2IGgJriblKLopqk1AqBxiAdfu0GrOKu7JAAvRw8ORw1J4tkbz5B-GfS-rK3E4D5THcLHaadbe-41b7AMI-o_yArTP54=s656)

*Don't use colors with insufficient contrast. The relationship between surfaces must be clear.*

> 图像说明：FAB without shadows, insufficiently separated from the surface beneath it.

### Surface color roles & elevation

You can pick from a range of surface and surface container color roles. These roles are not tied to elevation, and provide flexibility for defining containment areas.
Any overlapping containment areas or components should have different color roles in order to visually communicate separation.
[More on surface color roles](/m3/pages/color-roles/tab-1#89f972b1-e372-494c-aabc-69aea34ed591)

![Diagram of email home screen with "1" indicating the list item background color and "2" indicating the navigation bar background color.](https://lh3.googleusercontent.com/o5l8yV8a8-auXGtA7NMH32YcoPE3HviFEp6rOsHiD2yYvCusxshjgj0OeM6-1k5r2lIXfYto6aDWEHUCcNqxg3IGgMUubXpQhCbB7Jhka3Pm=s1352)

*Surface Surface container*

> 图像说明：Diagram of email home screen with "1" indicating the list item background color and "2" indicating the navigation bar background color.

## Shadows

Shadows can express the degree of elevation between surfaces in ways that other techniques can't.

Both a shadow’s size and amount of softness or diffusion express the degree of distance between two surfaces. For example, a surface with a shadow that's small and sharp indicates a surface’s close proximity to the surface behind it. Larger, softer shadows express more distance.

![Podcast app with each show displayed as a card separated from the background using small dark shadows.](https://lh3.googleusercontent.com/tal7oyZ-rwrGymLaK_EVIRaC9TN1heh50SBRm5fNVTFk8ZWr8T5sW4_6mcPT-pvgK3lWoky7j8n1hFJSLD4jJKBezm-sZXEYMkHNA5hU0KRxKQ=s1004)

*Smaller, sharper shadows indicate a surface’s close proximity to the surface behind it*

> 图像说明：Podcast app with each show displayed as a card separated from the background using small dark shadows.

![Podcast app with each show displayed as a card separated from the background using more fuzzy and diffused shadows.](https://lh3.googleusercontent.com/QPGLmyLa-8MsDyJYpNkwfnJiTJRkE9Z13rvb5OJNth5Y4WLgg3fI1gMVOGiqjqkkm5HvT2OAv4yymdZ9sFNDlIUzHBWTNKb79MmiGTudrMBs=s1004)

*Larger, softer shadows express more distance between a surface and the one behind it*

> 图像说明：Podcast app with each show displayed as a card separated from the background using more fuzzy and diffused shadows.

When it comes to applying shadows, less is more. The fewer levels in your UI, the more power they have to direct attention and action.

### When to use visible shadows

#### Protect elements

When a background is patterned or visually busy, the hairline style might not provide sufficient protection. In these cases, use elevation to separate and emphasize elements such as cards, chips, or buttons.

![Buttons with shadows separating them from a background image.](https://lh3.googleusercontent.com/6koduHD7x5cDJhCumtxjIWPGaYscnZFO5HnW465r8KEyznh9f-JiSElAgHCREfFOB6Zpx5fBusMArnx60rlPgu04KPKXrLea74fDa4AwG_pV9g=s1352)

*Interactive elements are emphasized with elevation*

> 图像说明：Buttons with shadows separating them from a background image.

#### Encourage interaction

Elements can temporarily lift on focus, selection, or another kind of interaction, like swipe. A raised element can also lower when a higher element appears.

[▶ 观看视频：Elevation encourages interaction](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwynmywr-GM3-Styles-Elevation-Applying_Elevation-1-v01.mp4?alt=media)

> 图像说明：Screen in an email app in which sliding over an email card allows you to delete it.

## Scrims

A scrim can bring focus to specific elements by increasing the visual contrast of a large layered surface. Use the scrim beneath elements like modals and expanded navigation menus.

Scrims use the scrim color role at an opacity of 32%.

![Large screen news app with a navigation rail separated from the body content by a scrim.](https://lh3.googleusercontent.com/o3L8_GNnb4_qMq2FgGYj4FtlXtq5jYuHkJfFjPNXPKD0ARCseQMpj3apgI_8nd2zqh5RIjGKdFkPu6BIBX-P6VWVTXYcfN5Feq2dwldzQKK1=s2048)

*Scrims help bring focus to important elements like the navigation rail*

> 图像说明：Large screen news app with a navigation rail separated from the body content by a scrim.

## Tokens

<!-- canonical tab URL: https://m3.material.io/styles/elevation/tokens -->

## Tokens

Elevation levels can be implemented with tokens. Surface tint color is deprecated. Use elevation level tokens (0–5) instead. [Learn more about design tokens](/m3/pages/design-tokens/overview)

_Interactive design-token table `ELEVATION` archived as `raw/source/dsdb/ELEVATION.20543ce18892f7d9.json.gz`._

## Component elevation

Most components have a default elevation. Component elevation is only used to determine where the component sits in relation to other components, including when hovered or focused, which usually raises elevation by one level. Elevation has no shadow or value of its own by default.

| Resting level | Component | dp height |
| --- | --- | --- |
| 5 | (not assigned as resting level) | 12dp |
| 4 | (not assigned as resting level) | 8dp |
| 3 | Date pickers Dialogs (modal) Extended FAB FAB FAB menu (close button) Search Time pickers | 6dp |
| 2 | App bar (scrolled) Menu Navigation bar Rich tooltip Toolbar | 3dp |
| 1 | Banner Bottom sheet (modal) Button (elevated) Card (elevated) Chips (elevated) Navigation drawer (modal) Side sheet (modal) | 1dp |
| 0 | App bar (not scrolled) Buttons (filled, tonal, outlined) Button groups Cards (filled, outlined) Carousel Chips Dialog (full-screen) Extended FAB (in navigation rail) FAB (in navigation rail) FAB menu (list items) Icon buttons List Navigation rail Segmented button Side sheet (docked) Slider Split button Tabs | 0dp |
