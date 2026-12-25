# Design for desktop

> 来源：https://m3.material.io/foundations/desktop ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

Create desktop experiences with adaptive layouts and multiple inputs

_Updated: 2026-11-16T07:26:16.407Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/foundations/desktop/overview -->

- People can use any Android app in a desktop environment by opening it on a Chromebook or Googlebook, docking a tablet to a folio, or connecting a phone to an external monitor
- Design apps so they’re easy to use on desktop, rather than feeling like a stretched mobile app
- Take advantage of the expanded space and longer viewing distances, and consider denser layouts that show more information at once
- Use adaptive [components](/m3/pages/desktop/components) and [layouts](/m3/pages/layout-overview/adaptive-design) so apps scale smoothly across breakpoints
- Support external devices for efficient navigation across every input type, including mice, trackpads, and physical keyboards

## Availability & resources

| Type | Resource | Status |
| --- | --- | --- |
| Design | M3 Design Kit (Figma) | Available |
| Design | Android design guidelines | Available |
| | Material layout guidelines | Available |
| Implementation | Android large screen dev docs | Available |
| Implementation | Jetpack Compose | Available |
| | Android media query API | Available |

## Design principles

### Adaptive from the start

Adapting an app to the desktop experience shouldn’t be an afterthought. Design an app's layout and information hierarchy in a flexible and modular way, so it can seamlessly adapt from mobile to a larger screen.

[More on adaptive design](/m3/pages/layout-overview/adaptive-design)

