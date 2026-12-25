# Bottom sheets

> 来源：https://m3.material.io/components/bottom-sheets ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-12-03T19:30:55.621Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/bottom-sheets/overview -->

- Use bottom sheets at compact and medium breakpoints
- Two variants: standard and modal
- Content should be secondary, and not the product’s main content
- Bottom sheets can be dismissed in order to interact with the main content

![Side by side view of standard and modal bottom sheets.](https://lh3.googleusercontent.com/UZbwobXXxqPGNz-3999COCXFRXveiS2RaxPIC5QZ5q4fxRBefNQewkkSYXwJ_Ws9AVKFgrYiGpSEW7w2hbaoVhcvrLhBNl8xmrD8TJBbypMb=s2048)

*Standard bottom sheet Modal bottom sheet*

> 图像说明：Side by side view of standard and modal bottom sheets.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Android / MDC | Android Views (MDC-Android) | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/BottomSheet.md) |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |
| LIT_IMPLEMENTATION | Web | Unavailable | — |
| Flutter | Flutter | Available | [打开](https://api.flutter.dev/flutter/material/BottomSheet-class.html) |
| Jetpack Compose | Jetpack Compose | Available | [打开](https://developer.android.com/develop/ui/compose/components/bottom-sheets) |

## Differences from M2

- Color: New color mappings and compatibility with dynamic color
- Shape: Bottom sheets have a 28dp top corner radius
- Layout: New max-width of 640dp and an optional drag handle with an accessible 48dp hit target

![M3 bottom sheet on mobile.](https://lh3.googleusercontent.com/ZPPreUHGqDlsHN5oadHb02oNEIld7bhD_S008ik5Rc4nP6bv-jAbIHNyKhzNlU2QWxzHOTAuJ7_PRcIzq2nHj6FEJi5P0Fllhs0MlAzSBlY8=s1352)

*M3 bottom sheet*

> 图像说明：M3 bottom sheet on mobile.

## Specs

<!-- canonical tab URL: https://m3.material.io/components/bottom-sheets/specs -->

## Anatomy

Modal bottom sheets are above a scrim while standard bottom sheets don't have a scrim. Besides this, both variants of bottom sheets have the same specs.

![Diagram of a bottom sheet’s container, drag handle, scrim.](https://lh3.googleusercontent.com/wvjshcoOqUnTi0mf7yh_G0wkOr1viXLt53VITa6RHBXI93Att_4pTDADBpL024OdCjoakJj4CCWUkPU-7uAW_VnkLwNnQ3HG69RvTQ7xjBlo3g=s2048)

*Container Drag handle (optional) Scrim (modal only)*

> 图像说明：Diagram of a bottom sheet’s container, drag handle, scrim.

## Tokens & specs

Browse the component elements, attributes, tokens, and their values. [Learn more about design tokens](/m3/pages/design-tokens/overview)

_Interactive component token table (component tokens) archived as `raw/source/dsdb/TOKEN_TABLE.75e530a1014802b3.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview)

![2 diagrams featuring bottom sheet elements in light and dark modes.](https://lh3.googleusercontent.com/L_7TMLVOgh2g9qLewN_REbVkCULSMduaxS9Hw4nKVrEp4ZwZVxRmwGAYdiSpQMUCvSuS-AFnQJ1Xu6qZUgLG_E0PYOa_j5FWYHQX0WMP2RI=s2048)

*Bottom sheet color roles used for both light and dark themes: Scrim* On surface variant Surface container low *On Android platforms, the scrim color and opacity is automatically handled by the system UI.*

> 图像说明：2 diagrams featuring bottom sheet elements in light and dark modes.

## Measurements

Bottom sheets span the full window width up to 640dp. When the window width exceeds 640dp, bottom sheets adjust to have a top margin of 56dp and side margins of 56dp.

![Bottom sheet on larger device with 56dp top and 56dp side margins.](https://lh3.googleusercontent.com/arux1T1Hvjjt1COXRg4Yq4Ig7kr9X3pxOji_mGF_AjtcouzZFLyIXnU7T2cxP3n_cH9GeLJrYAcDyGODeAvTpt-4MxC1hvoKXHukVi14oKXW=s2048)

*Bottom sheet padding and size measurements*

> 图像说明：Bottom sheet on larger device with 56dp top and 56dp side margins.

| Attribute | Value |
| --- | --- |
| Drag handle alignment (horizontal) | Center |
| Drag handle padding top/bottom | 16dp |
| Top margin | 72dp |
| Top margin (window width > 640dp) | 56dp |
| Start/end margin (window width > 640dp) | 56dp |
| Width | Full width, up to max-width 640dp |
| Height | Variable |

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/bottom-sheets/guidelines -->

![2 variants of bottom sheets.](https://lh3.googleusercontent.com/eQo_07EA5ctTdAGX_-zgs2Oq0wBhqG0ATiRe4zAqcZce7PjZzi98ESiv9BOD7W--Pw4cgEnbd6JazQgi__fKTyCLOBbc7daSa6yWkL0K-jXP=s2048)

*Standard bottom sheets Modal bottom sheets*

> 图像说明：2 variants of bottom sheets.

## Usage

Bottom sheets display supplementary content and actions on a mobile screen.

![Photo sharing bottom sheet with contact list, app icons, and action buttons.](https://lh3.googleusercontent.com/954EgQfxBEUJb8NMf43S-fY0dnRQj0CqKig_VLlA8w1n57-qLw5o8444MwDclDcZZlsiTo_mJSfuB5lpO5AAtBXhfRZCrJoOZm7ew3uOA-M=s1352)

*Bottom sheet containing contacts and applications*

> 图像说明：Photo sharing bottom sheet with contact list, app icons, and action buttons.

Bottom sheets are a versatile component that can contain a wide variety of information and layouts, including menu items (in list or grid layouts), actions, and supplemental content.

![Bottom sheet displaying 3 menu options.](https://lh3.googleusercontent.com/0Mg_trQWdNzif6ydXBD0GXJUkuazp4plTBxU6f2jZqebkd5tpgpqnIPvW8e1AOEli08nRXcY8yVArO9WjlrOBWtourN7gp2QNiHoaQNmTXAx=s1352)

*Bottom sheet with menu items in a list*

> 图像说明：Bottom sheet displaying 3 menu options.

## Anatomy

A container is the only required element of a bottom sheet. Bottom sheet layouts can vary widely to support the kinds of content they contain.

![3 elements of a bottom sheet.](https://lh3.googleusercontent.com/hQfkjUIizyGYmQCapC3gO3E82IxwxB6G0zQXwfeDajczACRk-cD7ZjiGIbXReL9Z6VIEFVg_qz6tdNMghJUYE1fyL6Bq9yrxwFN6n3OOu41PRg=s2048)

*Container Drag handle (optional) Scrim (modal only)*

> 图像说明：3 elements of a bottom sheet.

### Container

Bottom sheet containers hold all bottom sheet elements. Their size is determined by the space those elements occupy.

The container is the only required element of a bottom sheet. All other elements are optional.

![Empty bottom sheet container.](https://lh3.googleusercontent.com/38A8IVJ8rLiWlWDc5cIaAudbooleUywgKyvfw1AlFdcJ6-NGyIYArvqLF29BAV6ikTLs80KSAiVoiK3GOarZ1vOX8nVZIjcGNymFOdWZWvA9Rg=s1352)

*Bottom sheets are flexible containers that adapt to their content and available space*

> 图像说明：Empty bottom sheet container.

### List items (optional)

Lists are a continuous group of text or images. List items can include label text, icons, and text buttons, among other elements.

![A bottom sheet displaying a list of actions for a song.](https://lh3.googleusercontent.com/nzAXzyd5RxQzYFtjYgUnbQsA_2wI0hx-1L6Lu357njXlE7hS-kp_MUHkSqt_eDUV8JOjgOQY8N296fQL5e65njhJ85LR7JFeXt8csYutVWw=s1352)

*Bottom sheet containing a list with icons*

> 图像说明：A bottom sheet displaying a list of actions for a song.

### Dividers (optional)

Dividers can be used to separate related content in bottom sheets.

![Bottom sheet with image action buttons and contact list separated by an inset divider.](https://lh3.googleusercontent.com/q6YNYUbnue23P_H9ZaT9xBQXFF-HN5tp-AkEyh2tYrUGPXpR87sEwDU_ewtSW_BZhfEtUAr3nDDs_5mTSdk9U_-z3jao-6fokgXYGGk9qzll=s1352)

*Bottom sheet with a divider separating kinds of actions*

> 图像说明：Bottom sheet with image action buttons and contact list separated by an inset divider.

### Media (optional)

**Thumbnail**
Bottom sheets can include thumbnails for an avatar or logo.

**Image**
Bottom sheets can include photos, illustrations, and other graphics, such as weather icons.

**Video**
Bottom sheets can include video.

![A bottom sheet displaying various media formats, including thumbnails and images.](https://lh3.googleusercontent.com/9b3eKiuJbKo3JtNXDPPlpgIjYDXhucf_MfqDaq5LDH1r8PB0iWw99VTfTJBTjfSM2cSDEA4LknU56vgH5BR-8EuWjb5ZG-7dHZvyYbPPlir_=s1352)

*Bottom sheets can contain thumbnails, images, and video*

> 图像说明：A bottom sheet displaying various media formats, including thumbnails and images.

## Standard bottom sheets

Standard bottom sheets co-exist with the screen’s main UI region and allow for simultaneously viewing and interacting with both regions, especially when the main UI region is frequently scrolled or panned.

Use a standard bottom sheet to display content that complements the screen’s primary content, such as an audio player in a music app.

![Bottom sheet with music player controls visible while browsing albums.](https://lh3.googleusercontent.com/WgHJXnDrS7bU-vsZ6y4Rd9UESN87SkEz-wBUlT8-as7oZITXrd-Oe1Ifq0dM4GhFYJqH9_ErzR_c8VT4fZLRO5Z4S98C2CCWvsQNiqEN_1g8=s1352)

*The music player in this standard bottom sheet allows people to control their music while browsing albums*

> 图像说明：Bottom sheet with music player controls visible while browsing albums.

At full-screen height, standard bottom sheets contain a collapse icon in an app bar to return to their initial position.

Standard bottom sheets can contain supplementary content that continues below the screen, such as location information over a map.

[▶ 观看视频：A bottom sheet can have preset positions from full-screen height to preview](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmx7uvceh-GM3%20-%20Botton%20sheet%20-%20Guidelines%2010-%20v01.mp4?alt=media)

> 图像说明：A standard bottom sheet over a map covers the full screen. The collapsible icon on the sheet is used to scroll it down.

## Modal bottom sheets

Like dialogs, modal bottom sheets appear in front of app content, disabling all other app functionality when they appear, and remaining on screen until confirmed, dismissed, or a required action has been taken.

![A modal sheet with filter options to categorize files in the app.](https://lh3.googleusercontent.com/KK5GWi0QqqxCvnIXRdGXwhayoqNGl_09i2Lb1b9DPLKoWCStZaEdYUus53oEX3_eM2i5ESuijH07WRyCuznE7bEKnElebl4bkXU2XSgc_xc=s1352)

*A modal bottom sheet must be interacted with or dismissed. Its blocking behavior makes it suitable for a menu, such as in this files app, to help people focus on their available choices.*

> 图像说明：A modal sheet with filter options to categorize files in the app.

Use a modal bottom sheet as an alternative to inline menus or simple dialogs on mobile, especially when offering a long list of action items, or when items require longer descriptions and icons.

Modal bottom sheets are used in mobile apps only.

![A modal bottom sheet displayed as an alternative to a traditional menu, presenting a list of actions.](https://lh3.googleusercontent.com/u1ArF8Jvp_BQ9-VmkmlIq9qrfmFoWCEMdDI-rfWZYD27yAc6Y24LQUVVW2jfuHhDsyN_F_6L0Dit-5gSanFk336P5KIFgSgHxBrr2Mnwa7k=s1352)

*Modal bottom sheets can be used instead of menus to present additional actions*

> 图像说明：A modal bottom sheet displayed as an alternative to a traditional menu, presenting a list of actions.

### Visibility

To provide access to its top actions, the initial vertical position of modal bottom sheets is capped at 50% of the screen height.

Modal bottom sheets whose contents exceed 50% of the screen height can then be pulled across the full screen and scrolled internally to access their remaining items.

![A modal bottom sheet covering half of the screen, so both images and actions are accessible.](https://lh3.googleusercontent.com/mPM01YqBc2CiPi_GraKZxtGClX_TXB0_--S03vnGkH8BF3HuSJmP3jR9_fnetrRU8HhgM5G24hXCbX2ewjIn43SBgY1PTvjg3ylTwkRsaxtUIg=s1352)

*The initial vertical position of modal bottom sheets can't exceed 50% of the screen height*

> 图像说明：A modal bottom sheet covering half of the screen, so both images and actions are accessible.

Modal bottom sheets appear when triggered by an action, such as tapping a button or an overflow icon. They can be dismissed by:

- Tapping a menu item or action within the bottom sheet
- Tapping the scrim
- Swiping the sheet down
- Using a close affordance within the bottom sheet’s app bar, if available

Display a close affordance in a full-screen modal bottom sheet.

![A modal bottom sheet disappearing by tapping the scrim.](https://lh3.googleusercontent.com/-LV1rVDjck-LCjyB2GtidFho7Af5sxOu9slhMN8LMMdmdPsql9B6fCIYALEkT3qoQIxy2JVcKREfY15JH8J4VIW6BW1MtBZJqyN0cXfgTJY=s656)

*Tapping the scrim dismisses a modal bottom sheet*

> 图像说明：A modal bottom sheet disappearing by tapping the scrim.

![A modal bottom sheet disappearing by swiping the sheet down.](https://lh3.googleusercontent.com/b5XYkn9r1E0vmjB3wfw3ZvWrv0w-wSMEE3CMiceZ0uUx_8kZ3KLKF-kN-qnX7si8GgfCP__Phae-9ScQRGII7u7RvL5KkSgkRAPC2GNf_uFx=s656)

*A modal bottom sheet can be dismissed by swiping the sheet down*

> 图像说明：A modal bottom sheet disappearing by swiping the sheet down.

## Adaptive design

### Compact breakpoints

At a compact breakpoint, like on mobile devices, bottom sheets extend across the width of a screen and are elevated above the primary content.

![A bottom sheet extended to the width of a mobile screen.](https://lh3.googleusercontent.com/u_G9BCiBIG7a3Bryg5i29_0QQmiWx6c0o7pWp86wl49ZXoewU1_4S3iyedhq0dDuutnK-n9oAWXoPqRFwYYo5pYBa_ruCvHT8c0Oxg0IXpYb=s1352)

*Bottom sheets should extend to the width of the screen on mobile*

> 图像说明：A bottom sheet extended to the width of a mobile screen.

### Medium & expanded breakpoints

For larger screens at medium and expanded breakpoints, bottom sheets have a default max-width to prevent undesired layouts and awkward spacing. However, this can be overridden if needed. For more complex tasks and flows, consider using a non-transient surface such as a floating sheet.

![A bottom sheet extended to its max-width on a large screen device, not spanning the full screen.](https://lh3.googleusercontent.com/5U1m9XXcpLaxHZU3ni5-lxE6odTKQMoI_nSKLU9ZJ8lf-joLxxseRELVKQ3_zKU3pp2rDDiNBTkqTz3dW33KsjYZLoq4I05Kj-NCUoiAhsYH=s1352)

*Bottom sheets on larger screens like tablet have a max width that can be overridden*

> 图像说明：A bottom sheet extended to its max-width on a large screen device, not spanning the full screen.

At expanded breakpoints and larger, like on desktop, a bottom sheet can be swapped for a side sheet that shows similar content.

![A side sheet on desktop.](https://lh3.googleusercontent.com/HRJz2nKjwBVsqDa9SG_arvJ6JduYRAscnIZFCVYLEOW9Ipg63iFGSxYtNjcoTURfj-EaIeJ0OJOlnTb_UrDwfnZvMGgWM9H4atWrU3CcoTsm=s1352)

*Side sheets can contain the same content as bottom sheets and may be more suitable for desktop*

> 图像说明：A side sheet on desktop.

## Behavior

Bottom sheets can offer an expansion option where the sheet is fully raised and toggled between a collapsed and expanded state. This provides a more predictable footprint of the sheet, and can be set by the system or toggled by the user.

![Bottom sheet fully raised, showing photo actions, sharing options, and albums to add the photo to.](https://lh3.googleusercontent.com/5N4M4L2BzRtac5UZT7FuVtpvdLcIFEDQFUOZXg9Qe1fJXM7Q5eUSWRxgfSgjEYhIZmxgeUTLuH7jUEWGgZ9E77h7vogVQ_aUsSro_NH41N4=s1312)

*A bottom sheet for sharing can appear fully raised if needed*

> 图像说明：Bottom sheet fully raised, showing photo actions, sharing options, and albums to add the photo to.

![Collapsed bottom sheet, showing a focused set of options.](https://lh3.googleusercontent.com/DVHM6TdLEyPdcYpyr5vRDceYek1IonU-T1d8Tcq-O-z1AEhBSuaUo5VJBU0M6cw5KtESIKvDxTebLEqkAehAg5ThgirH3vBw4fKnIHiYARY=s1312)

*Alternately, a bottom sheet for sharing can appear collapsed for a more focused set of actions*

> 图像说明：Collapsed bottom sheet, showing a focused set of options.

### Custom positioning

The drag handle can be dragged or selected to change the bottom sheet height. 
Sheets should be able to cycle through preset heights and close completely without dragging. Selecting the drag handle should toggle through preset heights or close the sheet, while selecting the scrim should always close the bottom sheet.
If the bottom sheet has multiple preset heights but can’t use a drag handle, Material requires the inclusion of a single-pointer alternative to change height.

![Bottom sheet with a visible drag handle that can be used to adjust its height.](https://lh3.googleusercontent.com/OQIN2veQ2UJy-tzzn_y758kT-eVU3GBDQeRele_Dqz0nNAD3WNdjwsASwnMPmHP0dHCpsjEGLba5CiSPD38EEr5WkKMyehB5EDYAoZ2NRYo=s656)

*Interacting with the drag handle can quickly move a bottom sheet through preset heights*

> 图像说明：Bottom sheet with a visible drag handle that can be used to adjust its height.

![A bottom sheet automatically resized to fit 1 row of photos.](https://lh3.googleusercontent.com/rkxmoDjJDmJOG7BF4py4XAUBNn7QkCYwbx_2g_USVXLP6M6WPcjPuBuy9OWDU-N-bDu-x89I0TWKZ6UJHAGftOtQsWR9-CJoGRtNbuCMYe6Exg=s656)

*A bottom sheet can automatically resize to another height after interacting with the drag handle*

> 图像说明：A bottom sheet automatically resized to fit 1 row of photos.

### Scrolling

Bottom sheets can be horizontally scrolled, independent of the rest of the screen’s content.

![Bottom sheet that can be scrolled horizontally.](https://lh3.googleusercontent.com/huaw0-B-pd6NhevxdEwleaYik2z-9Ytd_si2BTOr6dFhSWHbs244OjFu7zOg6tRp70u_yQbsGhjnOwvJZikLiR-8mNETEukCIwT-2PzOb1K_4A=s1352)

*Bottom sheets should be scrollable when their content exceeds the initial viewable area*

> 图像说明：Bottom sheet that can be scrolled horizontally.

### Back

On Android, a gesture called [predictive back](https://developer.android.com/develop/ui/compose/system/predictive-back) allows a person to swipe left or right on the bottom sheet.

- Bottom sheet detaches from the left and right edges of the screen to signal it will close
- Previous screen is revealed in a preview

A list of compatible components is available in the [gestures article](/m3/pages/gestures).

[▶ 观看视频：Preview of the result of the gesture, release to commit, fling to commit, and cancel](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmx7vrnow-GM3%20-%20Botton%20sheet%20-%20Guidelines%2026-%20v01.mp4?alt=media)

> 图像说明：A bottom sheet is opened on a mobile photo app, then closed using a predictive back gesture.

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/bottom-sheets/accessibility -->

## Use cases

People should be able to:

- Resize bottom sheets without having to rely on touch gestures

## Interaction & style

### Touch target area

The top 48dp portion of the bottom sheet is interactive when user-initiated resizing is available and the drag handle is present.

![Touch target area of a bottom sheet.](https://lh3.googleusercontent.com/8TDxkkSQO_M7Rj5GxNDpImiB3Vt9XOA9OaKP7fujEdEqemLN4GyvtsAipPSO4mVBpJ8mRAE_5rgPC0CrhyH1RP9x9dwDn847mLM1tIUVqZkS=s1352)

*To ensure touch target accessibility, the top portion of a bottom sheet can be reserved for resize interactions*

> 图像说明：Touch target area of a bottom sheet.

### Initial focus

The optional drag handle can be focused in the tab order and interacted with using non-touch inputs, such as keyboard or switch controls.

![Focus on the drag handle of a bottom sheet.](https://lh3.googleusercontent.com/nfsIqoOGCyJxxkMriaWeYpi19L7R7psT1gw3ggly1F-fsCRVSfWWJ4_jCa7w3J4XEB5Ia9JuJSdC-Hks6TqpWgLYOHslzSFyvakqumLeXY0oAg=s1352)

*Visible focus shown on the drag handle affordance*

> 图像说明：Focus on the drag handle of a bottom sheet.

### Dragging

Include a single-pointer alternative for any action that can be completed by dragging.
Drag handles should cycle the bottom sheet through available heights when selected. If a drag handle can’t be used, add a button to do this action.

![Bottom sheet with focused drag handle at lower preset height.](https://lh3.googleusercontent.com/UQbafGFakcKZX6WBJzKytrpKnsH3ZWuv9Dte-FYuKfVordIwHgFtqc5-n43-TEF6KZ9HAoXcRWHTNDFb7ZLo_3VBb76I7kpbNh2g_XwGqgg=s656)

*Interacting with the drag handle can quickly move a bottom sheet through preset heights*

> 图像说明：Bottom sheet with focused drag handle at lower preset height.

![Bottom sheet with drag handle at higher preset height.](https://lh3.googleusercontent.com/TdKGi-Vv4QYQTLgBBPoIj0Ece4QKWNHzVpumvEpDOn8cH8iun_NXTEHZqhiQn7tAlCOVtOrrPpC4MpAWT7zFokj0tq65Jcw87p8h7drkeY4=s656)

*A bottom sheet can automatically resize to another height after interacting with the drag handle*

> 图像说明：Bottom sheet with drag handle at higher preset height.

## Keyboard navigation

| Keys | Actions |
| --- | --- |
| Tab | Focus lands on drag handle |
| Space or Enter | Toggles between available heights |

## Labeling

Label only the drag handle. The accessibility role for the drag handle is **button**.

![Labeled drag handle with role of button.](https://lh3.googleusercontent.com/bcFJjtfImWkOCnYegGa9YXx_KaoJp856vJELvv7CD8nC3tNgaC2Vk2-Ikou3qBfDkq2z6kxjmWuAXblk9xCY8Aaac2rEDd6rfrt2Z9jO6QO5=s1352)

*Label the drag handle*

> 图像说明：Labeled drag handle with role of button.
