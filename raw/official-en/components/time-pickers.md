# Time pickers

> 来源：https://m3.material.io/components/time-pickers ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-11-23T18:36:53.462Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/time-pickers/overview -->

- Time pickers can be placed on a page, embedded directly within lists and sheets, or presented as modals
- Use **scroll pickers** inline, **dial pickers** in a modal, and have an option to swap these to **input pickers** for text input
- Can adapt to 12-hour and 24-hour time, horizontal or vertical orientations
- Only use for selecting hours and minutes
- Make sure time can easily be selected on a mobile device

![A scroll time picker, with the ability to select day of the week, next to a 12-hour dial time picker.](https://lh3.googleusercontent.com/WGUprkAuiGE6Yr1XS9w1Qt7Xhm88sxexgkul3hYrSzZqsJvvDfqS6Qi0RWhIuZN_AzQ-A2J3R1BfcpD7AUivEX2JYP-BKh7GaHhMt9CZ5vJ3MQ=s2048)

*Time selection can be paired with day of the week and accessed through multiple inputs*

> 图像说明：A scroll time picker, with the ability to select day of the week, next to a 12-hour dial time picker.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| LIT_IMPLEMENTATION | Web: Expressive | Unavailable | — |
| LIT_IMPLEMENTATION | Web | Unavailable | — |
| Flutter | Flutter | Available | [打开](https://api.flutter.dev/flutter/material/TimePickerDialog-class.html) |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |
| Android / MDC | Android Views (MDC-Android) | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/TimePicker.md) |
| Jetpack Compose | Jetpack Compose: Expressive | Available | [打开](https://developer.android.com/reference/kotlin/androidx/compose/material3/VibrantTimePickerDialog.composable) |
| Android / MDC | Android Views (MDC-Android): Expressive | Unavailable | — |
| Jetpack Compose | Jetpack Compose | Available | [打开](https://developer.android.com/develop/ui/compose/components/time-pickers) |

## M3 Expressive update

The expressive update added the scroll time picker variant, updated shapes, and updated color styling to all variants. [More on M3 Expressive](https://m3.material.io/blog/building-with-m3-expressive)

> Note: star Note: In Jetpack Compose, the Expressive styling is called "vibrant"

**Oct 2026**

Variants and naming

- Added **scroll time picker**
- Updated **input time picker** and **dial time picker** with expressive styles

Expressive styles

- Higher contrast on hour and minute fields, and dial selector
- Expressive button shape, color, and behavior for AM and PM buttons
- Removed **select time** label

![Expressive variants for time picker: scroll, input, and dial.](https://lh3.googleusercontent.com/rY2Q1QNrh2lRO5443KzA34v6gb0wOFboJYE-eW_8neAxzRxlQw1yqUTEexYS2W6V2jrVKC_1QgfdTsmGSrpFXNBbidKCxEgCsbM4B2xx4SUCYw=s2704)

*The expressive update added scroll time pickers , and updated input and dial time pickers*

> 图像说明：Expressive variants for time picker: scroll, input, and dial.

## Differences from M2 to M3 baseline

- Color: New color mappings and compatibility with dynamic color

![Time picker’s old color mappings. The selected hour of 7 and AM text is purple, on a purple background.](https://lh3.googleusercontent.com/NFgPP9w9yh9-ZxZ5gLA0Wh-SXsechSvgGQxRLjMkXeQ-XXhvNz4Tk5j5K8Swr0d7Bz8mCfP1HmqHFDnLPGruMHJ_MIitYq1Wnt8v_roUykJMVw=s1004)

*M2: Time pickers had different color mappings*

> 图像说明：Time picker’s old color mappings. The selected hour of 7 and AM text is purple, on a purple background.

![Time picker's new color mappings. The selected hour of 7 and AM text is black, with different background colors.](https://lh3.googleusercontent.com/1wLfKTfayu3yrhYEQXGEPwB4uKnZmeMviMPOzNSCZJAC4u1JBq-DKFElfI5XXwtcp16tRp47M9mIKYv6y3OM3ocXqcsiUDwWZ-BDD_Qh8nxE=s1004)

*M3: Time pickers have new color mappings compatible with dynamic color*

> 图像说明：Time picker's new color mappings. The selected hour of 7 and AM text is black, with different background colors.

## Specs

<!-- canonical tab URL: https://m3.material.io/components/time-pickers/specs -->

## Expressive variants

Scroll time picker was added in the expressive update. Input and dial time pickers have updated visuals.

![Three expressive variants: scroll, input, and dial time pickers.](https://lh3.googleusercontent.com/5O5_jBMYyjbwAhqegI6YjI_BoZfv4fjK5zcB0RgJyASnE12T4HmAtoN2m1g6XRWS8ylN_TwTfcjcvEXiMMHunqNbmGkkieWPu-oAkdJNcX2a=s2048)

*Scroll time picker Input time picker Dial time picker*

> 图像说明：Three expressive variants: scroll, input, and dial time pickers.

## Baseline variants

Baseline variants for input time picker and dial time picker are no longer recommended. [Jump to baseline time picker specs](/m3/pages/time-pickers/specs#298a79d2-01ae-42ac-bbf0-ec89cecd7d6e)

![Baseline versions of input and dial time picker.](https://lh3.googleusercontent.com/jleceY4Qt4ejjOMlAJfK8paDociqr-5dQ-CTfzr0nNBNcu1cSRZuJnIb6YCBnzjn-Krh4e7QspZDvElBmYekhGV-jX4m-IhdnCpiuNgXc4kx=s2048)

*Baseline time pickers are no longer recommended: 1. Input time picker 2. Dial time picker*

> 图像说明：Baseline versions of input and dial time picker.

| Variant | M3 | M3 Expressive |
| --- | --- | --- |
| Scroll time picker | -- | Available |
| Input time picker | Available | Available |
| Dial time picker | Available | Available |

## Configurations

### Behavior: Inline or modal

Expressive scroll and input time pickers can be placed inline with page content. Baseline input time pickers are only available as modal.

#### Scroll time picker

![Inline and modal scroll time pickers. Modal has text buttons for OK and Cancel.](https://lh3.googleusercontent.com/WJMUtvDzRttZHlsSFhk85iQLuQWdrp_24I8g0DCi3RUSmqumdd9uuAXuWPGmbr7Iz9rTAr7pLq1CB-m_pqLchn1Wog43PlPIvcqsHmTJyEGX_w=s2048)

*Inline Modal*

> 图像说明：Inline and modal scroll time pickers. Modal has text buttons for OK and Cancel.

#### Input time picker

![Inline and modal input time pickers. Modal has text buttons for OK and Cancel.](https://lh3.googleusercontent.com/STmWmsa55hBHGqvS6bchEfAQWuHWllT9UApDloKKZ6xU5K4_jDKYV13ZpZEyu3W2u8UQbp6Dn_mVFqQAVVZtV3su8jncqhXHWmOeeHZ4tbq9rA=s2048)

*Inline Modal*

> 图像说明：Inline and modal input time pickers. Modal has text buttons for OK and Cancel.

#### Dial orientation: horizontal or vertical

![Comparing vertical and horizontal dial time pickers.](https://lh3.googleusercontent.com/BpALszuJPzlM_TJzeYUJboIdjVDUL6IMOZgNpM1yoC791jkvVlt8toDLJcqKoLIoSPdN7HOQAG_Y3KMvocwhL3rIVFSelwVckNDlS8z0b3jP5Q=s2048)

*Vertical layout (default on mobile) Horizontal layout*

> 图像说明：Comparing vertical and horizontal dial time pickers.

#### Time length: 12-hour or 24-hour

24-hour time pickers don’t have the AM or PM buttons, so are have a smaller width when modal. Dial time pickers have an outer dial for 0 to 11, and an inner dial for 12 to 23.

##### Scroll time picker

![2 24-hour scroll time pickers with vertical and horizontal layouts.](https://lh3.googleusercontent.com/jToJFGNTxBNJQS2dJpv6dFsId5XhK4PG7H97HK9WWBndUy__rWgrLJzh3N8hGOk63H3xIoWjPuigVvUVybKmC-8uBQ1VjREO5rONaFK5G2tZ=s2048)

*Inline Modal*

> 图像说明：2 24-hour scroll time pickers with vertical and horizontal layouts.

##### Dial time picker

![2 24-hour dial time pickers with vertical and horizontal layouts.](https://lh3.googleusercontent.com/ssXWi08YaBOrEFHSLVGa6Nh0SfHwDjhH8BScMhkvpgY_5Srv1v3OBl-sSEstiipdrb1zd9SzP060js7miFm_avgZjS-00boEKa_sOZB5uHpr=s2048)

*24h dial in vertical layout (default on mobile) 24h dial in horizontal layout*

> 图像说明：2 24-hour dial time pickers with vertical and horizontal layouts.

##### Input time picker

![12-hour and 24-hour input time pickers.](https://lh3.googleusercontent.com/76uCVNZ-yvVdbni8G3jiBdCXvDEXU_CHyK8no2pUUgFp4tt24rpAVK3afPvLsPjAKQk5G1m60dYGBoag74cS3fpJ2BL8pHxVBuG4LjWEGsWN=s2048)

*Inline Modal*

> 图像说明：12-hour and 24-hour input time pickers.

| Category | Configuration | M3 | M3 Expressive |
| --- | --- | --- | --- |
| Behavior | Inline | Available (input only) | Available (input & scroll only) |
| | Modal | Available | Available |
| Time length | 12-hour, 24-hour | Available | Available |
| Dial orientation | Horizontal, vertical | Available | Available |

## Tokens & specs

Select a component variant below to see its elements, attributes, tokens, and their values. [Learn more about design tokens](/m3/pages/design-tokens)

_Interactive component token table (Time pickers) archived as `raw/source/dsdb/TOKEN_TABLE.39f4b152dd9bd292.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Anatomy

### Scroll time picker

![Diagram identifying the 4 elements of a scroll time picker.](https://lh3.googleusercontent.com/mGunN-W1R_HfwPEqnk1NXkcwny2sbZgy9--O8SlOhm3u1zbXUV6jreMuXJOPpg0INf14pJr5U-oDnb6OZLuvbVL_9igdkofUdZBj5WveGjpJ=s2048)

*Scroll field Separator Period selector Input mode toggle*

> 图像说明：Diagram identifying the 4 elements of a scroll time picker.

### Input & dial time picker

![Diagram identifying the 13 elements of a dial and input time picker.](https://lh3.googleusercontent.com/romTeX8K3RQ6Zv7xwRLhaMu8mIcXhI4doxw4IxK6V8GHGA_wcZWI90GwX9Vu8R7BUMVuGzUu2owpct5S6i34o8JEG-qrsNz2m33dkKg0SFGqKQ=s2048)

*Scroll field Selected active value Separator Container Toggle label button Period selector label text Clock dial selector center Clock dial selector track Text buttons Icon button Clock dial selector container Clock dial label text Clock dial container*

> 图像说明：Diagram identifying the 13 elements of a dial and input time picker.

## Color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview)

### Scroll time picker color

![Side-by-side light and dark diagrams identifying the 9 different color elements of a scroll time picker.](https://lh3.googleusercontent.com/wXR4kHMp4cDTdgKS8bn0dDwlyfhJeoEruz5zF0FUiTW-gyXZwPS3MW7BKOaVyyb0mDiF73khC2ROudjGNihZKNAfDFH_Mm1NlOpoDeFOSgTh=s2048)

*Scroll time picker color roles used for light and dark themes: Surface container lowest On surface On surface Outline Primary container On primary container Surface container lowest On surface variant On surface variant*

> 图像说明：Side-by-side light and dark diagrams identifying the 9 different color elements of a scroll time picker.

### Dial & input time picker color

![Side-by-side light and dark themed diagrams identifying the 13 different color elements of a dial and input time picker.](https://lh3.googleusercontent.com/-iRjxk5GhJ_pQEz1IQZa9hCpYEx0n7LJw-nKhB38pqESNAfUWr1myTMiCogeEfXvOV-fnAgLvcWDGYqaH_Gze93Yi3_CTSKZF-eZe6fkMkar=s2048)

*Dial and input time picker color roles used for light and dark themes: Primary Primary On surface Surface container lowest Primary container On primary container Surface container lowest On surface variant Surface container lowest On surface Primary On surface variant Primary*

> 图像说明：Side-by-side light and dark themed diagrams identifying the 13 different color elements of a dial and input time picker.

## States

![Digram showing the 4 interactive states of a time picker, in both light theme and dark theme.](https://lh3.googleusercontent.com/V7IXWklQbXo4Jg8E4nUTbtTArjbwUtG-PU9g5cPM6b2VEz5EYe5atvi5EgEo-oXdfevqJy_JCsQgkVcJEFchzYQp2WlTLJUpp3Lb9G_r4kWU=s2048)

*States for scroll (default), text input, and AM/PM buttons: Enabled Hovered Focused Pressed Disabled Error*

> 图像说明：Digram showing the 4 interactive states of a time picker, in both light theme and dark theme.

![Digram showing the 3 interactive states of a time picker’s clock dials, in both light and dark theme.](https://lh3.googleusercontent.com/sqTMOvffpd1tTAz3KGmA7IeIA9wL1cGGKqCw-_6z_eceOe3F0UHL3laE1dAQMRrFwEJS_bj8jJE7Owd2KTGxfBGbEip0V8hGMIpN5ZMD1NJP=s2048)

*States for clock dials: Enabled Hovered Focused*

> 图像说明：Digram showing the 3 interactive states of a time picker’s clock dials, in both light and dark theme.

## Measurements

### Inline time picker (input & scroll)

![Diagram of scroll time picker measurements.](https://lh3.googleusercontent.com/vg3dkSOy9rvUAC_iJXjMhHe5_IhLFwbbTgDFPbUjaXl3l2NoFLKS7uV8EOa_deO3Cr-_xW3qswHKS6QbGw0vH5o4L81V5xkQWW0J9vYDvWM=s2048)

*Scroll time picker padding and size measurements*

> 图像说明：Diagram of scroll time picker measurements.

### Modal time picker (input & scroll)

![Diagram of input time picker measurements.](https://lh3.googleusercontent.com/iwmHRH_xoTMazmYovn6eAyvCabFEaslEBOmeUxzyjQoy7ZG38U4puvDJ44lJinSaZMbu6WNM-iE3HaND7jzOx4xX0fnmXs1IDZMfKEBPiXyB=s2048)

*Input time picker padding and size measurements*

> 图像说明：Diagram of input time picker measurements.

### Dial time picker (vertical)

![Diagram of vertical dial time picker measurements.](https://lh3.googleusercontent.com/9-qN0p20APU2HxNu1_xxG9JeIh6lSsAXNd8cTZzhrFeAvGG7aXaXftpBzZA10BB558xG173sl1iZF8Me7b-ZMNHpNpg35FFwvSBtHwzvlQYW=s2048)

*Vertical dial time picker padding and size measurements*

> 图像说明：Diagram of vertical dial time picker measurements.

### Dial time picker (horizontal)

![Diagram of horizontal dial time picker measurements.](https://lh3.googleusercontent.com/loyIzSBx82pKgfc34MVqDHExnLo6KtgRT36pwjCoumk3wgDOp3oaXYtbBdgS5huMT2EHRLEqSwksMVAoG6GKHsZY7VYqJI_BPqKweklmfwo=s2048)

*Horizontal dial time picker padding and size measurements*

> 图像说明：Diagram of horizontal dial time picker measurements.

## Baseline

### Tokens & specs

Select a token set to view in the table's menu. Baseline time picker token sets are organized into dial and input sets. [Learn more about design tokens](/m3/pages/design-tokens)

_Interactive component token table (Time picker - Input, Time picker - Dial) archived as `raw/source/dsdb/TOKEN_TABLE.39f4b152dd9bd292.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Configurations

Vertical and horizontal orientation for dial time picker is the same for expressive and baseline.

#### 24-hour dial time picker

![2 24-hour baseline time picker dials with vertical and horizontal layouts.](https://lh3.googleusercontent.com/QxMO9mq0HWSUN4lz5cLLKynPOOfMXLSZ-lFivXnf9VKP1p6_NbtDP_0eWwKroJz37FikHb3YRzjAJkFr45i-xi_Gm8mURfpzFfHONUir68hf=s2048)

*24h dial in vertical layout (default on mobile) 24h dial in horizontal layout*

> 图像说明：2 24-hour baseline time picker dials with vertical and horizontal layouts.

#### 12-hour and 24-hour input time pickers

![Compare 12-hour and 24-hour baseline time picker inputs.](https://lh3.googleusercontent.com/O9BGM2tjMTG7Y3o0r2ygUgcLBu-bln0_cXa1dBn_90ea9l73cmURsfh-Je_h2X1rKbdNWRPoY_s5fuvxwDWIDLzuW2aCij2p7QEsz9DKyRrNjA=s2048)

*12h input 24h input*

> 图像说明：Compare 12-hour and 24-hour baseline time picker inputs.

### Anatomy

#### Input time picker

![Diagram identifying the 10 elements of a baseline input time picker.](https://lh3.googleusercontent.com/RjYIGw6cRdDIJb6Mb40bqPM1QP88IeYtrW9cEHJEhhjg1wvMFRWMccQFGJ-UCmG6Agi7vcxa0foo7JY0TwYiqDYurGiTp4tlR1STwgwYc5xD=s2048)

*Headline Time input field separator Container Period selector container Period selector label text Text buttons Icon button Time input field supporting text Time input field label text Time input field container*

> 图像说明：Diagram identifying the 10 elements of a baseline input time picker.

#### Dial time picker

![Diagram identifying the 14 elements of a baseline dial time picker.](https://lh3.googleusercontent.com/zXTGkqWN_mEhaZLaPRRKvWOoGg66XNi3MCCGv8wha8q0cLz7XOkr5Arkr0nDcHGeEjlxNumHBlLtnwC0WFf6SP-w3glfxhcHgTtFv0H4Gno=s2048)

*Headline Time selector separator Container Period selector container Period selector label text Clock dial selector center Clock dial selector track Text buttons Icon button Clock dial selector container Clock dial label text Clock dial container Time selector label text Time selector container*

> 图像说明：Diagram identifying the 14 elements of a baseline dial time picker.

### Color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview)

#### Input time picker color

![Side-by-side light and dark diagrams indicating the 13 different color elements of a time picker input.](https://lh3.googleusercontent.com/UPw8Js0HoKe8mQgWKipCfJqg6XAuzOe_mvbr30vGpmyqt3mD108J1O50ZZnF7CzXanVt4T3uD09YN_dDVfoLsGd08G-fWqzF_EyNrf7WAGg=s2048)

*Input time picker color roles used for light and dark themes: On surface variant On surface Surface container highest On surface Tertiary container On tertiary container Surface container high Outline On surface Primary On surface variant On primary container Primary container*

> 图像说明：Side-by-side light and dark diagrams indicating the 13 different color elements of a time picker input.

#### Dial time picker color

![Side-by-side light and dark diagrams identifying the 17 different color elements of a baseline dial time picker.](https://lh3.googleusercontent.com/dyKvb_HaJcV9UPA1_MMOR4YdtAAqXkz4F1A9yRt_QyE2g4IqHnmqHTeRvBBM_CMMUT8GyYVBNZvjdqz8loXrx7MkfhBHdWc1oO9cX0xqh6I=s2048)

*Dial time picker color roles used for light and dark themes: On surface variant On surface Surface container highest On surface Tertiary container On tertiary container Surface container high Outline On surface Primary On primary Primary On surface variant On surface Surface container highest On primary container Primary container*

> 图像说明：Side-by-side light and dark diagrams identifying the 17 different color elements of a baseline dial time picker.

### States

![Digram showing the 4 interactive states of a time picker, in both light theme and dark theme.](https://lh3.googleusercontent.com/i62EOAkNAgKofejbz6lkGcfbhUl6N_Huq5YfdV25H5Z8VMTT0wX4-C-7Xgxl-4Su05-TZGPv0EJnQ50bovPx_cMRIssZPhy3ZkewNVPad9Y=s2048)

*Enabled Hover Focus Pressed*

> 图像说明：Digram showing the 4 interactive states of a time picker, in both light theme and dark theme.

[States specs can be found in the token module above](/m3/pages/time-pickers/specs#2ccd9809-9246-4667-85fa-7747f4ac7349)

### Measurements

#### Input time picker

![Diagram of time picker input measurements.](https://lh3.googleusercontent.com/kAbzSccQxzDU206rinW0mU_g75e-Zw1eTuFXbCZfOiU8r-OcgU5oMPybtF4BAsRc8_bKRK2LZfUxxsdonJGRVzqIS1GZBHr_FOt3hNIPeE21sg=s2048)

*Time picker input padding and size measurements*

> 图像说明：Diagram of time picker input measurements.

| Element | Attribute | Value |
| --- | --- | --- |
| Container | Width | Dynamic |
| Container | Height | Dynamic |
| | Headline alignment | Left |
| | Top/bottom padding | 24dp |
| | Left/right padding | 24dp |
| Time input field container | Width | 96dp |
| Time input field container | Height | 72dp |
| Period selector container | Width | 52dp |
| Period selector container | Height | 72dp |

#### Dial time picker (vertical)

![Diagram of baseline vertical dial time picker measurements.](https://lh3.googleusercontent.com/7RPhsaMgtMBeehu4YuzF7eUx2q-xldVsKiR3gWjQzKQALyLGACbutgDjTP3MymSldwHvAZ2kgtwbNgs5a-J2bR9G50GLe-V952kIIs7pdBT2fA=s2048)

*Vertical dial time picker padding and size measurements*

> 图像说明：Diagram of baseline vertical dial time picker measurements.

| Element | Attribute | Value |
| --- | --- | --- |
| Container | Width | Dynamic |
| Container | Height | Dynamic |
| | Headline alignment | Left |
| | Top/bottom padding | 24dp |
| | Left/right padding | 24dp |
| Time selector container | Width | 96dp |
| Time selector container | Width (24h vertical) | 114dp |
| | Height | 80dp |
| Period selector container | Width (vertical layout) | 52dp |
| Period selector container | Height (vertical layout) | 80dp |
| | Width (horizontal layout) | 216dp |
| | Height (horizontal layout) | 38dp |
| Clock dial container | Size | 256dp |
| Clock dial selector handle | Size | 48dp |
| Clock dial selector center | Size | 8dp |
| Clock dial selector track | Width | 2dp |

#### Dial time picker (horizontal)

![Diagram of baseline horizontal dial time picker measurements.](https://lh3.googleusercontent.com/uzLUzr8NJrf-HvAgePPxCVpIDcsrAfcfvBwQ1pwjaXCsT5tj6yiTy_eZ2WH5YHNeCa0aWG8v2PtzBRz3CrWYOQzTbwuY27rGtfGjOdrRSX-H=s2048)

*Horizontal dial time picker padding and size measurements*

> 图像说明：Diagram of baseline horizontal dial time picker measurements.

| Element | Attribute | Value |
| --- | --- | --- |
| Container | Width | Dynamic |
| Container | Height | Dynamic |
| | Headline alignment | Left |
| | Top/bottom padding | 24dp |
| | Left/right padding | 24dp |
| Time selector container | Width | 96dp |
| Time selector container | Width (24h vertical) | 114dp |
| | Height | 80dp |
| Period selector container | Width (vertical layout) | 52dp |
| Period selector container | Height (vertical layout) | 80dp |
| | Width (horizontal layout) | 216dp |
| | Height (horizontal layout) | 38dp |
| Clock dial container | Size | 256dp |
| Clock dial selector handle | Size | 48dp |
| Clock dial selector center | Size | 8dp |
| Clock dial selector track | Width | 2dp |

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/time-pickers/guidelines -->

![Full-scale presentation of three time picker variants: scroll, input, and dial.](https://lh3.googleusercontent.com/VmvMf7fhKTdUBXQE9NMl75eRlieQBrHJQ_gLWw6mEVZ85yq4RlJhN5ahqtUg00aeDKm3Ww7H1FV5K7Qskd8T5hEiTVsIBIC0WypqRcmuROw=s2048)

*Use the time picker that best complements the available space and existing interaction patterns: Scroll time picker Input time picker Dial input picker*

> 图像说明：Full-scale presentation of three time picker variants: scroll, input, and dial.

## Usage

Time pickers are used to enter a specific time value, usually hours and minutes. They can be placed inline with other content, on surfaces like bottom sheets, side sheets, menus, or in modal dialogs. Whenever possible, place time pickers inline so surrounding content remains visible.

Time pickers can be used for a wide range of use cases, like:

- Setting an alarm
- Scheduling a meeting
- Choosing a time range

There are three time pickers: **scroll**, **input**, and **dial**.

![Scroll time picker setting an alert with an option for recurring alert and additional fields for day of week and AM or PM.](https://lh3.googleusercontent.com/CemWzGTQCwXJHZRnwN9CB9ZfckaXIVGOrak9vfoWkNJLkpDHm27qar1D7fhXpWepXWzmThWKsVry0L5-cxQk3asd3JgF9OruFzoAglLoGFQW_A=s1352)

*A scroll time picker can be used inline to set an alert*

> 图像说明：Scroll time picker setting an alert with an option for recurring alert and additional fields for day of week and AM or PM.

### Scroll time picker

The scroll time picker is a compact way to select time. It’s best placed inline with other content, but can also be used on surfaces like a sheet, menu, or modal dialog.

Use **scroll** time pickers instead of **dial** pickers when you want people to see surrounding content.

**Scroll** time pickers can toggle to **input** time pickers.

![Scroll time picker for a 12-hour clock, with AM/PM selector visible.](https://lh3.googleusercontent.com/pVb4deW4HDPy5t93Oq3uD3Qcz1Ze_F3THImUECmbre9JbJfYs0Y4DPlj8cgOjs2Nt9jUrEv5EgOMdW2movCJL29XEj2NaS7woioPboa8H_1KxQ=s1352)

*A scroll time picker for a 12-hour clock, with AM/PM selector visible*

> 图像说明：Scroll time picker for a 12-hour clock, with AM/PM selector visible.

### Input time picker

The input time picker uses keyboard entry to input time. Similar to scroll time picker, it can be used inline or modal, on any kind of surface.

Both the **dial** and **scroll** time pickers are built to toggle to **input** time pickers to ensure accessible time entry.

![Input time picker for a 12-hour clock with the hour field active and highlighted and AM/PM selector visible.](https://lh3.googleusercontent.com/Y1fL6KD8j9mlqPzJaYtKAiSK5yRmEOYR6OJfV7iQo-6YNqpeeUc9h0_PbxMH9_12pPI3Of07e7v0wQzIv5XJZvn58Mtb5p3p-yyJ-oCOWWE=s1352)

*Input selector for a 12-hour clock, with AM/PM selector*

> 图像说明：Input time picker for a 12-hour clock with the hour field active and highlighted and AM/PM selector visible.

### Dial time picker

Dial time pickers are the most engaging way to select time, but they take up the most space, and are only available in modal dialogs, not inline.

Avoid using dial time pickers for granular time selection, such as milliseconds for a stopwatch application.

**Dial** time pickers can toggle to **input** time pickers.

![Dial time picker for a 12-hour clock with hour 7 selected.](https://lh3.googleusercontent.com/q1ONQIoxWJ1Y4iwUDAH_IwD3MfkicsIXQqtYGgexwwW42YXfpD5qWsjWmzLokPFCj3lMnvQ8ETYGIFRtTJSBKB04ETA27FuMMoGJovBBYmw=s1352)

*When using a 12-hour clock for dial select, numbers only appear in the outer ring*

> 图像说明：Dial time picker for a 12-hour clock with hour 7 selected.

### Toggling to input selector

The input selector can be toggled from either the dial or scroll selector using the keyboard icon button.

Toggle back to dial picker with a clock icon. Toggle back to scroll picker with a swipe icon.

[▶ 观看视频：Selecting the keyboard icon switches to direct input. Selecting the dial icon switches back to dial input.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmukx8qrj-Gm3%20-%20Time%20Pickers%20-%20Guidelines%2006%20-IA%20-v01.mp4?alt=media)

> 图像说明：Dial time picker with keyboard icon button for toggling to input.

### 24-hour time selection

The time picker should auto-adjust to 24-hour time settings, removing the AM and PM buttons, and adding the inner dial. For dial picker, time moves from 0-11 on the outer dial, switches to 12-23 on the inner dial, and returns to 00 on the outer dial for the 24th hour.

![Time picker with scroll input, with the hour field set to 18 and the minute field set to 30.](https://lh3.googleusercontent.com/USD8K2Km_iodV_GOmH65sXMT0XTrGl8pKU_lHZjnEKYKH0DUJkSa_iS6hAy5D6vSSGeTc7VQ3_j_LCamxuE-JjJoMyZmFzyM7ypMhkENttvh=s1006)

*24-hour scroll and input time pickers have no AM and PM buttons*

> 图像说明：Time picker with scroll input, with the hour field set to 18 and the minute field set to 30.

![Time picker with dial input selecting hour 20. Hours 0–11 use an outer dial, while hours 13–24 use an inner dial.](https://lh3.googleusercontent.com/pxwDogOsgD-dUfYOx0h8A50SvwjQrKivqtTT1JJXQnp_3Qu3kOVxg_mvVjSCHe_ufagnH7A-mH1kZeo1wMjsGy-67ZDC-J6Q21VihpPkH98f=s1004)

*24-hour dial time picker has no AM and PM buttons, and has an inner dial*

> 图像说明：Time picker with dial input selecting hour 20. Hours 0–11 use an outer dial, while hours 13–24 use an inner dial.

### Alternate time selection components

Only use time pickers when any time can be chosen, down to the minute. If people only need to choose from preset times or intervals, consider using a simpler, smaller component like a button group, menu, or combo box.

![Button groups listing multiple reservation times, with some missing.](https://lh3.googleusercontent.com/uGNSTcRwLBOmAoImWhcbgzKtgQs1so-iieyma8MpaQ-n5pdxegNvXE_gFEQfuUKRoWJaSsv8O8geot_WfTd9vJQ3GsJhtR1eTtI_Ro0DWSQK=s1004)

*Use button groups when certain time options are unavailable*

> 图像说明：Button groups listing multiple reservation times, with some missing.

![A calendar app showing multiple times for a meeting, in 15-minute increments.](https://lh3.googleusercontent.com/O0c_wgCQQW2_N4BrmJmeIYiIJSuzp7CP37a-6FXcrRCroxwRWfdt9CHAGBnPWLHIaY5LGG-OqP6HqZrISqEDao6MIioB7kUTjqruMKgi0eO0=s1004)

*Use menus or combo boxes when time options are limited and part of a range*

> 图像说明：A calendar app showing multiple times for a meeting, in 15-minute increments.

## Customization

### Text & containers

Typography can be customized for more expressive time selection experiences, such as stretching, narrowing, and rounding the text.

When using narrower and larger typography, use taller scroll field heights so the surrounding options are at least half-visible.

![Scroll time picker with large, bold, and narrow numerals.](https://lh3.googleusercontent.com/sdhOamo6tDdBTsWFpbZXUqTyxBqF9XpGgBVee_qFHB07NLxFnEBQQbORiG-f2pCOLFqcbuToB2FGg2UvwJyiGJ4ECHZUNY3llYpvRauYe8DE=s1352)

*Adjust scroll field container height when increasing size of typography*

> 图像说明：Scroll time picker with large, bold, and narrow numerals.

### Color

When customizing color, make sure both active and inactive values maintain the required contrast ratio with the scroll field background.

![Scroll time picker with custom colors applied.](https://lh3.googleusercontent.com/fziLXRHS-RH4cC1ztCexPTm-5FDiUy-wsaWLD_sTsaM_1KB5Sui4iZdis89NXHNQE2i9R2C_g7Kd65jH1CGK2TPjJuQJTTlmXMz7gzz1uulu=s1352)

*When customizing color, maintain proper contrast between the numerals and scroll field*

> 图像说明：Scroll time picker with custom colors applied.

### Container (modal)

When in a modal dialog, the time picker container should always be visible, appearing above other screen elements in front of a scrim.

The container usually isn’t needed when inline with other content.

![2 input time pickers, with and without containers.](https://lh3.googleusercontent.com/VB-pBPm20fu52uMNXGU5OU_meqvgLrLTAIHnTbTSMaxqedpG7fn8CENo3PWAWAHHJshEpMzOV4k4PkJLe-ZDl_EmdcNfPdoKYXNlhh6HlkZL9w=s1352)

*Input time picker modal (with a container) Input time picker inline (without a container)*

> 图像说明：2 input time pickers, with and without containers.

### Input toggle button

An icon button must be present to toggle from a dial or scroll time picker to an input time picker.

If not using the built-in toggle, make sure a toggle is placed nearby.

![Cropped portion of dial selector without keyboard icon, removing path to input selector.](https://lh3.googleusercontent.com/aaecV6ma6AMRP-1-KPJD79oDlVbSf_csO66tF2Mj3N4RnjVY2o1Td_WZjQvMwWNc7Oc54HfM-lS2V9kGks8BWcTC-cCfVfBPlY6sbVHQKDZ4=s1352)

*Don’t remove the built-in toggle button from dial or scroll time pickers without providing another way to toggle*

> 图像说明：Cropped portion of dial selector without keyboard icon, removing path to input selector.

## Placement

### Inline

Whenever possible, place time pickers inline with content, rather than as a modal dialog. This makes it much easier for people to reference other content on the page when making their decision.

[▶ 观看视频：Inline time pickers can be shown and hidden to preserve space when not in use](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmukygx94-Gm3%20-%20Time%20Pickers%20-%20Guidelines%2016%20-IA%20-v02.mp4?alt=media)

> 图像说明：A UI displaying a scroll time picker for the specific time of an event, surrounded by fields for date and setting time zone.

### Menus

On touch devices, when time pickers can't be placed inline, consider using a scroll time picker in a menu.

[▶ 观看视频：If inline layout is not possible, use a menu to fully display the time picker](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmukyl4kd-GM3%20-%20Time%20Pickers%20-%20Guidelines%2017%20-%20IA%20-%20v01.mp4?alt=media)

> 图像说明：Scroll time picker displayed in a menu.

### Modals

Time pickers can be in modal dialogs above a scrim. However, modals should be used rarely, when the UI is too cluttered for more components.

Dial time pickers are only available in modals.

![A modal showing input time picker above a UI filled with fields for event details.](https://lh3.googleusercontent.com/lxBedEqHuGvbSX9YomUBivoxbrGNYRfueL7SQ4K8VinKJQVl33iCozEQDqEx-ST7Y3A7Fsim7MNxBP7tUyrP24RNAkdlhi_DAz111h1-S2o_=s1352)

*Modals block all other actions when active, though can save space in a busy UI*

> 图像说明：A modal showing input time picker above a UI filled with fields for event details.

## Adaptive design

Scroll and input time pickers can resize to fit the container they’re placed in. Each field should resize evenly.

[▶ 观看视频：Scroll fields should expand in larger panes to allow for larger tap targets](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmukyuab1-GM3%20-%20Time%20Picker%20-%20Guidelines%2018%20-%20IA%20-%20v02.mp4?alt=media)

> 图像说明：A calendar app using inline scroll time picker that expands when moving from compact to larger breakpoints.

Dial time pickers should swap orientation or variant depending on the breakpoint and available vertical space. Avoid adding scrolling to dial time pickers.

For example:

- At larger breakpoints with more space, swap from the vertical to horizontal dial time picker
- When vertical space is reduced, like rotating a phone, swap to the landscape dial picker to avoid scrolling or cutting off the dial
- When vertical space is very limited, or the interface is zoomed in, swap from dial to a scroll or input time picker

![A dial time picker in vertical configuration, which is too tall for mobile in landscape mode.](https://lh3.googleusercontent.com/RWp4ROY4OBBcHIc5MmOrfl_2-oTnY78py3IP2cJa3PHdPIUbqYTvKOB7urgW4KxLjmgt7slIPX3wB4CF5POM-s-TYHdLUtqnMML7LTsrJLk=s1352)

*Don’t cut off the dial time picker. Instead, swap to horizontal orientation, or to another time picker.*

> 图像说明：A dial time picker in vertical configuration, which is too tall for mobile in landscape mode.

## Behavior

### Scroll time pickers

Swipe the scroll fields to select a time value. Values snap into place when released.

Tap the inactive value above or below to navigate to it.

The keyboard icon swaps the component to an input time picker.

[▶ 观看视频：The scroll time picker supports both scrolling and direct input](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmul1fz56-GM3%20-%20Time%20Picker%20-%20Guidelines%2019%20-%20IA%20-%20v01.mp4?alt=media)

> 图像说明：Scroll time picker with options to swipe and tap, or select the keyboard icon for direct input.

### Dial time pickers

When the dial time picker is opened, the hour field is selected by default. Once hour is selected by dial, the minutes field will activate to then select minutes by dial.

Selecting either field will reactivate the corresponding dial to select another option.

The keyboard icon swaps the component to an input time picker.

[▶ 观看视频：The dial time picker supports both direct and dial input](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmul1ikkm-GMe-%20Time%20Pickers%20-%20Guidelines%2021%20-%20IA%20-v02.mp4?alt=media)

> 图像说明：Dial time picker with hour field selected, and keyboard icon to access direct input.

### Input time picker

Select a text field to activate the keyboard entry and input a time value.

Errors should appear below the time picker, and highlight the invalid field with an error color scheme.

![Input time picker with swiping icon to access scroll selector.](https://lh3.googleusercontent.com/JXnAOPynhJ253byaXDWRfN0FFjYrvWclG2MLhwZxwTw_gU2cW-vA_mrsnjN6KLH7IZ_nhK0RMOGnuhx5L3ng3XDsCjA5gpMBNS7H-uk_Wts=s1352)

*The swipe icon allows the input selector to switch to scroll selector*

> 图像说明：Input time picker with swiping icon to access scroll selector.

### Modals & motion

When appearing in a modal, time pickers use [appearing and disappearing transitions](/m3/pages/dialogs/guidelines#71058dbd-d228-4cd5-95e6-eb39761f4c29) similar to dialogs.

The **OK** button confirms the selection and closes the modal. The **Cancel** button, and interacting on the scrim, dismisses the changes and closes the modal.

[▶ 观看视频：OK or Cancel closes the modal](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmul1scnh-GM3-%20Time%20Pickers%20-%20Guidelines%2023%20-%20IA-%20v02.mp4?alt=media)

> 图像说明：Time picker enter and exit transitions based on dialogs.

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/time-pickers/accessibility -->

## Use cases

People should be able to use assistive technology to:

- Select or enter hours, minutes, seconds, or milliseconds
- Choose between 12-hour or 24-hour clock format
- Enter time selection directly using input fields

## Interaction & style

Material requires time pickers to allow direct time entry through text input in addition to the scroll and dial selector. This toggle is built into the component by default.

Allowing text input makes it easier for those using keyboard inputs rather than touch screens.

![Time picker with active manual text input for hours.](https://lh3.googleusercontent.com/9q_sIbqZZdldOvTa_vcJjRNhRMM58lW1uQM5-LopLrLlFW7gwTslpjrFnhWSXKuINfN4Kc4TX4H_dc4xVk03qsy5St147Ai7OPH3aTFk0-LV=s1352)

*Text input is available for both dial and scroll time pickers*

> 图像说明：Time picker with active manual text input for hours.

### Targets

Targets for a scroll field’s inactive values need to be at least 48dp high.

The tap targets for the AM/PM button and input toggle need to be at least 48x48dp.

![Diagram showing scroll fields' target sizes.](https://lh3.googleusercontent.com/MS_6LTTjtcDMjhdsunS9ge5ZrrWe8dd52X3MbDEqHxk8k7askAujfFgg4Oz1aCta-gemXbQ0eDZxACtWD0eL9uCmjDkwqe26ti9EISTiRmaR=s1352)

*Scroll fields, whether active or inactive, must be at least 48dp high*

> 图像说明：Diagram showing scroll fields' target sizes.

Targets for each dial item need to be at least 48x48dp.

![Dial time picker selector specs, selecting hour 7.](https://lh3.googleusercontent.com/DRhqR7IpPhHxtDMI-m7cI9ad6dSo6202QxHFDxvDh9yP_gDJpGxQJ3wP_3EA-KEkRW2xmvbwOuU9fLy8DF6uKllTOjP7nj9CIl9gwAq2oKw=s1352)

*Dial targets should be a minimum of 48x48dp*

> 图像说明：Dial time picker selector specs, selecting hour 7.

## Keyboard navigation

| Keys | Actions |
| --- | --- |
| Tab | Focus lands on (non-disabled) time slot, and moves to the next element |
| Shift + Tab | Focus moves to the previous element |
| Arrow keys | Focus moves between hours or minutes, once hour or minute field is selected. When AM/PM radio group is focused, selection moves between AM and PM. Up / down moves to previous / next option in scroll field. |
| Space or Enter | Activates the (non-disabled) time slot or button. Allows direct entry of numbers in input. Confirms hour and minute for dial, input, and scroll. |

## Labeling elements

The hour and minute fields have different roles depending on the type of time picker.

![Accessibility tag on a dial time picker's hour field lists “Toggle” for the element.](https://lh3.googleusercontent.com/TOqNZxgF1kWjUG4uaNKOvp41RsukfSrVh79P6YzQ-XmmIpdek7St-8GyRZQiXe3u_6Q8kWCs1ClBaWjOx5KtBUAPnS2ajQ2g56M6-GDtXYQ=s656)

*On dial time pickers, the fields are toggles, not directly editable text fields*

> 图像说明：Accessibility tag on a dial time picker's hour field lists “Toggle” for the element.

![Accessibility tag on an input time picker's hour field lists “Text input” for role.](https://lh3.googleusercontent.com/6CIqFDPGZMq4mUZYMihdgmVF9QWbaPefVswBuMjb2JzGns5Tx_UxfcYqZhgggutsyZXnxC9Ucdzv4Em2GWxIxHKvOjBKMU-1qDSEY1mbaS0=s656)

*On input time pickers, the fields are text inputs*

> 图像说明：Accessibility tag on an input time picker's hour field lists “Text input” for role.

![Accessibility tag on a scroll time picker's hour field lists “Rotor” for element.](https://lh3.googleusercontent.com/fYkMUwcABjI58ZsM_I1TVanPOLM490nsW6mNC8tZRKtclM7rg4JrNiHwfoTD94INKWoBdoTWNNgW8lLHJRtnyE_U_8t0SQhhG1H701BzHOY=s656)

*On scroll time pickers, the fields are rotors*

> 图像说明：Accessibility tag on a scroll time picker's hour field lists “Rotor” for element.

The AM/PM buttons use a **radio group** role, as only one can be selected at a time.

![Accessibility tag on the AM button lists “Label: AM, Role: Button.”](https://lh3.googleusercontent.com/_-sLweulkXrQQSe__rpPWKyJeV7UdkP0V25g8iDUpv2LHXpEPeXaQsX-BO1fUlhVRUuF_LhXVQ1kYmLT-OReQHWE99zOAK9T0OA34eyFK0rb=s1352)

*The AM/PM buttons are radio group . Selecting one unselects the other.*

> 图像说明：Accessibility tag on the AM button lists “Label: AM, Role: Button.”

Each hour on the dial input is listed out of 12 for a 12-hour dial. Minutes are listed out of 60. Examples:

- “Hour 7 of 12”
- “Hour 23”
- “Minute 24 of 60”

![Accessibility tag on the time picker's dial selector lists "Hour 7 of 12.”](https://lh3.googleusercontent.com/k3kSdvaUex9HCRNEJqa2xQ0M113zAckQkQZJFWWHkDs_fitibknpnB29OvawABcbxeLc2t5eYJ_ZU7dZ2YbEzguUQPFe2G0iQfGRMYyNNQLc_A=s1352)

*The label on a dial time picker shows the hour out of 12, on a 12-hour dial*

> 图像说明：Accessibility tag on the time picker's dial selector lists "Hour 7 of 12.”

| Element | Accessibility label | Role (Wiz and Jetpack Compose) | Role (Android Views) |
| --- | --- | --- | --- |
| Hour input | Hour | Text input | Text input |
| Hour scroll | Hour | Rotor (element) | Rotor (element) |
| Hour dial | Hour | Toggle (element) | Toggle (element) |
| Minute input | Minute | Text input | Text input |
| Minute dial | Minute | Rotor (element) | Rotor (element) |
| Minute toggle | Minute | Toggle (element) | Toggle (element) |
| AM/PM selection | AM PM | Radio group | Radio group |
| Picker toggle button | Toggle input picker Toggle dial picker Toggle scroll picker | Button | Button |
| Cancel button | Cancel | Button | Button |
| OK button | OK | Button | Button |
| Clock dial time selection | 12-hour: Hour {Value} of 12 24-hour: Hour {Value} Minutes: Minute {Value} of 60 | Button | Button |

## Navigation

### Initial focus

Initial focus lands on the hour field.

![Dial time picker with hour in focus.](https://lh3.googleusercontent.com/HuC5UditEhy5ar_YbR9UWvMfYaKl20_W93iUy1kZj5nEqTo394lTUfvQvJ5S54rO2Nr84RNYVxY4KnooQeW0ZNRmD7gmt_MOuWoXS7o_rbBsIA=s1352)

*The hour field is focused first*

> 图像说明：Dial time picker with hour in focus.

### Dial navigation

**Tab** to move through the hour, minute, and AM/PM options. Use arrow keys to toggle between AM and PM, and **Enter** to select.

**Enter** on the hour or minute field will allow selection of specific numbers. Once focus moves to the dial, it begins on minute 0 or hour 12. **Right** or **Down** will move through hours or minutes clockwise. **Left** or **Up** will move counter-clockwise.

Selecting **Enter** will confirm hour or minute.

[▶ 观看视频：Right or Down moves the dial clockwise. Left or Up moves the dial counter-clockwise.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmul49fpq-GMe-%20Time%20Pickers%20-%20Accessibility%2010%20-%20IA%20-%20V01.mp4?alt=media)

> 图像说明：A dial time picker with Tab and Left key moving the dial selector clockwise.
