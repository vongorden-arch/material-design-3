# Spacing

> 来源：https://m3.material.io/styles/spacing ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

Spacing is the distance around and between component and layout elements

_Updated: 2026-07-17T05:30:14.238Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/styles/spacing/overview -->

- Apply spacing tokens to the margins, padding, and gaps of a component, UI element, or layout
- Adapt spacing to different values based on context, like mobile vs desktop, or density settings
- The spacing system is measured on an 8dp scale, where **space100 = 8dp**
- Spacing is applied to the flow of elements (horizontal, vertical), or in relation to the elements (leading, trailing, top, bottom, gap)
- [More details on grid & spacing design principles](/m3/pages/grids-spacing)

![Bottom padding of small and large buttons is space200 and space400. Leading padding is space300 and space600.](https://lh3.googleusercontent.com/24cJJF12Ekrkmg01esHU0eZ-5hdLQKOomNKm0Ru1dcuWgtuOhM4NW7oxMX4tGv9SJudE7WvGcDl2pRvS50g-8gxTzlb-hsH8TiLl06lgD6VX8w=s2048)

*Spacing should adapt to component size, layout, form factor, and other contexts*

> 图像说明：Bottom padding of small and large buttons is space200 and space400. Leading padding is space300 and space600.

## Availability & resources

| Type | Resource | Status |
| --- | --- | --- |
| Implementation | Android Views (MDC-Android) | Unavailable |
| Implementation | Jetpack Compose | Available |
| | Web | Unavailable |

## Spacing units

Spacing units follow an 8dp scale. Rather than defining every value, Material only defines the most recommended spacing unit values on the scale. The system can be extended to add more spacing units and patterns as needed. [More on spacing tokens](/m3/pages/spacing/tokens/)

![A spacing scale shows 2, 4, 6, and 8 at the bottom range and 48, 56, 64, and 72 at the top of the range.](https://lh3.googleusercontent.com/1i7Vixnqdo_v6OoC6HEdjtxmTUO0OwKO7c8j8mpuBxWqxiefhSK4BbdTjNsiNNDlgDsk_N93MBo6rEzrdtPUKPYe5UeBhPqPb9zky19PzRg=s2048)

*Spacing units are are created as a multiplier from the baseline unit of 8dp, which is space100*

> 图像说明：A spacing scale shows 2, 4, 6, and 8 at the bottom range and 48, 56, 64, and 72 at the top of the range.

### Component layouts

In **components**, spacing units define the padding and gaps between individual elements of a component, such as text, icons, and controls.

![Padding and gaps applied to a mobile layout and 2 components.](https://lh3.googleusercontent.com/t0CnLhPEL0Fk48e3nFvz1UpbeB8nr1QPiDkDF056kbp-YbhX-MGOpjzbu7wQNjJ00OlItzaktU8oW3sBlk8ZnTrq_LHwkL9pTkWrVTpfidc_Gg=s1352)

*Spacing concepts for components: Vertical padding (top & bottom) Vertical gap Horizontal padding (leading & trailing) Horizontal gap*

> 图像说明：Padding and gaps applied to a mobile layout and 2 components.

### Page layouts

In **layouts**, spacing units standardize the overall composition of the page, like where text, UI elements, and components go.
Layouts use:

- Panes, spacers, and margins to structure the page
- Padding and gaps to organize content within the panes.

![Padding and gaps applied to a mobile layout and 2 components.](https://lh3.googleusercontent.com/BD4bZmIvqRNBDUlmGsj0j2ejXijtPrDP4T8YKguBPEPsR1u7ucaju3KxCp7TSQbpZtLbtQGRQACQaQhXvlhnTtOd0i2-U1L0LRM4bGaWGFHA_A=s1352)

*Spacing concepts for layouts: Margin Top padding Horizontal padding (leading & trailing) Spacer (gap) Vertical gap*

> 图像说明：Padding and gaps applied to a mobile layout and 2 components.

## Parts of spacing

Spacing has three categories: **padding**, **gaps**, and **margins**.

- Padding: Space inside an element
- Gap: Space between elements in a grid or container
- Margins: Space outside an element

The position of the spacing can be **vertical**, **top**, **bottom**, **horizontal**, **leading**, or **trailing**.

- **Leading** and **trailing** edges swap sides in right-to-left (RTL) languages. [More on RTL layout design](/m3/pages/bidirectionality-rtl)

For example, the [search](/m3/pages/search/specs) container has:

- 8dp vertical padding
- 8dp horizontal gaps
- 24dp horizontal margins (12dp when focused)

![Default search spacing.](https://lh3.googleusercontent.com/1RvaP5xzVyd30lDFFi71y0C9ijr_3VSJjt4qzKpNobWQLiL4pub9O4LW22Vp9BiovPgP2QTLs7g-U-k7HtYOVDIVFnnU1EyXk-EPnbV3_KNI=s656)

*Search horizontal margins are 24dp by default to ensure accurate placement from the screen edge*

> 图像说明：Default search spacing.

![Active search spacing.](https://lh3.googleusercontent.com/MHgdxZ1Y0_XEnKfI7wOePraReLCFF7aAROKGrB3U7EEHlDbDb-9yvoR8LCLEfUispP3vsE1EYsoMLWzHPLJS3GVFZFUozx1WvoAeAPH1OwOs=s656)

*Search margins change to 12dp when focused, while the container padding and horizontal gaps remain the same*

> 图像说明：Active search spacing.

### Padding

Padding is the spacing inside an element. It adds a buffer from the container edge to the content, like text and icons.

![Examples of each possible padding value.](https://lh3.googleusercontent.com/4fjlCb1Hv1GklRTAFDXy6jRaZHimXBCf5cRlky0bkhcqnXureSn9ZgJomsREu6LzjISwmz11q1ujfAOGWCROHtRR9Bo4qv4gT7MulTKX1tnO=s1352)

*Padding can be horizontal or vertical, or on a specific edge: leading, trailing, top, or bottom*

> 图像说明：Examples of each possible padding value.

### Gaps

Gaps are the spaces between elements in a grid or container. Horizontal gaps are between side-by-side elements, and vertical gaps are between stacked elements.

Use a **horizontal gap** and **vertical gap** for simple components where gaps are always the same size.

Complex components with many different gaps should define them by the elements on each side, like an **icon-label gap.**

![Examples of each possible gap value.](https://lh3.googleusercontent.com/URv7R0u6VP0fTFOsR57eNxhV5zWqXT5YGGhupe1R6scjMKc7fk62m7c3xIPbG1fkwHMyVsPFig0p5kfhx8D8acOhp2roy6m2klHizW41HQnY=s1352)

*Gaps can be horizontal, vertical, or defined by the elements around it*

> 图像说明：Examples of each possible gap value.

### Margins

Margins are the spacing outside an element. They add a buffer between the element and the parent container or screen edge.

**Use padding & gaps before using margins:**

- Material rarely uses margins in components; padding and gaps tend to apply spacing in a more uniform way
- Only use margins to apply further spacing beyond the parent container’s padding, or in layouts

![Examples of each possible margin value.](https://lh3.googleusercontent.com/Uej531phqGhBTYMQKH5AP-VwMyYP_UI1t7bbRz488DmpAyMy3BuBISMZsNCN0p0vs3GTHKBjQtZcyhvKyUdavTwawKp93V2EoNJpEYtdgnhA=s1352)

*Margins can be horizontal or vertical, or on a specific edge: leading, trailing, top, or bottom*

> 图像说明：Examples of each possible margin value.

![Button with uniform container horizontal padding.](https://lh3.googleusercontent.com/AUjGhLqpLlbTU8kF_e98BPSLOW9exO2OYRsNauGYtgcsvZns5gcaKZcpAu7NXPEFuxXm-Ys3pyVrgHWHLyYZ0SCciYK1tr63msIeHNJWGA=s1004)

*Define padding and gaps on the parent container to organize all elements inside*

> 图像说明：Button with uniform container horizontal padding.

![Button icon with different leading and trailing margin values.](https://lh3.googleusercontent.com/WOj0iXnSEcn6lgEmib19ln0ylwaxB7cy4BXqcyG3Ep6TX_WgJZquxUo5WOPfhZyjYU1Ryxg3BWpEYDr-pUILrTmb6KtVO5wJCKqIzX1aJWvB=s1004)

*Avoid defining margins on child elements as they usually aren’t uniform, and require more tokens*

> 图像说明：Button icon with different leading and trailing margin values.

## Applying spacing

<!-- canonical tab URL: https://m3.material.io/styles/spacing/applying-spacing -->

Material’s spacing system is intentionally designed to be a simple linear scale. Unlike the color system, which adjusts light and dark theme logic across all components at once, tailored spacing logic is built within each component.

![Component and system token mapping for the leading padding of three different icon buttons.](https://lh3.googleusercontent.com/cf3bGl-B-QvrOsOEplzAecpwNlHNYzUGFNxpMtlLyN1bcPgOPb4TVNuONKdisSJQLwaRztN2pIInXkoS0c0DYajzQ2vL1cJApYAFfaxfNPs=s2048)

*Components have padding tokens that map to system tokens, which resolve to final values*

> 图像说明：Component and system token mapping for the leading padding of three different icon buttons.

## What to use

### Pre-tokenized components

Some Material components map to spacing system tokens out of the box. This mapping can be customized by products to adapt to form factor or density.

Note: Work is ongoing to hook up all Material components to spacing tokens.

### System tokens

Spacing system tokens define the recommended values. Apply these to your product’s custom components and layouts, replacing any hardcoded values.

If the right system token doesn’t exist, [customize the system](/m3/pages/spacing/applying-spacing#f1a6df59-f03d-4949-b1e6-d2dd4422c730) and add your own.

![Button with spacing tokens for all padding and gaps.](https://lh3.googleusercontent.com/z9LPTFFXUOp8IfQnf_Kq6n3h68w-ocY3iiE2QsU-AJGgncj01zTAs2eeES2WzByRSBHXs9-CNuImsEhsZvVtzNaM6Cpqq1ZIMNQRo-j0UA5x_g=s656)

*Many Material components map to spacing system tokens*

> 图像说明：Button with spacing tokens for all padding and gaps.

![A list of spacing system tokens from 100 to 400.](https://lh3.googleusercontent.com/3lzSTlvPFdLGIagDMoDkYnL-oDXu3fHutM9nq1NoON8uXNzPoOCan_vpyZhujeuEs5zK4I1ch-ygMjG4o50tqtk6ftEgMnqzyKfbyTrAm_0=s656)

*System tokens define all spacing values recommended by Material*

> 图像说明：A list of spacing system tokens from 100 to 400.

### Spacing complements text scaling

When text is scaled up to 200%, the same spacing should be preserved by default.

![A button with text scaled to 200% uses the same spacing tokens as an unscaled button.](https://lh3.googleusercontent.com/epgZ8hBgCnveeu_vvgtquM7wosl4AqLnIzGvt3kxBsrybiHqYZFbI7T1gy7CRQ8LzEEZzb1xSEGeMNkIXm6VApGQP8-oak3xrMnvfhMFxTkIuw=s1352)

*Keep the same spacing when text scales*

> 图像说明：A button with text scaled to 200% uses the same spacing tokens as an unscaled button.

## Customizing the system

The spacing system is meant to capture Material’s design intent, but customization is expected and often necessary. How you customize the system depends on your needs:

### Customize Material’s existing component spacing

Use this approach to customize how the base component appears across the entire product.

- For example, change the “button top padding” mapping from **space125** to **space200** for a taller default button.

![A button’s vertical padding is changed from space125 to space200.](https://lh3.googleusercontent.com/J2BRgKID4IdFbohfbYoYPqv9QhDwId9-paOQBv-vuMyAMNwzsaKaaPaTjT2bPBlIhMmQ2OtfsKn2NiuTeT-Xb_eeadmtks14Z7ql_8-LBCY=s1352)

*Customize component spacing to change it across the entire product*

> 图像说明：A button’s vertical padding is changed from space125 to space200.

### Add custom system spacing & patterns

Use this approach when you need spacing units beyond what Material provides, or have common adaptive spacing patterns in your product.

- Follow the multiplier pattern for new space tokens, so **space225 = 18dp** (8dp x 2.25).
- Spacing patterns unique to your product can be tokenized.

- For example, if cards and sheets adapt horizontal content padding the same way, you could create a **surface content horizontal padding** token for that pattern.

![An outlined card and a bottom sheet both use the surface-content.padding.horizontal spacing pattern token.](https://lh3.googleusercontent.com/y6FGYvYsLpzQmnYrRWiqq2Xhb-seiC6QJ881081ACr_E_AJxl_2bi6WIKacr8-EFp1gxnYHfM0tcmnrg4a4xO3tSAwQRJgNlR0W-LuH9J_Xz=s1352)

*For products that adapt spacing the exact same way, consider creating a token for that pattern*

> 图像说明：An outlined card and a bottom sheet both use the surface-content.padding.horizontal spacing pattern token.

### Add adaptive layout & density

Use this approach when you want the same core component, but want it to appear differently in specific situations, like screen sizes and density settings.

- Adaptive layout: Map the spacing to different system tokens for each device type, such as mobile or desktop
- Density: Adapt vertical padding to different spacing values for each setting

[▶ 观看视频：Components can be customized to adapt spacing to each form factor](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmp47k75s-GM3%20-%20Spacing%20-%20Applying%2001%20-%20%20IA%20-%20v01.mp4?alt=media)

> 图像说明：A button’s spacing changes based on if it’s on mobile, desktop, cars, XR, or TVs.

[▶ 观看视频：Components can be customized to adapt spacing to density settings](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmp47kp67-GM3%20-%20Spacing%20-%20Applying%2002%20-%20%20IA%20-%20v01.mp4?alt=media)

> 图像说明：A list item’s spacing changes based on density settings of 0 to -4.

## Tokens

<!-- canonical tab URL: https://m3.material.io/styles/spacing/tokens -->

> Note: star Note: The spacing system tokens are only used on Jetpack Compose.

## System spacing tokens

_Interactive design-token table `MEASUREMENT` archived as `raw/source/dsdb/MEASUREMENT.20543ce18892f7d9.json.gz`._

System spacing tokens are a linear range of spacing values recommended by Material. They’re intended to cover the majority of spacing needs within the design system. The base unit of measurement **md.sys.measurement.space100** is **8dp**. [Learn more about design tokens](/m3/pages/design-tokens/overview/)

![The spacing system tokens, built from 8dp (1x). The range covers 0x to 9x.](https://lh3.googleusercontent.com/Yq-cKbwvdQq1Fxf1l9KrK9PMZ2AqxJjGlVmNdZrN2ddkVR0i0LRlQgEDtS4cytP3rSUtzGTQQXISBWxJWSYCg4Csgny75MGFF0I4CVmW7v14=s2048)

*The main spacing units are multiples of 8dp*

> 图像说明：The spacing system tokens, built from 8dp (1x). The range covers 0x to 9x.

### Nested units

Values other than multiples of 8 are also used in layouts and Material components, like 2dp, 4dp, 6dp, and 10dp. Material only defines the most recommended nested units.

![The spacing system defines tokens for 0.25x, 0.5x, 0.75x. 1.25x nested units.](https://lh3.googleusercontent.com/JBeB4XxuaOwDHMYkaxOrhI0uMu2tXdYS9KVA-PvnGVBJapyJxL3FP5XpE2q_-1IRKyKKTnmRX_dwC7BjRt5G-5ihfNb-dlPO2xfzE_o_hLws=s1352)

*Material only defines nested units that are actively used in common layouts or Material components*

> 图像说明：The spacing system defines tokens for 0.25x, 0.5x, 0.75x. 1.25x nested units.

## Component spacing

Most Material component spacing attributes will map to system spacing tokens. Spacing logic, like adaptive design or density, should be applied to the component attribute.

Component attributes follow a new naming strategy:

- Going forward, all component spacing attributes will use **padding**, **margin**, and **gap**, and positional language: **horizontal**, **vertical**, **leading**, **trailing**, **top**, and **bottom**

  - Example: “Medium button: leading padding”

- Past component spacing tokens use “**space**” to describe all padding, gaps, and margins, like **leading-space**, **trailing-space**, **top-space**, **bottom-space**, and **between-space**.

  - Example: “Medium button: leading space”
