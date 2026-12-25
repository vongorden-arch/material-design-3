# States

> 来源：https://m3.material.io/foundations/interaction/states ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

States show the interaction status of a component or UI element

_Updated: 2026-07-17T05:30:14.238Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/foundations/interaction/states/overview -->

- States have two visual indicators to ensure accessibility
- States can be combined, such as selection and hover
- Apply states consistently across components

## Resources

| Type | Link | Status |
| --- | --- | --- |
| Design | Design Kit | Available |

1. [Enabled](/m3/pages/interaction-states/applying-states#39b2fc90-01db-41b5-b6f8-47be61ed1479)An enabled state communicates an interactive component or element.

2. [Disabled](/m3/pages/interaction-states/applying-states#4aff9c51-d20f-4580-a510-862d2e25e931)
A disabled state communicates an inoperable component or element.

![Enabled button has a strong contrast between container and text.](https://lh3.googleusercontent.com/Ixobuc2qJGcTIIVh8lgkj4cZZ3JdO4iOj2k8iwOWXNm2HGYkC_8rBl0DTMElWcOPRJ7LWqTUdQn3bL1X7DQKmnMDB4d12fpWnhkfBLgUzK23=s656)

*Enabled button*

> 图像说明：Enabled button has a strong contrast between container and text.

![Disabled button has low contrast grey text on grey container.](https://lh3.googleusercontent.com/JFd4L7K0bNSBOdV_1J0iA2Okaiw8_vCKEIJc2Kx_Io2iZL3yFjipSft_wrvv_LnB6JWxT_Xc5M8DF4KbymebS8H-IaYkEXqXNp2QKJ0td_I=s656)

*Disabled button*

> 图像说明：Disabled button has low contrast grey text on grey container.

3. [Hover](/m3/pages/interaction-states/applying-states#71c347c2-dd75-485b-892e-04d2900bd844)
A hover state communicates when a user has placed a cursor above an interactive element.

4. [Focused](/m3/pages/interaction-states/applying-states#bc6d6853-48ef-490e-8076-448e89e69f0f)
A focused state communicates when a user has highlighted an element, using an input method such as a keyboard or voice.

![Cursor positioned over a button.](https://lh3.googleusercontent.com/4OdlNzMJumZ-r_RSwnqvtadd6V4D8pXfEW4bozEN4sMCsmxOmk4qLKpncvbfYDjof6AInOq5vsMFQSAw3QTprRcb_MT4YPreWNnZRmCbZvNUSA=s656)

*Hovered button*

> 图像说明：Cursor positioned over a button.

![The focused button has a strong contrast between container and text.](https://lh3.googleusercontent.com/v8ID15GjbB7Y8vNDDeSFAjMS0UMxxFaADX4TKLuuv6hs8XOPkSyGDOrEZ4cFGwuCK2v8DPQgridNC_C2PNZQwMUT5NBkl-J7vzpWhCzK44DJ=s656)

*Focused button*

> 图像说明：The focused button has a strong contrast between container and text.

5. [Pressed](/m3/pages/interaction-states/applying-states#c3690714-b741-492d-97b0-5fc1960e43e6)
A pressed state communicates a user tap.

6. [Dragged](/m3/pages/interaction-states/applying-states#c97582c4-5fef-42ce-9c34-71f8dcc5b8ad)
A dragged state communicates when a user presses and moves an element.

![The pressed button has a strong contrast between container and text.](https://lh3.googleusercontent.com/YDgdR-qw98M6pajjXKMqhH7JQwDnHnQ9_UiC7ig7wvS6Rjiuh0DmDE0DLMfJf8LMnrrQB9ohR_4vqd0Fbr6CJYhV3A7tzwBag77IJNElCpI=s656)

*Pressed button*

> 图像说明：The pressed button has a strong contrast between container and text.

![Dragged chip](https://lh3.googleusercontent.com/TdIm5_aM93rxyR24rQMVBpdH__ywLxh9YwgMf0B37bhQHAkB6LErB2I2KmlzAa8yf_bjyxQFlGuXM1yFT8rSnoMCV3vj-D7QzH9psnATYNyY=s656)

*Dragged chip*

## State layers

<!-- canonical tab URL: https://m3.material.io/foundations/interaction/states/state-layers -->

## State layers

A state layer is a semi-transparent covering on an element that indicates its state. State layers provide a systematic approach to visualizing states by using opacity. A layer can be applied to an entire element or in a circular shape and only one state layer can be applied at a given time.

To transition from an enabled style to a stateful style requires the addition of a state layer.

The state layer is an overlay with a fixed opacity for each state and uses the same color as the content.

For example, if the enabled style uses the **secondary container** color for the container and **on secondary container** for content, the state layer will be an overlay using the **on secondary container** color.

If the enabled style uses the **surface** color for the container and the **primary** color role for content, then the state layer will be an overlay using the **primary** color.

![State layer sandwiched between the container and content.](https://lh3.googleusercontent.com/OwyBjolB0IiRHmPZ-dQ_ibjCyfNrgaRImGcOoyN7uWvi5l4kR6xGadNnRPOX255BWtr4iRyPwNMcn9ijoZeMeIryaWxkPo18EShokVpiPdw=s1004)

*Container State layer Content*

> 图像说明：State layer sandwiched between the container and content.

The size of state layers is 40dp while the interactive target size is 48dp.

![Interaction target is larger than the state layer.](https://lh3.googleusercontent.com/MMM18etKfdnhAAfcB23xH14QVCTAE2-9FD_SSQHiWG-HIly3OQ3mr8DMBkFQuzmXkoXQghw9STEnZJclOX-X-dQ4BDHkZ_tgHMgk9-9PoqFX=s1004)

*State layer Interactive target*

> 图像说明：Interaction target is larger than the state layer.

### On colors

By default, a component’s state layer color is derived from the color of its content, either the color of an icon or label text if no icon is present.

An [on color](/m3/pages/color-roles#19e75989-7485-4f5b-a769-940c4e4364bc) is a color role used by the content. Each container color has its own corresponding on color. 
For example, if a container color is **secondary container**, the content will use the **on secondary container** color role.

![State layer sandwiched between the content and container.](https://lh3.googleusercontent.com/uJ1_t7uVHw0folOcUqs1C4dkdzSm__2JDslLw1Y0hMaazR4W91zBVOgMh9rgtvdG0DbawWTkFy__8kcfzPKt8xtBse9aVNgTFc5aFxjz1oko=s1004)

*Order of surface layers shows the state layer (2) between the container (1) and content (3) layers*

> 图像说明：State layer sandwiched between the content and container.

### State layer tokens & values

The state layer uses a fixed percentage for the opacity for each state. A state layer uses the color used by content (usually the [on color](/m3/pages/color-roles#19e75989-7485-4f5b-a769-940c4e4364bc)) and the percentage opacity for its respective state.

![The opacity values of four overlay states.](https://lh3.googleusercontent.com/bIiv-axK821TPQPIj3PzxHe9WdfpEVLH3Moimu17oWGxNuo91qFwwDtZTfcPPQ3ZFy6jFGC96jkzPAZqiBdkq3H3frnqODwk4WCBZ0J002X3=s2048)

*Four overlay states and their values: Hover +8% opacity Focus +10% opacity Press +10% opacity Drag +16% opacity*

> 图像说明：The opacity values of four overlay states.

_Interactive design-token table `TOKEN_TYPE_UNSPECIFIED` archived as `raw/source/dsdb/TOKEN_TYPE_UNSPECIFIED.20543ce18892f7d9.json.gz`._

### Activated states

Unlike hover, focus, pressed, and dragged states that use state layers, the container and content of activated components change color directly.

Activated components use the **secondary container** color for the component container and change the content color to **on secondary container**.

![Activated flights container with color changed compared to containers for hotels, and restaurants both not in activated state.](https://lh3.googleusercontent.com/9776uG2RWOguzhbH4AAEeM6N3KFjCEN9yJ1SGBRKVfZ6KDuuWJGPUdHvSuyoxZqDlzNmi4ZmiVezs0w8RX72eOjfH1H_kpDA6xEb8onPg2rj=s1004)

*Activated state*

> 图像说明：Activated flights container with color changed compared to containers for hotels, and restaurants both not in activated state.

## Applying states

<!-- canonical tab URL: https://m3.material.io/foundations/interaction/states/applying-states -->

## Enabled

An enabled state communicates an interactive component or element. Enabled states use the default styling for each interactive component.

![Enabled state of 4 components.](https://lh3.googleusercontent.com/fjhQDfDLqBHjxyJV9bbkc4xjNn0kCYa8cgttJEnA_dTBq6wXwWEcI-a9Z2qc4oci6LAAhKxh5eNZrZvt6dH73_IrLNgIDxlKpG5nWtvEkkg=s1004)

*Enabled states for: Button FAB Switch Text field*

> 图像说明：Enabled state of 4 components.

## Disabled

A disabled state communicates when a component or element isn’t interactive. This state is visually communicated through color changes and reduced elevation.

**Disabled states don't need to meet Material's contrast requirements.**

![Low opacity solitary button labeled disabled, indicates a disabled/inoperable state.](https://lh3.googleusercontent.com/fJ7YXlFxhUq0NhMpGSyNagoXBYjenlqpwmeb8r3DzffuqfdTmeBpJiHJxdscOMKv7W6X_5J-zCBUK0exCCJNFazslNCalpCRodSMV_I1fKke=s1004)

*Disabled button*

> 图像说明：Low opacity solitary button labeled disabled, indicates a disabled/inoperable state.

Disabled states **are** inherited by action, selection, and input components:

- Buttons
- Cards
- Checkboxes
- Chips
- List items
- Radio buttons
- Switches
- Text fields

![Inoperable state of 4 components.](https://lh3.googleusercontent.com/STfJqX0sRaGZHTAONlbX6fF5c5GvVHktJ0hzIiyf_0FXSdXYtwdibetmm8HyaBdGbrUvFWyXYFz-aBpkNA1TH2tTSl-cZNLsp1Sj3WeaVXb6=s1004)

*Disabled states for: Checkbox Icon button Radio button Segmented button*

> 图像说明：Inoperable state of 4 components.

Disabled states **aren't** inherited by communication, containment, navigation, and some actions components:

- App bars
- Badges
- Dialogs
- Floating action buttons (FABs)
- Menus
- Navigation bar, drawer, and rail
- Sheets
- Tabs
- Tooltips

![Screen erroneously showing edit FAB in inoperable state, though the edit function is unavailable.](https://lh3.googleusercontent.com/UWuf0eIwNJHOcLoN6J_ZSrgyo_m_klMsq6ojkHl1VXBU9ptSK91Eev1WH1vv7yda1dRDu-YmDfgwPFTS01naLD8PKrM6rOffm9txpWNUGhKD=s1004)

*If the action represented in the FAB is unavailable, the FAB shouldn't appear*

> 图像说明：Screen erroneously showing edit FAB in inoperable state, though the edit function is unavailable.

### Behavior

Disabled components can’t be focused, dragged, or pressed, and they don’t change state when tapped or hovered over.

[▶ 观看视频：A disabled button doesn’t inherit hover or other state layers](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fly2vtf7p-GM3-Foundations-Interaction-States-DisabledBehavior-v01.mp4?alt=media)

> 图像说明：A cursor moves over and clicks on an disabled/inoperable button and the button doesn’t change.

There can be any number of disabled states in a layout.

![Disabled components on a screen.](https://lh3.googleusercontent.com/XX3zH53WBboImyVt6fFO3MqmOt8o15MuOCkTnMHsPtT_Y0G76ME6d2W3mKkAI02D_o1MwNJus7uPCmCqiF6ULbf6xFOr8iQl8vYwIlXO76U=s1004)

*Disabled redo icon button Disabled checklist icon button*

> 图像说明：Disabled components on a screen.

## Hover

Hover states are initiated by the user pausing over an interactive element using a cursor.

The lower-emphasis surface overlay for hover states can be applied to the entire component, elements within a component, or as a circular shape over part of the component.

![Cursor moves toward button which reads “enabled” and when the cursor touches the button text changes to “hovered.”](https://lh3.googleusercontent.com/LqEGux_5Wbt85E7i7KLcQG0PiqnoSrMXOVzl7FO5PSHxu9EwTimw0S14BJnCpw-IoveZxsI13aj3CEQDLhvhrkeuIIS-D3Ti4VBl38a8Sew=s1004)

*Hovered button*

> 图像说明：Cursor moves toward button which reads “enabled” and when the cursor touches the button text changes to “hovered.”

Hover states **are** inherited by action, selection, and input components:

- Buttons
- Cards
- Checkbox
- Chips
- Date and time pickers
- List items
- Slider
- Switch
- Text fields

![Hover state of 4 components.](https://lh3.googleusercontent.com/IP3_TF3p0BICavtGTLDN2B6GLAaIqE-Y9SWv5N0M4KNUeY_3vvcaevpssqtNviDovJpAJcZwuJ9JYwU1wwYTKDsXDOR_6RzdPIsYQvVlgVwD=s1004)

*Hovered states for: FAB Icon button Chip Segmented buttons*

> 图像说明：Hover state of 4 components.

Hover states **aren’t** inherited by communication, containment, or navigation components:

- App bars
- Badges
- Dialogs
- Menus
- Navigation bar, drawer, and rail
- Sheets
- Tabs

![Mobile screen with the whole app bar wrongly in hover state.](https://lh3.googleusercontent.com/yF8dSqr_rISpREFgR9CNoWvS8ZMpLQo3bOACZbB8WNPI6UvQ6215wA0s-CqSXYfcyWFF5QjmlwN35c62owQ7WCKhPwUit7JSVHYeM1bHxfo=s1006)

*The individual components that are actionable within the app bar inherit hover states, not the whole app bar*

> 图像说明：Mobile screen with the whole app bar wrongly in hover state.

### Behavior

Hover states are initiated by the user pausing over an interactive element using a cursor.

[▶ 观看视频：Hover states appear and disappear using a low-emphasis animated fade](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fly2w0utg-GM3-Foundations-Interaction-States-HoverBehavior-1-v01.mp4?alt=media)

> 图像说明：Button’s text“Enabled” changes to“Hovered” when cursor moves over the button.

Hover states can be combined with focused, activated, selected, or pressed states.

[▶ 观看视频：A selected filter chip in both selected and hover states](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fm3%2Fimages%2Fmq7s3uq1-03%20-%20GM3-Foundations-Interaction-States-HoverBehavior-2-v02.mp4?alt=media)

> 图像说明：Filter chip text matches state as it's unselected, hovered, and selected by a cursor.

There can only be one hover state at a time in a layout.

[▶ 观看视频：Hover state can only be on one element at a time based on cursor position](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fly2w8zl5-GM3-Foundations-Interaction-States-HoverBehavior-3-v01.mp4?alt=media)

> 图像说明：Hover state moves from one card to another with cursor movement.

## Focused

A focused state communicates when a user has highlighted an element using a keyboard or voice. Focus states apply to all interactive components.

The higher-emphasis surface overlay for focused states can be applied to the entire component, elements within a component, or as a circular shape over part of the component.

![A button in focused state.](https://lh3.googleusercontent.com/CyVQwz0jXK872QywRdPxVIPRZAnjJkl8ciOZAsyfl1G4ohJB39R5rqY4pUpg4zlku_7jF2rCf7GEaau-DgdaSgTw7CIwIDHoW_sbVML6ch4=s1006)

*Focused button*

> 图像说明：A button in focused state.

Focus states **are** inherited by action, selection, and input components:

- Buttons
- Cards
- Checkbox
- Chips
- Date and time pickers
- List items
- Selection controls
- Text fields

![Focus state of 4 components.](https://lh3.googleusercontent.com/VasdqRwyayBLmY3G53_ZF-XqAu8JJFN9GA3DNMejF1m0G2gicNBGW_4xGXC4I66IdQsvhS8tAd_W0--cQC9XIsZuwUGxIps7j9KzkNfMpvZK=s1004)

*Focused states for: FAB Icon button Chip Segmented buttons*

> 图像说明：Focus state of 4 components.

Focus states **aren’t** inherited by most communication, containment, or navigation components:

- App bars
- Badges
- Banner
- Card
- Dialogs
- Navigation bar, drawer, and rail
- Sheets

![Mobile screen showing entire app bar in focus state, which is an error.](https://lh3.googleusercontent.com/yYIlW68YowF6dMx5HRRzkoWOz5LNRKzQtaXVX94AUHh5w4tho9OdJJsNB2q4-KinKvj-UbrJ-Vi1wmfy8xAJa9pef3HOG1A97oyM0Eh9b2Zv=s1004)

*The individual components that are actionable within the app bar inherit focus states, not the whole app bar*

> 图像说明：Mobile screen showing entire app bar in focus state, which is an error.

### Keyboard focus indicator

Many people use the **Tab** key or other shortcut to navigate the interactive elements of a web page, like links, buttons, and chips.

When an element is tabbed to, it appears in its focused state with a ring-like **keyboard focus indicator**. This indicator helps web users know where they are on the page.

While focused, an element can be acted on with the keyboard.

![A single filled button in focused state, displaying the keyboard focus indicator.](https://lh3.googleusercontent.com/kgFwXe6Aai5prS1XNYGCvDqvZcHSsIWCjGzN8ukoaWoV7tRhlNbaSoZonNmhmxVB4HKNxbzX48kSLYknsmLSUUlQSmIGAvI4ghX_LuF52AM=s1006)

*Keyboard focus indicator for a filled button*

> 图像说明：A single filled button in focused state, displaying the keyboard focus indicator.

### Behavior

Focus states are initiated by the user by pressing the **Tab** key on the keyboard (or equivalent).

Focus states can be represented in combination with hover, activated, or selected states.

![A single filter chip simultaneously in selected state and focus state.](https://lh3.googleusercontent.com/xmnyaJnNxpQcvXJPcIX87TZ5lc_2UMFcXxP8QYPtSzS4mgS10DXe9tTeYrg04q08D8Zd66bdF0XkICsO1fodbtBbxvPtCbLZzJFOKYikCkhQSQ=s1006)

*A selected filter chip in both selected and focused states*

> 图像说明：A single filter chip simultaneously in selected state and focus state.

There can only be one focus state at a time in a layout.

[▶ 观看视频：A focus state applied to one card at a time](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fly2whda4-GM3-Foundations-Interaction-States-FocusedBehavior-v01.mp4?alt=media)

> 图像说明：Cursor moving from one card in focus state to another card moves the focus state to the second card.

## Activated

Activated states indicate which item from a set of options is currently being viewed. They are initiated either by default or user choice, using input methods such as a tap, cursor, keyboard, or voice input.

Activated states are higher emphasis and signified by an overlay, color change, or other visual treatments applied to elements or segments within a component.

![The activated tab has a different color and shape than the enabled tabs.](https://lh3.googleusercontent.com/PrC0KJRphE13vuSXtEjO2cO4nn26oY9nGQz0sjlgswCRj-mshMrXTDkzdXBszEKiji8QjGuU_StfxrxQAi2dakFPbV8N7y0ivGKrH_ub-y44aw=s1006)

*Activated tab*

> 图像说明：The activated tab has a different color and shape than the enabled tabs.

An activated state differs from a selected state because it communicates a highlighted destination.

Activation states **are** inherited by items within some navigation components:

✓ Navigation bar, drawer, and rail
✓ Tabs

![The tab and navigation drawer are both in activated states.](https://lh3.googleusercontent.com/4nEJDl0aWZwwyifrFIfvWmnrHib-GP0elJ2eNtOS_CEwAHmIbv72yGQYGSBRZUK7Yknn5qhWA_fUa2xH5vN5Ttmb0hwaSxJ_p3_7m7MZ4_o=s1004)

*Tab (1) and navigation drawer (2) with activated states*

> 图像说明：The tab and navigation drawer are both in activated states.

Activation states **aren’t** inherited by action, communication, containment, selection, or input components:

✗ App bars
✗ Badges
✗ Buttons
✗ Checkbox
✗ Chips
✗ Dialogs
✗ Sheets
✗ Sliders
✗ Switch
✗ Text fields

![Activated state applied to a button in error.](https://lh3.googleusercontent.com/sNdOI56GC4avCi3214qCHLBWA7tPWTr-6F13CYqcsvnL0y2gyOshzRDHLdvgJ6FUQVaGGhZkDilbpBimMZ2-b8L-XlWJqj3Etch0QG08BRnSEA=s1004)

*Activated states are applied to navigational components, like tab items, to indicate a destination, not action components, like a button*

> 图像说明：Activated state applied to a button in error.

### Behavior

Activated states can be represented in combination with hover and focus states.

[▶ 观看视频：Activated states appear in user-initiated order](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fm3%2Fimages%2Flfom53fi-3P-activated%20behavior.mp4?alt=media)

> 图像说明：A cursor hovers over unselected button in a hovered state. On a click it switches to active state.

Activated states can be represented in combination with hover and focus states.

![Screen showing inbox in focus and activated states.](https://lh3.googleusercontent.com/vrtQQz6zBdiObT4J_FFlEVvcWr3J0xb1n_fDc2TQjpMhv1atalwuodz9bWxW6TWwun29Tn9hiQz5NDEL7dJ6mz3hm76IZ4nK90lmCgHmf-QK=s2048)

*Activated states can be represented in combination with hover and focus*

> 图像说明：Screen showing inbox in focus and activated states.

Within a single set of options, only one activated state may be present at a time.

![Email settings navigation list “inbox”is activated. The selection components has one activated state as well.](https://lh3.googleusercontent.com/YAKYoWW_J4nyMs_Xz2Rm8RTnOr6751kiT4nJDdj1pDqqEZsJQDgsA-q4oKS3CBrsrw6pZUbntv8LpPLM_ETdtRjYFHXb2nFtiQ8kUNuzpWNBoQ=s2008)

*This activated navigational list differs from the selection components in the same layout*

> 图像说明：Email settings navigation list “inbox”is activated. The selection components has one activated state as well.

## Pressed

A pressed state communicates a user-initiated tap or click via cursor, keyboard, or voice input. This state applies to all interactive components.

Pressed states trigger a change in composition and should be high-emphasis.

A ripple overlay signifies a pressed state. It can be applied to an entire component or elements within a component, or as a circular shape over part of the component.

![Button using a ripple overlay to signify it’s in a pressed state.](https://lh3.googleusercontent.com/Fk_yXmJO7NNGw7ZUaSOPydrwkCVoTZCoe9bC3TRDdFRB9QC8Mu0MwwokPWOi3fZaYHV7NukPm26EJ0Aw7wHM8XAOyAt0Fv2hCTSYTcE0Cs3K=s1004)

*Pressed button*

> 图像说明：Button using a ripple overlay to signify it’s in a pressed state.

Some components, such as buttons or cards, can inherit elevation to signify a pressed state.

![Button using elevation to signify it’s in a pressed state.](https://lh3.googleusercontent.com/6XPwXoHou_VbrthXR10y49Hayg4hkFjp1Px5BBKNKhwJXK8i8ss4Tby3jijI-3kmEitQBubwU98p43ZJjPyjBSowrhdJT2q-Y4cb3XYknHmN=s1004)

*Pressed button with elevation*

> 图像说明：Button using elevation to signify it’s in a pressed state.

Pressed states **are** inherited by action, selection, and some containment components:

- Buttons
- Cards
- Checkbox
- Chips
- List items
- Text fields

![Four components shown in pressed state.](https://lh3.googleusercontent.com/VjL_c-UM3KsYzfWOd3TE8ZUL8L6ZbwXxgAmRCAnoah0lJV8ZMWA_6V8YWNX4WLvCSjQfctVyUwO3yyrPX9YYieXBRMWx0ILm4Aq-Qs44-IHN=s1004)

*Pressed states for: FAB Icon button Chip Segmented button*

> 图像说明：Four components shown in pressed state.

Pressed states **aren’t** inherited by communication, navigation, or some containment components:

- App bars
- Badges
- Bottom navigation
- Dialogs
- Menus
- Sheets
- Tabs

![Mobile screen showing entire app bar in pressed state is an error.](https://lh3.googleusercontent.com/8bVCWXh0UBdJ5DM8sfHzIAvuGmCKmsB4fGDwkTYsWjPikLKUqHRawljKiu1Lr5TEHtiA64ypq-mfJ05FNlB9ZLwjFKP0MXtIJPa9uzlDdVfFLQ=s1004)

*The individual components that are actionable within the app bar inherit pressed states, not the whole app bar*

> 图像说明：Mobile screen showing entire app bar in pressed state is an error.

### Behavior

Pressed states are initiated by user keyboard or voice input on an interactive element.

[▶ 观看视频：Activated states appear in user-initiated order](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fly2wqo0t-GM3-Foundations-Interaction-States-PressedBehavior-1-v01.mp4?alt=media)

> 图像说明：Enabled state activated to pressed state.

Pressed states can be combined with hovered, focused, activated, or selected states.

[▶ 观看视频：Activated states can be represented in combination with hover and focus](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fly2wrufa-GM3-Foundations-Interaction-States-PressedBehavior-2-v01.mp4?alt=media)

> 图像说明：Hovered state activated to a pressed state.

There may only be a single pressed state at a time in a layout.

[▶ 观看视频：A pressed state applied to one card at a time](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fly2wt4k8-GM3-Foundations-Interaction-States-PressedBehavior-3-v01.mp4?alt=media)

> 图像说明：Pressed state on one card at a time.

## Dragged

A dragged state occurs when a user presses and moves an element or component. Dragged states should be low emphasis, to avoid distracting users from their task.

Dragged states use a lower emphasis overlay. It can be applied to the entire component or to elements within a component.

Some components, such as list items, chips, or cards, can inherit elevation to signify a dragged state.

![List item shown in dragged state.](https://lh3.googleusercontent.com/RuZdNp7368oyU3Q9LRqA9uOsdTk4JeSOzPUJmTAOBcuYrkwL5I-TZkFn8sLs94CcNr24LapbcLlbyB7O1m_Cs9DSnViwMiBZPv8MYwRQL7kuMA=s1004)

*Dragged list item*

> 图像说明：List item shown in dragged state.

Dragged states **are** inherited by some containment and selection components:

- Cards
- Chips
- List items
- Sliders

![A chip and a card both shown in dragged state.](https://lh3.googleusercontent.com/D0HddbYLrMo3wFgywPYzwiU65QacBshED0MyyiybkF_mh-jKZVfbsd5QPDPmxZPSmcY85yaLiXMOyfAZxvtl5pK0P6DE8ADSg6WPKaqISby7=s1004)

*Dragged states for: Chip Card*

> 图像说明：A chip and a card both shown in dragged state.

Dragged states **aren’t** inherited by action, communication, navigation, or some containment components:

- App bars
- Badges
- Buttons
- Dialogs
- Menus
- Navigation bar, drawer, and rail

![Mobile screen with app bar in dragged state is an error.](https://lh3.googleusercontent.com/Jg6AQv4UQmbjmU_MVP5bb3roJxl41TOvzBaKdjw4YB9rFKQi-cidDbxM6DRAVBduh5ZfhIG8JvncYqw9XhJJRZCZQ1qUjxrScZ9txLXVx0c=s1004)

*Components like an app bar that require consistent placement should not inherit dragged states*

> 图像说明：Mobile screen with app bar in dragged state is an error.

### Behavior

Dragged states are initiated when users touch and hold elements, using an input method such as a tap or click.

[▶ 观看视频：A list item in a dragged state](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fly2wxglg-GM3-Foundations-Interaction-States-DraggedBehavior-1-v01.mp4?alt=media)

> 图像说明：Going through the states of a draggable list item:  enabled, hovered, dragged.

There may only be a single dragged state at a time within a layout.

[▶ 观看视频：Dragged state applied to one card at a time](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fly2wyr5e-GM3-Foundations-Interaction-States-DraggedBehavior-2-v01.mp4?alt=media)

> 图像说明：Cursor dragging cards one at a time.
