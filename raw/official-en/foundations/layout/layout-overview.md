# Layout overview

> 来源：https://m3.material.io/foundations/layout/layout-overview ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

Layout is the visual and strategic arrangement of elements on a screen

_Updated: 2026-08-18T21:59:31.203Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/foundations/layout/layout-overview/overview -->

- Use layout to organize all elements in a screen, signal hierarchy, and draw attention to key actions
- Adapt layouts to compact, medium, expanded, large, and extra-large breakpoints (previously window size classes)
- Build from an established [canonical layout example](/m3/pages/canonical-examples)
- Design for [bidirectionality](/m3/pages/bidirectionality-rtl) to support both left-to-right (LTR) and right-to-left (RTL) languages
- Apply consistent arrangement, sizing, and spacing to create a functional layout structure
- Material layout guidance is implemented on Android and applies to web

![7 elements of layout.](https://lh3.googleusercontent.com/9nfkgSKA0COKmPPiikSJfYC0x9skYIF9m92Uz-vM0qAZ_sI8rHe667GShpDMUddPPsBLbkjxhVC457_lc2Ymd-DqezXc-vH5zTTprso26Ns=s0)

*Column Fold Margin Bar Drag handle Pane Rail*

> 图像说明：7 elements of layout.

## Availability & resources

| Type | Resource | Status |
| --- | --- | --- |
| Design | M3 Design Kit (Figma) | Available |
| Design | Spacing system & tokens | Available |
| Implementation | Jetpack Compose: Canonical layouts | Available |
| Implementation | Jetpack Compose: Rulers | Available |
| | Android Views (MDC-Android): Canonical layouts | Available |
| | Jetpack Compose: Navigation3 | Available |

## What's new

When creating new layouts, use the layout scaffold, start from a canonical layout example, and ensure layouts scale across breakpoints.

##### **May 2026**

Layout structure and design:

- Introduced layout scaffold, to create adaptive layouts efficiently
- New adaptive guidelines for mobile, desktop, and spatial devices
- Updated canonical layout examples
- [Spacing system](/m3/pages/spacing/overview)

Naming:

- Window size classes renamed to breakpoints
- Responsive layout renamed to [adaptive design](/m3/pages/layout-overview/adaptive-design)

![Compact and expanded layouts for differently sized screens.](https://lh3.googleusercontent.com/3x8jZ1E4eoWkrr0rnvz39upEADyawriuyw2Tw8-OxSwmKSos1LV0WmEIwr4hmqx2PFzo7bKvDa35uYtbk7NE_COKNkoslBje4qGmISWQhEN_=s1352)

*The Material layout scaffold enables layouts to adapt across different screen sizes*

> 图像说明：Compact and expanded layouts for differently sized screens.

## Layout terms

- **Adaptive design**: Techniques that allow an interface to dynamically respond to contexts like user preferences, device type, state, and breakpoints
- **Bars**: Can frame the page to help people navigate through a product, and typically house the app bar and bottom navigation bar
- **Bidirectionality**: A writing system that displays text and content from right-to-left (RTL)
- **Breakpoints**: Opinionated window sizes where a layout changes to match available space, device conventions, and ergonomics (previously window size classes)
- **Column**: One or more vertical blocks of content within a pane
- **Drag handle**: The component that resizes panes
- **Fold**: A flexible area of the screen or a hinge that separates two displays on foldable devices
- **Gap**: The space between components or elements within a container
- **Margin**: The space between the edge of the screen and any elements inside of it
- **Multi-window mode**: Enables multiple apps to share the same screen simultaneously
- **Pane**: A layout container that houses other components and elements within a single app. A pane can be fixed, flexible, floating, or semi-permanent.
- **Rails**: The perimeter space surrounding panes that holds key elements such as navigation rails, toolbars, and pane control
- **Right-to-left (RTL) language**: Languages written and read right-to-left, such as Arabic, Hebrew, and Farsi, used by [over 2 billion people](https://www.w3.org/International/questions/qa-scripts.en.html)
- **Rulers**: An opinionated set of global alignment lines that help organize building blocks in a layout
- **Safety region**: Zones reserved for system UI elements outside the application space, such as status bar or gesture bar
- **Scaffold**: A fundamental UI design structure that provides a standard platform for assembling key screen components
- **Spacer**: The space between two panes on a foldable device

## Parts of layout

<!-- canonical tab URL: https://m3.material.io/foundations/layout/layout-overview/parts-of-layout -->

## Parts of layout

### Windows

A window frames and contains an app or product.

Many systems support multi-window views, which display multiple apps at once.

[Multi-window support guide for Android](https://developer.android.com/develop/ui/compose/layouts/adaptive/support-multi-window-mode)

![Stacked windows with a single taskbar underneath.](https://lh3.googleusercontent.com/uB0fujmjoHfN3-kAWnzisWfO8WdYwpso17u7qKiu15lN1z3fIbyK6eK_Js1dn2AYBAYUQ2jYnvIer944PO-ynHQmo5ytsy3Gx3JFZ6oHCHTv=s2704)

*Two windows can be shown at once with a taskbar underneath*

> 图像说明：Stacked windows with a single taskbar underneath.

On desktop, windows can be resized and moved around freely. They should adapt to various screen sizes.

[More on adaptive design](/m3/pages/layout-overview/adaptive-design)

![2 overlapping desktop windows.](https://lh3.googleusercontent.com/MEtcoynvlrvziUdqSuSaPAxRGpO2R6QEtRoayu8E6yUrEt0pcsgZ579KqRTSEBxd8g7A9aXKjcpK8HoeNu71vGR5_aa8kWFSHe5VBBT5S1c=s1352)

*Windows can be moved around, resized, and adapt to different screen sizes*

> 图像说明：2 overlapping desktop windows.

### Grids

The layout grid is the foundation for every layout. It provides a structural framework for organizing components, content, and actions.

Use the grid to:

- Group related information in columns
- Apply spacing consistently
- Create focal points for primary actions
- Align building blocks like bars, rails, and panes

[More on grids](/m3/pages/grids-spacing/grids)

![Side-by-side compact and expanded windows with different grid spacing.](https://lh3.googleusercontent.com/Uj3wtxJIlH29ngd55XWjHZ8henQ_GvipEuxIK0_ee94eeK51sbjO6cgj-yc5ymrgD3nFKbRQ0-cesCC9pljXyfwbDEPDgbWgCdu47sz7bCkyGg=s1352)

*Column count, width, and spacing dynamically adjust to different breakpoints*

> 图像说明：Side-by-side compact and expanded windows with different grid spacing.

## Layout scaffold

### Bars

Bars help people navigate through a product. Use bars to:

- Frame the main content
- Contain an app bar or navigation bar
- Span one or multiple panes

[More on bars](/m3/pages/scaffold/bars)

![A photo app with an app bar below the safety region.](https://lh3.googleusercontent.com/x8OEjUka7oL1RvB48qJuueAIreEkTRbiFywYNCPCjuwhFgHLnYHbuOCjQmDKXZgFw76-KsjNtbJHc77nigywa_YJVGrCYBwPs_Rh081wvk8=s1352)

*1. App bars are placed at the top of the screen to help people navigate by providing a description of the screen and 1–2 essential actions, like search or back navigation*

> 图像说明：A photo app with an app bar below the safety region.

### Rails

Rails are the next level in layout after bars, filling the perimeter space surrounding panes, or floating above them. They contain key elements such as navigation rails, toolbars, chat inputs, FABs, and other primary controls.

[More on rails](/m3/pages/scaffold/rails)

![Mobile layout with a toolbar, and a desktop layout with a start-aligned navigation rail.](https://lh3.googleusercontent.com/QHT0mHlGfufn52zk80SBf-kZch40xVanK6rO6NxqPmYQsKq2PM_r1phAii_vwPSwe32WhJoTSKIfRkAy3FIgTCmbcgTg97xG5wCxFjdbaaqNJA=s1352)

*On mobile, the rail region can contain a toolbar On desktop, the rail region can contain the navigation rail*

> 图像说明：Mobile layout with a toolbar, and a desktop layout with a start-aligned navigation rail.

### Panes

Just like panes of glass that make up a window in the real world, panes in Material make up most of the layout in a window.

All content must be in a pane. A layout can contain 1–3 panes of various widths, which adapt dynamically to the breakpoint (formerly window size class) and the person’s language setting. For right-to-left (RTL) languages, navigation components will be on the right.

People can navigate to or between panes. Presenting multiple panes at once can make a product more efficient and easier to use.

[More on panes](/m3/pages/scaffold/panes/)

![2-pane layout on a tablet.](https://lh3.googleusercontent.com/U_c2xIi7F18ajE5iKgqbFjNyn2huGCgzAuXNo2oIwLfYsVHvMCwNN742v2kN7fY3A1NGV_5_l_0ImwilLBCu8wOm4SczLp3sEOgaFTk-BliN=s2704)

*First pane Second pane*

> 图像说明：2-pane layout on a tablet.

#### Containment

On most devices, panes can blend in with the background. This is called implicit grouping, and helps show relationships between panes.

Explicit grouping uses distinct colors or outlines to visually delineate content.

[More on spacing to group content](/m3/pages/grids-spacing/spacing#e7e6d1ac-031a-4757-afcf-b223f23654ea)

![2 panes in an email app, with the same color as the background.](https://lh3.googleusercontent.com/i8cskMFV9srdgnm2_4PTiIn1yl2v-EHeyRJGxMhD0FJkEWGB_lvp_4Ff5tsDEgIklJupCarb07CbstDfe-PbW44OAJl5cwaY6s88uvFi9RwM=s1352)

*In multiple-pane layouts, use color to show emphasis and close spacing to group related content*

> 图像说明：2 panes in an email app, with the same color as the background.

In spatial environments, panes use a container color to separate them from the passthrough or virtual environment.

![2-pane layout in a spatialized environment, with a virtual reality background.](https://lh3.googleusercontent.com/AlRR036phzV4pc3P_TdqNYwDAWbTE3aifaHx4ALPe1JIE2wIYGI0KtH5mpgQ-Mu4Mwb6BtK-FHH7OYvrae_y6QBwmwcJesFs-lwU93rXVvZLSw=s0)

*Use contrast between panes and the background to create a spatial effect in XR*

> 图像说明：2-pane layout in a spatialized environment, with a virtual reality background.

### Drag handles

Drag handles can be used to resize panes in a layout. They can:

- Adjust the width of flexible panes
- Fully collapse and expand fixed panes to quickly switch between a single and two-pane layout

[▶ 观看视频：Drag handles can adjust pane size in a list-detail layout](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmp4771l5-GM3_Applaying%20Layout_Understanding_Part_11_IA_v01.mp4?alt=media)

> 图像说明：A drag handle is used to collapse a two-pane layout into a single-pane layout.

### Rulers

Rulers are a set of global alignment lines. They help to align elements across all layers of the layout.

[How to implement rulers in Compose](https://developer.android.com/reference/kotlin/androidx/compose/ui/layout/Ruler)

![A 2-pane email in box, with rulers.](https://lh3.googleusercontent.com/okoEkLuyAdoek5iBW7CXpnW3GNgFMpTr9TimG8x9dDCPXZnWKmc5lId7AJA_RGg65HwSGIQwsqZAlnkTcQL6sEiP7wypnh9tGGQ5z6wY3C0=s0)

*Rulers ensure global alignment across a product, keeping margins and placement consistent*

> 图像说明：A 2-pane email in box, with rulers.

## Adaptive design

<!-- canonical tab URL: https://m3.material.io/foundations/layout/layout-overview/adaptive-design -->

## What’s adaptive design?

Adaptive design is a set of techniques to change an interface to fit different contexts. While responsive design scales a single layout to fit any screen, adaptive design customizes a product to optimize the experience on each device.

Designing adaptive experiences goes beyond customizable properties like color, typography, and shape. The structure, individual components, and entire layouts can adapt based on:

- People: Individual preferences and settings
- Devices: Watch, phone, foldable, tablet, desktop, or XR device
- Usage: Screens dynamically change as a person resizes windows, changes orientation, or switches device

## Designing adaptive experiences

Layouts must be versatile, designed to adapt fluidly across three primary experience types: **mobile**, **desktop**, and **spatial**. Start with mobile and make sure your product's layout and components can scale and adapt seamlessly all the way up to spatial environments.

While each experience has different primary input methods, designs should be built with all inputs in mind—touch, pointer, and physical keyboard—since users may use your product in a desktop environment regardless of their device type.

### Mobile

Mobile experiences include phones, foldables, and tablets.

On mobile, an app can be shown in several window modes:

- Full-screen: The app takes up the entire screen, the default for mobile
- Split-screen: Two or more apps share the screen simultaneously, common on tablets and foldables
- Bubbles: Floating windows that let people multitask without leaving their current context

![A mobile app in full screen mode.](https://lh3.googleusercontent.com/qfe3TJAMvP00iIO0e1SVwPzOO05PXqy7bzQYag12hLeSXwwd0xWC6IpXuT-_GoiCxTie7MmD0X7bfj0w6s_N_zl5IC6ilNAcFnBi_lwSsUc=s1004)

*Mobile layouts default to a full-screen window*

> 图像说明：A mobile app in full screen mode.

### Desktop

Desktop experiences use free-form windows that adapt across breakpoints.

People can use split screens, floating windows, and free-form windows for multi-tasking.

A tablet can convert to a desktop experience when a physical keyboard and mouse are connected. Similarly, Android mobile devices can transition into a desktop-like environment when connected to an external monitor.

![2 desktop layouts adapted to large and medium breakpoints.](https://lh3.googleusercontent.com/-ma95ohq1x11Qj2qbpGfvAClmW-ZN6E_luPL5APAu7FuBd1Op23qWav49zHRKcDEhnyMZicPE_jHxCiR8ZFdNJurZbM6ENgKTlb9XmLCWVIxag=s1352)

*A desktop layout can adjust from three to two columns to fit a medium breakpoint*

> 图像说明：2 desktop layouts adapted to large and medium breakpoints.

### Spatial

Extended reality (XR) experiences use multiple free-form windows within virtually limitless screens. Immersive modes, such as Android XR’s [full space](https://developer.android.com/design/ui/xr/guides/foundations), allow components to be positioned freely in 3D space.

[More on XR design](/m3/pages/xr-design)

![An XR layout inimmersive full space mode.](https://lh3.googleusercontent.com/pJMRIbS8Uf9jM7AEdy3Gc8EBmXS16hlBVo0Uzaf0Sp4TCKexWckOdgfkPvw9_LB9LZeuVdJlusPPRBzO-hD16lEMr2ydxPNYgtaN_c94BPHy=s1352)

*In an XR full space layout, a navigation rail can become an orbiter, and float to the side of the main pane*

> 图像说明：An XR layout inimmersive full space mode.

## Adaptive layouts

The Material 3 adaptive system uses panes and breakpoints to organize content into adaptive layouts.

Panes are the building blocks of layout; a pane is a single destination in the product. For example, in a messaging app, the list of messages is one pane, and and a specific conversation thread is another.

![Mobile and tablet in portrait layout with 1 pane. Tablet in landscape layout with 2 panes.](https://lh3.googleusercontent.com/_nHl3M5LQG7TyIQR95KNKXQq2ZhJAEu1lBCdhhnvRDzIq5GyJq6M9mHTYbNQpwqkHF5jcXuS8yKpm7THPc_lWRUo6n6aovztr1IwDo8vkHI=s2048)

*Panes are the primary segments of a layout, and can change based on context*

> 图像说明：Mobile and tablet in portrait layout with 1 pane. Tablet in landscape layout with 2 panes.

As the pane or window resizes—or as someone navigates a product—panes may change size, enter and exit the screen, and reorganize themselves to make the experience more usable or easier to navigate. These patterns are called adaptive strategies. Material has three adaptive strategies that create a cohesive experience across breakpoints: [show and hide](/m3/pages/scaffold/panes#bbe68948-bc05-4f7c-b870-6254439e4fd8), [levitate](/m3/pages/scaffold/panes#96bf71b8-04b8-4fff-97c7-9bc782fbf401), and [reflow](/m3/pages/scaffold/panes#e0a573e9-8c62-4772-8d81-47955ff83196).

![A foldable open screen with 2 co-planar panes displayed side by side.](https://lh3.googleusercontent.com/Ayz_JdHJ9-F_eaOPewZnkAN_Q71JhOmkdzgZsufXB3IqHY2WGarRqAWN02bRWsm88ogJC-Of4JeTY_K6343mabbTNXRe630ha9auyGjsthXV=s656)

*Co-planar: Panes are displayed side by side*

> 图像说明：A foldable open screen with 2 co-planar panes displayed side by side.

![A foldable open screen with a floating pane displayed above other elements.](https://lh3.googleusercontent.com/S0I8_RBQqJfItov0FgWxwEpR8_htiHsRfZyokceuVJIN85j2IYmM74EQuYC3FtPlGRImZ5kLl3_oJO34_MgLDPGB6V_DlrP7GS8SuA1pApfrKg=s656)

*Floating: A pane is displayed above other panes or content, like a dialog*

> 图像说明：A foldable open screen with a floating pane displayed above other elements.

![A foldable open screen with a docked pane to the bottom of the screen displayed above other elements.](https://lh3.googleusercontent.com/ICZwHDbHd94Z6VXOvbAX-2wBWEMx5mg4_fggPySQ0yWEg0zr1b5vk6eMLj3K9JxSwR4FWGl2MNdUqPUs34ZuQgtsIv9A_pIaVnEEzFXRvJMWQQ=s656)

*Docked: A pane is displayed above other panes and one of its edges extends beyond one side of the screen, like a bottom sheet*

> 图像说明：A foldable open screen with a docked pane to the bottom of the screen displayed above other elements.

In Compose, the [Navigation 3](https://developer.android.com/guide/navigation/navigation-3) library allows multiple destinations to be shown on screen at the same time, and enables layouts to adapt seamlessly across window sizes and screens.

[▶ 观看视频：Navigation destinations remain consistent regardless of screen sizes with Navigation 3](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fm3%2Fimages%2Fmsz6rtgu-Layout%20-%20Adaptive%20Design%20-%20IA%20-%20v01.mp4?alt=media)

> 图像说明：A video demonstrating how navigation destinations remain consistent across screen sizes using the Navigation 3 library.

### Adapting components

Components can adapt in appearance, placement, and behavior based on factors like:

- Where components are placed in relation to their containers, content, and pane boundaries
- How components use space
- How components enable usage across different device and input types

Most Material components respond using three main strategies: resizing, showing and hiding, and presentation changes.

#### Resizing

Components should resize in response to their content and their placement in a layout.

For example, buttons may scale along with their parent container, or hug their contents and maintain a left or right alignment.

![A card with a button that spans the full width, and a card with a button that’s start-aligned and hugs its contents.](https://lh3.googleusercontent.com/rd9dy41mfiBiryH8uUT6TAmFL1HspfM2CTP9UvunCkfCxZ2Wbk1WGOCkQNUDwRL-tiZGi57ntsVL7QNqTSzW87k-lMg4yDFE8N1m3ZMS83Md=s2704)

*Buttons can hug their contents or span their containers based on context*

> 图像说明：A card with a button that spans the full width, and a card with a button that’s start-aligned and hugs its contents.

#### Showing & hiding

Components should show and hide information, or collapse and expand to selectively reveal content that best suits the space.

For example, list items may reveal descriptions or other additional information as their parent container scales.

![A list on mobile and on tablet. List items show additional text on tablet.](https://lh3.googleusercontent.com/gXgwueYZHWmRsnUUbsNX2NrJLtBQHlEjdg8hZdIeUdkqsECYWdFe_KWAoWx8GmGhn-Uq7YfpSRpmF3bhXsXdLctxbi5aGi2UnWd8TAwngB0ceQ=s0)

*List items can reveal more text on a tablet*

> 图像说明：A list on mobile and on tablet. List items show additional text on tablet.

#### Presentation changes

Presentation changes include the orientation of elements and changes to specific properties, like color, type, and shape.

Components can also change configurations. For example, when a window size increases, a FAB can change to an extended FAB, and navigation rails can be automatically expanded.

![A large desktop window with an extended FAB. A smaller window shows a standard FAB.](https://lh3.googleusercontent.com/GnQJt5b1rMJgFUeRady_8V6S-jiEPzfbECGIniPesUbDvKeldNCqDi6_qx3FMjQFrkvY-Bx9e-ffrlu35GLgk9Skwdni5PG4Froc1SW2OUuF=s0)

*The extended FAB can change to a standard FAB when the window is smaller*

> 图像说明：A large desktop window with an extended FAB. A smaller window shows a standard FAB.

## Spacing

<!-- canonical tab URL: https://m3.material.io/foundations/layout/layout-overview/spacing -->

## Grouping

Grouping is a method for connecting related elements that share a context, such as an image grouped with a caption. It visually relates elements and establishes boundaries to differentiate unrelated elements.

![Photo of dumplings with a caption reading “restaurants in the area”](https://lh3.googleusercontent.com/RjV27t_ytJjxcBVF3KZUV4HnAQxfWr_iNH6BfMTZ0mfHvJUw5p1kuVJVVKgKOuLqvHDWYy1fT-Bsdx-ozTyHyEAUwBPWZoMbFN5IzClETOo=s1352)

*By placing a caption under an image this composition shows an explicit group*

> 图像说明：Photo of dumplings with a caption reading “restaurants in the area”

**Explicit grouping** uses visual boundaries such as outlines, dividers, and shadows to group related elements in an enclosed area. Explicit grouping can also indicate that an item is interactive, such as list items contained between dividers, or a card displaying an image and its caption.

![Container of a contact grouped with photo and caption](https://lh3.googleusercontent.com/JcqhVMHyRKYULmIwZOmjxmQAYLh9A9umbJum3szURbG-wkrMhKcW_1MyPC1Irijbv36My8SAZ6wYhAt3ux2dqGh8xQUJ8Qo6Nkp4N_IesX8=s1352)

*The elements in this card are explicitly grouped*

> 图像说明：Container of a contact grouped with photo and caption

**Implicit grouping** uses close proximity and open space (rather than lines and shadows) to group related items. For example, a headline closely followed by a subhead and thumbnail image are implicitly grouped together by proximity and separated from other headline-subhead-thumbnail groups by open space.

![Carousel of images](https://lh3.googleusercontent.com/sOh0mKsimcTzR6xL3TTEvrDdfznHHDHLSdji3flXnxV7hGM11vctau8NY880yXP2lcHHE0Li1rbqH0aIv3dO2KHoQcSBjMXX9kmoSikSw8Yg=s1352)

*Images in a carousel are grouped by their proximity*

> 图像说明：Carousel of images

## Margins

Margins are the spaces between the edge of a window area and the elements within that window area.
Margin widths are defined using fixed or scaling values for each window size class. To better adapt to the window, the margin width can change at different breakpoints. Wider margins are more appropriate for larger screens, as they create more open space around the perimeter of content.
See margin measurements for each window class: compact, medium, expanded, large, and extra-large.

![Screen highlighting vertical blue margin on left side of screen](https://lh3.googleusercontent.com/i7HyuPUgAPyRpvB8-gmyPZdoASSK5YCs2OzFXQxphhcNArGRjnWuepDW4yrM-xTY6Xge_HUaCVhbw9zW5Cq60IKHC_Ow4gE8ZYccqhMDP5qu=s1352)

*A margin separates the edge of the screen from the elements on the screen*

> 图像说明：Screen highlighting vertical blue margin on left side of screen

## Spacers

A spacer refers to the space between two panes in a layout. Spacers measure 24dp wide.

![Screen highlighting vertical blue margin on left side of screen](https://lh3.googleusercontent.com/bklfrQC8V5-pakYbyFsc0A-vBtScihXslphQGcq7jFeg0Sy_2sFfcvHur6WgHhaxaC416GXd4Tz87s9p3lxU5OiH6R5EUsaoOmZIIgiJ9KI4=s1352)

*A spacer splits two panes from each other*

> 图像说明：Screen highlighting vertical blue margin on left side of screen

A spacer can contain a drag handle that adjusts the size and layout of the panes. The handle's touch target slightly overlaps the panes.

![Pane drag handle touch target overlapping two panes.](https://lh3.googleusercontent.com/ZXg5FbOYhnac8ySBESF8cbMFJ3vIX1nVVwA9MN0eckm6iu4tzuVJNJcS8Fxwih16qfZO61QcAFrF3USHJ0GILN2nPs7eUQJUYElzMtQPRFRaiA=s1352)

*Drag handle touch target*

> 图像说明：Pane drag handle touch target overlapping two panes.

## Padding

Padding refers to the space between UI elements. Padding can be measured vertically and horizontally and does not need to span the entire height or width of a layout. Padding is measured in increments of 4dp.

![Full screen-width photo with padding below it and text below the padding](https://lh3.googleusercontent.com/YUhUwe5039KkwzF9lNJrGMHA9-N6ZDJBUVxkRp8dAbQad-bbzE3Kbja601qAoOSE0-IgtdlNdWPVuijVYLpUYPWwP6OlEvZ5I2jk1nnB_jI=s1352)

*Padding separates a headline from a image above*

> 图像说明：Full screen-width photo with padding below it and text below the padding

## Density

<!-- canonical tab URL: https://m3.material.io/foundations/layout/layout-overview/density -->

## Overview

- Information density is the consideration of the amount of information visible on the screen
- The default target size should be at least 48x48 CSS pixels
- Users can change density as long as the density controls are accessible
- Apply density thoughtfully; not every layout needs it
- Layout and component scaling (component adaptation or component density) can allow users to scan, view, or compare more information at once

[▶ 观看视频：Information density](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm6fec25z-GM3-Components-Density-2-v03.mp4?alt=media)

> 图像说明：A website design with a denser arrangement of text and graphics.

[▶ 观看视频：Component scaling](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm6fedlg1-GM3-Components-Density-1-v02.mp4?alt=media)

> 图像说明：Visual representation of component scaling with multiple size examples.

**Information density**

- Information density can be achieved through layout and design decisions without using component scaling
- Users may not benefit from increased density

**Component scaling**

- Components can adapt and change dimensions to allow users to scan, view, or compare different amounts of information
- Don't apply component scaling by default if it would result in a target below 48x48 CSS pixels

[▶ 观看视频：Information density and component scaling can be used together to provide more information and additional user control](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm6feg3jn-GM3-Components-Density-3-v02.mp4?alt=media)

> 图像说明：An email app on desktop with a menu open to change information density between cozy, comfortable, and compact.

## Information density

Information density refers to the amount of content (such as text, images, or videos) in a given screen space.

A layout’s spacing dimensions, including margins, spacers, and padding, can change to increase or decrease its information density. High density layouts can be useful when users need to scan, view, or compare a lot of information, such as in a data table. Increasing the layout density of lists, tables, and long forms makes more content available on-screen.

Consider density settings in the context of a device. Although a user may prefer a denser layout for desktop, they may not for mobile. Density shouldn’t automatically change across window-size classes or device orientation without users changing it.

![High density layout](https://lh3.googleusercontent.com/3cipxy4dk_xUDgPKfZPTorRPSOZT-pgrGcn8zq4cdfmLB_E_c9rewb_bLI1-_18Nw4MYvsCVEcHcPzVu2F0Dl25gMpxdmIcwXOtWuf5od5o=s676)

*Consider using higher density information design when users need to scan lots of information*

> 图像说明：High density layout

![News website on desktop displaying a high information density.](https://lh3.googleusercontent.com/8i_i4fglFTluJomEY1QbxJW9F1U4WtBgAiOL0Jsng40g2G91FbS0ai7YKDS67EitXYef5ITdiBGZG7p22vdgZ7s3txD3QJH3rPUow_78Lx8=s502)

*Consider the amount and priority of information on-screen. Higher density can be useful for data-rich sites (news, financial portals, dashboards) where users expect lots of information quickly.*

> 图像说明：News website on desktop displaying a high information density.

![News website on desktop displaying a low information density.](https://lh3.googleusercontent.com/1DYmMOn3bFtqPvVXGxcG9wt0J_93BQXXFmeAShXZAzB-2EQgpACZXaidzKg1gULwu-zKkvhR4aY4ClNM_X5kTsv_VDEQ2AGNuz2f2u8RHSWilw=s502)

*Lower density can be better for sites prioritizing aesthetics, a focused message, less information, or easier navigation*

> 图像说明：News website on desktop displaying a low information density.

## Component scaling

The component density scale controls the internal spacing of individual components.

The density scale is numbered, starting at 0 for a component’s default density. The scale moves to negative numbers (-1, -2, -3) as space decreases, creating higher density.

Higher density is typically applied by decreasing the top and bottom padding or overall height by 4dp.

![Three buttons, with densities of +1, 0, and -1.](https://lh3.googleusercontent.com/_ldA-25cQuIuwl7Y2nBqTEQLqxkOumzd89FM9NNWfS_zLCqE6HGWXujZf1BR58ESv6R54C4Rc2JUPCBaw0W12l5BT52mfVt-hRyn9UDv9pLr=s1352)

*Buttons in 3 different densities. Apply button density based on the needs and layout of a design.*

> 图像说明：Three buttons, with densities of +1, 0, and -1.

Center the grouped element within the component container.

Text size shouldn’t change as the container size scales.

![Stacked element showing 20 dp between label and input](https://lh3.googleusercontent.com/UGk0gXUBFZAsP2XDiZEtzD0yTTEAYCLnqW06srRbyq-s_rDcrfRNCJPR3w_RimKXCWy8RKJWYT6yeofzoruFECACoOFaq0psTrTCd6t8mR2T=s656)

*The measurement between the label and input is 20dp*

> 图像说明：Stacked element showing 20 dp between label and input

![Parent container showing label above input.](https://lh3.googleusercontent.com/PXnv7zazVX1O9HYk4C5-YgFxvvidw4XUyNTDSQWlkYGKXezB0u2clYNU-p_Nqs_1EK_G8zfK0xHuHu_ZbGcIyiWloynbKL5z1FIj4TMcBJVx=s656)

*The label and input are centered within their parent container*

> 图像说明：Parent container showing label above input.

![Dropdown menu selectable space height of 36 dp](https://lh3.googleusercontent.com/yqzpCG8YrLaVv3hb8qZcwbhmOoXdECgs7eb9V7tqrdkgCM29zxamjCLAvKSVcfZp_pSErZTszC0ef99DLpXPsX8JFNmL1KiyrlK8cG5mqE2e=s1004)

*Don’t increase density in UIs that involve focused tasks, such as selecting from a menu. It reduces usability by limiting selectable space.*

> 图像说明：Dropdown menu selectable space height of 36 dp

![Single-line snackbar](https://lh3.googleusercontent.com/oUv8SmAFlstgIsa-wf4_cG1MN1XiZs68uqIcEvMZzZGUz27PEe_PxCsmRDPt5MIQX-YNkiU_tL93wGg8jTMHwOjhS6ByVByWk942t_yMmzkq=s1004)

*Don't increase the density in components that alert the user of changes, such as snackbars or dialogs*

> 图像说明：Single-line snackbar

### Avoid applying component scaling by default

- Don't apply component scaling to layouts by default that lower the target size below a default size of 48x48 CSS pixels
- Allow users to opt for a higher density layout or theme, and provide a simple, accessible way to revert to default best practices

People should be able to **opt****in** to dense layouts and components.

To ensure that density settings can be easily reverted, targets in settings interactions must follow defaults (48x48 CSS pixels).

![A density menu with large, medium, and small options to customize the screen layout of a table on desktop.](https://lh3.googleusercontent.com/N3vCFpbA0idaVuQpFP_kvgv0C62YcAgiXiNfmKZF5wXYwwu56ExSs_3-VZA49hv5UfjpollnojcGQ6TrMvJVGwytnNbS3isd1uPaefDXONG-=s2048)

> 图像说明：A density menu with large, medium, and small options to customize the screen layout of a table on desktop.

## Targets

Dense components can be less accessible because interactive elements are smaller, so use caution when increasing information density.

![Selectable target of only 40 dp](https://lh3.googleusercontent.com/krxoXUPkhFcLfjFcO9hUpwsgIhB2b4dzxe9pXOkidfA2jekJIrznWhx8wP6XXSU9IR6hX0M0_lPmyZh_VBxRXlmPEW9cJkXfur1CCYwkwJD5=s1352)

*Use caution when applying component scaling where selectable targets will be reduced to less than the 48x48dp best practice and only apply density where it provides a better user experience.*

> 图像说明：Selectable target of only 40 dp

Use caution when applying density to interaction targets. Following best practices, accessible targets should retain a minimum of 48x48dp, even if their visual element (such as an icon) is smaller.

![Settings button is 24 by 24 dp, but has interaction target of 48 x 48 dp.](https://lh3.googleusercontent.com/Xu0iv6Ve7oKWIK1HtQjWDFdFl-zKhsqv8cKRYz3JGWLLP0cK6H-XcWGSnvFgl6CujR1JOKjUKoV1oCT7wMMa1PN2Cc0jGheP7ZcPIJTJTNXp=s656)

*The target should remain 48x48, even if the icon is smaller.*

> 图像说明：Settings button is 24 by 24 dp, but has interaction target of 48 x 48 dp.

![Button with height of 36 dp and interaction target of 48 dp](https://lh3.googleusercontent.com/qUm_x36FBf5iuvjwVqZnOs_1Om0aewUxk37CmjXoJMS7mZ96NyJq3Hd9sn-V140vmUFdjojA_lBXEoNAKjSZiRDWeEEuZZ4IBc6WRhaBgPM=s656)

*The interaction target of a common button can be larger, as long as it meets the 48x48dp minimum size.*

> 图像说明：Button with height of 36 dp and interaction target of 48 dp

## Pixel density

The number of pixels that fit into an inch is referred to as pixel density. High-density screens have more pixels per inch than low-density ones. As a result, UI elements of the same pixel dimensions appear larger on low-density screens, and smaller on high-density screens.

To calculate pixel density:

Screen density = Screen width (or height) in pixels / Screen width (or height) in inches

![Magnified UI element showing a high number pixels in the focus area](https://lh3.googleusercontent.com/iSVAuxRUklbxmUkj6SY5YlKuCVRUSXfMTq0_fVwL5Hf7M0d5tG_LxD75zagGawKt8ibhD-gS6JgkkitW-_89nUQx10K--h7VLlo7XRoUyQyp=s656)

*A high-density ui element*

> 图像说明：Magnified UI element showing a high number pixels in the focus area

![Magnified UI element showing the low number of pixels in the focus area](https://lh3.googleusercontent.com/bazUmEAxecaiIM_L-43IhZWCahVXP-js9FN8vhXlwfcgIGGK_0j2gvyXzW0cS0WsBgZSk30HWTL6m-vvePF__LIWYxX61UryoJOf7K9sxRb6=s656)

*A low-density UI element*

> 图像说明：Magnified UI element showing the low number of pixels in the focus area

### Density-independent pixels

Density-independent pixels, written as dp, are flexible units that scale to have uniform dimensions on any screen. They provide a flexible way to accommodate a design across devices. Material design system uses density-independent pixels to display elements consistently on screens with different densities.

A dp is equal to one physical pixel on a screen with a density of 160.

To calculate dp: dp = (width in pixels * 160) / screen density

![Screen with grid representing low number of pixels](https://lh3.googleusercontent.com/0bn0ae21VFyDAaxo1FNr4OZ7KDWl55CDqpf338ShbCD6X10OAd6_Z40sWn2theR2hsyLWCFqsaei9_DWoQHRV1qEcQsX7E-d80PZW3VNMrWO=s656)

*Low-density screen displayed with density independence*

> 图像说明：Screen with grid representing low number of pixels

![Screen with grid representing high number of pixels](https://lh3.googleusercontent.com/ENVAgpa48qUgvqKDwilLcsnVeqDoTLd2Va6lZtF3SQfbFKFiYB0nBjFP25hBNjbsn9Tl3YjqHXO0lLQ85z6aQdmW8ulRwXbQIXCMrWtvAg-p=s656)

*High-density screen displayed with density independence*

> 图像说明：Screen with grid representing high number of pixels

| Screen physical width | Screen density | Screen width in pixels | Screen width in dps |
| --- | --- | --- | --- |
| 1.5 in | 120 | 180 px | 240 dp |
| 1.5 in | 160 | 240 px | 240 dp |
| 1.5 in | 240 | 360 px | |

## Hardware considerations

<!-- canonical tab URL: https://m3.material.io/foundations/layout/layout-overview/hardware-considerations -->

**Window size classes** provide the foundation for top level layout decisions, but display-specific considerations are also needed.

## Display cutout

A display cutout is an area on some devices that extends into the display surface. It allows for an edge-to-edge experience while providing space for important sensors on the screen of the device.

Applications can extend around display cutouts or other features, but some parts of the UI might be obscured.

![Content safe area shown in portrait and in landscape mode.](https://lh3.googleusercontent.com/G7WT28vzVx3bRy-VKFFCwC-12XTWMElcBY2Jnyu2HefKZ5cpyX5xs--iYay-kOOnBzijMXKeeosVLqlcimXgGAxtGjvwdB9HdtZNfzVV5-04Ng=s2704)

*A mobile device’s content-safe area around a display cutout for the front-facing camera*

> 图像说明：Content safe area shown in portrait and in landscape mode.

## Foldable devices

Foldable devices use a folding mechanism to fold and unfold. They have unique characteristics to consider when designing layouts.

### Fold

The fold of a foldable device divides the screen into two portions, either horizontally or vertically. The fold can be a flexible area of the screen or, on dual-screen devices, a hinge that separates two displays.

A flexible fold is barely visible, although some users may feel a tactile difference on the screen surface. Content can flow over the fold fairly easily.

![Center fold of a foldable device layout.](https://lh3.googleusercontent.com/uqD-k2Allfz-xkOI_-J3eDfkmfTEPw1b-2b6RWiChPAJeCd_MmU5cD92PCW6R9KxNXCuTMzLG6BrR28mGNOTMVdTjaIPM8CoInnPlzogcIs=s2704)

*Folds are typically found in the center of the device screen and can present a seamless experience*

> 图像说明：Center fold of a foldable device layout.

On devices with a physical hinge, designing the screen as two distinct sections (separate window areas or panes) allows a composition to work well across the hinge and screens.

![Center fold on a foldable device with a physical hinge.](https://lh3.googleusercontent.com/S0S7g4bbRZJlD04fyO8uSr2fGz5wvWfgsUjAUwiEC1ei2IRNnUN5Mhp9j0iYmpJ14tjK-OOZafdNgYGBFbHTVQNBddkAty-q2ICSjTES7BXn=s1352)

*A physical hinge separates two parts. There is no display hardware in this region.*

> 图像说明：Center fold on a foldable device with a physical hinge.

### Device state

Foldable devices can have several physical states: folded, open flat, and tabletop.

#### Folded

The folded state can include a front screen, which often fits in the compact window size class, just like a mobile phone in portrait orientation.

![Compact window of a folded device.](https://lh3.googleusercontent.com/M4mPSSRnvR0N6ng0oP09uI0-WdhRAXn64RdLrLu_OdfB_lrFLQC6qBNF2d7hL4-2mAxRXgvPZCee0geYxQLsxav_TdL1pPwXyebv4oAd5-u2=s1352)

*The front screen of a foldable device*

> 图像说明：Compact window of a folded device.

#### Open flat

An open flat state refers to the fully opened screen, which usually increases the window size class to medium or expanded. An open device can be used in landscape or portrait orientations.

![Open portrait state of a mobile device.](https://lh3.googleusercontent.com/6dhm7qpuPTW1Cc_EC8cY8psXhzs5xm6urBvpbz1KTbnfgZHJAWp_pEvJ7lA1r6ZB9UFv4GBbcJRDH-IrhXNPRtOx1zkqkfRiEDZog6FVA9Zb=s1312)

*In an open portrait state, the longer device edge is vertical while the shorter edge is horizontal*

> 图像说明：Open portrait state of a mobile device.

![Open landscape state of a mobile device.](https://lh3.googleusercontent.com/CBYeb1rDcz_NjG2pSa8_dHz51tpSBggggoTGXowwnAYMW5VS5t0RxigzgNG-5KrC_cXxnll1TwLJKnOqOy1M-fMxOncY5-SHfZTZHYhCXWk=s1322)

*In an open landscape state, the longer device edge is horizontal while the vertical edge is shorter*

> 图像说明：Open landscape state of a mobile device.

#### Tabletop

Tabletop refers to a half-opened state forming a rough 90 degree angle, with one half of the device resting on a surface. This posture resembles a laptop.

UI controls near the fold can be difficult for users to access, and text overlaying the fold can be hard to read.

![Tabletop state of a mobile device showing camera ;ems on the vertical plane.](https://lh3.googleusercontent.com/-dh4NCBZyjP5GSGEhN06kaX0pfFySn6jbooe3O96-CcouYPD4vMkQWmoenMEVlaASAF_9UvsSZmSM7M1SExtpgS0cp_T_oF9FOY986k3YoE=s1352)

*If camera hardware is present, a tabletop device is best positioned on a side without any protruding hardware elements*

> 图像说明：Tabletop state of a mobile device showing camera ;ems on the vertical plane.

### Interaction

#### App continuity

When running on a foldable device, an app can transition from one screen to another automatically. After the transition, the app should resume in the same state and location, and the current task should continue seamlessly.

![A news app in compact mode compared to the open landscape state where the news app expands with a new column next to the compact news feed.](https://lh3.googleusercontent.com/lUgYV6pAsc4z74YQ605RgLsD0qVK2a_epInBqhJpfvsqskMesvHdO4p-BeuOwo-O3VPnr5FFr6id9att6TUWhjXvkaLOH50dTLGyWSJd9K9k=s2704)

*A news app shows a feed in a compact and expanded window class when a foldable device switches device state*

> 图像说明：A news app in compact mode compared to the open landscape state where the news app expands with a new column next to the compact news feed.

#### Scrolling and multiple panes

Depending on how your app uses panes, the scroll behavior of a folded design may change in the unfolded design.

If you expand a pane, you can decide whether the whole window will scroll together or if each side (each pane) scrolls independently.

![A foldable device screen in open landscape mode with a single pane showing vertical scroll arrows.](https://lh3.googleusercontent.com/4ues-VkhSRazXnmnvb5mG3HOIRQtbnvCp3l9MKw4YrTTbYYYZcb4GJfgPZ85HIsg0ebjfQEmVbntH0h7qfF2skplfBFOYoAWhwyGboH1tpBR=s2704)

*A single pane can scroll its inside content vertically and horizontally*

> 图像说明：A foldable device screen in open landscape mode with a single pane showing vertical scroll arrows.

If your design has multiple panes, each pane can operate as an independently scrollable area.

![A foldable device screen in open portrait mode with double panes each with a vertical scroll arrow.](https://lh3.googleusercontent.com/e4C-H4lXWh7pbeo1w6TQBem9-O9eK1s4PsbwnYvtUHGMPVHOPkSKT6x9Csg1DSAo7ac5ghKvCGHu_51ioOQ90fOXOEHXDt9q8LIt9R2p_8YzXw=s2704)

*Multiple panes can scroll inside content independently of one another*

> 图像说明：A foldable device screen in open portrait mode with double panes each with a vertical scroll arrow.

## Multi-window mode

Multi-window mode is an Android system feature for **displaying multiple apps on the same screen.**This can be especially useful for multi-tasking, or workflows that depend on comparing information.

Note: This concept should not be confused with using multiple panes to display content from a single app. For more on that, see: Panes.

![2 apps appear side-by-side with a task bar below spanning the width of the screen.](https://lh3.googleusercontent.com/T7q_NIRi07fMKuwp-0J10Y8UYv2PwoJPbnhlo4svwOogNY03eOVfzRPgUAm1-VeA8y5zn3emvebNKudOJcLgjmp4ac5HmjdnirembnyVvhqM=s0)

*Screen displaying an email app and a contacts app in multi-window mode*

> 图像说明：2 apps appear side-by-side with a task bar below spanning the width of the screen.

### User needs

The ways that windows are created, arranged, and adjusted should feel straightforward for all users and across any window size class. Methods for seamless window management include:

- Apply smooth transitions as described in motion guidance
- Ensure that users can create multiple windows easily and move between them as needed
- Keep mental models and interaction patterns simple so that users aren’t required to think about which mode is appropriate for each task
- Design and implement window dynamics consistently across variations in foldable hardware, including those with a hinge that separates two displays

### Window creation and behavior

Android provides several ways for users to create a multi-window view.

### Taskbar

The taskbar provides a launching point for pinned and suggested apps to easily become a separate window.

To create a new window, a user selects and drags an app from the taskbar and moves the app icon to indicate where the new window should be displayed.

![The taskbar is positioned at the bottom of a screen.](https://lh3.googleusercontent.com/EZ8IF29UFvycIO64COVPl9PSUg8-TJ_mS86V0vQcW4uyrqwiO7mN9ltFS3HNSdecwzGUq0cCHOX9dA3yRhQeSSN8-AzLUPmSocLpkr6eQkT5kA=s2706)

*Android taskbar*

> 图像说明：The taskbar is positioned at the bottom of a screen.

### Context menu

Users can also create multiple windows through the overview by the app context menu.

![2 apps appear side-by-side with a task bar below spanning the width of the screen.](https://lh3.googleusercontent.com/Ow8K76kfuMe_62mLY2BVvIIc-RJ0rzUa6-qfrhJWCv_pDOlhQA9Xh6ChDTgR4UAtayM0djVU7yGxGwn6OhVd83SemwJV-BS5W3A81fpl7Nup=s2704)

*Multi-window mode can have vertical positioning*

> 图像说明：2 apps appear side-by-side with a task bar below spanning the width of the screen.

![2 apps are stacked in landscape mode with a task bar below spanning the width of the screen.](https://lh3.googleusercontent.com/LTBLjlNwhhuTl7gv4WNlygcSL9r12jZvz1AULILaSakjO6mbs7_1Gtj-qZ9XbloELTkDsy0g5wYDV0723b2vCIWpoqeVusSwUvl-_Fvt6evv=s2704)

*Multi-window mode can have horizontal positioning*

> 图像说明：2 apps are stacked in landscape mode with a task bar below spanning the width of the screen.

### Adjusting window sizes

By default multiple windows are created as a 50/50 side-by-side split.

The windows can be adjusted further to 1:3 or 2:3 proportions. These ratios provide a primary and secondary window dynamic, offering greater flexibility and allowing focus on one application as needed.

When in a multi-window mode, the available screen area often changes from medium or expanded window class to compact. Layouts should adapt accordingly.

![2 apps appear side-by-side with the left-side app using two-thirds of the screen, and the right app one-third.](https://lh3.googleusercontent.com/Na3UVWO_HX_5TWQsaSjqTZBdBzbqpkLhiO4XVKOo7d6JT0fNbFziB0JlwIzZKrUxWQsVSyntEi--RNkqHWmxzjebgLsAhJS7svCoNj1OxVAZ=s2704)

*The screen handle can be dragged and released to create the desired window ratio. The handle automatically adjusts to the closest snap point.*

> 图像说明：2 apps appear side-by-side with the left-side app using two-thirds of the screen, and the right app one-third.

## Bidirectionality & RTL

<!-- canonical tab URL: https://m3.material.io/foundations/layout/layout-overview/bidirectionality-rtl -->

[Over 2 billion people](https://www.w3.org/International/questions/qa-scripts.en.html) read and write in right-to-left (RTL) languages like Arabic, Hebrew, Farsi and Urdu. Layouts should support both left-to-right (LTR) and RTL languages through mirroring and other best practices to ensure content is easy for global audiences to understand and navigate. Consider the holistic experience including [global writing](/m3/pages/global-writing/overview#0d0f8403-e5ff-4579-be74-0c4dbcef7fcb), localizing voice and [design principles for culturally appropriate icons](/m3/pages/icons/designing-icons#1056d971-81ca-4abe-b931-42185dd76638). Material's components are built to support RTL, such as naming elements and tokens as "leading" and "trailing." However, extra configuration may be needed to achieve specific RTL situations.

## Mirroring

When a layout is changed from LTR to RTL (or vice-versa), and flipped horizontally, it’s often called mirroring. UI elements and text that typically appear on the left in LTR aligns to the right. Reading flow starts from the top right corner, instead of the top left.
Not all elements mirror with RTL languages. For example, graphs and charts maintain a LTR directionality for Persian and Urdu.

![Layout in LTR and mirrored for RTL language.](https://lh3.googleusercontent.com/j21U1OCAbaN26in3wdBCViJt9pQVVfMA6FEwk5pJjJolWUH8ve_GNBMxi3rDsayJ8vJZANg4gf9bQ6NiPOW9rVDKzX8EL1ExJmz7PQvzHaur=s2704)

*A mirrored layout in an RTL language reverses the alignment and ordering of elements.*

> 图像说明：Layout in LTR and mirrored for RTL language.

## Text rendering

Correct text rendering is foundational for a great user experience and it’s critical for readability and usability. Text rendering has two parts:

1. Alignment: How the edges of the text box are placed alongside other elements.
2. Directionality: How text and other elements flow within a text box, like left-to-right, or right-to-left.

In RTL languages, text is usually right-aligned, and elements flow from right-to-left.   Common issues with RTL language rendering are text entry, cursor position, punctuation, phone numbers, and URLs.   Improperly rendering text in RTL languages can create cognitive overload and negatively impact user sentiment and trust.

![Text field incorrectly displaying the word order of an email address and cursor placement.](https://lh3.googleusercontent.com/dGXxr6C-8n3fJJLE0pFvZ9LpJvF0KhKKAnoHBUd6Nn1iM-G7UeiOuvXMDix7lBfGC77vZnjqUJWP7vtZAQV6QKqHl8eHOhDMWVcu6Dyk0C-PQw=s1312)

*Don't reverse the order of the email username and domain (@google.com). The domain should always be to the right of the username.  Usernames can still be written RTL, with the cursor moving to the left. Note this example is not translated to illustrate a common issue with text rendering*

> 图像说明：Text field incorrectly displaying the word order of an email address and cursor placement.

![Dialog window incorrectly displaying word order decreasing readability.](https://lh3.googleusercontent.com/LF2lHKz-y2dHfC1eRLilwX8m2_AGCUvSt_bgVe-Qai7o129OK1nKLNHd1_1cdpjOO_YBM9wcGPce855LPc2eXl6IbUc2LhVGKvoF5RAZjEZm=s1312)

*Don’t apply LTR directionality to RTL content because it may scramble word order. To ensure readability across all languages. The content should have both RTL alignment and directionality. Note this example is not translated to illustrate a common issue with text rendering*

> 图像说明：Dialog window incorrectly displaying word order decreasing readability.

## Icons and symbols

In RTL languages, directional UI icons, like back and forward, should be mirrored. However, in Hebrew timelines and media controls on a page should retain left-to-right directionality.
The meaning of icons and symbols can vary significantly across cultures.

![Back and forward icons in LTR and RTL.](https://lh3.googleusercontent.com/DcIa9t7_mZoNvT30XzKmrk4cISUOzrjdN9yjGEvL8cGuwpdX67mIKcx9Su0M9AWB1q07BTmFysTzGr7xLHtzXuRMnkCgPW_NHZdq22p18ck=s1312)

*Back and foward icons are mirrored in RTL*

> 图像说明：Back and forward icons in LTR and RTL.

![Send and question mark in LTR and RTL.](https://lh3.googleusercontent.com/92vl1kywa6sFUWfwlGL_d2r4f7ZMfrRDdVKm36xKecUYnut1U6ypjnmk_k8tRBl8lGOQeipMi2yBcnCTHk24m8zLYtJ5TYc8TCSRZxYMVq41qQ=s1312)

*Send buttons are mirrored in RTL. Help icons are mirrored in some RTL languages, like Urdu and Persian.*

> 图像说明：Send and question mark in LTR and RTL.

## Time

Linear representations of time are often mirrored in RTL language experiences. 
Linear progress indicators should move from right to left for most RTL languages, except Hebrew where it should remain LTR.
Circular representations of time remain the same.

![RTL linear progress indicators filling from right to left and circular progress indicators filling clockwise .](https://lh3.googleusercontent.com/6ZapA9u1rfMeJp0LnVk1YuocUaVC8hxhpOSX--Qkub3B7UmgMvYxQXtn-HwTPacvI91pTddV2mOovn2vxA_tUjsgNvV_vOMaruxykwzuEZl5Gg=s1352)

*RTL linear progress indicator starts to fill progress from the right Circular progress indicators move clockwise*

> 图像说明：RTL linear progress indicators filling from right to left and circular progress indicators filling clockwise .

### Media players

Media controls for video or audio players are always LTR.

![Media player with control and progress in LTR and all other content is RTL.](https://lh3.googleusercontent.com/EjI5Vs__mjxiRQgJwkOr2ZItYdcrBTyQGCG_qlacQj50subL0UyCurEVO2vnWEMsK9cNgQAgdWd16PAbcEVec5tm3HTxeocCJ_KhwP3S100=s1352)

*In Urdu, controls and progress for media and a podcast title are shown in LTR, while all other content is RTL.*

> 图像说明：Media player with control and progress in LTR and all other content is RTL.

### Clock

For RTL languages, the directionality of time remains LTR, and clocks still turn clockwise. However, the AM/PM symbols for 12h clocks should be placed to the left. The 24-hour clock is often used in countries where the primary language is not English.
Clock icons, circular refresh icons, and progress indicators with arrows pointing clockwise should not be mirrored.

![24 hour clock in RTL.](https://lh3.googleusercontent.com/7gM9T4zWHPt8gG5iDbPj4SjQZzj3o2ytZCzhVV-51ziS_4FDeas-XDC2d7EhD8wsSloG8yGXS3BBtsslpwYNPcTbqj9AsL1g2z_w_6pCpaI=s1312)

*24-hour clocks in RTL move clockwise, but mirror elements such as buttons*

> 图像说明：24 hour clock in RTL.

![12 hour clock in RTL.](https://lh3.googleusercontent.com/GaYfns5C4GHm9MGjyztLQKQzDak7OCBt5Q8Mrw82uQjGpKbMj-gALr6ptT4aC-YByfuITb3x6EipIYK5POHY7Zn7TNmHghVR6C5AUdyDCDUkUw=s1312)

*12-hour clocks in RTL move clockwise, but mirror UI elements such as AM/PM and buttons*

> 图像说明：12 hour clock in RTL.

## Canonical layout examples

### List-detail

The [list-detail](/m3/pages/canonical-layouts/list-detail) layout divides the app window into two side-by-side panes, and is mirrored in RTL.

![RTL list layout.](https://lh3.googleusercontent.com/iwVDDACZenPOhUZ1Z4hzajUOEgdb7kd4o6qgDmmqtazXMDE-ffBMFRCZjLJgYz2fOARogQhyq8pnOwnBRjmOpxpBwp2_9Z4JGj0A8eltYCTVZg=s1352)

*List-detail mirrored for RTL, where text and other elements are aligned to the right and flow from right to left*

> 图像说明：RTL list layout.

### Feed

Use a [feed layout](/m3/pages/canonical-layouts/feed) to arrange content elements like cards in a configurable grid for quick, convenient viewing of a large amount of content. The feed layout is mirrored in RTL.

![RTL feed layout.](https://lh3.googleusercontent.com/oGpo7sOwAgPsVroMewBBwCX0GbHr7oATi6uqtk559S6m7NrHJl-xJWIYWgwkrW-YCuDbE6kNarBXKjDFH71jPfYIoVEh98GBMDrtDJ8Kt9iuZA=s1352)

*Feed layout mirrored for RTL, where the order of text, grid, and other elements align to the right and flow from right to left*

> 图像说明：RTL feed layout.

### Supporting pane

Use the [supporting pane](/m3/pages/canonical-layouts/supporting-pane) layout to organize app content into primary and secondary display areas. The supporting pane layout is mirrored in RTL.

![RTL supporting pane in a RTL language.](https://lh3.googleusercontent.com/zPGbDdzWbjOAJ1_lCLRRNnXGu6Qgd4PwpG7OO6MeMDP3ci-ZK3XmsbzqW1CwrsNjWJsQQh65DwJfLpGZdqaNcU2b-J6kYOcGtPuyhiIm67o=s1352)

*Supporting pane to the left of the primary content. Text and other elements within the pane are aligned to the right and flow from right to left.*

> 图像说明：RTL supporting pane in a RTL language.

## Component examples

### Badges

Change the position and alignment of [badges](/m3/pages/badges/specs) for RTL languages.

![Small badge on the top left of the icon.](https://lh3.googleusercontent.com/4ivOvjD-oXNmwhX6P_vMEmkuXcq9yZ9JuNRAe4Qg6rpAqrEWjSVHU1QLQVjoWe_xxCxwCHotlnbieUsKFE6MmuwkyDkQxzJzCXI1e_wdtKvTqA=s656)

*Small badge appears on the top left of the icon*

> 图像说明：Small badge on the top left of the icon.

![Large badge on the top left of the icon.](https://lh3.googleusercontent.com/1S9mKud7rMQk6aRZvoQVS-N2o9H0fO1uzr2ilvXlfLEwdLl1x4Gy-xLTQqIzsCtxaY0Imv1q_QkdGDdcl65DftJyi7JxtNO5V1x2PRgQzQ4x=s656)

*Large badge appears on the top left of the icon*

> 图像说明：Large badge on the top left of the icon.

### Toolbar

[Toolbars](/m3/pages/toolbars/guidelines) provide actions related to the current page. For RTL languages, mirror the order of the tools.

![RTL floating toolbar](https://lh3.googleusercontent.com/vJXzgBPOhjldo7WY5RopuHczELv2Q6gFFOV9qfzbScgrdaaPlNe-tfWaDy1ExbeYJokecz57a9NcPlKJVJ-_Ax-4kUbCuKUbnPZXzwZYhd__Pw=s1352)

*Mirrored floating toolbar, where the FAB appears on the left of the screen*

> 图像说明：RTL floating toolbar

### App bar

[App bars](/m3/pages/app-bars/overview) are placed at the top of the screen to help people navigate through a product.
Mirror app bar layout in RTL, and flip appropriate icons, such as arrows.

![3 app bars in RTL.](https://lh3.googleusercontent.com/lMs8t2KTfZ7O0wmdC1EK_ANix7VDdT7TGSi1Rp9rq9TwS92sTSA53px6VyXN6OipbVcekkUP4km9MaA-nBcxwkt_ZqD2weO50qF_dZpP5nkW0w=s1352)

*RTL center-aligned/small RTL medium flexible RTL large flexible*

> 图像说明：3 app bars in RTL.

### Navigation drawer

[Navigation drawers](/m3/pages/navigation-drawer) that open from the side are always placed on the leading edge of the screen, on the left for LTR languages, and on the right for RTL.

![RTL navigation drawer, including a mirrored icons.](https://lh3.googleusercontent.com/ASCJBlwuh3XOPOqf5m53_O6crV_KQVCGUnf0jy5N3YtusurJj3HRiZsb0DqhVMgPLb1E7mwhe862N3L6Bz4uJhCle_PWPJD8zfRqr8WCJ6CS=s1352)

*RTL navigation drawer, including a mirrored icon for outbox*

> 图像说明：RTL navigation drawer, including a mirrored icons.

### Navigation rail

The [navigation rail](/m3/pages/navigation-rail/guidelines) is placed on the leading edge of the screen, on the left side for LTR, and on the right for RTL.

![Nav rail in the right side for RTL languages, and left side for LTR languages.](https://lh3.googleusercontent.com/APpaxtowkjnNY9qjRPgZbeFWugtefbw6LwI_Hovw0IHj-d-rC2bWo2NpptuKZiz5ZhQRsG_5Ss4N9FgQx0EOAoH7T7lWxUq-Z2I9gpylhewG=s1352)

*Based on the language being used, a navigation rail is set on a screen’s leading edge. This is the right side for RTL languages, and left side for LTR languages.*

> 图像说明：Nav rail in the right side for RTL languages, and left side for LTR languages.

### Text fields

Icons in [text fields](/m3/pages/text-fields/guidelines#5c8a5f07-b1a5-455f-bf76-7ff0d724f6b0) are optional. Leading and trailing icons change their position based on LTR or RTL contexts.

![Text fields in RTL with leading and trailing icons.](https://lh3.googleusercontent.com/ciBu7rngJ__BZfdnardS-lFT5GZe6mIyMjhOmOU0emsUUrztaNJTlHBMHzL-YNiDFBAKX24alQGQQtV4QT_MC5N3eDh70N1qbjVFS-VlbWb_1g=s1352)

*Icons, symbols and label text for RTL: Icon signifier Valid or error icon Clear icon Voice input icon Dropdown icon Image*

> 图像说明：Text fields in RTL with leading and trailing icons.

### Chips

The leading icon of input chips can be an icon, logo, or circular image.
The trailing icon is always aligned to the end side of the container. It’s placed on the right for LTR and on the left for RTL.

![Filter chips in RTL layout.](https://lh3.googleusercontent.com/xrIOEdJIgx1jZ_Rwqrfr2mM6J5yUqAB1eL1eTnLY9XpLDMoGMxlmhk0HR5_ZJpsg-Qt2_5dzPSyfQBINonCkIPHy4-KVpWN5JoDdRQu8VXthsA=s1352)

*Filter chips shown in an RTL layout. Note this example is not translated to help illustrate mirroring.*

> 图像说明：Filter chips in RTL layout.

## Swipe gestures

Gestures are the ways people interact with UI elements using touch or body motion.
People can navigate horizontally between peer views like tabs, and to complete actions. 
RTL swiping and gestures should mirror their counterparts in LTR. If an app includes a "delete" icon revealed when swiped from the right for LTR languages, the same should be possible on the left for RTL languages.

![RTL list layout with swipe gesture revealing additional actions.](https://lh3.googleusercontent.com/93J0fABqvCpVvwfnTiF60R0lxWH1AqVub4Qr0664rN_DPzE-SpWDRpbhqoaN7xsJ6257MugaT1hCUV5qsfWKgDOUTVHi88CncuMhn08iJWb8=s1352)

*Swiping reveals additional action in RTL list layout*

> 图像说明：RTL list layout with swipe gesture revealing additional actions.

On Android, [predictive back](https://github.com/material-components/material-components-android/blob/master/docs/foundations/PredictiveBack.md) allows people to swipe left or right on the screen to go back or dismiss modal components.
RTL predictive back features should mirror those found in a LTR context.

[▶ 观看视频：Preview of the result of the gesture for RTL languages](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fm3%2Fimages%2Fm8p23uu6-GM3_Bidirectionality_Interaction%20Gestures_6_IA_v02.mp4?alt=media)

> 图像说明：Back swipe for RTL languages. The back swipe on a bottom sheet takes user back to previous screen of a photo feed.
