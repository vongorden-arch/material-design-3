# Breakpoints

> 来源：https://m3.material.io/foundations/layout/breakpoints ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

Breakpoints ensure layouts work across a wide range of devices

_Updated: 2026-12-15T19:11:27.711Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/foundations/layout/breakpoints/overview -->

Material uses breakpoints to create adaptive designs that work across devices:

- There are five main breakpoints: compact, medium, expanded, large, and extra-large
- Layouts typically transition from a single pane to two or three panes as window size increases
- When moving across breakpoints, decide which elements to reveal, divide, resize, reposition, or swap

## Breakpoints overview

A breakpoint (previously window size class) is the window size at which a layout needs to change to match available space, device conventions, and ergonomics. These apply to Android and web.

All devices fall into one of five Material breakpoints:

- Compact
- Medium
- Expanded
- Large
- Extra-large

Rather than designing for an ever-increasing number of display states, focusing on breakpoints ensures layouts work across a wide range of devices.

![3 breakpoints from small to expanded.](https://lh3.googleusercontent.com/xi4LO0MCu6jQ0SEG1BZ1SFLUU4RT0Z4wcwSluRtZiE9gHz-yotgpIFP24T_iaFCgU247zAdz1qdRp7Vw8vFSzOGrRIFBYrq3Ls97eSMUpei7JA=s2704)

*Compact Medium Expanded*

> 图像说明：3 breakpoints from small to expanded.

Large and extra-large breakpoints are used on devices like laptops, desktops, and external monitors.

![2 devices with large and extra-large breakpoints.](https://lh3.googleusercontent.com/YO1fIoADKS1ivIRSgIY0ZdVqU_HSmN5lCh6_XjHxPxHH7_2NZo1q0J3uNeZolrPz57KjYi8TaRJRSjirDryeuB43BHU9gQcuUSyqiDtL1-o=s2704)

*Large Extra-large*

> 图像说明：2 devices with large and extra-large breakpoints.

**Design for breakpoints instead of specific devices because:**

- The amount of available window space is dynamic and changes based on user behavior, such as multi-window modes or unfolding a foldable device
- Devices fall into different breakpoints based on orientation

| Breakpoint | Width (dp) | Common devices |
| --- | --- | --- |
| Compact | Under 600dp | Phone in portrait |
| Medium | 600–839dp | Tablet in portrait Foldable in portrait (unfolded) |
| Expanded | 840–1199dp | Phone in landscape Tablet in landscape Foldable in landscape (unfolded) Desktop |
| Large | 1200–1599dp | Desktop |
| Extra-large | 1600dp+ | Desktop Ultra-wide monitors |

### Height breakpoints

On Android, compact, medium, and expanded breakpoints are also available for [height](https://developer.android.com/develop/ui/compose/layouts/adaptive/support-different-display-sizes#window_size_classes). These can be used to adjust the layout when available vertical space is unusually small or large. However, since most layouts contain vertically scrolling content, it's rare that layouts need to adjust to available height.

## Designing across breakpoints

[▶ 观看视频：Products should automatically adapt to any breakpoint](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmxng2dgy-GM3_Applaying%20Layout_Expanded_07_IA_v01%20(1).mp4?alt=media)

> 图像说明：An email app shown at 3 breakpoints: compact, medium, and expanded.

[▶ 观看视频：A product’s layout should adjust to fit each breakpoint. For example, a large window can have two panes, while an extra-large window can have three.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmxng82ex-GM3%20-%20Layout%20-%20Breaking%20Point%202%20-%20IA%20-%20v01%20%20(1).mp4?alt=media)

> 图像说明：2 screens at large and extra-large breakpoints.

Each product view should have a layout for the breakpoints most appropriate for your platform and users.

Different components are recommended for performing the same function across the five layouts.

| Breakpoint | Panes | Navigation | Communication | Action |
| --- | --- | --- | --- | --- |
| Compact | 1 | Navigation bar, modal expanded navigation rail | Simple dialog Full-screen dialog | Bottom sheet |
| Medium | 1 (recommended) or 2 | Navigation bar, modal expanded navigation rail | Simple dialog | Menu |
| Expanded | 1 or 2 (recommended) | Modal or standard expanded navigation rail | Simple dialog | Menu |
| Large | 1 or 2 (recommended) | Modal or standard expanded navigation rail | Simple dialog | Menu |
| Extra-large | 1 to 3 (recommended) | Modal or standard expanded navigation rail | Simple dialog | Menu |

Start by designing for one breakpoint, then adjust the layout for the next size by asking these five questions:

### 1. What should be revealed?

Parts of the UI that are hidden on smaller devices can be revealed in larger layouts.

For example:

- On mobile, the navigation rail is collapsed by default
- On an expanded device, the navigation rail can be open by default, revealing more actions and features

![Email app layouts in compact and expanded windows.](https://lh3.googleusercontent.com/6U_xAstajHNy0PS2jeJLNinstnlkFZD9k4hHWikyft8FqZ1bT6JR6Fq0U8RGiNhzk3Is84VcpjuHyle4vjlIWCZ5M5Zsjo4P8ET9X1avuNF-4w=s2704)

*A product’s navigation rail can be revealed in an expanded layout*

> 图像说明：Email app layouts in compact and expanded windows.

The same can be applied to [panes](/m3/pages/scaffold/panes). Larger layouts can simultaneously display an inbox pane and a pane containing a selected conversation. Additional space doesn’t just mean making the same thing bigger.

![Messaging app layouts in compact and expanded windows.](https://lh3.googleusercontent.com/bS0RhDmvsRxdCuDOcB5phx3q4-gOeUUi3tMz2tkzOUX2vSceCYM4Q3kstBn1CBGfyysnYSliimkS1L_AzYKYSFIlbz7AGanTCxKLyfRhG_92=s2704)

*An expanded layout for a messaging app reveals a second pane with the selected conversation*

> 图像说明：Messaging app layouts in compact and expanded windows.

### 2. How should a screen be divided?

When dividing a screen into layout panes, consider the breakpoint:

- Compact and medium breakpoints:  A single pane works best
- Expanded and large breakpoints:  Two panes are recommended
- Extra-large breakpoints: Consider using three panes

![A compact and medium window have a single pane. A larger window has 2 panes.](https://lh3.googleusercontent.com/A-Z6aLzv-1D8qLWevpqk5dS2MFud9RAls-SwKVQEQ4uo8C1YPwbzEn3SZ7bhjr8va-nuhOMqQTsOIe_iF29AkmzrElEKsTtBW4yWalldKjEe=s2704)

*Compact and medium breakpoints should use a single pane, while larger breakpoints can use two*

> 图像说明：A compact and medium window have a single pane. A larger window has 2 panes.

At medium breakpoints, two panes are useful when they contain low-density content with clear actions.

Don’t use two panes in medium layouts with high information density, as it can reduce usability.

![Medium window with 2 panes with low-density content: an email setting menu and a list of setting switches.](https://lh3.googleusercontent.com/tMJL78UojIy08PObu3SQB_Cz-Y-pbTSjM8kiB6bzy_MuUpL57MC7VdJom441mwhTTZW8yi64edVYxDuSx8ogFrOhTVMVDlHMpj8QEGxZgG0=s2704)

*A settings view with low-density content and quick actions is a good use of two panes in a medium layout*

> 图像说明：Medium window with 2 panes with low-density content: an email setting menu and a list of setting switches.

![Video app in a medium window has 1 pane in portrait layout and 2 in landscape.](https://lh3.googleusercontent.com/1b8u1joST5ZXzFhtAmyortSfE7i24D1UdHsUhCdHwVd7feEe9dSZIKxyefeK7Q9JKfX71KcMNbi3eF3ELj5zhCoaZ6emO_5EJ-EHkw5Sv4RZ=s0)

*Rotating a device often changes the breakpoint. A layout can have two panes in landscape orientation, and one pane in portrait.*

> 图像说明：Video app in a medium window has 1 pane in portrait layout and 2 in landscape.

Single-pane layouts can focus attention on one action or view, creating a distraction-free environment for a specific goal such as:

- Playing a game
- Watching a movie
- Video calls
- Creative applications

![Video app in a single-pane landscape layout at an expanded breakpoint.](https://lh3.googleusercontent.com/hV4jQR0VEW9UTcLnKlZZMnr7EoGvgA97or2IgVBGQ7JpHx0rNIB4aKu6J5yvyPn-2Jgdxap1gpFrFJxOuXoDDVMhPoGI9PsA5uQcDTZwMyZOMg=s2704)

*Consider using an immersive single-pane layout for video calls*

> 图像说明：Video app in a single-pane landscape layout at an expanded breakpoint.

### 3. What should be resized?

UI elements that are small on compact screens can grow as breakpoints increase. Panes can also expand to rearrange elements and make better use of space.

Consider resizing:

- Cards
- Feeds
- Lists
- Panes

Resizing can highlight imagery and improve text readability. This type of adaptation affects the scale of content and the relationship between objects on screen. For example, a vertical card on mobile can adjust its margins, orientation, text size, and density to better fit a tablet.

Across all breakpoints, adjust margins and type styles to keep text between 40–60 characters per line.

![2 cards in compact and medium layouts. The image and text are rearranged and resized to be more legible in the medium layout.](https://lh3.googleusercontent.com/afsuw0us-oTfjvDHG4YfT3q6p8CRzYjhDUcVjQHg0-_VOdoRqEhHmZcV5DMKtOoFDPRj617Qtd8w9CsPSu5RQnjgeQ-JBOIaeIHJSCMbYiL3=s2704)

*A small card in a compact layout can be resized larger in a medium or expanded layout*

> 图像说明：2 cards in compact and medium layouts. The image and text are rearranged and resized to be more legible in the medium layout.

### 4. What should be repositioned?

A UI and its components can reflow or reposition to make use of additional space on expanded screens and in resized panes. Repositioning is also a way to match the ergonomic and input needs that change across device sizes, such as shifting actions from the bottom of a compact window to the leading edge of medium and expanded windows. This method is similar to responsive design on the web.

Consider:

- Repositioning cards
- Adding a second column of content
- Creating a more complex layout of photos
- Introducing more negative space
- Ensuring reachability for navigation and interactive elements

Internal elements can be anchored to the left, right, or center as a parent container scales. Internal elements can also maintain fixed positions, such as a floating action button (FAB) in a navigation rail.

![Comparison of compact and medium breakpoints with tabs anchored to the middle of each layout.](https://lh3.googleusercontent.com/cXSwmqAh42PibR6INTJO7SylMRdAkByi_EWmVyq3v7d7vk0PzXePDE_JL_914FS1qlAemI1e8yl5kawJKoiutqw9_Tn3pF_c9WkfrGm41aA=s2704)

*Tabs can remain anchored to the middle of a layout at both compact and medium breakpoints*

> 图像说明：Comparison of compact and medium breakpoints with tabs anchored to the middle of each layout.

In the case of a button, the icon and text label within the button container can remain anchored to each other, staying centered as the button container scales horizontally.

![Label text remains the same size and centered as button size increases.](https://lh3.googleusercontent.com/NUFiLDx1UMzgQcxp7SB2BA1Nd_cVIf739kxluds000w3y9r0kB1dWLfUlYV-56GeNuSh4LGUwq4CdTt9qSjnbSdeSvMlZ5b5FgwCr2h-NPc=s1352)

*Button icons and label text can remain anchored to each other no matter the width*

> 图像说明：Label text remains the same size and centered as button size increases.

### 5. What should be swapped?

As a layout changes across breakpoints, components with similar functions can also be exchanged. This makes it possible to adjust a layout for large-scale changes to the ergonomic and functional qualities of an interface.

For example, a bottom navigation bar in a compact layout can be swapped with a navigation rail in a medium layout.

![A compact layout’s navigation bar becomes a navigation rail in an expanded layout.](https://lh3.googleusercontent.com/sLEfLAt_3JZ7kIRPaA_HAuCjrTjC2wx7I9vPCe-w4WB0ENNQUIYZqkigrZ5tU4FxTAgHWN-Ua6kNF4GeQEhjDRcV-2H5bjemtXIYwsKrwxU=s2704)

*Swap a navigation bar in a compact layout for a navigation rail in a medium or expanded layout*

> 图像说明：A compact layout’s navigation bar becomes a navigation rail in an expanded layout.

Likewise, a navigation rail can swap from collapsed to expanded at larger breakpoints.

Use caution when swapping components. Make sure:

- The interchangeable components are functionally equivalent
- The component swap serves a functional and ergonomic purpose

Don’t swap a button for a chip. Be careful when changing between list items and cards.

![A compact layout’s navigation rail expands in an extra-large layout.](https://lh3.googleusercontent.com/e0xbT970JGEGJbTWPQvgxFPvA6M0X_Qw5kHK0r6d0hF7s5OTiOyLKxvk1vMpwUTTF4dikswoYer7Fq95G4VOchDQQ0Fp2oPl4DkgcYJNCb-prw=s2704)

*A collapsed navigation rail in medium or expanded layouts can become an expanded navigation rail in large or extra-large layouts*

> 图像说明：A compact layout’s navigation rail expands in an extra-large layout.

![A button is swapped out for a menu in a food delivery app.](https://lh3.googleusercontent.com/3mR_gPQ7TMGfoXQ-gabUmSRC1fhcgatRQeDtLqHycc3qYLQcKDjWYrk995_pt_0mEgrVyfk_WprcVRFq4uVWNAdx2ccxhBFBvBvUIsc8_SWi=s2048)

*Don’t arbitrarily swap components that aren’t functionally equivalent, such as swapping a button with a menu*

> 图像说明：A button is swapped out for a menu in a food delivery app.

### Common swappable components

| Component type | Compact | Medium | Expanded |
| --- | --- | --- | --- |
| Navigation | Navigation bar | Collapsed navigation rail | Collapsed navigation rail |
| Navigation | Modal expanded navigation rail | Modal expanded navigation rail | Standard expanded navigation rail |
| Communication | Basic or full-screen dialog | Basic dialog | Basic dialog |
| Supplemental selection | Bottom sheet | Menu | Menu |

## Compact

<!-- canonical tab URL: https://m3.material.io/foundations/layout/breakpoints/compact -->

Layouts for compact breakpoints are for **screen widths smaller than 600dp.**

![Messaging app at a compact breakpoint.](https://lh3.googleusercontent.com/JkLI4Mh-41odpqo15JNgF5RCIjlGVZmWLFftezDE1v-1glad7xOW7wyF6zS15EfL2ehprFgzVxy4Qc0ZImzRdgnwzVREDNX12x-7TsInaTHm=s0)

*A compact breakpoint focuses on a single view*

> 图像说明：Messaging app at a compact breakpoint.

## Navigation

Use a navigation bar or modal expanded navigation rail.

Place navigation components close to the edge of the screen where they’re easier to reach.

![Navigation bar and FAB are close to the bottom of a mobile app in a compact window.](https://lh3.googleusercontent.com/jEMNPMeJCpEq6JiWlc7bbuT7hGTEzVhpkz6y0gF9VucuHcuONF2qIP-Mzxg3_ipBVGuwY_k9_-h7dE0KwuT-iepccw1sHs-z7Sc1DbRNq7PvOA=s2704)

*Place navigation elements near the bottom of a compact window so they’re easy to reach*

> 图像说明：Navigation bar and FAB are close to the bottom of a mobile app in a compact window.

## Panes

Use a single pane in compact layouts.

![The single pane consumes most of the area in a compact window.](https://lh3.googleusercontent.com/C8hXt1bty6sffeEg-O23Jc_Ogn-_baUofLM2gaZEaBuZq5nPGI3i8S4IpfWSEIb5pZB4QKU8AGQgxY4fnP55k6vEE8ZO2htUWYBhAYVwXpHs=s2704)

*Single-pane layouts work best for compact breakpoints*

> 图像说明：The single pane consumes most of the area in a compact window.

## Spacing

Margins are 16dp from the leading and trailing edge of the window.

![The left and right margins of a compact window pane are 16dp.](https://lh3.googleusercontent.com/S33W4i3Yhif_k553g0X4rIxYJW9iiTtlS5cdex6BnLdUTHV78p0mmqseOidab4ckmgNKhYJ0TTM-e2ne_mmFlKC1kkMCMyv1K_s3mjHugrCg=s2704)

*In compact layouts, use 16dp margins*

> 图像说明：The left and right margins of a compact window pane are 16dp.

## Special considerations

A compact layout will need to transition dynamically to a medium or expanded layout when:

- A foldable device is unfolded
- A mobile device is rotated from portrait to landscape
- A tablet exits split-screen mode
- A product is resized to be larger in multi-window mode
- A free-form window is resized

![2 mobile layouts showing a messaging app with a 1-pane list and an expanded navigation rail.](https://lh3.googleusercontent.com/O1Q8DmWbBPTZz4iT4CbsNF_aCD0syYxFVW_jA7UsetFN9Na_wpgbuADcv7icuUt6EzwMpD8S8rMcZ94XFjIjKFqq6a8bj6BFOUxF9CvrrWR9mA=s2704)

*Compact layouts should dynamically transition to larger layouts when a device is unfolded or rotated*

> 图像说明：2 mobile layouts showing a messaging app with a 1-pane list and an expanded navigation rail.

## Medium

<!-- canonical tab URL: https://m3.material.io/foundations/layout/breakpoints/medium -->

Layouts for medium breakpoints are for **screen widths from 600dp to 839dp.**

![A medium breakpoint with a video call app in full-screen mode.](https://lh3.googleusercontent.com/k1HGN5_0lvwIFRj0GH6pxKAK_fBGm3KXMCF31z4PlOeeK_Dm4hFjhPMOjoKZvenejJt_qp7lOPhSjRW-QGwMjlES4tqMySPQ0gU_UgaZQRk=s0)

*Single-pane layouts can focus attention on one action or view, such as a video call*

> 图像说明：A medium breakpoint with a video call app in full-screen mode.

## Navigation

Place navigation components close to edges of the window where they’re easier to reach:

- Single-pane layouts: Navigation rail
- Two-pane layouts: Navigation bar

The navigation rail can be hidden in secondary destinations as long as the primary destination can still be accessed using a back button.

![The navigation area of a medium breakpoint is a vertical bar at the leading edge, beside a single pane.](https://lh3.googleusercontent.com/6sLjaHJEhwM3b_aA6_Euf5FzVL17YBPiG8rGnZbn9jMfiOtBvSpLTPBfPgiF0UBRDJm76i1mefA3NCJLlMYwJCnVH_XyKCF3BVVVpVWM5cnY=s2704)

*Navigation area Single pane*

> 图像说明：The navigation area of a medium breakpoint is a vertical bar at the leading edge, beside a single pane.

## Panes

### Single-pane layout

In a medium layout, a single pane is recommended because of limited screen width.

![A single pane uses most of the space in a medium window.](https://lh3.googleusercontent.com/kuLfh4S1X_Bvf5OA3Imd1R7FP7jSFQ8jyzfDYM9SpZhi2A-mC41x4MGj9BL4jrK4gKRuH_bA1U2zm2IVGAzGM47WMlBMCp5o7aYpZq2Fl4U=s2704)

*A single-pane layout is recommended for medium breakpoints*

> 图像说明：A single pane uses most of the space in a medium window.

### Two-pane layout

Limit use of two panes for content with lower information density, such as a settings screen.

Each pane in a two-pane layout should take up 50% of the window width. Avoid setting custom widths. A drag handle can be used to expand or collapse panes to be 100% of the window width.

![2-pane layout in a medium window. Both panes fit 50% of the window width by default.](https://lh3.googleusercontent.com/npU3JkIH87rVwClmAfGIVAga33_N7JbRT2F86tYWFCyvm-4xiCrTYy8CB5B10H_iPU8bP17MV45L9yngNyrMv8WbDgp5gdcJmSmpaewLS7I=s2704)

*Two-pane layouts should use 50% widths for each pane by default*

> 图像说明：2-pane layout in a medium window. Both panes fit 50% of the window width by default.

When adding navigation to a two-pane layout, use a navigation bar. This allows the panes to fully use the available window width.

![A navigation bar extends over 2 panes at the bottom of a medium window.](https://lh3.googleusercontent.com/ehHTIN9r49X5Grf81vtJghk3eeqBBPxVm1FDeWW9z9gYQfWj_1NYBV4lVtRl4jVGKp2IsDyAQvuqcEdWdOLDJsxHOyKifNoZp4PYmilV2Q5A=s2704)

*Two-pane layout with: Navigation bar*

> 图像说明：A navigation bar extends over 2 panes at the bottom of a medium window.

## Spacing

Medium layouts have margins of 24dp.

The spacer between panes is also 24dp.

![2 pane layout with 24dp margins and 24dp space between panes.](https://lh3.googleusercontent.com/TRXH5OwCXsfCt9hRinDPYJHFRamlnOli2fP_7DdPc3HXxunMxBh9jtHt7yiRnh33MC30-psJQFGrHrKMx0aX-z7vFEcDpk3dG5_UGMEsmHcK=s2704)

*Use 24dp for margins and spacer in a medium layout*

> 图像说明：2 pane layout with 24dp margins and 24dp space between panes.

## Special considerations

A medium layout will need to transition dynamically to a compact or expanded layout when:

- A foldable device is folded
- A tablet is rotated from portrait to landscape
- A product goes from full-screen to split-screen
- Multi-window mode is initiated
- A free-form window is resized

![Email app with 2 panes at a medium breakpoint.](https://lh3.googleusercontent.com/wHZQWSJqIfRw4n0ttQ0LKjSYeJKLTvyzKDTIW0oXkFrbVInc2PBIFt541DYyEAbGaDfN-R37QJ_3OfYOHioDJebnduauzbbRpXRbgo5oZH-g=s1352)

*Think of how a medium layout should change to a compact or expanded layout*

> 图像说明：Email app with 2 panes at a medium breakpoint.

### Reachability

For horizontal tablets and unfolded foldables, the top 25% of the screen is likely out of reach, unless the grip is adjusted. To accommodate device and hand sizes, limit the amount of interactions that are placed in the upper 25% of the screen.

![The hard-to-reach top quarter of a medium breakpoint in landscape mode.](https://lh3.googleusercontent.com/A0RH1Zl6LUUmR9qkhD2of6Gu0ccM62jrocS2eXyXEpqtC_A9BAoSscjPmHoD-JIgtHrD5_ERfJNR_sHW1A-goTugkcIYoRAHq4vTHK0NU-I=s2704)

*Limit interactions in the upper quarter of a screen, as they can be hard to reach*

> 图像说明：The hard-to-reach top quarter of a medium breakpoint in landscape mode.

Avoid placing essential interactive elements too close to the bottom edge of the screen. Some users, particularly those with larger hands, might struggle to reach this area.

Specify interactions in a layout with these ergonomic regions in mind:

1. Users can reach this area by extending their fingers, which makes it inconvenient
2. Users can reach this area comfortably
3. Reaching this area is challenging when holding the device

![The 3 ergonomic regions of a medium breakpoint.](https://lh3.googleusercontent.com/GsKezZr2_2kx4tu1KIU-tebFHIycWtTrW3NU2cP8CBy_wdo5a_UtzC47ZNUm4o65Hodj4J8gHtND-M1RAhjiKyz5RtiDUg2zHdpm0Sp_wUce=s2704)

*Medium breakpoint ergonomic regions: Inconvenient Comfortable Challenging*

> 图像说明：The 3 ergonomic regions of a medium breakpoint.

## Expanded

<!-- canonical tab URL: https://m3.material.io/foundations/layout/breakpoints/expanded -->

Layouts for expanded breakpoints are for **screen widths from 840dp to 1199dp.**

![Supporting pane layout of a video app. The large, primary pane has the video, title, and actions. The secondary pane has queued videos.](https://lh3.googleusercontent.com/CqeRyVQBXYSdMkDvib6YS7G2sc4M-B7kTwfgYWWnicoWP8VfXx3Uf2vihQowofkMt2dxd_nFw6OTWZK1jJtszsH7hYwPiMb-m3zhTDVle7isTI7wIMu4-TEfdA=s0)

*Two-pane layouts are often best for expanded breakpoints*

> 图像说明：Supporting pane layout of a video app. The large, primary pane has the video, title, and actions. The secondary pane has queued videos.

## Navigation

Place navigation components close to edges of the window where they’re easier to reach. Use a navigation rail, either collapsed or expanded.

The navigation rail can be hidden in secondary destinations as long as the primary destination can still be accessed using a back button.

For sorting, filtering, or secondary navigation, use tabs or other components directly in the pane.

![The navigation area is a vertical bar at the left of the screen. To its right, the body pane fills the rest of the window.](https://lh3.googleusercontent.com/bfj_2tuXSec1ah1VeQHnvJswa6Y55cqkYdbjIiqDFsKUztBVF7iD8HvCsx_7u4J5Ylk0aSTV4JDQ6ylILnvBoWxasKj5hv1goRzfB4Pmkjtz=s2704)

*Navigation area Single pane*

> 图像说明：The navigation area is a vertical bar at the left of the screen. To its right, the body pane fills the rest of the window.

## Panes

Use a single-pane or two-pane layout.

A two-pane layout is often best for expanded breakpoints. However, a single-pane layout can work when displaying visually- or information-dense content, such as videos.

![A single pane covers most of the expanded screen except for the navigation area and margins.](https://lh3.googleusercontent.com/UhJ-2SynFF7RhDDzVvgk5D3SXLvS-ibXAv2dIc4oWjA0val3lRX2uzsBqWYD3UWkqcjyTtOR4cbmheJ65maEMeslx7FyXjh6ZBA3d8tsXB0=s2704)

*At an expanded breakpoint, reserve single-pane layouts for information-dense content*

> 图像说明：A single pane covers most of the expanded screen except for the navigation area and margins.

When using a [fixed-and-flexible](https://carbon.corp.google.com/m3/pages/scaffold/panes#92371c3b-587d-4c6f-8105-05b69dcec81a) layout, the fixed pane should have a width of 360dp by default.

[▶ 观看视频：In a fixed-and-flexible layout, the fixed pane is 360dp by default](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmxngqmjk-GM3%20-%20Applaying%20Layout%20-%20Undestanding%20Part%2010%20-%20v02%20(1).mp4?alt=media)

> 图像说明：A 2-pane layout at an expanded breakpoint. The fixed pane starts at 360dp, then expands to a single-pane layout.

A [split-pane layout](/m3/pages/scaffold/panes#dc7982b7-754c-410a-9e88-18a54557c87b) uses two flexible panes and visually centers the spacer by default.

[▶ 观看视频：The navigation and first pane are 50% of the window width to keep the spacer visually centered](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmxngtcqo-ly7433ph-GM3-Styles-Foundations-Layout-ApplyingLayout-2-v01%20(1).mp4?alt=media)

> 图像说明：A nav rail and a pane fill 50% of the window. A second pane fills the remaining 50%.

## Spacing

Expanded layouts have a leading and trailing margin of 24dp.

The spacer between panes is 24dp.

![2 pane layout with 24dp margins and 24dp space between panes.](https://lh3.googleusercontent.com/-yxyH5bNLuqMsgWnBYPuC_crQmhsWxoS9DhHihm436A1G0e1xq3L7gIyfJPYALQZbu0oQig4Sq0rXCaqc3hhG6pF2GlleOKNjOKB6rGFJbc=s1352)

*Use 24dp for margins and spacer in an expanded layout*

> 图像说明：2 pane layout with 24dp margins and 24dp space between panes.

## Special considerations

An expanded layout will need to transition dynamically to a compact or medium layout when:

- A foldable device is folded
- A tablet is rotated from landscape to portrait
- The app goes from full-screen to split-screen
- Multi-window mode is initiated
- A free-form window is resized

[▶ 观看视频：Consider how an expanded layout should change at medium and compact breakpoints](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmxngwyz6-GM3_Applaying%20Layout_Expanded_07_IA_v01%20(2).mp4?alt=media)

> 图像说明：Email app moves from 2-pane expanded layout to medium to 1-pane small layout.

## Large & extra-large

<!-- canonical tab URL: https://m3.material.io/foundations/layout/breakpoints/large-extra-large -->

These breakpoints are most useful for creating web experiences tailored to laptop and desktop devices. Some products may not need large and extra-large breakpoints. Consider your platform’s conventions and users when making decisions on which breakpoints to design for.

- Layouts for large breakpoints are for screen widths **from 1200dp to 1599dp**
- Layouts for extra-large breakpoints are for screen widths of **1600dp and larger**

![Large window with a video app in 2 pane layout.](https://lh3.googleusercontent.com/TmFJUzWRzD246hCls-F8IJfjK02BRH2UeYvu7cF5PLSTRcu869D0ChbOVs2_qGga5c4-x_b9iuqMBHWNq7Y18g7WgA8lPKe9Qg59fRgwQIQ32g=s0)

*A two-pane layout is recommended for large and extra-large breakpoints*

> 图像说明：Large window with a video app in 2 pane layout.

## Navigation

Use a navigation rail, either collapsed or expanded, depending on the amount of content.

For sorting, filtering, or secondary navigation, use tabs or other components directly in the pane.

![Large web browser with a small navigation area on the leading edge with 1 pane filling the rest of the window.](https://lh3.googleusercontent.com/0zYNwIvQb_034T9Aaps6HyTDtfhZlyMPZ7Mqp6u29BqbgSOdaQONbM4gmx_LFNk8Unutc3TYUSfQ-Wo_azIYHT29MJe-zOdRBIuvKTpmHR1R=s2704)

*Collapsed navigation area Single-pane layout*

> 图像说明：Large web browser with a small navigation area on the leading edge with 1 pane filling the rest of the window.

An expanded navigation rail is best suited for extra-large windows, where there's still plenty of room for content. Consider collapsing the navigation rail when space is needed, or when on pages deeper in the page hierarchy.

![Extra-large web browser with an expanded navigation area and 1 pane filling the rest of the window.](https://lh3.googleusercontent.com/E0CZjq_KGkeOGr0Zc-rjdAPv6ZYU7U_xQEXi4HVdNJ11pPCM6F3HoIe9poZH1ddUVd3zq4EuhYzdPn2y4p6c_ZUOGVzoqCRnrHU_J1wBrd5iqw=s0)

*Expanded navigation area Single-pane layout*

> 图像说明：Extra-large web browser with an expanded navigation area and 1 pane filling the rest of the window.

## Panes

A two-pane layout is often best for large and extra-large breakpoints.

However, a single-pane layout can work when displaying visually- or information-dense content, such as videos.

![The single pane covers most of a large screen except for the navigation area and margins.](https://lh3.googleusercontent.com/ZdY2LGg_kd4nwi-3ZCh_YTxGQ_w1XWVP-jrclCn0kQzLZFNZMFGFzFUKiwVq4KCc0CDhDEogrLaPR9R34FcIxfBFFpD9YrkXRJBnqMHvmTCCmw=s2704)

*Only use a single-pane layout for dense content or media*

> 图像说明：The single pane covers most of a large screen except for the navigation area and margins.

When using a [fixed-and-flexible](/m3/pages/scaffold/panes#92371c3b-587d-4c6f-8105-05b69dcec81a) layout, the fixed pane should have a width of 412dp by default.

![A 2-pane layout with 1 pane fixed at 412dp.](https://lh3.googleusercontent.com/ZivafV6XcEmGiFgbiOyJr_HJOTZHqc7YTVNAZMqM6rTgGMnqDaLDJNFkfuu1q4e36Y2YLTPcl-zR0scq_hrcZUjPYM9R3xLhrwdXJLeo9SN5=s2704)

*Fixed panes should be 412dp in large and extra-large layouts*

> 图像说明：A 2-pane layout with 1 pane fixed at 412dp.

When using a [split-pane layout](/m3/pages/scaffold/panes#dc7982b7-754c-410a-9e88-18a54557c87b), the spacer should be visually centered by default, even when using an expanded navigation rail.

![An expanded nav rail and the first pane take up 50% of the window, and the second pane takes up 50%.](https://lh3.googleusercontent.com/No6sZqq2Y2899Ff0VedKKUmUKxHUQLBgXg1qHnijapi_N8CueOeXAQuVXsXRZVWzjCHqO4GNaBcWmwzOz-XWCZO7LldbZ0OXxAwaE4jb0Q_1=s2704)

*In split-pane layouts, navigation components shrink the leading pane, so the spacer remains centered*

> 图像说明：An expanded nav rail and the first pane take up 50% of the window, and the second pane takes up 50%.

## Additional panes

The extra-large breakpoint supports using a standard side sheet as a third pane. When the side sheet is present, the navigation rail can remain visible, collapse, or hide completely. Don't use more than three panes.

Note: Fixed panes in this window size are recommended to be 412dp, but side sheets have a default maximum width of 400dp.

![Extra-large window with 2 panes and a side sheet acting as a third pane.](https://lh3.googleusercontent.com/IzetHp-HoEFb4JOAWkKfcYbp1Q5KWw53RwbU27hlv8SEZRFlt5JEW4Dh7ARCVqGOvDb-K2DKFEo8cxKqQM1XjPShLcU8aT8OS5mYXwJIkwce=s0)

*Standard side sheet (third pane)*

> 图像说明：Extra-large window with 2 panes and a side sheet acting as a third pane.

## Spacing

Large and extra-large layouts have a leading and trailing margin of 24dp.

The spacer between panes is 24dp.

![2 pane layout with 24dp margins and 24dp space between panes.](https://lh3.googleusercontent.com/YLxKAsakuDNk8x9MF_88xROmHRU93dKPPfRjJTh16Z8gYv-HO-cZRhJT2L5TvcgMjlaYGXehuFP_nlnmMw6rzaeUow0bEHsbJGXpbe2g2aIx=s1352)

*Use 24dp for margins and spacers in large and extra-large layouts*

> 图像说明：2 pane layout with 24dp margins and 24dp space between panes.

## Special considerations

Large and extra-large layouts will need to transition dynamically to a smaller layout when:

- The app goes from full-screen to split-screen
- Multi-window mode is initiated
- A free-form window is resized

Pay attention to typographic elements such as line length to ensure readability on large and extra-large layouts.

![An email app with 2 panes in a large layout.](https://lh3.googleusercontent.com/8d17w9DWgaeqVYQ5PjoBucDVAXExAww1r3UnV8bsZhhM5L_xs9sc2NMRyGBgYLzXeies7qtVGNH-PwCipokbGELoVd2uJ5F7u_pVMb8FypKYLQ=s2704)

*Consider how a large layout should change at smaller breakpoints*

> 图像说明：An email app with 2 panes in a large layout.
