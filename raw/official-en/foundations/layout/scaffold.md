# Scaffold

> 来源：https://m3.material.io/foundations/layout/scaffold ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

A fundamental UI design structure that provides a standard platform for assembling key components

_Updated: 2026-07-17T05:27:18.520Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/foundations/layout/scaffold/overview -->

- The layout scaffold structures every piece of an adaptive layout into bars, rails, and panes
- Bars can frame the page to help people navigate through a product
- Rails create the perimeter space surrounding panes, creating space for elements like navigation and toolbars
- Panes hold a product’s primary content, adapting to breakpoints (previously window size classes) and other conditions

## Availability & resources

| Type | Resource | Status |
| --- | --- | --- |
| Design | M3 Design Kit (Figma) | Available |
| | Spacing system & tokens | Available |
| Implementation | Jetpack Compose: Rulers | Available |

![2 diagrams of mobile and desktop layouts, identifying the parts of a scaffold.](https://lh3.googleusercontent.com/X_iopcZ_HDzARO2RgWCorFKy3PTSQwOFRgpBSuznVJVTVtiM990qqUO3vGmAwfUVlNS97ptZjwnshxYnYs1hVI65g0SfZDokatMDJ6fP22ITzg=s2672)

*Safety region Bar Pane Rail*

> 图像说明：2 diagrams of mobile and desktop layouts, identifying the parts of a scaffold.

## Bars

<!-- canonical tab URL: https://m3.material.io/foundations/layout/scaffold/bars -->

## Bars

Bars frame the screen to help people navigate through a product. They typically contain an app bar or bottom navigation bar.

Bars can span a single pane or across the full width of a window.

![Navigation bar on mobile and app bar on desktop.](https://lh3.googleusercontent.com/hmr3XTXbsxjDca5z4OJPaQSm9QWFU6OcGSdAA9RBt9KhQ82BegXm4D0cpDjLwHeItPTv4u69zmmosQ_BSHw4qPLAwoKm7rFQH77jRH6eEZNxKA=s2048)

*A navigation bar occupies the bottom bar region on mobile An app bar occupies the top bar region on the web*

> 图像说明：Navigation bar on mobile and app bar on desktop.

App bars are placed at the top of the screen to help people navigate, providing a title and 1–2 essential actions like search or back.

![A photo app with an app bar below the safety region and above a grid of photos.](https://lh3.googleusercontent.com/rAczxwmStctcM5aVYymYix89otr2T_9xsgDHyARoal_ugfIgBT6raHX8nnGJ24jX6keKaJlT6p_NdsbWgJHKeRHAK-mWQ-DRoecKAiMsPwI=s1352)

*The app bar sits at the top of the screen, outside of the safety region*

> 图像说明：A photo app with an app bar below the safety region and above a grid of photos.

Navigation bars let people switch between 3–5 primary UI views at compact or medium breakpoints.

![A photo app with a navigation bar below a grid of photos.](https://lh3.googleusercontent.com/Pqsz1sb7M_qQDA1F-2pWNgfWSrbm8wi2krpvcGccbh0Khra-wyJJZtHwMptz4tR-oop_1om1rqC0A570umh2jY8o9JHTHYpOdjuVhjJQRLKDqA=s1352)

*The navigation bar sits at the bottom of the screen, above the safety region*

> 图像说明：A photo app with a navigation bar below a grid of photos.

### Safety region

Bars are placed adjacent to the safety regions, which contain [system UI](https://developer.android.com/develop/ui/compose/system/system-bars) elements.

The safety region shouldn’t contain primary content.

![A photo app with a safety region above an app bar and grid of photos.](https://lh3.googleusercontent.com/sAm3pAKtsjqdPbQLR15e5sZhwk-WVltxhRRZ7zMlkOX8AgpfJndng5v_0lS7bhstvKQFNRO3xi9dOBFsbRFijSj480PkPqf9jI48G1lwjlZX=s1352)

*The safety region—at the top and bottom edges of the screen on compact devices—protect system UI elements*

> 图像说明：A photo app with a safety region above an app bar and grid of photos.

## Rails

<!-- canonical tab URL: https://m3.material.io/foundations/layout/scaffold/rails -->

## Rails

Rails are the next level in layout after bars, filling the perimeter space surrounding panes or floating above them.

![Rail regions highlighted, a bottom toolbar on mobile, and a leading and trailing rail on desktop.](https://lh3.googleusercontent.com/GUqFeCsHq8iHrZ-MS1UkPM3-KZAMCxgNLwEsiveNNxzCg9Z2pmJEC0-EIMD4klZHbZ5zgKmHUwc1HE7cT1JzrXAbkAZulNhDmT8uXbOZXSPn=s2048)

*Rails occupy the spaces immediately adjacent to bars: A toolbar sits above the navigation bar A navigation rail and companion rail occupy the leading and trailing sides of a large window*

> 图像说明：Rail regions highlighted, a bottom toolbar on mobile, and a leading and trailing rail on desktop.

On compact screens, the top and bottom rail regions can be used for components like:

- Toolbars
- Chat inputs
- FABs
- Other primary controls related to an individual screen

![A mobile photo app highlighting a toolbar above a navigation bar.](https://lh3.googleusercontent.com/h3OktR7GAXgUu47Zgr64spV-NjrRaDdxdPdrXxthTgtYW0CRwc7H3YmGxuzsOjuS-TvekszujrK6vH-Cmw2howOLHrzI5_cqfkulzn2HOpHY=s1352)

*On mobile, a toolbar can float in the rail region*

> 图像说明：A mobile photo app highlighting a toolbar above a navigation bar.

On larger screens, there are rails on the sides of the screen (as well as top and bottom). The leading side rail region commonly holds the navigation rail.

![A photo app on desktop, highlighting an expanded navigation rail.](https://lh3.googleusercontent.com/uZecIarzU10_TfBM74FdePtLZQTgdZiKFszLm6yyRhTE85yVcKkj5DrEIKxR2pc74Wip9hqCnjGBW3-IJ2mThXyfl_1nSr-Ov9Ob3CHNuVjs=s1352)

*At larger breakpoints, the leading rail region can be occupied by an expanded navigation rail*

> 图像说明：A photo app on desktop, highlighting an expanded navigation rail.

The rail region on the trailing side of a large screen can hold supporting controls or actions that modify or relate to the content in a pane.

![A photo app on desktop, highlighting a trailing vertical toolbar.](https://lh3.googleusercontent.com/B4I2Kly_dtfu629K6h7_VbLuJ6hct2B92oqCN0KZQYZKveiDz5-1jE9tPYProKV7fwdkBZysfpMAuJbbme8XwpLI_P60uovzw6ian9o4F0CB=s1352)

*The rail region can also be occupied by a vertical toolbar or other controls*

> 图像说明：A photo app on desktop, highlighting a trailing vertical toolbar.

In [XR](/m3/pages/xr-design/overview/), rail components can become [orbiters](https://developer.android.com/design/ui/xr/guides/spatial-ui#orbiters), which float outside the visible content area.

![A photo app in immersive XR, with a navigation rail floating outside the pane.](https://lh3.googleusercontent.com/pmUrwIm_eI3QHUqPgSs8L5wcFT0t1RtJberitP0oCtbVfIheA-c1CHWgqRH3CUQCTiHRw2bJpRVfYSwTCXPs-YDmbovCYbuQMyA4FXwYrLTb=s1352)

*In full space, an XR navigation rail can float outside the main content as an orbiter*

> 图像说明：A photo app in immersive XR, with a navigation rail floating outside the pane.

## Panes

<!-- canonical tab URL: https://m3.material.io/foundations/layout/scaffold/panes -->

## Panes

All layouts are made up of 1–3 panes. The type of layout and amount of panes you choose should depend on the breakpoint (previously window size classes) and the type of product being built.

![A two-pane layout on desktop.](https://lh3.googleusercontent.com/DqjZlV78GQ4q0oZoS2UIfp9bRlE0pgs1vFNg2VSHaxd7hcxaIa-vRzhUhGzErnXu0NvJlI_QEsjz9IsKrlY6F1kobGscrABD3Bsy-77aHVt4=s2048)

*Layouts often include multiple panes that work together*

> 图像说明：A two-pane layout on desktop.

All layouts are made up of 1–3 visible panes. The type of layout and amount of panes you choose should depend on the breakpoint and the type of product you're building.

| Breakpoint | Recommended pane total | Other pane totals |
| --- | --- | --- |
| Compact | 1 | -- |
| Medium | 1 | 2 |
| Expanded | 2 | 1 |
| Large | 2 | 1 |
| Extra-large | 2 | 1, 3 |

Panes can be:

- Fixed: Width doesn’t change based on available space
- Flexible: Width changes based on available space, and can grow and shrink

All layouts need at least one flexible pane.

![A device with 2 panes: 1 fixed and 1 flexible.](https://lh3.googleusercontent.com/LjpMuTSvheKw3XagKPIN4OG_Wh-XxghyE8tUc1I87PbGH60Y7tlepVWQyDawZlIAvOnnDZKI3mtMQR9QTDrtReCn4FFGnjhRLIw4RM7OyqQ6sQ=s2704)

*Fixed pane Flexible pane*

> 图像说明：A device with 2 panes: 1 fixed and 1 flexible.

Panes can be permanent or temporary. Temporary panes can appear and be dismissed when necessary, affecting the layout and size of other panes.

![2 permanent panes.](https://lh3.googleusercontent.com/mZjJci7BRZKFiFG7vePzOT_OOsJ9ivq0pox8oq2fPxwQ3ERwMhKbrFhQWto2M4P67EcEPAdvVzhpU0bFTtQNCPQiyL_ZqLGXzJz3nOlQ3OvCcQ=s2624)

*Panes can be displayed permanently side by side*

> 图像说明：2 permanent panes.

[▶ 观看视频：Temporary panes can be dismissed](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmp3o8609-GM3_Applying%20Layouts_Co-planar%20semi-permanent%2006_IA_v01.mp4?alt=media)

> 图像说明：Right pane with a close button being dismissed. The left pane fills the available space.

### Single-pane layouts

Single-pane layouts use one flexible pane that extends to fit the available space in a layout’s width. They can be used at any breakpoint, but are recommended for compact and medium.

![A mobile screen with 1 flexible pane.](https://lh3.googleusercontent.com/fohWge8l6Yd44gEAc0Ex1by9cIbzJB0Ms2PCpJezADePGtfOI8sLQjNEhurs0S2aMMgbUtagQS7DPxKUdzgYQZVfZkJ64AGwuS2NRdT197ja=s2704)

*A single flexible pane adapts to fit any breakpoint*

> 图像说明：A mobile screen with 1 flexible pane.

### Two-pane layouts

**Split-pane layout**

A split-pane layout keeps the spacer visually centered. It’s best for foldable devices and dynamic layouts.

When a navigation rail or drawer is present, it only reduces the size of one pane. The other pane remains at 50% of the window width.

![2 flexible panes in a split-pane layout.](https://lh3.googleusercontent.com/uLu1_xlXo5uW1zkg7WMPQtNmhyJixI1x-pWfXu5Fd465HfYiro5CFK2X97n0gxkFvDwCSH1WY3WMBL08BlWfJwdLUfV4NHCrOtIuAX_UuKfY=s2704)

*The navigation and first pane should be 50% of the window width to keep the spacer centered*

> 图像说明：2 flexible panes in a split-pane layout.

With a navigation bar, or no navigation, both panes span 50% of the window width by default.

![2 flexible panes at 50% width, with a navigation bar below them spanning the whole window.](https://lh3.googleusercontent.com/e_71uI_wq4MsCHRpyDhQzERznhdiTAcQAHYAOsX8MkrGoPDmTdQYDY7-h2cYTlD1C8S2-4oVbjrUWeRSjF2f4zqX3S78np_V7E9KtAm7wM7p=s2704)

*With no navigation rail visible, split-pane layouts set each pane to 50% width by default*

> 图像说明：2 flexible panes at 50% width, with a navigation bar below them spanning the whole window.

**Fixed-and-flexible layout**

This layout is common for expanded, large, and extra-large breakpoints. The fixed-and-flexible panes can appear in whichever order is best for the content.

The fixed pane is often temporary, and used for side sheets or lists with light information density.

![Fixed and flexible panes arranged 2 different ways.](https://lh3.googleusercontent.com/qBCwNFMw7Q1MFORDkVjG-nXt9zvlQ6xF-mvLiE3_y7o75KnUS883I0GwA2jNaJFM4y2s5I2zuBkxDF4Ny2XGHHR2Byq2EDo5FMLRULcudCoHew=s2704)

*Fixed pane Flexible pane*

> 图像说明：Fixed and flexible panes arranged 2 different ways.

### Three-pane layouts

While less common, the extra-large breakpoint supports using a standard side sheet as a third pane. When the side sheet is present, the expanded navigation rail can remain visible, change into a collapsed navigation rail, or hide completely. Don't use more than three panes.

Note: Fixed panes at this breakpoint are recommended to be 412dp, but side sheets have a default maximum width of 400dp.

![Extra large breakpoint with 2 panes and a side sheet acting as a third pane.](https://lh3.googleusercontent.com/8vs0fxOvMWVorz0z86J4kF21--gGR4-ZIbgnP12H3mG3BiPoqATLTC4QvCKmoQQw3JK-Tuijqq_cE3IYUIBM_tdvnfXJFuC6fEoRPOx-OPxK=s0)

*A standard side sheet can be used as a third pane*

> 图像说明：Extra large breakpoint with 2 panes and a side sheet acting as a third pane.

## Pane expansion & resizing

Panes can be resized, expanded, and collapsed using drag handles.

- In a split-pane layout, both flexible panes can be freely adjusted, or can snap to certain widths.
- In a fixed-and-flexible layout, the drag handle can fully collapse and expand the fixed pane. This makes it easy to switch between a single-pane and two-pane layout.

The drag handle should also toggle between layout sizes when selected. This can be a tap, double tap, or long press.

[▶ 观看视频：Drag handles can adjust pane size in a list-detail layout](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmp3omlsl-GM3_Applaying%20Layout_Understanding_Part_09_IA_v01.mp4?alt=media)

> 图像说明：A drag handle is used to collapse a two-pane layout into a single-pane layout.

At expanded, large, and extra-large breakpoints, two-pane layouts can be customized to snap to set widths when resized.

The recommended custom widths are:

- 360dp
- 412dp
- Split-pane with spacer centered visually

[▶ 观看视频：Panes can snap to custom widths when releasing the drag handle](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmp3ooyrc-GM3_Applaying%20Layout_Understanding_Part_10_IA_v01.mp4?alt=media)

> 图像说明：A drag handle adjusts the panes to recommended custom widths.

### Persistent pane resizing

The persistent resizing behavior remembers a person's pane width preference. Use this for most resizable layouts.

[▶ 观看视频：Pane widths persist even after a person closes the app](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmp3org16-GM3_Applaying%20Layout_Understanding_Part_11_IA_v01.mp4?alt=media)

> 图像说明：Resizing the panes and then resetting the app preserves the set width.

The width persists even after a breakpoint change. This means that if a two-pane layout is collapsed to one pane at any size, it’ll remain collapsed even when changing breakpoints.

[▶ 观看视频：When a two-pane layout is resized to a single full-width pane, that pane should remain at full-width after switching breakpoints](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmp3otau7-GM3_Applaying%20Layout_Understanding_Part_12_IA_v02.mp4?alt=media)

> 图像说明：Resizing the panes and then rotating a tablet back and forth preserves the set width.

### Temporary pane resizing

The temporary resizing behavior doesn't remember a person’s preferences for pane width. This is primarily used in supporting pane layouts where resizing is uncommon.

[▶ 观看视频：Supporting pane layouts can have a pane drag handle to temporarily resize the secondary content](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmp5bgps3-GM3_Applaying%20Layout_Understanding_Part_13_IA_v01.mp4?alt=media)

> 图像说明：Resizing the panes and then closing the second pane resets the set width when expanded again.

With temporary resizing, panes should always return to the default layout after the pane or product is closed and reopened. This ensures content is a suitable size for most interactions.

[▶ 观看视频：The pane width can be temporarily adjusted using the drag handle, but will return to the default layout](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmp5bk7hu-lxx28ijn-GM3-Styles-Foundations-Layout-UnderstandingLayout-Parts-6-v02.mp4?alt=media)

> 图像说明：Layouts with temporary resizing reset any custom widths to the default.

## Displaying multiple panes

Multiple panes can be displayed in three ways: co-planar, floating, or docked. The layout depends on breakpoint, what the pane does, and how people interact with it:

- Co-planar: Two side-by-side panes. To stay accessible, persistent utilities like tool panels should be co-planar with primary content.
- Floating: A small pane displays above larger panes. Temporary tasks should remain floating regardless of breakpoint, such as a dialog.
- Docked: A small pane pinned to the edge of a window. For example, a bottom sheet can be docked to show additional actions.

![A foldable open screen with 2 co-planar panes displayed side by side.](https://lh3.googleusercontent.com/E9I6DB3fk_kmegnlg9sytFFFoxM2T0KDQRk1gNhTkT5NvCE9SOSSfhtuS5B3g5FTNrwELbo2DR81g_P-k95Eeu_kUVWIjFwRaY3jpuz5oSaTMA=s2624)

*Co-planar: Panes are displayed side by side*

> 图像说明：A foldable open screen with 2 co-planar panes displayed side by side.

![A foldable open screen with a floating pane displayed above other elements.](https://lh3.googleusercontent.com/FUEpU1uxUBhNHhTFBbtRHFTuIhZ4rotGFGoGY-Sau3T0OgP6hL6Pdy0WoXz90_P3bGmscR9SHnVS-RMWI4xGyN9wI0WhBfd0h7rUeuhDbIbr=s2624)

*Floating: A pane is displayed above other panes or content, like a dialog*

> 图像说明：A foldable open screen with a floating pane displayed above other elements.

![A foldable open screen with a docked pane to the bottom of the screen displayed above other elements.](https://lh3.googleusercontent.com/u_CFT4WH4pUbhAZAeuJO82xmzDSkm28be18u9H4cjPWvqpoO-Ef3jldkQU663FWI8maNyksOaCKH0xChvxeS4jzUer1XX9-prD2aG9ZjuWap=s2624)

*Docked: A pane is displayed above other panes and one of its edges extends beyond one side of the screen, like a bottom sheet*

> 图像说明：A foldable open screen with a docked pane to the bottom of the screen displayed above other elements.

## How panes adapt

Pane layouts can adapt using three strategies: **show and hide, levitate,** or **reflow**. When a window is resized or changes orientation, these strategies allow panes to reorganize themselves to preserve context and meaning.

### Show and hide

As the breakpoint size or orientation changes, panes can enter and exit the screen or appear next to one another.

[▶ 观看视频：A pane can be shown or hidden depending on the available space and orientation](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmp3p0wwo-GM3_Applying%20Layouts_Understanding_Parts_Reflow_17_IA_V01.mp4?alt=media)

> 图像说明：1 pane animates off-screen when the device is vertical, then reappears when horizontal.

### Levitate

Panes can be elevated above other content as **floating** or **docked** panes. This strategy helps panes appear relative to their triggers.

Floating panes:

- Appear in front of the body content
- Can be customized to be dragged or resized

When adding controls that resize or move a floating pane, provide accessible controls.

[▶ 观看视频：A co-planar pane can float when switching breakpoint or orientation](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmp3p3knn-GM3_Applying%20Layouts_Understanding_Parts_Reflow_18_IA_v01.mp4?alt=media)

> 图像说明：1 pane floats on top of the other when the device changes to a vertical orientation.

On large screens:

- Floating panes are the default
- The scrim behind a floating pane is optional

![2 ways of showing floating panes on large screens, with and without a scrim.](https://lh3.googleusercontent.com/KQwtnOPWOQ_pgLtkb6GgFeGYrvTEji7NnSZ2wHjw8fNkMdupy1DPB0b8f9PsaeoSPUUqQYqXcfq4rIuBGKbGfbi4_yBVZL0JzLhm8c1Vr86r=s0)

*Floating pane with a scrim Floating pane without a scrim*

> 图像说明：2 ways of showing floating panes on large screens, with and without a scrim.

Docked panes are usually at the bottom of the window, like a bottom sheet.

At medium and expanded breakpoints, docked panes can adapt into floating panes.

[▶ 观看视频：A docked pane can adapt into a floating pane at medium and expanded breakpoints](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmp3rcrfk-GM3_Applying%20Layouts_Understanding_Parts_Bottom%20Sheet%20to%20Floating%20Pane_19_IA_v01.mp4?alt=media)

> 图像说明：A docked pane on mobile turning into a floating pane on desktop.

Alternatively, at medium and expanded breakpoints, a docked pane can adapt into a co-planar pane.

[▶ 观看视频：A docked pane can also adapt into a co-planar pane at medium and expanded breakpoints](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmp3rfkvn-GM3_Applying%20Layouts_Understanding_Parts_Bottom%20Sheet%20to%20Co-planar%20Pane_20_IA_v01.mp4?alt=media)

> 图像说明：A docked pane on the lower half of a mobile screen changes to a co-planar pane on a larger screen.

On large screens, consider changing docked panes into co-planar panes.

![A docked pane on mobile and a co-planar pane on a tablet.](https://lh3.googleusercontent.com/cH2ZakUTEYzpoKqrshMTznPY3mmuaIU_lamwBwAMR6lamAJvdA-LX3tWEYbLLBTXVAkDQBstf40gcUf6HhiwaNz3sIwnDYCrFmSzyxp5gLw4vw=s0)

*A compact screen can have a docked pane On a large screen, it should change to a co-planar pane*

> 图像说明：A docked pane on mobile and a co-planar pane on a tablet.

### Reflow

Panes can be reorganized on screen as the breakpoint or orientation changes, also known as reflow.

For example, in a vertical orientation, the supporting pane can move underneath the primary pane.

[▶ 观看视频：In a vertical orientation, the supporting pane can move below the primary pane](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmp3skf28-GM3_Applying%20Layouts_Understanding_Parts_Reflow_23_IA_v01.mp4?alt=media)

> 图像说明：A supporting pane changes orientation and location as the screen changes orientation.

Reflow also applies to breakpoints. When there’s not enough horizontal space for panes, they can stack vertically instead.

[▶ 观看视频：Panes can change size, location, and orientation when switching screen sizes](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmp3smk3l-GM3_Applying%20Layouts_Understanding_Parts_Reflow%20wsc%20Change%2024_%20IA_v01.mp4?alt=media)

> 图像说明：A supporting pane on the right side of a large horizontal screen moves to the bottom of a vertical small screen.

## Spatial panels

On XR devices, pane layouts can be presented in disconnected spatial panels. These panels must have clear containment to make them easy to see on any background.

The content in a spatial panel can use implicit grouping when the pane has an explicit container to distinguish it from the environment.

![2-pane layout in XR with implicit content grouping and a virtual reality background.](https://lh3.googleusercontent.com/0XP35q85U-D1qCWqQjKaaKsCDJWyPAt-Ag8gZXq-U0JtyapC4L6a3h-nJXCy4F0esYO5uBgvRsSSOzwNiKmZBhOjo-wlrsyIO-4yMb_V3gc=s0)

*When a pane uses explicit containment, content can use implicit grouping*

> 图像说明：2-pane layout in XR with implicit content grouping and a virtual reality background.

## Accessibility considerations

**Coplanar panes**

- The focus order should match the visual arrangement of the panes on screen

**Floating panes**

Modal floating pane:

- When active, the elements behind it can’t be interacted with
- Focus moves automatically to the first element in the pane, and when the pane is closed, focus moves back to the element that triggered it, like a dialog
- If triggered automatically, focus should still move to it, but when it’s closed, focus should go to the next most logical element on screen
- It disappears when a person interacts with something behind it.

Non-modal floating pane:

- When open, other parts of a product can be interacted with
- Focus should be able to move to and from the pane
- The pane should be available in a logical reading order of the screen

**Docked panes**

- Have the same focus requirements as modal and non-modal panes
- The focus order should match the visual arrangement of the panes on screen
