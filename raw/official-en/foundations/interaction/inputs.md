# Inputs

> 来源：https://m3.material.io/foundations/interaction/inputs ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

Inputs are devices that provide interactive control of an app. Common inputs include a mouse, keyboard, or touchpad.

_Updated: 2026-12-01T23:43:01.155Z_

## Tab 1

<!-- canonical tab URL: https://m3.material.io/foundations/interaction/inputs -->

- Design for touch, keyboard, and mouse interactions
- Embrace multiple input methods and gestures within your app

![Editing interface on a large screen device. The selected text is highlighted and the text cursor is visible.](https://lh3.googleusercontent.com/eBJ5ot5GTRVxBcFWYk9-g5GcRSm8240E0Vx68AMZ9mbf4FeijdA9S6h-86MpDPBxzlxSXUS0JLtvjX1pHFVKpSze5oJt5d-YnHiq39UWwkbb=s2048)

*Designing for inputs allows people to use the inputs they prefer, like a mouse to highlight text on a tablet*

> 图像说明：Editing interface on a large screen device. The selected text is highlighted and the text cursor is visible.

## External inputs for devices

People can use external inputs like a mouse, keyboard, or stylus with their phone, tablet, foldable, TV, laptop, desktop computer, or XR device. When someone connects an external input to their device, they expect it to behave in familiar and useful ways. Designing for different input methods can make a product more usable and accessible on all screen sizes.

### Common features of external inputs

#### Mouse

- Left and right click
- Mouse wheel
- Extra buttons

#### Trackpad

- Left and right click
- Gestures
- Haptics

#### Physical keyboard

- Replaces virtual keyboard
- Media keys
- Modifier keys

![A mouse with a scroll wheel.](https://lh3.googleusercontent.com/OfqLhGadHy00uKBi_VSW2yCbNqm6IFqlV-CGOeXj4G1PoaLhg1iZ-SaLYj24_WjFhQKeeiHGFbZD0DPYVCFb9JwiICxyN2FtSwh_EBrSsmg=s656)

> 图像说明：A mouse with a scroll wheel.

![A laptop keyboard with its trackpad highlighted.](https://lh3.googleusercontent.com/pT2XLw148wkOWtiFNyO5BQYwJB0r9J3j5MhnhR7ZNf6kvVDnwOL74jIpqAP5e0cSFnTCAi4KbXDHYDAY6CibFSFSuiGnXihru-bq2-9P_MA=s656)

> 图像说明：A laptop keyboard with its trackpad highlighted.

![A keyboard with its keys highlighted.](https://lh3.googleusercontent.com/1LygUYLSl7bme5bhksbfK5427qwggGXpdAKgd3DGhw3i6rwH_13tyt2nFx15eaLbsuxBrukiNCTMnsCjIHWW-RpHI-PBjEAtZSXaFWAI74nn=s656)

> 图像说明：A keyboard with its keys highlighted.

### Input device behaviors

Depending on the input device, designers and developers can implement behaviors that meet standard conventions and user expectations.

| Input device action | Anticipated behavior |
| --- | --- |
| Mouse and trackpad movement | Show a mouse cursor on the screen |
| Primary click | Treat mouse clicks differently than touch events |
| Secondary click | Activate context menus |
| Hover | Change component states |
| Highlight | Allow text to be selected by the mouse cursor |
| Mouse wheel and trackpad two-finger drag | Scroll list vertically and horizontally |
| Trackpad pinch | Zoom an element or page |
| Physical keyboard | Hide and show on screen keyboard |

## Mouse & cursor interactions

When an external mouse is used, a mouse cursor should be shown, regardless of the device type. 
A mouse may be connected to tablets, laptops, phones, foldables, and more. On some devices, it's possible to use an external input device simultaneously with touch input.

### Primary click

On devices that don't specifically recognize mouse input, the mouse cursor input is mapped to touch input.

A mouse click should demonstrate the same feedback as touch input. For example, showing a ripple to indicate a pressed state.

![A view of a display with a visible mouse cursor.](https://lh3.googleusercontent.com/Rw0Nj9q7DIDJodu-sTigu5v-A4pDjlMMQ5GF5QIt1oFw8vECF2TzsWeoReAm9HpTb_EFMuFLMAPm9aOqH6eNc4vbOt9j2rre49Oex-5Iapk=s1352)

*A visible mouse cursor is seen when the external input is connected*

> 图像说明：A view of a display with a visible mouse cursor.

### Secondary click

#### Context menus

The secondary button of an external input device should activate a context menu. The context menu shows additional options for the object that's clicked.

![A context menu pop up from a link with the options: Open link in new window, Save link as, Copy link address, and Inspect.](https://lh3.googleusercontent.com/xUUuXucTPgXbCa2-BLLz3wUL88IlQRKu2rpmkeU0bzzieOCNjr5wPU78Iw2OGuXv10De_Bcn10VYLmRl2Jnu9F_XwBryM98-pTN1_09TkfX-=s2048)

*The context menu should appear when right clicking with a mouse or trackpad*

> 图像说明：A context menu pop up from a link with the options: Open link in new window, Save link as, Copy link address, and Inspect.

### Hover

Help people discover interactive objects by enabling visual changes when using a mouse cursor. When the mouse rests on an interactive element, the hover state is a valuable cue for interaction.
Hovering with a cursor or stylus should also invoke tooltips when applicable.

![Icon button, floating action button, and menu items in their enabled and hovered states.](https://lh3.googleusercontent.com/Tg1f19dDsiIyvIEZ41fhXnw9XLAKCEHvleCSRPE1zpuisrnT3Glg3Hzmn8bWQx4wW0a1t9w1heIuY8La3Yx5nTqbt_U2r2QW9R0IacaONPA=s1352)

*Components without a hover state Components with a hover state change applied*

> 图像说明：Icon button, floating action button, and menu items in their enabled and hovered states.

### Cursors

Cursors appear when using external input devices like a mouse or trackpad. The cursor can change to communicate more information about interactive elements. See cursor code for [Android Views](https://developer.android.com/reference/android/view/PointerIcon) and [Jetpack Compose](https://developer.android.com/reference/kotlin/androidx/compose/ui/input/pointer/PointerIcon)

#### Pointer

By default, an external input control should be rendered as a pointer.

![A cursor rendered as a pointer.](https://lh3.googleusercontent.com/oO12oxPmAQsSR9-S4h62blkEdowjt4STtUiiaK23fNS2Nju5dGPBZ6VkaiMyj5lsoN0uP_dW77grO4GoN0q6iLwVFpwuBTcAfBfknxVxet4=s1352)

*A pointer provides a visible indicator for input controls*

> 图像说明：A cursor rendered as a pointer.

#### Hand

The cursor should appear as a hand to indicate links or linked images.

![A link cursor (hand) shown when hovering over a linked image.](https://lh3.googleusercontent.com/A5p-DeNwwfljvKDuk4bcrYWI8mk3DFAeOy1FdDAel4bUlLu7hyYxAHBr2FWwG5pMeUkErDA6WZ-q2ZFEoVlwQw9wHfCaXLeA2A3hAck3Bz8=s1352)

*The hand cursor is used for links and clickable images*

> 图像说明：A link cursor (hand) shown when hovering over a linked image.

#### Resize arrows

The cursor should change to resize arrows on the boundaries of resizable elements.

![A cursor at the edge of the screen as resize arrows.](https://lh3.googleusercontent.com/kAR-3etH0Qf3UzPLAPVe98IATUBGQxSu3Tls9vvYVpW90Ie1OU-aWyeeLECY7zFSnsF8dokYc8v55jETnlWVdjrQIKLoH5CmOxGthuGhq-kc=s1352)

*Resize arrows indicate an element can be resized*

> 图像说明：A cursor at the edge of the screen as resize arrows.

#### I-beam

The cursor should appear as an I-beam when hovering on text. When manipulating editable text, the following interactions apply:

- Single click places the cursor
- Double click selects a word
- Triple click selects a paragraph
- Single click deselects text and repositions the cursor

![I-beam cursor hovering over selectable text.](https://lh3.googleusercontent.com/8twWCsh8RNUeH0pnbGm8Gtz_6ZhsTVYWEdLkHCs1kYSJtdCE-XcpiIebvHIzaMx2AE_mE89IXYfHH9VyNk8o14ukdt9hSsHWaAeb4uhvReuG=s1352)

*An I-beam cursor indicates selectable text*

> 图像说明：I-beam cursor hovering over selectable text.

### Text selection

When selecting text using a mouse, trackpad, or stylus:

- Highlight the selected area using a single color
- Don’t show touch controls next to the highlighted area

![Highlighted text in a single color.](https://lh3.googleusercontent.com/tLsun-vRkHqqmuhdYauZRjI4zORt4Y7iy4tpvAxF7v9AfeOWkkQ7qB7RGj1IafBCIfhZWlwrXkwaZmPdINwXKI65iJu1Fc4-dr-20G6-Wr8IFQ=s1352)

*Selected text shows a visible highlight*

> 图像说明：Highlighted text in a single color.

### Text selection with touch control

When interacting using touch, always show touch controls, even if other inputs are connected.
When using a mouse, trackpad, or stylus, show the I-beam and context menu, even if it's a touch device.

![Touch controls are produced on selected text, with mouse and trackpad detected.](https://lh3.googleusercontent.com/SZiCTpN2tq17pC0_t6xYbsR_pieVSTMF_FYg3l6dp0i0zblcAqIDoJmMr1Lp1KDibWVBCp9HggnShkZg9YbB-i6lk4uB8Rh7DDWfuUkaexC1=s1352)

*When using a touchscreen to select text, show touch controls*

> 图像说明：Touch controls are produced on selected text, with mouse and trackpad detected.

![Selected text with a context menu, with mouse and trackpad detected.](https://lh3.googleusercontent.com/wMozkNpPEDMGOHDXQrovbfmKPXWYQ-F6jpxM0vgO3Riwhq5InVt5JrEMYGPNKIft2g1vyjj6vWwnxHICbzgpFoGbcRXmF-wn1AGsUtjcDXjM=s1352)

*When using a mouse, trackpad, or stylus to select text, use the right-click context menu*

> 图像说明：Selected text with a context menu, with mouse and trackpad detected.

### Stylus input

When using a stylus, cursors are usually not necessary, unless they communicate tool properties such as brush size or shape.

![A cursor rendered as a circle.](https://lh3.googleusercontent.com/PwKoBgol3BvAe2rcdvLym024zALtWfE1bL10IKlAzzVTLon3kNOf43Jn5f6K4jqfv3WrcdK1ukwBCPhSPJ8Ra-wrWupQYdtHPt536bL8NcMU=s1352)

*The circle cursor indicates the selected stylus tool and size*

> 图像说明：A cursor rendered as a circle.

## Mouse wheel & trackpad gestures

When an external mouse or touchpad is used, the mouse wheel and trackpad gesture allow more actions.

### Vertical scroll

When a cursor is positioned on a list, the mouse wheel and two-finger touchpad gesture should allow vertical scrolling of the list.

[▶ 观看视频：Scrolling a vertical list using the mouse wheel or trackpad gestures. Note that only the detail panel under the cursor scrolls.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwyimd28-GM3-Foundations-Interaction-Inputs-Guidelines-1-v01.mp4?alt=media)

> 图像说明：Stationary cursor over a scrolling field controlled by a mouse wheel or trackpad.

### Touch scroll & mouse text selection

Upon touch and drag gesture, the text area will scroll. With a mouse interaction, dragging in a text area will select the text.

[▶ 观看视频：On a touch screen, dragging upward scrolls the field down](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwyinkvl-GM3-Foundations-Interaction-Inputs-Guidelines-2-1-v01.mp4?alt=media)

> 图像说明：Animation of a swipe gesture to scroll the screen.

[▶ 观看视频：When using a mouse, dragging upward selects text and images](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwyioh3s-GM3-Foundations-Interaction-Inputs-Guidelines-2-2-v01.mp4?alt=media)

> 图像说明：Animation showing a dragging gesture with a mouse to select text and image.

### Horizontal scroll

People should be able to scroll horizontally using a mouse wheel or a two-finger trackpad gesture.

[▶ 观看视频：Carousels can scroll horizontally using a scroll wheel or trackpad](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwyipb8r-GM3-Foundations-Interaction-Inputs-Guidelines-3-v01.mp4?alt=media)

> 图像说明：A news feed of horizontally scrolling cards.

## Physical keyboard

When a physical keyboard is connected to a device, either externally or as a built-in laptop keyboard, people should be able to perform any actions that the virtual keyboard provides, and more.

### Show & hide virtual keyboard

A virtual keyboard should appear or hide in response to the presence of a physical keyboard.

![Text being entered into a field with no on-screen keyboard displayed.](https://lh3.googleusercontent.com/5bU6zJAxz5TihxJULfomhANbY9PfYBLpuzSE9dsIXbw7ntelGFf1H5q4w6W76GzyYZJhCLrssaqLi1LmhJdnRdRtm1Puota4MIIJqxZV_oSw=s1352)

*When a physical keyboard is attached, hide the virtual keyboard*

> 图像说明：Text being entered into a field with no on-screen keyboard displayed.

![Text being entered into a field with an on-screen keyboard.](https://lh3.googleusercontent.com/RqIXt9RWOvzkjopdsHtnfLmSkqxt4MOFS1P7SB8jPZ1jvY6skRGOiA2V-v10DWMit84rDkwCTL2mY_QZMFnjG05LZgc57jdOFLieCCqwnwbu=s1352)

*When a physical keyboard is removed, show the virtual keyboard*

> 图像说明：Text being entered into a field with an on-screen keyboard.

### Common keyboard interactions

#### Enter key

People typically expect the **Enter** key on a physical keyboard to be enabled to allow a common function like sending a message.

[▶ 观看视频：The Enter key typically triggers actions like sending a message](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwyiq9rm-GM3-Foundations-Interaction-Inputs-Guidelines-4-v01.mp4?alt=media)

> 图像说明：A message being typed into a chat, and sent using the Enter key.

#### Spacebar control

People typically expect the **Spacebar** (or available media keys) to be enabled to play and pause music or video.

[▶ 观看视频：Pressing Space usually pauses and plays media](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwyirw27-GM3-Foundations-Interaction-Inputs-Guidelines-5-v01.mp4?alt=media)

> 图像说明：A video being paused and resumed by pressing the Spacebar.

#### Tab focus

When people use a keyboard to navigate a page using **Tab**, the focus on interactive items must follow a logical order. On most pages, that means left to right, top to bottom.
When focused from a keyboard or other input device, the focused state includes a ring-like keyboard focus indicator.

![Tab focus is on “small,” 1 of 4 size options for sweatshirts in an online store.](https://lh3.googleusercontent.com/MBcPPeAKJXCcdLEPDDAHs7Inkoe03aDAfl6i7vDpwxOJ3CpxIosUZC7pGRXdD4KEYz54cfUd4KfXQn-tsz6PfgzewInzRtz9rtWxD-arHGXtZA=s1004)

*Tab focus includes a visible keyboard focus indicator*

> 图像说明：Tab focus is on “small,” 1 of 4 size options for sweatshirts in an online store.

![Tab focus is on “medium,” 1 of 4 size options for sweatshirts in an online store.](https://lh3.googleusercontent.com/VTf7Nx3yx7s2g1jfmqAxkYEria_bdqlcUY-hGcS9j_rgE_vWWzJv9AnlOxNvJvzrhXg8_0rb21jC3ZJNkkb_hWNBzLGyFYa3MzLk-75f4pudUg=s1004)

*The focused state moves elements as the person presses Tab on their keyboard*

> 图像说明：Tab focus is on “medium,” 1 of 4 size options for sweatshirts in an online store.

#### Escape key

People typically expect the **Escape** key on a physical keyboard to dismiss elements, remove focus, or clear selections.

[▶ 观看视频：The Escape key should dismiss any visible modal elements like menus, dialogs, or bottom sheets](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fm3%2Fimages%2Fmb9r9yci-G_Foundations_Interaction%2BInputs_1_IA_v04%20(1).mp4?alt=media)

> 图像说明：Escape key dismisses menu.

[▶ 观看视频：The Escape key should remove any visible focus indicators and set the focus order to 0](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fm3%2Fimages%2Fmb9rakzb-G_Foundations_Interaction%2BInputs_2_IA_v02%20(1).mp4?alt=media)

> 图像说明：Escape key removes focus indicator from icon.

[▶ 观看视频：The Escape key should remove the text cursor when typing, but should not remove already-typed text](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fm3%2Fimages%2Fmb9rbhsj-G_Foundations_Interaction%2BInputs_3%20_IA_v02%20(1).mp4?alt=media)

> 图像说明：Escape key dismisses text cursor and leaves text itself unchanged.
