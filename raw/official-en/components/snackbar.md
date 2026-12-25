# Snackbar

> 来源：https://m3.material.io/components/snackbar ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-11-23T18:36:53.462Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/snackbar/overview -->

- Snackbars shouldn’t interrupt the user’s experience
- Usually appear at the bottom of the UI
- Can disappear on their own or remain on screen until the user takes action

![Diagram of snackbar placement](https://lh3.googleusercontent.com/IK-77x_Q-q32nHmSRXm1vtb_JcOfK-Lk-bZNPKrwhkoBUkR3cZq33YClZ3LllM5hVudkFhXcwnjA16U_QEFbRJtJrXnO6KtuyeBU61EiuQNI=s2048)

> 图像说明：Diagram of snackbar placement

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Android / MDC | Android Views (MDC-Android) | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/Snackbar.md) |
| LIT_IMPLEMENTATION | Web | Unavailable | — |
| Jetpack Compose | Jetpack Compose | Available | [打开](https://developer.android.com/develop/ui/compose/components/snackbar) |
| Flutter | Flutter | Available | [打开](https://api.flutter.dev/flutter/material/SnackBar-class.html) |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |

## Differences from M2

- Color: New color mappings and compatibility with dynamic color
- Behavior: Clarified that snackbars can either appear temporarily (dismissive) or persist until the user takes an action (non-dismissive)

![Example of snackbar on screen bottom](https://lh3.googleusercontent.com/PTQeijd03bR0B8HOTw5347QaMEpMl509EFWDyO848IJjqCjBLVu8CrrJx3UJuJoZLr5UXTjO_WEp0FfLZey4j9V5ko82WGTz8Ng3XPquHy5v=s1352)

*Snackbars have new color mappings*

> 图像说明：Example of snackbar on screen bottom

## Specs

<!-- canonical tab URL: https://m3.material.io/components/snackbar/specs -->

![Diagram of snackbar indicating the four parts of its anatomy](https://lh3.googleusercontent.com/oe-jEgmWKP97u0jsjhWPp2985Zn00p4FweCCB7iQbvx_xh1kkNRctD67TGEeJU_on8ch67ncdBPf84JXcOvaNlSmUXC8ypG3_32cRuGMlhN7=s2048)

*Container Icon (optional close affordance) Action (optional) Supporting text*

> 图像说明：Diagram of snackbar indicating the four parts of its anatomy

## Tokens and specs

Browse the component elements, attributes, tokens, and their values. [Learn more about design tokens](/m3/pages/design-tokens/overview)

_Interactive component token table (component tokens) archived as `raw/source/dsdb/TOKEN_TABLE.346ae12a744b45dd.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview)

![Diagram of snackbar indicating color and inverse text and labels](https://lh3.googleusercontent.com/TqN2bvamEg2OcfPTmDLrFjMzDjDhfoX3dVbCgn4qqFArx765sDUaubGeUw0RiTFP6y83dAh3XIhj8zds2PAmADSgaUSkxhWjYLzElENX55ca=s2048)

*Snackbar color roles used for light and dark schemes: Inverse surface Inverse on surface Inverse primary Inverse on surface*

> 图像说明：Diagram of snackbar indicating color and inverse text and labels

## Measurements

![Diagram of snackbar with action](https://lh3.googleusercontent.com/n1bxJJHcB0rD_PQuOaQL4U-nFlVYJ27WJyM-bsxB1Es0KgiWp-4UDnXLHUIMA42rrSWGNZ7nYCQGRNj5hemAC1g672z6akYe7iX1pv0113Q=s2048)

*Snackbar padding and size measurements*

> 图像说明：Diagram of snackbar with action

## Configurations

![5 snackbar configurations.](https://lh3.googleusercontent.com/Pd1qLYMI80pcYjx89JXrogC_QiOljw2S1pbGruxLf1oJu_bQnZBwoBxb7V3AnPcV-piQUix6mCFtdBH73KWXOmBI-Svt8rcfh8sRwlh6yJ26dg=s2048)

*Single line Single line with action Two lines Two lines with action Two lines with longer action*

> 图像说明：5 snackbar configurations.

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/snackbar/guidelines -->

![Snackbar at the bottom of a mobile device.](https://lh3.googleusercontent.com/GzZj54W7Ddxm2YcOoWE0vdZ_AKisOrL8DMkjzsDiVWm8hdu1hY8PUHx7vi9IcbJ7y_afN8PVVdeJiY76IGGz6C0AaK929u-oBoNZT0EZ7aZq4w=s2048)

> 图像说明：Snackbar at the bottom of a mobile device.

## Usage

Snackbars inform users of a process that an app has performed or will perform. They appear temporarily, towards the bottom of the screen.

They shouldn't interrupt the user experience. People can browse the page content without being required to interact with the snackbar.

**Frequency**
Only one snackbar may be displayed at a time.

**Actions**
A snackbar can contain a single action. "Dismiss" or "cancel" actions are optional.

![Snackbar showing 'Email archived' text with an 'Undo' text button.](https://lh3.googleusercontent.com/xKGn1EepJ-u3j_H1cqgwG17fcAJJS9a00QDo-EC9zwbrbAJ0JmhNdFMEpxoa9dv-7I83d6W8Qi_CQo7i1ZTX5wecBocJEY732riT3nggxdFNDA=s1352)

> 图像说明：Snackbar showing 'Email archived' text with an 'Undo' text button.

### Similar components

Dialogs are also designed to show important messages.

Choose the right component based on the importance of the message. This component messaging strategy can help avoid overusing snackbars.

![Dialog on a phone requiring the user to sign in to continue. Dismissing prevents them from progressing.](https://lh3.googleusercontent.com/-tiKvQVJlOCfknFRqwRFth2PAQgditPIXPneNZWGR_W7XuQHEfYzHpyZR8lkb7gDWylZmqw6jVl9ExMk2sIrWV5SJEDrph3YWse2wdx1X5fc=s1352)

*Dialogs require immediate action*

> 图像说明：Dialog on a phone requiring the user to sign in to continue. Dismissing prevents them from progressing.

**When to use snackbars**
Snackbars communicate messages that are minimally interruptive and don’t require user action.

| Component | Priority | User action |
| --- | --- | --- |
| Snackbar | Low priority | Optional: Snackbars disappear automatically |
| Dialog | High priority | Required: Dialogs block app usage until the user takes a dialog action or exits the dialog (if available) |

### Accessibility requirements for web

On web, auto-dismissing snackbars are inaccessible for people with low vision or who require additional time to perceive information. This can be solved in 2 ways:

#### 1. Add inline feedback

Information in auto-dismissing snackbars must also be communicated using another accessible method inline or near the action that triggered the snackbar.

For example, update the label on a "Save" button to “Saved”, and trigger an auto-dismissing snackbar that communicates the same message.

#### 2. Make the snackbar actionable

Alternatively, add actions to the snackbar so it doesn't dismiss until acted on.

![A button labelled "Save" changes to "Saved" after a moment. A snackbar confirms all changes are saved.](https://lh3.googleusercontent.com/8mJjNRc24uqA5iW4493fERe7_6GS3cVGduRrY0EPvLLRn49P0Q0SU_0IJSvOuMClgxIfgpbip4_XCR92jdoxMMjnGPSs1ClCMjDANZhf7G4UGg=s1352)

*Also communicate snackbar information near the action that triggered the snackbar*

> 图像说明：A button labelled "Save" changes to "Saved" after a moment. A snackbar confirms all changes are saved.

## Anatomy

![4 elements of a snackbar.](https://lh3.googleusercontent.com/Yru60A2bjpl_9rETKomQ3sj4PnI37cDy_bQvJB648tqSqyXs2FDYTl3b2OSHW5exNqo3bfzDcu1nGL_lD8faE9N2eGBg0lv9ePXRP-xs8IYl=s2048)

*Container Supporting text Action (optional) Close button (optional)*

> 图像说明：4 elements of a snackbar.

### Text label

Snackbars contain a text label that directly relates to the process being performed. In compact breakpoints, the text label can contain up to two lines of text.

![Snackbar on a mobile device reading: "Saved in Vacation album".](https://lh3.googleusercontent.com/I-7Uhv7mlUSqTUbx1oeWWQBMjlELr1EqzuXIb5W4oYvs4AOllZF9iL5ONAWhSSO4637aFr2SiPIFbRrN6lm7p2Ihb9uDsbFCd18vC8cDuCPF=s1352)

*Text labels are short, clear updates on processes that have been performed*

> 图像说明：Snackbar on a mobile device reading: "Saved in Vacation album".

![Snackbar on mobile with one line of content.](https://lh3.googleusercontent.com/tflB0QR5ky7rE6fXLvmM4xbFMBHl2Ecb3G6qLllYdSNt4sh4uqaPYoTox3tlnTBtRTxfoy5PqoNlNlyGDwqbSFx6qrn2Llb4Uc6-VeqGuHU=s1004)

*Keep the snackbar text label to one line long when possible*

> 图像说明：Snackbar on mobile with one line of content.

![Snackbar on mobile with two lines of content.](https://lh3.googleusercontent.com/pA-OW1naWxIWZ_hYCU4f5RCDTU8yc7U7P8KS70DjfcFnq4RVqb74aK2oVDeDQWVj5Dqd1e8J6_XmVrCA_03PFbawdpzxIUUHs8tVVZ-YWFzYHQ=s1004)

*On mobile, the text label can be up to two lines long*

> 图像说明：Snackbar on mobile with two lines of content.

![Snackbar on mobile with an icon and one line of content.](https://lh3.googleusercontent.com/IXe3LG7S0lkAI0yCR3_pqTdeThWsO5yW9H3Z0WBxvN1UMxxu9BX75lVu-GS2_hZCd4SosAme4ftWOHY4EKVd7HKRwHH_pF-s5F2SiDptpH1L=s1004)

*Avoid adding icons to snackbars. If your message needs an icon, consider using a different component such as a dialog.*

> 图像说明：Snackbar on mobile with an icon and one line of content.

![Snackbar on mobile with bolded and hyperlinked words.](https://lh3.googleusercontent.com/q7mq5qZ-a2xAcjTkhKxJxi684z6iEsHvRO40fNs3abpvpfAg404pxaaWYuBCJ7V2d8DcFpzYcyLQPx75hs-touWZWaRNqcwOVyCbrRq0RmI=s1004)

*Avoid using stylized text or inline links in snackbars; they can add unwanted complexity. If your message needs a link, add a button instead, or use a different component.*

> 图像说明：Snackbar on mobile with bolded and hyperlinked words.

### Container

Snackbars are displayed in rectangular containers with a grey background. Containers should be completely opaque, so that text labels remain legible.

![Snackbar showing a light text label on a black color container.](https://lh3.googleusercontent.com/bL6Px6m6nwXZzr4P0ERBMpNs24Tgjhgj_VneF7xvPGZB9XdgNLxsP7mHgLA-BzEwVpnj5pM1dG6zaMxTcOQR88FzgaoOBdnnn4C6As98kQAk=s1352)

*Snackbar containers use a solid background color with a shadow to stand out against content*

> 图像说明：Snackbar showing a light text label on a black color container.

![A snackbar with button text the same color as supporting text.](https://lh3.googleusercontent.com/4ZjkkltqgNzA13m457i7C95ZkoGaUoXwgffmVQBnSzhDn_qqntogMKz1zoZ3atzRsf9Iu83GJ9KxWN36I8FPXrBHeStry3i6Y-QPP1AAcSL5RQ=s1004)

*The text label shouldn’t share the same color as the text button*

> 图像说明：A snackbar with button text the same color as supporting text.

![A snackbar with the action in elevated style.](https://lh3.googleusercontent.com/b3InMdZt65Rjhh2v0XIVdSSStbaGd_Hzb2lnxzGsqpOgwaGnTk-i5f4uZrNBwjViXGXis6FZhuu7ZbP73NMc0fLH6jPdDIgemxqSwr4ImN-P=s1004)

*Don’t use a filled or elevated button in a snackbar, as it draws too much attention*

> 图像说明：A snackbar with the action in elevated style.

![An extended snackbar on tablet with a long text label.](https://lh3.googleusercontent.com/L797FiOM6D8N_fiWuvNHsV41HWdkqEmr6Q1Zo7bjS4JQFvsQ6DnIga5CaAEFpoeAHEuiYcS2yv8OnyPiXxsU2LH_HtT06i12zns8rvmK6EtHvA=s2048)

*In wide layouts, extend the container width to accommodate longer text labels*

> 图像说明：An extended snackbar on tablet with a long text label.

![Snackbar with a slightly transparent container and a clearly visible text label.](https://lh3.googleusercontent.com/-__s7EaJqHCoLJmMdm3sQwUG8Hn4QUO6_0cM5BrCza7ilciw_yltJWbUuog6Y-YZ36DLU1-mzoDG9R0bDb7LSgnwW70FfpbrQMSpfvTgX-d8_w=s1004)

*An app can apply slight transparency to the container background, as long as text remains clearly legible*

> 图像说明：Snackbar with a slightly transparent container and a clearly visible text label.

![Avoid significantly altering the shape of a snackbar container](https://lh3.googleusercontent.com/wRSGb89A9OdDvKQGTwECyeoCAktqqUuX3J_23KL6esPydrAgtfJAAx8t_b4XAv9SdvtdBkkAC2vahigGEutB1TvSOmW15O6dzC7lA5za9V7n=s1004)

*Avoid significantly altering the shape of a snackbar container*

### Action

Snackbars can display a single text button that lets users take action on a process performed by the app. Snackbars shouldn’t be the only way to access a core use case, to make an app usable.

![A snackbar container with rounded corners.](https://lh3.googleusercontent.com/yQ07I5B1s7HaPPv2d1GV2h4cVR6oQ7mgTgr5MLK3qlwrnLqwbL-ngGArcif2HyoeFNlYX2RfrB43Y5djaZzVrbIJrOVaRSvnIUyDIE0E8Yc=s1352)

*To distinguish the action from the text label, text buttons should display colored text*

> 图像说明：A snackbar container with rounded corners.

![Snackbar with a long text button displayed on a third line.](https://lh3.googleusercontent.com/o_mReuqMqmG27qSNHx2WZkYLMTzmgJfDLGeMtvDWMmXsNycomQFN_aWP5abRkXby0eYdcE4-7Eb0KArq75ah6CKsksHvJ8ytmvQkHnQZUjq2-A=s656)

*If an action is long, it can be displayed on a third line*

> 图像说明：Snackbar with a long text button displayed on a third line.

![Snackbar with a single text button labeled undo.](https://lh3.googleusercontent.com/MzUCXEswN7bLwCcTHEwG1THSrXK8EOaNUfZjkPYiBJSfxFCWFTGSKTg6JSIqoUudMu1yel9W_JDpsWVSpJ6cASOpN2Bs2ILbl4tm5Te3b6zU=s656)

*To allow users to amend choices, display an "Undo" action*

> 图像说明：Snackbar with a single text button labeled undo.

![Snackbar with a single text button labeled dismiss.](https://lh3.googleusercontent.com/qF2iLWRN8YqAegWhM_aurWTCsiCaGHRH4YQanzcUwUd43XVWnHSn6WnsrNFG2Q0pQT7ngVBZApobyyOZEIbhg72mEzcoAf0loQKGe9j4OQ=s656)

*A dismiss action is unnecessary, as snackbar disappears on their own by default*

> 图像说明：Snackbar with a single text button labeled dismiss.

## Placement

### At the bottom of a UI

Snackbars should be placed at the bottom of a UI, in front of the main content. In some cases, snackbars can be nudged upwards to avoid overlapping with other UI elements near the bottom, such as FABs or docked toolbars.

Avoid placing a snackbar in front of frequently used touch targets or navigation.

![Snackbar appearing in front of photo content.](https://lh3.googleusercontent.com/Me_FWuoEtPLUJLRMia2QHf-_22swDQvQ0fbA-sM2GY6FsGv0IU47sCOM9VQ6ivnMt2U8IrChAn75Sv3nr1jJDR8nSSdN388pGLZnNKGMz53e5g=s656)

*Place a snackbar in front of the main content*

> 图像说明：Snackbar appearing in front of photo content.

![Snackbar placed in front of the navigation components.](https://lh3.googleusercontent.com/hBqgArmYPBs57jBBr-S4qNx8Sev_UC8GhmzZzNE9ZkmWGeAXCQpLizxpY8aSftP96hv_uxR8319nbrFkM0fiT1tnW6BR25aEAxh1oc7oizs=s656)

*Avoid placing snackbars in front of navigation components*

> 图像说明：Snackbar placed in front of the navigation components.

To ensure accessibility for keyboard users on the web, avoid positioning the snackbar in a way that completely obscures actionable elements. Blocking elements makes it difficult to know what is being focused and selected.

![Thin snackbar in front of a focused element that is still visible.](https://lh3.googleusercontent.com/vg5GlpuWuNMO4YWdc0KGUyWNHahzYhB8tTa-uXWzkLg62Et6WGYvmeoY4A8iT5fW17tRL3aeUfWxEpl6Wyaz6hqqqfFp3ZuYeuhjmDhRvgSx=s1312)

*Adjust the size of the snackbar to avoid blocking elements in focus*

> 图像说明：Thin snackbar in front of a focused element that is still visible.

![Larger snackbar that is obscuring a focused element.](https://lh3.googleusercontent.com/kpbBuDWBK_Ys0lIMzxCNuXCENtyVH4hR1fZew7Plf3CLFO6w5xF-w_3BdgmDkR2FUBahDMfcS1Hj9KqjAmhyog4PmEHnUy9tF9BBS92Y13Q=s1312)

*Don’t let the snackbar fully cover elements in focus*

> 图像说明：Larger snackbar that is obscuring a focused element.

Snackbars can span the entire width of the screen only when a UI does not use persistent navigation components like app bars or navigation bars.

Snackbars that span the entire width of a UI can push up FABs when they appear.

![Snackbar spanning the width of a mobile device is placed in front of the navigation components and FAB.](https://lh3.googleusercontent.com/kpk0hoRuJCkDpaxlHqQt0sEQBkBlsAXsEiDgu1MuJ8W3efIgD8_6jo9dKW5OqRlKhGQ7Q1fF8KbwmAfD7j2n6q5LhSP_-2MR41lr5au6Bf5A=s1352)

*Snackbars can span the entire width of a UI. However, they should not appear in front of navigation or other important UI elements like floating action buttons.*

> 图像说明：Snackbar spanning the width of a mobile device is placed in front of the navigation components and FAB.

**Snackbars and floating action buttons (FABs)**

Snackbars should appear above FABs.

![Snackbar placed above a FAB on a mobile device.](https://lh3.googleusercontent.com/f6BvuaUw5hC34QWcaJMR2hCFXVci9N0NdwDYGxQwDQOnjxv1Tp1sft19wzbVRl_rlR7xV14mLrLNUO0W43_-L_tBuyI3x4fGvyiaVPcOE2s=s1352)

*Snackbar above a FAB*

> 图像说明：Snackbar placed above a FAB on a mobile device.

![Snackbar placed in front of a FAB on a mobile device.](https://lh3.googleusercontent.com/112fQoNYbzFpqlHl2DQk4_0pHm0U8o5VUaKhgku_2ahMaWfobygSxpW3UegH9cWAor3YEDpZAspxsWR9j0coy7CpClaYBn_RaPdBnSF80vI6=s1004)

*Don’t place a snackbar in front of a FAB*

> 图像说明：Snackbar placed in front of a FAB on a mobile device.

![Snackbar placed behind a FAB on a mobile device.](https://lh3.googleusercontent.com/rhuVUzhVWiCykgtul1Vwxst_OeNt6_ikYre5wTWlhuRtMnvZ6Kvy-KFWH1ThSqXzPtDVH1-JE_XyAOtruZGgzA0Jd4S57a0bKUjpa3b7BwB0hg=s1004)

*Don’t place a snackbar behind a FAB*

> 图像说明：Snackbar placed behind a FAB on a mobile device.

## Responsive layout

### Compact breakpoint

In compact breakpoints, snackbars should expand vertically from 48dp to 64dp to accommodate one or two lines of text, while maintaining a  fixed distance from the leading, trailing, and bottom edges of the screen.

![Snackbar with its label text extending to the second line and maintaining fixed distance from the edges of a mobile device.](https://lh3.googleusercontent.com/aUxveSIaHogEUvV_UOU8E8aOpMQZ4MW3hWKYgivjDhtGNGkvhuglYHHkiMCR4jjQGnXNTS6eyFqnTfBHp9FWFFxrUWunAhkFvuemqARUCGySLw=s1352)

> 图像说明：Snackbar with its label text extending to the second line and maintaining fixed distance from the edges of a mobile device.

### Medium & expanded breakpoints

On medium and expanded breakpoints, like tablet and desktop, snackbars should scale horizontally to accommodate longer text strings, keeping in mind that the ideal line length for text is typically between 40-60 characters.

Snackbars use a flexible distance from the trailing edge of the screen. Whenever possible, snackbars on medium and large displays should aim for a single line of text with an  optional button.

![A horizontally expanded snackbar placed at the bottom of screen on a medium-size device.](https://lh3.googleusercontent.com/X3e5vBFxlzsItSQeSm-PzOvNoVmi6VPpw5XXQ15OT4NfO08Pkt9Nj5svHYiyV9MeHPIPTtbClZj3xVf_IGD-WyUIDBcx_FR8WNNhdnPVSeyj=s1352)

> 图像说明：A horizontally expanded snackbar placed at the bottom of screen on a medium-size device.

In wider layouts, snackbars can be left-aligned or center-aligned if they are consistently placed on the same spot at the bottom of the screen.

![A left-aligned snackbar placed at the bottom of screen on a medium-size device.](https://lh3.googleusercontent.com/y0sEQNHOaYo8dFTpLUvrGCdWmONhT5wiy1tQJmTWfpHP1_V4WpJ-_j4q7rddffVk30ovy8oQ7kmxB682tCveJSolh2Dz-zB1mBJA0DVN5VQveg=s1004)

*Left-aligned snackbar*

> 图像说明：A left-aligned snackbar placed at the bottom of screen on a medium-size device.

![A center-aligned snackbar placed at the bottom of screen on a medium-size device.](https://lh3.googleusercontent.com/3y6JQdPeZa8MG92_F7Xzcnzj6GxFflfJu6WHkzaaGaKTwVF9zk_MWF4eYjuAMr6SzQxtnA8JIEuR1sVkuvQ-Lx9n5T0dfG6am7vFD-GW7sFU=s1004)

*Center-aligned snackbar*

> 图像说明：A center-aligned snackbar placed at the bottom of screen on a medium-size device.

![Snackbar displayed at the left edge of the screen, near the bottom, on a medium-sized device.](https://lh3.googleusercontent.com/31lW1WIYT75nNWrdmMIpaPc3F1li8pdovxS-wfb4EPMkAyZOwTPcOhw2EmNvQ7IsBKjkF-BnlA8ciLYiewbuRaf_A7fM3279CbPZEZkhgEw-=s2048)

*Don’t place snackbars flush to one edge of the layout*

> 图像说明：Snackbar displayed at the left edge of the screen, near the bottom, on a medium-sized device.

![2 snackbars placed side-by-side at the bottom of the screen on a medium-size device.](https://lh3.googleusercontent.com/OfYvxPiin9tChm76P70MCXk-eBs2mdE5Lg-EIsARo0YiUY5UDsthxozOFefNXX0RhhW-SJ7mKpeHpofakdr6uN5i2XBdNcNYjgv_MNXvlCT4=s2048)

*Don’t place consecutive snackbars side by side or next to one another*

> 图像说明：2 snackbars placed side-by-side at the bottom of the screen on a medium-size device.

## Behavior

### Appearing and disappearing

Snackbars appear without warning, but they don’t block users from interacting with page content.

Snackbars without actions can auto-dismiss after 4–10 seconds, depending on platform. Avoid using auto-dismissing snackbars on web unless there's also inline feedback.

[▶ 观看视频：Snackbar without an action button appearing and disappearing within 4 seconds from the screen of a mobile device.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwp03p7p-GM3-Components-Snackbar-Guidelines-1-v01.mp4?alt=media)

Snackbars with actions should remain on the screen until the user takes an action on the snackbar, or dismisses it.

[▶ 观看视频：Snackbars with actions should remain on the screen until the user takes an action on the snackbar, or dismisses it.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fm3%2Fimages%2Fm7ca02x7-m6f92ux5-GM3-Components-Snackbar-Behavior-1-v01.mp4?alt=media)

### Consecutive snackbars

Consecutive snackbars must appear one at a time.

Snackbars without actions appear and disappear automatically, while those with actions remain on screen until dismissed. However, a snackbar with updated information can immediately replace an outdated snackbar.

[▶ 观看视频：Two snackbars appear sequentially on a mobile device. The first includes an action button.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwp06c42-GM3-Components-Snackbar-Guidelines-2-4-v02.mp4?alt=media)

[▶ 观看视频：Don’t stack snackbars on top of one another](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwp08dxf-GM3-Components-Snackbar-Guidelines-3-v01.mp4?alt=media)

> 图像说明：2 snackbars appear sequentially on a mobile device and are stacked on top of one another. The first includes an action button.

[▶ 观看视频：Don’t animate other components along with snackbar animations, such as the floating action button](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwp0a03k-GM3-Components-Snackbar-Guidelines-2-3-v01.mp4?alt=media)

> 图像说明：FAB's position is displaced when a snackbar enters the screen of a mobile device.

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/snackbar/accessibility -->

### Use cases

Users should be able to:

- Be alerted, but not disrupted, when a snackbar appears
- Move focus to an actionable snackbar
- Take action on a snackbar using assistive technology

### Interaction & style

Snackbars with actions shouldn't auto-dismiss. This way, users can read and interact with it at their own pace.

Snackbars without actions can auto-dismiss after a sufficient amount of time, however this can still present difficulties on web without additional feedback.

Each platform has its own requirements for auto-dismiss durations, however common acceptable durations are 4–10 seconds.

![A snackbar saying "Email marked as read" with no button.](https://lh3.googleusercontent.com/MZQcBY23MFarz7HDozNpYxN3Mp9ZWWj4-t352JLaYvdTPO7OrKCpDWOrqlVQkD6qalIHnD6bOH52rh94IYNQdnTsAdgOq4vU1ayMNJiK7MJM=s1352)

*Auto-dismissing snackbars should remain on screen long enough to read the information*

> 图像说明：A snackbar saying "Email marked as read" with no button.

Snackbars use a color intended to stand out against UI elements. Use the default color mapping to avoid color conflict issues.

![Snackbar with a dark container on a UI page in light theme.](https://lh3.googleusercontent.com/yCyA6KzSFnjZl4Hd7R4ta9DbbZCvCS5Lnvr36oKoI_X1bWx004yIJow53xdrG4bB3pXhuKVMLXzi2tbJ-mF0XgMBm5qemVEKLlAM6dabM8_9YQ=s1352)

*Snackbar should visually stand out*

> 图像说明：Snackbar with a dark container on a UI page in light theme.

### Accessibility requirements on web

On web, auto-dismissing snackbars can be difficult to navigate for people with low vision or who require additional time to perceive information. This information can be made clearer for all users in two ways:

#### 1. Add inline feedback

Information in auto-dismissing snackbars must also be communicated inline or near the action that triggered the snackbar.

For example, update the label on a "Save" button to “Saved”, and trigger an auto-dismissing snackbar that communicates the same message.

#### 2. Make the snackbar actionable

Alternatively, add actions to the snackbar so it doesn't dismiss until acted on. Actionable snackbars shouldn't auto-dismiss.

![A "save" button changes to say "saved", alongside a snackbar that confirms changes were saved.](https://lh3.googleusercontent.com/AicUzjuMZq5xOpGtMPlOzkoq8Qsohbl2E8960iPtLDDIa9KoSo7USzHFa2Yu0BX10NxVNWRfM_EE7pfzA-_9XBIuAxJ4oXJOItveTsGJsSLn=s1352)

*Communicate snackbar information near the action that triggered the snackbar*

> 图像说明：A "save" button changes to say "saved", alongside a snackbar that confirms changes were saved.

**Note: Material Web doesn't yet include the snackbar component. This guidance still applies to custom-made snackbars.**

### Focus

Snackbars have the following focus requirements:

- When a snackbar appears, announce the message but don't move focus.
- Don't automatically move focus.
- Don't trap focus in the snackbar. Users should be able to freely navigate in and out.
- On web, a shortcut should exist for users to move focus to snackbars with actions (like Alt+G). Ensure that this shortcut is clearly documented, like in a help article.

[▶ 观看视频：Focus returns from the snackbar (1) to the previously focused element (2)](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwp0eako-GM3-Components-Snackbar-Accessibility-1-v01.mp4?alt=media)

> 图像说明：Taking a menu item action moves focus to a snackbar. Moving focus out of the snackbar returns it to the same menu item.

Focus exits the snackbar differently per platform:

- Ideally, focus should either return to the element that triggered the snackbar, or go to the next most logical element on the page.
- On Android Compose, focus may move to the nearest visible element, or to the first actionable item on the page.

[▶ 观看视频：If the previously focused element is no longer on the page, focus should move from the snackbar (1) to the next most logical element (2)](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwp0g1ed-GM3-Components-Snackbar-Accessibility-2-v01.mp4?alt=media)

> 图像说明：Confirming in a dialog moves focus to a snackbar. Moving focus out of the snackbar returns it to a page element.

### Keyboard navigation

| Keys | Actions |
| --- | --- |
| Tab | Moves focus between interactive elements |
| Esc | Dismisses the snackbar when in focus |

### Labeling elements

Snackbars should be announced once they appear on the screen, but shouldn’t grab focus or prevent people from completing their current task.

- On Android and web, use a live region with a polite (queued) announcement instead of an assertive announcement.
- On iOS 17+, snackbars use polite announcements by default.

If a snackbar appears when the app is launched, it should be announced after the page’s title, but not receive focus.

![Snackbar accessibility label examples.](https://lh3.googleusercontent.com/T_KwPf_rpSE3ree_3mFMt2C53xtXu1NZ67-FWB7-dRxb8jIeyk4T3J2-evC6G3Jly9WNV_gjKI-h98xqnBN3F_1npn_okXgBAUS4eo495UM=s1352)

*Snackbars are announced when they appear, but don't trap focus*

> 图像说明：Snackbar accessibility label examples.