![4 devices: tablet, mobile, laptop, and desktop.](https://lh3.googleusercontent.com/Ild-ZwElJMsriMiXuJpJgg6oTu3d765BIQrEUyWlnzOm_YA_3IyVHaPXDbXyuN68oS8B9od4TmQEshiJKfRtc9Hd9q09fuQxxcKrrLcT2Unx=s2048)

*Design layouts to adapt seamlessly from mobile to expanded windows*

> 图像说明：4 devices: tablet, mobile, laptop, and desktop.

### More screen, more done

Use the expanded window to show more information in a denser layout. Don’t simply scale elements to fill empty space.
[More on desktop layouts](/m3/pages/desktop/layout)

![Desktop document editor showing full-page text beside an open comments side panel in a single expanded window.](https://lh3.googleusercontent.com/tWrMtoftbt2y3w-2kGNlfaR4HCLyKgPjmh2pHDOxJ7LQc_9WpbWj6ws6Z-oFIl_A4ymIBlSP_QAF4ZpWD--bs8S1zfgdl8vJPPyYHH0KQKTw=s1352)

*On desktop, use dense layouts to take advantage of the large screen*

> 图像说明：Desktop document editor showing full-page text beside an open comments side panel in a single expanded window.

### Refine the motion

Desktop transitions can be faster with small elements and short distances because the screen is unobstructed. When moving large elements across long distances, slow down or simplify transitions to prevent visual overwhelm.

[▶ 观看视频：Motion duration should adjust based on distance and element size](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmvjpxskt-GM3%20-%20Desktop%20-%20Overview%20-%20Refine%20motion%20-%20IA%20-%20v06.mp4?alt=media)

> 图像说明：In mobile and desktop email views, a navigation rail collapses and expands at different speeds.

### Multitasking at the core

People expect to work on more than one thing at a time on desktop. While the multi-window OS supports working across apps, allow people to multitask within an app too.

![Overlapping desktop windows showing a multi-pane email app and a video playing in the left corner.](https://lh3.googleusercontent.com/UhLPK-UCAaEiWSyJP0pKm9PzmzNWqCUCYK9HqqmltYN4Qmm-ssrQiSCiE2uzNafAq4L7UB01tP_X2ymT28_fAUwvKRcYhfarJkONoHZLrXc=s0)

*In-app panels and multi-window views support concurrent workflows*

> 图像说明：Overlapping desktop windows showing a multi-pane email app and a video playing in the left corner.

### Balance efficiency with simplicity

While mobile design focuses on simplicity, people expect to accomplish more in fewer steps on desktop.

Balance shorter task flows with clear layouts to avoid overwhelming people with information.

![Desktop photo app with a collapsed navigation rail, organized multi-column image grid in the primary pane, and item details in a supporting pane.](https://lh3.googleusercontent.com/3qFg9kFeSuTV_7TINquJLsv3s19PzkTY0io3mSJUT6JpHl_v4AB9tC9CjRzA7eceHLlApAXs3jTG2mbrZV2Q_HbArTM3If9AXx5Bs6yjw_w=s0)

*Desktop workflows should balance density with visual clarity*

> 图像说明：Desktop photo app with a collapsed navigation rail, organized multi-column image grid in the primary pane, and item details in a supporting pane.

### All input types are equally important

People frequently switch between touch, pointer, and physical keyboard inputs while on desktop. Support pointer and keyboard interactions to ensure efficient navigation across every input type.
[More on desktop interactions](/m3/pages/desktop/interaction)

![3 inputs: hands using touch on a screen, typing on a physical keyboard, and controlling a mouse.](https://lh3.googleusercontent.com/sk8xV6K5dz92mEjb8DJNwBO0I0Bkeu4QyXYQERkUDonG6LlXQqTYXxXUVfziuZYyYnGtzryTF2h5zFMDUbdhZU4QIId-pOFkhLGOQP2xjR8H=s2048)

*Support all input types, including touch, keyboard, and pointer*

> 图像说明：3 inputs: hands using touch on a screen, typing on a physical keyboard, and controlling a mouse.

## Layout

<!-- canonical tab URL: https://m3.material.io/foundations/desktop/layout -->

## Adaptive desktop layouts

Desktop apps typically open at medium or large breakpoints and can expand to extra-large. The quality bar is higher because of the larger window sizes and people’s expectation for greater information density. Make sure the app makes good use of the expanded space.
Use these guidelines to scale a mobile app to a desktop layout.

### Use adaptive pane layouts

Consider using multi-column or multi-pane layouts for medium, large, and extra-large breakpoints to show more content at once.

If keeping a single pane on desktop, cap and center the content width to avoid looking like a stretched phone UI.

[More on pane layouts](/m3/pages/scaffold/panes)

![A mobile app shown on desktop is capped and centered on the screen.](https://lh3.googleusercontent.com/AzqcKGeH2TkI58MoCLAATfcR9O6Ha8xx7bWsbU7xFUPl9yvoLUvZ_VQkj6SWa9SQWRbIXytU6f0030LTQvdJd_E9hgsOMYeanBavBwrM0AA=s0)

*Cap and center content in single-pane layouts to avoid stretched views*

> 图像说明：A mobile app shown on desktop is capped and centered on the screen.

### Consider navigation & usability

Start with Material canonical layouts to automatically adapt mobile layouts to fill the available space on desktop. These make app navigation simple and predictable:

- [Feed](/m3/pages/canonical-examples/feed): For long scrolling pages of content
- [List-detail](/m3/pages/canonical-examples/list-detail): For selecting and opening an item, like chat or email
- [Supporting pane](/m3/pages/canonical-examples/supporting-pane): For showing additional tools or supporting information

[More canonical layout examples](/m3/pages/canonical-examples/overview)

![A desktop app has an expanded navigation rail and a supporting pane with a list of “Lessons in this course.”](https://lh3.googleusercontent.com/rLFWDZdE5rS5ijnUTQFT54fLnwLDlvghPkf08A4v2pFywV0Wl3EyLZJWN9jtZiXb8xTbiDyojBu4RnEfUH9pHbPatZ4COdufH_IjxbAZU_hV=s0)

*Add columns or panes to support faster navigation and richer workflows*

> 图像说明：A desktop app has an expanded navigation rail and a supporting pane with a list of “Lessons in this course.”

### Adapt components

Material components can adapt their layout across breakpoints to optimize space and support mouse and keyboard inputs.

For example, at medium and larger breakpoints, changing the navigation bar to a navigation rail gives more vertical space to the content.

[More on adapting components for desktop](/m3/pages/desktop/components)

![A clock timer mobile UI has a navigation bar which switches to a navigation rail on a tablet.](https://lh3.googleusercontent.com/zJAbP5SHBzVqbjjJgpl-O9N1SmBtxHi0jocG_qRERjMbyFobtbXzF_9kCsryMR9wERrLWjUj3Lxen_MSxrPoIV8ekDz0TusVYifg-QqtzUw=s1352)

*A navigation bar on mobile should adapt to a navigation rail in larger windows*

> 图像说明：A clock timer mobile UI has a navigation bar which switches to a navigation rail on a tablet.

## Components

<!-- canonical tab URL: https://m3.material.io/foundations/desktop/components -->

## Adapt components for desktop experiences

Components like navigation rails, menus, side sheets, dialogs, and carousels are optimized for larger screens and desktop inputs.

### Don’t overstretch components

While full-width buttons and text fields work well on mobile, they can feel imprecise on large screens. On desktop, maintain default component widths and padding, and don’t stretch these components to fill the pane.

### Use navigation rails

If a mobile app uses a navigation bar, switch to a navigation rail at medium breakpoints and above.

At extra-large breakpoints, consider expanding the navigation rail by default to improve label readability.

[▶ 观看视频：Use navigation rails at medium breakpoints and above, and consider expanding them by default at extra-large breakpoints](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmvjtxssk-GM3_Expressive_Nav-Rail_Guidelines_27_IA_V07.mp4?alt=media)

> 图像说明：A collapsed navigation rail in a clock app expands and shows more menu items.

### Replace bottom sheets

On mobile, bottom sheets are easy to reach, and their attachment to the device edge and scrim creates an immersive view.

However, on desktop, bottom sheets often require excessive cursor travel and can obstruct primary content. For an improved desktop experience, consider replacing bottom sheets with:

- Context menus
- Side sheets
- Dialogs

If using a bottom sheet on desktop, it must be detached from the bottom edge of the window.

![Mobile map UI with a bottom sheet anchored to the bottom edge with 6 actions.](https://lh3.googleusercontent.com/NgN7q6f420a0l_HrixsvVNmcQlcQhlU-SwqKgY6wgN3PVkUneirt0jnkn-CnNVqVWgFEkHZbkdhLnSgOSOyh-Ze0vZdd-chICfFRNrXc_2gb=s1352)

*Bottom sheets provide an easy-to-reach view on mobile devices*

> 图像说明：Mobile map UI with a bottom sheet anchored to the bottom edge with 6 actions.

#### Context menus

Use right-click context menus when replacing bottom sheets triggered by press-and-hold or overflow actions on mobile.

![Satellite map on desktop with a context menu with 5 actions next to a pointer cursor.](https://lh3.googleusercontent.com/pqnECkAXmzvHZ2ZufKKa3Z7eDB_3_oz7S2eMUj06jSkdIJoVQ3HbMo2aKNJ64ugR5Qgls6h1RFLOSLxlKJQC_E8N_eM1tQNUG59tCMUZq4mDww=s1352)

*Replace press-and-hold bottom sheets with right-click context menus on desktop*

> 图像说明：Satellite map on desktop with a context menu with 5 actions next to a pointer cursor.

#### Side sheets

Use a side sheet with no scrim to show complex tools or configuration panels on desktop without obstructing the main content.

![Satellite map on desktop with a side sheet with 6 location options.](https://lh3.googleusercontent.com/geZXmCDD12lwDVnfG5oMFVYkHUgqh6Lb4yo5uuWR1E3qsrudO94QouHg4tjK_abNdgNTtYeSPTtb1a2f2MmZqeCCUJVQKlI2553B9866l972=s1352)

*On desktop, use side sheets to display tools or configuration panels alongside the main content*

> 图像说明：Satellite map on desktop with a side sheet with 6 location options.

#### Dialogs

Use a dialog when replacing modal bottom sheets that require a decision, since attention on desktop is focused higher on the screen.

![Satellite map on desktop with a centered dialog displaying pin coordinates and 2 action buttons.](https://lh3.googleusercontent.com/KUqc5wU_z8kB5Lv8aOeCjUA9Zu1LzBV6ehpV96SGH3e4gmmjA3So2dSq0QvqAOh8qXadlR5QeG-tttRwS3cVOsWub9_eeVl7UJTBD26VJ0QD=s1352)

*On desktop, use a dialog to keep important decisions in the person's line of sight*

> 图像说明：Satellite map on desktop with a centered dialog displaying pin coordinates and 2 action buttons.

### Ensure carousels work with desktop inputs

For better cursor and keyboard interaction control, carousels can display direct targets for navigation when hovered.
Only hero carousels have built-in next and previous actions. If adding these buttons to other carousels, they should appear when the carousel is hovered or focused.
Consider adding a **Show all** button near the carousel to give people a persistent way to view all items.

[▶ 观看视频：When hovered, a multi-browse carousel can show next and previous buttons](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmvju3y1g-GM3-%20Desktop%20-%20Components%20-%20Carousel%20-%20IA%20-%20V02.mp4?alt=media)

> 图像说明：Photo carousel on desktop that scrolls horizontally. When a pointer hovers on it, previous and next buttons appear at the leading and trailing edges.

Hero and full-screen carousels can also include pagination dots for quicker navigation.

![Photo carousel on desktop with a hero-centered item and dot pagination showing 5 total items.](https://lh3.googleusercontent.com/3TpmWhgt1huaCPcbx_ICAUcHfV1K8gS7Hh-wr729C_I_xBZBXaKQB-2B1V9b7Ckc7BUI_mYjkOWNGkyK9n80L3y3sj6ze8DgNLWe4vJuNkRX=s1352)

*A hero-centered carousel can show dot pagination*

> 图像说明：Photo carousel on desktop with a hero-centered item and dot pagination showing 5 total items.

#### Scrolling carousels on desktop

People can use a mouse wheel to scroll vertical hero carousels, or hold **Shift** to scroll horizontal carousels. On touchpad, people can scroll using a two-finger swipe. A single-pointer alternative is also required.

## Interaction

<!-- canonical tab URL: https://m3.material.io/foundations/desktop/interaction -->

## Support desktop interactions & inputs

People navigate desktop apps using touch, pointer devices, and physical keyboards. To make sure interactions like drag and drop, zoom, and refresh work across inputs:

- Provide single-click controls
- Support keyboard shortcuts
- Show clear hover and focus states

## Drag & drop

Drag and drop allows people to quickly move or copy files, text, cards, list items, or input chips.

### Provide clear visual feedback

Use Material states to give clear feedback throughout a drag-and-drop interaction:

- When dragging starts, apply the dragged state and elevation to create depth and focus
- Make the dragged item translucent so drop targets are visible beneath it
- Highlight valid drop targets with a border or insertion point when an item hovers above them

All drag-and-drop actions should include a single-click alternative, like a + icon button that opens a menu to upload an image without dragging.

![Laptop with photo and chat apps open. A hand cursor drags a semi-transparent photo tile into the chat attachment field.](https://lh3.googleusercontent.com/F5H53i27U9vhmeSyzfRH1Ik5p5b0-qELzUZhTljdPHWMF9cW8eRZ9DQQNyxyCizhQVeiOrE--QyuZesQ_xOKF8VPzZJjvIKx2LX1Cuvv5lU=s2900)

*Represent dragged items with translucent images to keep drop targets visible*

> 图像说明：Laptop with photo and chat apps open. A hand cursor drags a semi-transparent photo tile into the chat attachment field.

### Show clear error states

Display a prohibitive cursor symbol when hovering over invalid drop targets.

If an item is dropped where the action can't be completed, it should return to its original location or visually dissolve.

![A cursor with a red blocked badge drags a photo tile over a read-only pane in a desktop photo app.](https://lh3.googleusercontent.com/RMsB689LeAZUSiGbriHOX6qmGQB4kHyCAK5-MvhD1rljteGPBmj2cBU09KlneOX7Ratb6W4RWm0io199XxddXpTfnVHMzxojEHZThfpsd166dQ=s1390)

*Display a prohibitive cursor symbol over invalid drop targets*

> 图像说明：A cursor with a red blocked badge drags a photo tile over a read-only pane in a desktop photo app.

### Make pointer dragging instant

Pointer dragging should be instantaneous, unlike touch interactions that often require a long press.

[▶ 观看视频：Pointer drag interactions should be performed instantly](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmvjutkyl-GM3%20-%20Desktop%20-%20Interaction%20-%20Pointer%20efficientcy%20-%20IA%20-v05.mp4?alt=media)

> 图像说明：On a laptop, a clock app time is dragged and dropped instantly into a new location, compared to a long press on mobile.

## Zooming & panning

Support zooming and panning across pointer, keyboard, and touch inputs so people can efficiently navigate large-scale content.

### Provide multiple ways to zoom

On desktop, people should be able to zoom with keyboard shortcuts, scroll actions, and touch gestures:

- Zoom-first content: Scroll to zoom in and out on a map
- Pan-first content: Hold **Control** or **Cmd** while scrolling a canvas
- Single-pointer control: Include dedicated + and - icon buttons
- Touchpads: Support a two-finger pinch-to-zoom gesture

![Satellite map window with a location card, and trailing zoom + and - icon buttons.](https://lh3.googleusercontent.com/IZr8VICjNWkAf6GRfw91kScXlClu0OhhivIz1seAimw0rMuXKHbwHTFB4nxYaFI5Dj1szKh7kRgqM_Pp9WawOtIPksleU6XnT1qU_npgIdny=s2900)

*Include dedicated + and - buttons as an accessible single-pointer zoom alternative*

> 图像说明：Satellite map window with a location card, and trailing zoom + and - icon buttons.

### Adapt panning interactions

For zoom-first content, people should be able to pan by clicking and dragging with a mouse or touchpad once zoomed in.

For pan-first content, people should be able to pan by:

- Scrolling vertically, or holding **Shift** and scrolling horizontally
- Swiping with two fingers on a touchpad

[▶ 观看视频：People should be able to swipe, scroll, or click and drag to pan zoomed-in content](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmvjv5650-GM3%20-%20Desktop%20-%20Interaction%20-%20Panning%20-%20IA%20-v02.mp4?alt=media)

> 图像说明：Satellite map window showing a pointer over alpine terrain. The map is zoomed in then pans.

## Secondary actions

To save screen space and reduce visual complexity on desktop, consider hiding secondary actions and revealing them only when necessary.

### Use context menus

A context menu helps people maintain focus in the main window during element-specific tasks, like copy and paste.

Context menus should open with a secondary click, a long press, or an overflow icon button.

![Satellite map window showing a floating menu of 6 actions beside the pointer and a trailing location card.](https://lh3.googleusercontent.com/9Va14KxiKoT1fn2fKFhZCS3UlWJa4Vo4Fm2qA1eIfMIWwaVnlgxosbn3-TFTZNTMWOUaDrYllwwKNv3EByAwvODOw5zECNs-TVZmFo4yesc=s2900)

*Context menus open with a secondary click, a long press, or an overflow icon*

> 图像说明：Satellite map window showing a floating menu of 6 actions beside the pointer and a trailing location card.

### Reveal actions on hover

Secondary actions can also appear when a cursor or stylus hovers over an area.

Don’t use hover as the only way to access these actions.

![On a satellite map, a hand cursor hovers over Tremorgio Lake to reveal a location card with a "Save to atlas" button.](https://lh3.googleusercontent.com/fnzqTI5aBuZkGJt8CCTm17lTEqofFT_rLihTGhduQ52JoxeIBK37lqNMfaRS_WuTe4SEDxTk7bvEF1PORPi5jmaKlTgLdWMgu4J03UhHK_Av=s2900)

*Secondary actions can appear on hover*

> 图像说明：On a satellite map, a hand cursor hovers over Tremorgio Lake to reveal a location card with a "Save to atlas" button.

## Making multiple selections

Multi-select helps people complete bulk actions.

On desktop, people can use the following pointer and keyboard interactions to select multiple items:

- Select one-by-one: **Control** + click. or **Cmd** + click (Mac)
- Select a range: **Shift** + click
- Select a group: Click + drag
- Select all: **Control** + A, or **Cmd** + A (Mac)

![Desktop journal app with 3 items selected.](https://lh3.googleusercontent.com/TOAAgucXVp7iD4RQJC_Sc_Q8Vzs4ZSQsudNm0F_mHR5s1EfnBytCqLbMBDVKpltCqTlRuQLcibLXKBJ6Z_LrBc-_hT93jbEkGNtx2PV-eZY5=s2900)

*People can select multiple items using Shift + click*

> 图像说明：Desktop journal app with 3 items selected.

## Refreshing

When designing a refresh action, make sure to consider all input types.

On desktop, people can refresh a page by pressing **Control** + R, or **Cmd** + R on Mac.

Include a dedicated button so people using non-touch pointer devices or assistive technologies can refresh content with a single click.

![Browser window showing a course page with a selected reload icon in the search bar.](https://lh3.googleusercontent.com/JWgERTGrTNqp22FiPAXfwX1jrNlY1r0WKbX2zfYTjmtLIfwtyXVYp8rYcCffeb2bIb3Il-xbTsIzzKxEEaNQTCP1Xjzypn_jH1U2jvzS5-yB=s2900)

*Include a dedicated button for people to refresh content*

> 图像说明：Browser window showing a course page with a selected reload icon in the search bar.
