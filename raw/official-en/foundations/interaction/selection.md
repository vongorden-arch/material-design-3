# Selection

> 来源：https://m3.material.io/foundations/interaction/selection ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

Selection is how people interact with UI elements or choose which items to act on

_Updated: 2026-11-30T22:14:35.585Z_

## Tab 1

<!-- canonical tab URL: https://m3.material.io/foundations/interaction/selection -->

- Selection is shown through changes to surface color or other visible elements
- An entire component can be selected, or just certain parts in a component
- Selection can be performed via tap, cursor, keyboard, or voice

## Resources

| Type | Link | Status |
| --- | --- | --- |
| Design | Design Kit (Figma) | Available |

## Selection indicators

Selections are displayed using a check mark icon, a checkbox component, a change in surface color, or a combination.

Selections are inherited by the following components:

- Cards
- Checkboxes
- Chips
- Data tables
- Icon buttons
- List items
- Menu items
- Pickers
- Radio buttons
- Segmented buttons
- Sliders
- Switch

![Seven types of selected components.](https://lh3.googleusercontent.com/VbexF6FFLYE55-YZgRto479WylJgOSGqtiZ9ZxGxnrYDwEYUGl89JC16ukOazSOn6rMATxYx3sIyM9errOkW3DThRJBc78eRfUOooh_DGHF3ow=s2704)

*Selected components: Segmented buttons Chips List items Checkboxes Radio buttons Switch Slider*

> 图像说明：Seven types of selected components.

The following components use an active indicator to represent which item is currently selected:

- Navigation bar
- Navigation drawer
- Navigation rail
- Tabs

The color and shape of the active indicator varies between components. In these components, only one item should be selected at a time.

![Tabs and navigation drawer with one destination item selected. Selection is identified with an active indicator.](https://lh3.googleusercontent.com/MMUEowGgWsYRCwcCScql9o9GGQ86k7Yv-NHgCUE1Vf7pEg06-HNb-80WCpHSSOIe8rgefQLkuX48IAQQN2qSdHKCwvLg8wvN4GvuDHSfbJm-=s1352)

*Selected components with active indicators: Tab Expanded navigation rail*

> 图像说明：Tabs and navigation drawer with one destination item selected. Selection is identified with an active indicator.

## Types of selection

### Touch

On touch devices, select items using:

- Long press touch or two-finger touch
- Selection shortcut, if available, such as tapping an avatar

[▶ 观看视频：Items in a list selected via touch](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwvoyebi-GM3-Foundations-Interaction-Selection-Guidelines-1-v01.mp4?alt=media)

> 图像说明：Touch used to select 3 list items one after another.

### Entering & exiting selection mode

To select an item and enter selection mode, long press the item or use a shortcut, such as tapping the item’s avatar. To select additional items, tap each of them.

To exit a selection mode, tap each selected item until they’re unselected, or tap an action on the toolbar.

[▶ 观看视频：Entering and exiting selection mode](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwvozn9v-GM3-Foundations-Interaction-Selection-Guidelines-2-v02.mp4?alt=media)

> 图像说明：List items are tapped to select and unselect them.

### Larger selections

To select multiple items simultaneously, long press and drag across items. Don’t use this gesture combination if it's already in use to pick up and move items, like cards.

[▶ 观看视频：Long press and drag can be used together to select items in batches](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwvp1iai-GM3-Foundations-Interaction-Selection-Guidelines-3-v01.mp4?alt=media)

> 图像说明：Long press and drag used to select multiple images in a photo feed.

[▶ 观看视频：If the long press and drag combination is already in use to pick up and move components, like cards, then the combined gesture can’t also be used for selecting items in batches](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwvp2p5n-GM3-Foundations-Interaction-Selection-Guidelines-4-v01.mp4?alt=media)

> 图像说明：Long press and drag combination used to move cards, but can’t be used to batch select items while in use.

### Click

On desktop, checkboxes are always visible when selection is the primary activity. When selection is secondary, checkboxes (or other indicators) are displayed:

- As a single checkbox for that item on hover
- For all items after one item is selected

To make a selection, hover over an item to reveal a checkbox. The checkbox can then be clicked.

[▶ 观看视频：Checkboxes are visible by default in this table because selection is a primary activity](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0b935j3-GM3-Foundations-Interaction-Selection-Guidelines-5-v01.mp4?alt=media)

> 图像说明：Checkboxes being selected and unselected.
