# Scroll fields

> 来源：https://m3.material.io/components/scroll-fields ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-11-17T22:18:50.735Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/scroll-fields/overview -->

- Two different modes of input: scroll and input
- Three recommended sizes: small (1-2 digits), medium (3 digits), and large (4 digits)
- Can be finite or an infinitely looping list
- Can be combined to select different measurements and include multiple values

![6 variations of the scroll field at varying widths.](https://lh3.googleusercontent.com/Kxmp1AjmHePy6vfWGM3xMp1oeWfTMHxoq18ffE53tmTnoufQQw2Myuq6BKYqpq-J1J1Iutef-AeSPRjN-osclZwFNFNjABvBBrVAK7iYiDYNRA=s2048)

*Scroll fields come in three sizes: small, medium, and large*

> 图像说明：6 variations of the scroll field at varying widths.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460/material-3-design-kit) |
| WIZ_IMPLEMENTATION | Wiz: Expressive | Unavailable | — |
| Jetpack Compose | Jetpack Compose: Expressive | Available | [打开](https://developer.android.com/reference/kotlin/androidx/compose/material3/ScrollField.composable) |
| Android / MDC | Android Views: Expressive | Unavailable | — |

## M3 Expressive update

The scroll field was introduced in the expressive update. More on M3 Expressive

## Specs

<!-- canonical tab URL: https://m3.material.io/components/scroll-fields/specs -->

## Tokens & specs

Select a component variant below to see its elements, attributes, tokens, and their values. [Learn more about design tokens](/m3/pages/design-tokens)

_Interactive component token table (component tokens) archived as `raw/source/dsdb/TOKEN_TABLE.42f95ef205743188.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Anatomy

![Diagram identifying the 6 elements of a scroll field.](https://lh3.googleusercontent.com/_NTkAt_axDuVG4sy4o87lZfqjqmR-wFZmhntpyM48JNOHszQutdTnN2P6ZmkY6lEeYLNx_iRIOlr0zkMqVIlhlrEeuMs6xwE4UaDzmUsPX4=s2048)

*Scroll field container Inactive number Active number Selected scroll field container Selected active number Cursor*

> 图像说明：Diagram identifying the 6 elements of a scroll field.

## Color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens)

![Side-by-side light and dark diagrams indicating the 6 different color elements of a scroll field.](https://lh3.googleusercontent.com/QSedqWaqWD9RnylsY_nMtGvaCj4vRMw0_5yRV5D7L6OMRrQM-UAWmfNabWEeM6gzkh-oCTqSr24Un0fIwmPZQ2ncoi_Df4AjAVB0GVilFnWo=s2048)

*Scroll field color roles used for light and dark themes: Surface container lowest Outline On surface Primary Primary Primary*

> 图像说明：Side-by-side light and dark diagrams indicating the 6 different color elements of a scroll field.

## States

![Side-by-side light and dark diagram showing the 8 interactive states of scroll fields.](https://lh3.googleusercontent.com/p1dPFIVt-Rcxi8oqlvQNn0VSKp7RkNWUZAiZyO4YRhX7cNWASmuKmhCTwMvVqmFOxrx2X4gJTWCS3YgJyPcF_Zdoc6wn3GTwPleVVtejnzw=s2048)

*Enabled (inactive) Hovered (inactive) Focused (inactive) Disabled (inactive) Enabled (active) Hovered (active) Focused (active) Disabled (active)*

> 图像说明：Side-by-side light and dark diagram showing the 8 interactive states of scroll fields.

## Measurements

Scroll fields hug the contents by default, down to a minimum width and height per size. In larger windows, the fields can fill the container instead, or have a custom fixed size.

![Diagram of width and height measurements for scroll fields, by number of digits.](https://lh3.googleusercontent.com/Vwd79EDzb-Dl0_TlVuHorLgACJ4nHhmJK-Si9MjXLCjdTLBKkhUhz7jca0D9rCcESsC-aiadUHZgRtJ639cdyffGCIcCddM6J8M5jLPRXr-5Jg=s2048)

*Small (1-2 digits) Medium (3 digits) Large (4 digits)*

> 图像说明：Diagram of width and height measurements for scroll fields, by number of digits.

## High contrast

High contrast mode is an accessibility feature that aims to maximize legibility by using a limited color palette, like black and white. [Learn more about high contrast](/m3/pages/color/how-the-system-works#0207ef40-7f0d-4da8-9280-f062aa6b3e04)

![Two fields, one with scroll and one with direct input, using high-contrast mode.](https://lh3.googleusercontent.com/YXU0p0oVV0tEI0cpA4O5O4ydgnGWI9RHaoXcJzrpjLtc6c2yBgC7FQH9T1dkCIQWOlYsmKeCKVYo8JA-P9HzUUB1JzgCSxoqRsUkEugRmWRgSA=s2048)

*Scroll field in high-contrast mode*

> 图像说明：Two fields, one with scroll and one with direct input, using high-contrast mode.

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/scroll-fields/guidelines -->

[▶ 观看视频：Scroll fields provide a flexible, focused way for people to input or adjust specific measurements and numeric values](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmugsv6yd-GM3%20-%20Scroll%20Fields%20-%20Guidelines%2001%20-%20IA%20-%20v01.mp4?alt=media)

> 图像说明：Close-up of a scroll field component selecting height.

## Usage

Scroll fields are an expressive way to select from a list of options. They're best used for numbers, but can be customized to many different use cases.

![Fitness app with scroll fields used to set desired heart rate.](https://lh3.googleusercontent.com/HkQ7rBrnJInK1J0PCGLm1qy8jNkyh4fcZZEXbc8lBUbsO0FWRSkGFWo6Vh26PaatmQY8Bnl4RhLMa8wTYBCZ2skWZE0nv_htnxr_1yfsT0V8dw=s1352)

*Scroll fields are best used for choosing from a list of numbers*

> 图像说明：Fitness app with scroll fields used to set desired heart rate.

Scroll fields can be used for time selection, as well as other units of measurement like distance, weight, or temperature.

![UI displaying scroll fields setting temperature.](https://lh3.googleusercontent.com/H3Bjr4QGPtszquoAMEHpR94URdhyjMjdhvolXxEHhT1C-hQ4nGdvftjVPR6zMPGIRZRZFv2rwuDr_zANJZrlpXl8adD-DaPagR9fevPW6wqIxA=s1352)

*Temperature can be set through paired scroll fields*

> 图像说明：UI displaying scroll fields setting temperature.

Use scroll fields alongside other controls, like button groups, to set more specific filters or add greater choice.

If using scroll fields to choose time, use a time picker instead.

![Bottom sheet with an alarm using scroll fields for time, along with button group options for date of week.](https://lh3.googleusercontent.com/DqkLeyJ_XnwiZYrc0kJksdl5w12iojb5P1hpywkTbT1XJSXk086Tq9Ue3oNoaZhnakHInR8HWbKYefn9YNG_eOlsaNhT7JLHpjAuHlEzECo=s1352)

*Scroll fields can be used along with options for day to add precision*

> 图像说明：Bottom sheet with an alarm using scroll fields for time, along with button group options for date of week.

Multiple scroll fields can be placed side by side. If each scroll field is tracking a different value, clearly label each field.

![A timer with three scroll fields aligned to hours, minutes, and seconds.](https://lh3.googleusercontent.com/P7UXN2_odBz8kvAQpdOnlYY-ngai-mCHWVD-A2_Oa4axGyzIfREXUVF6N9hCxR5DKotQv3hFngq3bciqTLOgb8lxgsGFY7RRB5LWI7rCH02yaA=s1352)

*Add labels to scroll fields affecting different values*

> 图像说明：A timer with three scroll fields aligned to hours, minutes, and seconds.

### Support keyboard input

For accessibility, scroll fields should have an option to swap to text input for keyboard users. Place this button near the scroll field.

In scroll time pickers, this button is built-in.

![Fitness app displaying a field for calories through scroll, with a keyboard icon to switch to text input.](https://lh3.googleusercontent.com/j_8m4pDF-AGScagvi2JRLqOjVw0y-zupiztSNq9WSVr-6UZuUwrGoEcBql40CCf1KphmBsXeoPCDSuKBLWCF3EvWC2-sx6RWSFZZqAq-ePoJKw=s1352)

*When scroll fields are present, the keyboard icon allows switching to text input*

> 图像说明：Fitness app displaying a field for calories through scroll, with a keyboard icon to switch to text input.

## Anatomy

The scroll field has different parts that can be customized.

![Diagram of scroll field listing container, inactive value, and active value.](https://lh3.googleusercontent.com/EZbDBXz1W5-zRvoCqe6dRIdVnxClM2siwOrqaHrwTtwGvw_EGIw_pXQVrg32xQNXvvbHWkoUQBFvcobsFyT8ABJSc_psTa7PJTkZ2kWx4BumJg=s1004)

*Scroll field container Inactive value Active value*

> 图像说明：Diagram of scroll field listing container, inactive value, and active value.

![Diagram of scroll field elements with an active value and a container using a highlight and cursor.](https://lh3.googleusercontent.com/ePa27bCLeWrFzpONaNGjm5Ipuor_zIDODxZziA0sgU6UlS9pKjswYGsA7fixaurhht63ofCjSygxrJfVh6WPP5hIAjbBLrrIeseB5wtDQRpG=s1004)

*Selected scroll field container with highlight Selected active value Cursor*

> 图像说明：Diagram of scroll field elements with an active value and a container using a highlight and cursor.

## Behavior

### Scrolling

To scroll between values in a field, swipe the field, or tap the inactive value above or below to navigate to it.

[▶ 观看视频：Scroll through values by swiping or tapping the inactive values](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmugsxvyc-GM3%20-%20Scroll%20Fields%20-%20Guidelines%2009%20-%20IA%20-%20v01.mp4?alt=media)

> 图像说明：ISO values are listed on a camera app, with inactive values scrollable by swiping or selecting the values themselves.

### Motion

Scrolled items snap to always be vertically centered. The active value is darker with an increased font size.

[▶ 观看视频：The item in the center of the container snaps into place](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmugt1cdm-GM3%20-%20Scroll%20Field%20-%20Guidelines%2010%20-%20IA%20-%20v01.mp4?alt=media)

> 图像说明：Month and day in separate scroll fields being used for date selection.

### Input behavior

When text input is selected, the numeric or standard keyboard can be used to select values.

For strings, the selection should auto-complete based on the initial character entered.

Any errors should appear below the scroll fields, and should highlight the incorrect value.

[▶ 观看视频：Choosing text input swaps the focused scroll field to a text field](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmugt5bp2-GM3%20-%20Scroll%20Field%20-%20Guidelines%2011%20-%20IA%20-%20v01.mp4?alt=media)

> 图像说明：UI for logging water shows numeric values added by keyboard after first selecting keyboard icon.

## Sizing

Material recommends only using up to four digits in scroll fields. However, more digits can still be added as needed. There are three size options with their own minimum widths:

- Small (1-2 digits): 100dp
- Medium (3 digits): 144dp
- Large (4 digits): 186dp

![Three different sizes of scroll fields: small with 2 digits, medium with 3 digits, and large with 4 digits.](https://lh3.googleusercontent.com/aGgJBI0FiG-JSXGQdknAopDJ5txBE64BGt5wksqA1ywcR3cokW88zMWtaPGv3WXgiSavkbw8tN_rnQwyIh97ewg79JikiBRd_FQMFAaPZWC-5Q=s2048)

*Small (1-2 digits) Medium (3 digits) Large (4 digits)*

> 图像说明：Three different sizes of scroll fields: small with 2 digits, medium with 3 digits, and large with 4 digits.

Avoid very long lists in scroll fields, such as consecutive numbers with five or more digits. Values should be quick to scroll to.

To avoid excessive scrolling time, add intervals between values, or use a different component for precise entry, like a text field.

![A banking app set to transfer money with the dollar amount running to five digits on a scroll field.](https://lh3.googleusercontent.com/D2wvInvYu0642yEdHB61yssdw6NQjHOyp3HHG_D4PnrctTgFZGjXH6xQIYmcW81IG16N9UdrYKU646-9ieH9-rTow0ETt82PtyLhuHEtmzSM=s1352)

*Using five or more digits implies a long scroll time, unless values aren’t consecutive*

> 图像说明：A banking app set to transfer money with the dollar amount running to five digits on a scroll field.

## Placement

### Inline is preferred

Whenever possible, place scroll fields inline with content. When scroll fields are inline, people can easily see surrounding content.

![Camera app showing values for aperture and shutter speed above a scroll field to select ISO value.](https://lh3.googleusercontent.com/v2ggccoszPaka1BnhtZtBLr3qS8ZREGtZbchix74d87opnXUgyneGrsvByBIZYfLLP-aa-IgQItVD8EwPU1dheujWkDtIC8DYqjxTW5Ef2p6=s1352)

*Inline scroll fields are ideal for multiple values that should be set together, like ISO, shutter speed, and aperture camera settings*

> 图像说明：Camera app showing values for aperture and shutter speed above a scroll field to select ISO value.

### Non-modal dialog

When scroll fields can’t be placed inline, use a popup container like a non-modal dialog.

![An option to select a “custom amount” produces 2 scroll fields as a non-modal dialog to select total amount in ounces or liters.](https://lh3.googleusercontent.com/TKMOAa-kLccF9CMLr07wuvH2flRgv1Y98W3GZmIJNB57WggsUhS2K_FdlPax98vHJ52pSFxKuyataNGK8ULm8HRsL5rYHJtGCzt6L1h-qYPy5g=s1352)

*When space is limited, scroll fields can be placed in a non-modal dialog*

> 图像说明：An option to select a “custom amount” produces 2 scroll fields as a non-modal dialog to select total amount in ounces or liters.

### Modal dialog

Modal dialogs should be used rarely, when the UI is too cluttered for a non-modal dialog.

![A modal listing temperature settings through two scroll fields.](https://lh3.googleusercontent.com/w0QM2gP9jcSx7AO5uPUy3jb37XTBU61QaYZT6DdHApsyUp7DmgVS64RUniZDgykWR0_HmnVGziHPvnAzyp2VN-vIhtxTj73xG-Or9kvM6PcqYQ=s1352)

*Scroll fields can be placed in modals if needed*

> 图像说明：A modal listing temperature settings through two scroll fields.

## Adaptive design

On larger screens, consider increasing scroll field height and width to more comfortably fill the containers they’re placed within.

[▶ 观看视频：A taller and wider scroll field better fits the larger layout](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmugtau30-GM3%20-%20Scroll%20Field%20-%20Guidelines%2017%20-%20IA%20-%20v01.mp4?alt=media)

> 图像说明：Scroll fields adapt to smaller or larger device size, filling the space.

### Customizations

Scroll fields can be customized to have a fixed size, or to adapt in size depending on the space they’re placed in. To preserve usability:

- Visually crop inactive values to indicate that more values are available by scrolling
- Corner radius shouldn't be less than 16dp

![Custom widths for a scroll field.](https://lh3.googleusercontent.com/ATC6D-f3luiK9rlS4m-q5_fxnG-1yeFqriHjOhbpuDnZBndOsm8rFr4sZu4ntHQc1kvJUrb2KVKdMqRd60xDLrHsjv40O13U8uVd3kNbH8A=s2048)

*Scroll fields are customizable to fit panes of any size*

> 图像说明：Custom widths for a scroll field.

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/scroll-fields/accessibility -->

## Use cases

People should be able to use assistive technology to:

- Select or enter values and units of measurement
- Enter measurement selection manually using input fields

## Interaction & style

### Include both swipe & text input options

Any scroll field needs a way to also input text with a keyboard, like a toggle button next to the scroll fields, or a separate text field.

Material's scroll time picker has a built-in button that toggles to an input time picker. Consider using a similar pattern.

[▶ 观看视频：Scroll fields are always paired with an input toggle in time pickers to allow text input](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmuguspn0-GM3%20-%20Scroll%20Field%20-%20Guidelines%2011%20-%20IA%20-%20v01.mp4?alt=media)

> 图像说明：The keyboard toggle on a scroll field activates input mode and allows direct entry of liters.

### Targets

Targets for inactive values need to maintain a minimum height of 48dp, which stretches outside the container by default.

![Diagram showing scroll field’s tap targets.](https://lh3.googleusercontent.com/flMmmsJ0RZrtqCoMWA3Isye1BPzdzUhHqNQBAvAuwHw9ON67x9NLWIe9r272cDUXlLU_A8YRa9Ink7E7zkleAg5e73PjsocvMutvPWavBE0=s1352)

*All inactive values present should have a minimum 48dp height*

> 图像说明：Diagram showing scroll field’s tap targets.

## Keyboard navigation

| Keys | Actions |
| --- | --- |
| Tab | Focus lands on scroll field |
| Space or Enter | Activates the scroll field |
| Up / Down | Selects option above or below in scroll field’s list |
