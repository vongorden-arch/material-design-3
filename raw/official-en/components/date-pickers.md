# Date pickers

> 来源：https://m3.material.io/components/date-pickers ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-10-22T09:39:07.139Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/date-pickers/overview -->

- Date pickers can display past, present, or future dates
- Three variants: docked, modal, modal input
- Clearly indicate important dates, such as current and selected days
- Follow common patterns, like a calendar view

![3 variants of date pickers side-by-side. The docked date picker has an outlined text field above a calendar view. The modal date picker allows people to select a date from a calendar view. The modal date input lets someone type in a date.](https://lh3.googleusercontent.com/scx0F_FP8Bk_u2z2f8HM4WJ59csEZkyCms0kEkaIoSsenbn-Su2jbjxpYhViYKtXNnyti0eCfv7oYYI0gL83S7VHRrc06hCozMO_lP1fL0hS=s2048)

*Docked date picker Modal date picker Modal date input*

> 图像说明：3 variants of date pickers side-by-side. The docked date picker has an outlined text field above a calendar view. The modal date picker allows people to select a date from a calendar view. The modal date input lets someone type in a date.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Android / MDC | Android Views (MDC-Android) | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/DatePicker.md) |
| LIT_IMPLEMENTATION | Web | Unavailable | — |
| Flutter | Flutter | Available | [打开](https://api.flutter.dev/flutter/material/DatePickerDialog-class.html) |
| Jetpack Compose | Jetpack Compose | Available | [打开](https://developer.android.com/develop/ui/compose/components/datepickers) |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |

## Differences from M2

- Typography and spacing: Titles and labels are larger and have increased spacing to accommodate 48dp target size
- Color: New color mappings and compatibility with dynamic color
- Variants: The three variants of date pickers have been renamed to not be device-dependent. The former desktop date picker is now known as the docked date picker. The former mobile date picker and date input are now known as modal date picker and modal date input to reinforce that the user must take an action.

![Old version of a date picker with a white background and shadows.](https://lh3.googleusercontent.com/lvtkrv7pzsda2EWBtgRae_0NfPNWjC0HRf2CEDjzlpSqBRbliXwtMZTUKsdZ5GBA2u88Y4UpkJPIf196c5DOAJbcldwW2g9To6R7ojn1kczD=s1004)

*M2: Date pickers had a drop shadow and different color mappings*

> 图像说明：Old version of a date picker with a white background and shadows.

![New version of date picker with a colorful background, rounded corners, and no shadows.](https://lh3.googleusercontent.com/HWA4owUgCVU0oIuTW-9x1wyLuHIA6m_aaks97Ih_BEz-wvMRKQqmb8-FsElnU5Jxck9-Hi-br9L52IDZBwYY22tVVJyY8NtOKnsOlqxB8gJdpQ=s1004)

*M3: Date pickers have larger typography, no shadow, and new color mappings compatible with dynamic color*

> 图像说明：New version of date picker with a colorful background, rounded corners, and no shadows.

## Specs

<!-- canonical tab URL: https://m3.material.io/components/date-pickers/specs -->

## Tokens & specs

Select a component variant below to see its elements, attributes, tokens, and their values.

_Interactive component token table (Date picker - Docked, Date picker - Modal, Date picker - Modal input) archived as `raw/source/dsdb/TOKEN_TABLE.01c5310367774eb8.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Docked date picker

![Diagram indicating the 11 elements of a docked date picker.](https://lh3.googleusercontent.com/tETsEHo8OLEiIv-Aaw1wjb742B5Thac-7QZTp95nvITcOKMWXrSKJTl0gTnbAwyOiSl9EvWo8aMtz52MJtC8vm1VZx6EaOgPVWoP7AaDkvjs=s2048)

*Outlined text field Menu button: Month selection Menu button: Year selection Icon button Weekdays label text Unselected date Today’s date Outside month date Text buttons Selected date Container*

> 图像说明：Diagram indicating the 11 elements of a docked date picker.

![Diagram indicating 8 elements of a docked date picker with an open dropdown menu showing the months May to November.](https://lh3.googleusercontent.com/MKNjpAopgtytl_kFpz85rnKyX4WdXng4gAvBAcQPMcDKWYzvwPrFzXEaKJoof31oj0KDhcCZLG0nBVwAlvpPlXrUf3UljRtKNCAjO4sC2K4w=s2048)

*Outlined text field Menu button: Month selection (pressed) Menu button: Year selection (disabled) Header Menu Selected list item Unselected menu list item Container*

> 图像说明：Diagram indicating 8 elements of a docked date picker with an open dropdown menu showing the months May to November.

### Docked date picker color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview/)

![11 color roles of a docked date picker in light and dark themes.](https://lh3.googleusercontent.com/t5niu5LsIjOjw0wey4JXXcQ9J0PQuCxTW7cXasgVguRXLf1Sjuuv7VDs81XvQvD9GfrYj9CXwjPpij_rLi-ylLRJt6BIiv-Io_jGktOkZzY=s2048)

*Docked date picker color roles used for light and dark themes: Primary On surface variant On surface variant On surface On surface Primary On surface variant Primary Surface container high Primary On primary*

> 图像说明：11 color roles of a docked date picker in light and dark themes.

![7 color roles of a docked date picker menu in light and dark themes.](https://lh3.googleusercontent.com/8dm3XqLpo47xIT6RMfiGCFeylnMi_-bxLabwkeigMuXB6e17c35Pf_uhK7ykl7vKRDm5NzrY5V_rracq3Uz8KYoMRrNKA_GejWGHbtR0jRM=s2048)

*Docked date picker menu color roles used for light and dark themes: Primary On surface variant On surface Outline variant Surface container high Surface variant On surface*

> 图像说明：7 color roles of a docked date picker menu in light and dark themes.

### Docked date picker measurements

![Diagram of padding, size, and layout measurements.](https://lh3.googleusercontent.com/PTixdykCflNGubuMrHJpl5MMA4Gg3W9U8LDFn2SjrMoswSQ2F_uJAVkm8NtkjoxRvJbQsyUev55lyKIPDhTcgFQlGsMlruJKGYNfdOH9Lu0e1Q=s2048)

*Docked date picker padding and size measurements*

> 图像说明：Diagram of padding, size, and layout measurements.

![Diagram of padding, size, and layout measurements.](https://lh3.googleusercontent.com/MTNVLCkRAS7bSuaXx8wcn3u_6dmltsszWRSC3Qo7cnc_G2Lk1K_QkeULzwaGWNidXlO12HIxRvKnYspR2Z5ae9WC-V87xrRK6I9JqpwjnZOd=s2048)

*Docked date picker month menu padding and size measurements*

> 图像说明：Diagram of padding, size, and layout measurements.

### Docked date picker configurations

![3 configurations of docked date picker.](https://lh3.googleusercontent.com/LpdT8F1acz-J6VISmCSL1-BMFHSFrOP0Ey9WkdUVp0xjdG_8xA4mWV3fz2aSuws2Sjq5YllidbsViN5M2T3XsG2mmOXzJAMlEwySnUG-GYY=s2048)

*Day selection Month selection Year selection*

> 图像说明：3 configurations of docked date picker.

## Modal date picker

![Diagram indicating the 13 elements of a modal date picker in the day selection view.](https://lh3.googleusercontent.com/lTTHd1QoFOtnUn9kre2Ifx3m8tZlBEcNzwIbibxsbeIo3srW5t25mBOewAYkO5fFIFLzW4JA0uiDk-0srfUGaXKuUhnyTB29Xvx3prdUIZE=s2048)

*Headline Supporting text Header Container Icon button Icon buttons Weekdays Today’s date Unselected date Text buttons Selected date Menu button Divider*

> 图像说明：Diagram indicating the 13 elements of a modal date picker in the day selection view.

![10 elements of a modal date picker menu.](https://lh3.googleusercontent.com/MEsCpopd1hOL195tikhDp1oekUbo_Dgjj3C8uO-1DuhPneuxpqu6Rntq6FMue_xJj6Bg0cvUFGBr3nSvdonOPiJ2nLFHghJ9rUc_uLz--W3p=s2048)

*Headline Supporting text Header Container Icon button Unselected year Selected year Text buttons Divider Menu button*

> 图像说明：10 elements of a modal date picker menu.

![Diagram indicating the 15 elements of a modal date picker when selecting a range of dates.](https://lh3.googleusercontent.com/VAgYqCiSgxR776ucqoudANiddYBjkUwzrtQPxdVWC3vLAjapPUH0OjC_aHhHU1gX-a7jAtlSdyfL6nZ8zZTRi9UggwYWdkEnMXOdZfA-5Fk=s2048)

*Headline Supporting text Icon button Header Text button Icon button Weekdays label text Container Today’s date Unselected date In-range active indicator In-range date Month subhead Selected date Divider*

> 图像说明：Diagram indicating the 15 elements of a modal date picker when selecting a range of dates.

### Modal date picker color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview/)

![12 color roles of a modal date picker day selection view.](https://lh3.googleusercontent.com/KtGAhuY4gAAooTlzNro5r28R-JqaNn-GIuLF784YUnV4r9xuN73HBLIGoK2ngiHQTkEBH3-Pv5i_KhcGI86MpUTOFXtNXKl44_CULQTkD_Acjw=s2048)

*Modal date picker color roles used for light and dark themes in a day selection menu: On surface On surface variant Surface container high On surface variant On surface variant On surface Primary On surface Primary Primary On surface variant Outline variant*

> 图像说明：12 color roles of a modal date picker day selection view.

![Diagram of 9 color roles of a modal date picker year selection view.](https://lh3.googleusercontent.com/z3NPv_bl1zhqrcVdxulXJmeLSWmbTfWTkIMYyQCoeXa4HbUQUuV3mm1rtgBDFRBxgZ__Q-YBLJ__9ffRDqk8d2anxULFonL4YcxS2u7fI12j=s2048)

*Modal date picker color roles used for light and dark themes in a year selection menu: On surface On surface variant Surface container high On surface variant On surface variant Primary Primary Outline variant On surface variant*

> 图像说明：Diagram of 9 color roles of a modal date picker year selection view.

![Diagram of 14 color roles of a modal date picker when selecting a range of dates.](https://lh3.googleusercontent.com/KEpszqYIa1lMPVecD3eDqQDiYPTnl02lIWnD6vRP4EuLg1B1bCy9pvIWH567lYGjxPeOeC_Hdvm_CxRF8HXfi6WXlnrvKp3puWzqZxeq1g=s2048)

*Modal date picker range selector color roles used for light and dark themes: On surface On surface variant On surface variant Surface container high Primary On surface variant On surface Primary On surface Secondary container On secondary container Outline variant On surface variant Primary*

> 图像说明：Diagram of 14 color roles of a modal date picker when selecting a range of dates.

### Modal date picker measurements

![Diagram of size and padding measurements in day selection view.](https://lh3.googleusercontent.com/Qe-iPyRhBKhCxHScEGB4S8BssYvRdETO_pEbYIPRrGLewt2ObrK4fEJXcRN7DnsWZeAWSlL0J1fXPjVuBSfxUt3ZgeFKXuRIojAVlEClcuw=s2048)

*Modal date picker padding and size measurements*

> 图像说明：Diagram of size and padding measurements in day selection view.

![Diagram of size and padding measurements in year selection view.](https://lh3.googleusercontent.com/LkaUY6KA1A3o2AsE0U9A8Yka862hS-QLjbWWC7etGxAi8UU55KnFHwor3AeHy814pTq_IJgpND4k_UN-UPlc8cRhALLZIh6tP88xh6Lneb0s=s2048)

*Modal date picker year selector padding and size measurements*

> 图像说明：Diagram of size and padding measurements in year selection view.

![Diagram of size and padding measurements when selecting a range of dates.](https://lh3.googleusercontent.com/-H_XlEpqZPu5-zavBZl448ZPXeg3RwDWwmtidrkSwPBcUKrXk0b_4uZrjvsdt-chOrMLLquYznzK0jWn8iZ_L4zJ3lR1zTkBIXwJrv3M283H=s2048)

*Modal date picker date range selector padding and size measurements*

> 图像说明：Diagram of size and padding measurements when selecting a range of dates.

### Modal date picker configurations

![3 configurations of a modal date picker shown in dark mode.](https://lh3.googleusercontent.com/X5qMWXDD7RFiXL6-gzkVulqL9pNGDfUX0efsHAsahVvpsZYW9bLkl-4UyWkXho6YWmAxoVSpz3dhhve7Rw_bFdsVFtCwp29xfoGlKrZlanIy=s2048)

*Single date selection Date range selection Year selection*

> 图像说明：3 configurations of a modal date picker shown in dark mode.

## Modal date input

![Diagram indicating the 8 elements of a modal date input.](https://lh3.googleusercontent.com/y_Bb20CqP7MSVjr8eJmNwxui08VclLGtULHxuZijAxVbdPmwcdepZbOoM1dKSK0YSXbOaKhGQqangV1Ol662UAR5TsDqKH0zzYB2hoLmkktz=s2048)

*Headline Supporting text Header Container Icon button Outlined text field Text buttons Divider*

> 图像说明：Diagram indicating the 8 elements of a modal date input.

### Modal date input color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview/)

![Diagram indicating the 7 color roles of a modal date input.](https://lh3.googleusercontent.com/iefNrcoiuJ0ugSFq7Sr-IDU2JcAbmJPJqObTZJRuoEd3MIKOdAZZuy2PBx-hnXJEYrmXuN-BwMsIVLtdS2gzzaZrN9L_kfy-PyUDrocRjsNoYw=s2048)

*Modal date input color roles used for light and dark themes: On surface On surface variant Surface container high On surface variant Primary Primary Outline variant*

> 图像说明：Diagram indicating the 7 color roles of a modal date input.

### Modal date input measurements

![Diagram of the padding and size measurements of a modal date input.](https://lh3.googleusercontent.com/M_rfbkLJHuLrKAZGQQmuEVaZMyte_u_3ybmULmG8aiNvTnIcB9OmLtKv9dswOeVNC0NML5TtfQVSUop_Q9vz5pLqrwp9Xchth7vF4cumQCuN=s2048)

*Modal date input padding and size measurements*

> 图像说明：Diagram of the padding and size measurements of a modal date input.

### Modal date input configurations

![2 configurations of modal date input.](https://lh3.googleusercontent.com/dL3RrXAFk0yAelVnpdVtEswLMzDgTjbDjVW1Ws00MppaklNXca5Dwx0PDdWkU6pc7SYy9I0xUXQ1ttwm38Oh7d5XCSTr6Kbph0EqGtMMgKtWbA=s2036)

*Single date input Date range input*

> 图像说明：2 configurations of modal date input.

## Element states

![Diagram of 5 various states for date and year elements within date pickers.](https://lh3.googleusercontent.com/6XspP-OQE7aCNEQ93nEte0mKmgkyvY2j9jfFYbQHtiUK-tfwKvK1ncuufXe5RMFHSrGkqZSvzbPTExmW-sakoDgzKxiN0ebx-ZlcVaS_afDe=s2048)

*States for date and year selection: Default (enabled) Disabled Hovered Focused Pressed (ripple)*

> 图像说明：Diagram of 5 various states for date and year elements within date pickers.

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/date-pickers/guidelines -->

![A date picker opens in a form UI.](https://lh3.googleusercontent.com/-B7y__POXO1TRy7YCk58_iKe471zSap9qn8mQKhP5avLepVzeLvS3Y6MUa-vOWiT4OM9MBctZUoRYeHzgRFIm5n6fT02beBPA1jXHg4pW7nD=s2048)

*Docked date picker on desktop*

> 图像说明：A date picker opens in a form UI.

## Usage

Date pickers let people select a date or range of dates. They should be suitable for the context in which they appear.

Date pickers can be embedded into:

1. Dialogs on compact [breakpoints](/m3/pages/breakpoints) like mobile
2. Text field drop-downs on medium and expanded breakpoints like tablet and desktop

![2 date picker variations: a dialog on mobile and a dropdown within a text field on desktop.](https://lh3.googleusercontent.com/E9Cy_S4sP6wp4bha0MknvEo4e8gL68yIbF_uDm1mOt9Somm9XHyWggA3mwbgbv-njRc-1I5A0znXJ6KaEDoKH05cEutFjqLncyogFhB7y2o=s1352)

*Date picker dialog on mobile Date picker text field dropdown on desktop*

> 图像说明：2 date picker variations: a dialog on mobile and a dropdown within a text field on desktop.

There are three variants of date pickers:

1. Docked date picker
2. Modal date picker
3. Modal date input

![A docked date picker component.](https://lh3.googleusercontent.com/T1v6U_4JgTmfe-Cj19Q3mOM2LxJAKV_pOpoVEH6ew_ISqTBvfddDIF1IUZnjEKlFOUdQaIzYLFv41GE3q89WsVCj_l9ibyJU-USFTMuTg8fz2g=s1352)

*1. Docked date picker*

> 图像说明：A docked date picker component.

![A modal date picker component.](https://lh3.googleusercontent.com/Nh2_6KNJg_OWp4KaGmQfW2SKwh0Kbfz2bhKLmtRzLRm2JASPInIA44Mi3otoJjjz5nXmmXnzH2RJrsoQak15BNU6PLbnCHE7mFNrNx531S2m=s1004)

*2. Modal date picker*

> 图像说明：A modal date picker component.

![A modal date input component.](https://lh3.googleusercontent.com/QQy6aygsttAHWKTpICZJcWL21zl2ltxSmL8mrXeyjyAhQc0DLNhqmFL3iqF8kIznBfrJuNpeBD9XF1Zi5P2sOwK01obRjBCnUuzCZGD7vNRZ=s1004)

*3. Modal date input*

> 图像说明：A modal date input component.

## Anatomy

### Docked date picker

![7 elements of a docked date picker.](https://lh3.googleusercontent.com/sjDM9ofqYWHR1T5O_YG-VdTVaXsu_CpoO2vaMReoQWCWzH6cW99FlStO4MGc1YPsGER3eQf9YK8TAijx_eexJkJ22gSz1tJmyxBLYmmJqedeOA=s1004)

*Text field Menu button Icon button Label text Menu Text buttons Container*

> 图像说明：7 elements of a docked date picker.

![3 elements of a docked date picker.](https://lh3.googleusercontent.com/TAlllEguC6bNW9u45cA3ifw-yMaDeIC-gBSGaV8zkuWlEgD0bG9_fMXLvwwz8a5keNIamUCWTZIu7iMWXH_xLlhSUqhqoX5fxHu9dLZeFljP=s1004)

*1. Text field 2. Menu button 3. Menu*

> 图像说明：3 elements of a docked date picker.

### Modal date picker

![12 elements of a modal date picker.](https://lh3.googleusercontent.com/9x1uzTz1QaaHqa6ZHwKoMURKZWgwBm0ZRBoPldNDSRXtJM4MNCHoM2nX_tH5G5PzhwBaT9p32COexBzfW7FvDmAjWG_E6yd0WON3nDABFLdY=s1004)

*Headline Supporting text Container Icon button Previous/next month buttons Day of week labels Today’s date Unselected date Text buttons Selected date Menu button Divider*

> 图像说明：12 elements of a modal date picker.

![9 elements of a modal date picker.](https://lh3.googleusercontent.com/_EXALCwgCHHFuaXlIUOOrHCZXt2hhUygmbdtyWnfeVTg6IflispLJb753omo_C6xG7VPVuyCJJ-o9iP6XHJCBoUT_ttJ76SramxLr2ac2Yc=s1004)

*Headline Supporting text Container Icon button Unselected year Selected year Text buttons Divider Menu button*

> 图像说明：9 elements of a modal date picker.

### Modal date input

![7 elements of a modal date input.](https://lh3.googleusercontent.com/pe_zBi3HVJOCr3GceR4n1VkmDvUy4v-7M2lyyYrVMFmaJkGGBkINI4RCBge20vwablCFBS2egWnOVWw2KK0b_F4367CJnLelEbrT3_efQgjO=s2048)

*1. Headline 2. Supporting text 3. Container 4. Icon button 5. Date input 6. Text buttons 7. Divider*

> 图像说明：7 elements of a modal date input.

### Full-screen date picker

![14 elements of a full-screen date picker.](https://lh3.googleusercontent.com/KXyVj5QS-iHAE0ARdbftDWZTRy6FXBXF5lr6tb7DxvmQSMCMomgjW6CA2RI0cAoa1Rk87KQ4ggGcvs2NCrNbT3ryb5dv-XW8JUagfMsLHJqSCA=s2048)

*1. Headline 2. Supporting text 3. Icon button 4. Container 5. Text button 6. Icon button 7. Divider 8. Day of week labels 9. Today’s date 10. Selected date range 11. Unselected date 12. Text buttons 13. Selected date range start date 14. Month label*

> 图像说明：14 elements of a full-screen date picker.

## Docked date picker

### Usage

Docked date pickers allow the selection of a specific date and year. The docked date picker displays a date input field by default, and a dropdown calendar appears when the user taps on the input field. Either form of date entry can be interacted with.
Docked date pickers are ideal for navigating dates in both the near future or past and the distant future or past, as they provide multiple ways to select dates.

![Docked date picker on a desktop screen.](https://lh3.googleusercontent.com/O78E0o34bASGlfzt3IPPzg2hDByP6H73mowxt8SAMgSp1ne-70n12rtqw1Xf3LRSx7pSVdXrgE6MEqfuo4ON5GNQgO7SmgQfr-MDrSt5H0DX=s1352)

*Docked date picker on desktop*

> 图像说明：Docked date picker on a desktop screen.

### Behavior

Dates can be added by using a keyboard or by navigating the calendar UI; both options are immediately available when the docked date picker is accessed.

![Docked date picker with a text field and the UI picker showing the selected date.](https://lh3.googleusercontent.com/pIreqV4D4Ge-g3iFGX8ovVS1vPsFFSCOtL15QYYYGOBfhbJSSFDAgt8RlOUAeDN5ix07kGOnS33rn4bflaVJkfRQ0gy_N8h3TpJLZuARvgyGyw=s1352)

*Docked date picker*

> 图像说明：Docked date picker with a text field and the UI picker showing the selected date.

[▶ 观看视频：Docked date pickers adjust size dynamically](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwhi1ze1-GM3-Components-DatePickers-Guidelines-1-v01.mp4?alt=media)

> 图像说明：Animation of a docked date picker adjusting its size to the selected month.

[▶ 观看视频：The year selection menu replaces the calendar view](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwhi7618-GM3-Components-DatePickers-Guidelines-1-2-v01.mp4?alt=media)

> 图像说明：Animation of a docked date picker changing from calendar view to year selection menu view.

### Month selection

Month selection can be navigated with the corresponding back and next arrows or by tapping the dropdown menu.

![Docked date picker with a list of months May through September. August is selected.](https://lh3.googleusercontent.com/dY3kHX0_ecFKqQE611mhBBnrbXJ75C3vJANteBDZaDMwbJbBf0F-UHx0VxndDxO2utuwBhb2PItIWLA-EmcCemx2J97TwM6jbygCbeF0KBFb=s1352)

*Docked date picker month selection*

> 图像说明：Docked date picker with a list of months May through September. August is selected.

### Year selection

Year selection can be navigated with the corresponding back and next arrows or by tapping the dropdown menu.

![Docked date picker with a list of years 2025 to 2029. 2025 is selected.](https://lh3.googleusercontent.com/xrhuY9fp2kY0qfuI6uc1MRO8V26VzzOlDB1lYXgCYmMdQkBD2uep4NaHb8QhB6EJeXD3QtWYH2DDmhGJDBwh_h5NW-1kPweLlqP0GkdwDuzH=s1352)

*Docked date picker year selection*

> 图像说明：Docked date picker with a list of years 2025 to 2029. 2025 is selected.

## Modal date picker

### Behavior

Modal date pickers navigate across dates in several ways:

- To navigate across months, swipe horizontally
- To navigate across years, scroll vertically
- To access the year picker, tap the year

Don’t use a modal date picker to prompt for dates in the distant past or future, such as a date of birth. In these cases, use a modal input picker or a docked date picker instead.

[▶ 观看视频：To navigate across months, swipe horizontally](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwhkhvz2-GM3-Components-DatePickers-Guidelines-2-v01.mp4?alt=media)

> 图像说明：Animation of a docked date picker being swiped horizontally to navigate across months.

[▶ 观看视频：To navigate across years, tap the year picker and scroll vertically](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwhkizck-GM3-Components-DatePickers-Guidelines-2-1-v01.mp4?alt=media)

> 图像说明：Animation of a year picker in a docked date picker being tapped and scrolled vertically to navigate across years.

### Date range selection

Date range selection provides a start and end date. Common use cases include:

- Booking a flight
- Reserving a hotel

Modal date pickers navigate across date ranges in several ways:

- To select a range of dates, tap the start and end dates on the calendar
- To navigate across months, scroll vertically

[▶ 观看视频：Modal date range picker](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwhklm21-GM3-Components-DatePickers-Guidelines-3-1-v01.mp4?alt=media)

> 图像说明：Animation of a date range being selected on a modal date range picker.

[▶ 观看视频：Modal date range picker with vertical scroll](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwhkmci9-GM3-Components-DatePickers-Guidelines-3-2-v01.mp4?alt=media)

> 图像说明：Animation of a modal date range picker being scrolled vertically to navigate across months.

## Modal date input

### Usage

Modal date inputs allow the manual entry of dates using the numbers on a keyboard. People can input a date or a range of dates in a dialog.

![A modal date input component.](https://lh3.googleusercontent.com/wbHwuEl9MeIt2pQ5wmqX9YW1lxacBtujJsdVzrrUiSgoDgLE9N0wdrrEoSGFczbL4pERYLHOjlKOlCKGeYOvIitH6YapvNiFB2nZbLZtWYNx=s1352)

*Modal date with manual input*

> 图像说明：A modal date input component.

![A modal date input component showing a day in 1979, which would be difficult to choose using UI.](https://lh3.googleusercontent.com/dNV24VRpQEmzTzZrzM4xAR3pSZszkiT2dbgT9DV2EZ4wmZ0L_jyzkINyUC1ixOj3gSLU69EVmNsLf9OGmDsSZykGxIhE96JF9-ehiBOU96uHWg=s1004)

*For dates that don’t require a calendar view, the modal date input can be the default view*

> 图像说明：A modal date input component showing a day in 1979, which would be difficult to choose using UI.

![A modal date input with hint text for entering the date.](https://lh3.googleusercontent.com/Oov_PnKwlHfUmRZea8iKDyVDX33dNeyP7W-br5x-ZbDJGz-qMxq78jbTuG-hb6kMw7S3TiDdDK5mmtaf4dxmJoPuwDgzyHwErpyBVfiBfYOBYg=s1004)

*Alternatively, a text field with appropriate hint text can prompt for dates, such as in a form*

> 图像说明：A modal date input with hint text for entering the date.

### Behavior

You can swap between the modal date picker and modal date input using the edit or calendar icon.

[▶ 观看视频：Switching from a modal date picker to a mobile date input for selecting ranges](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwhkrz7i-GM3-Components-DatePickers-Guidelines-4-1-v01.mp4?alt=media)

> 图像说明：Animation of a modal date picker switching to a modal date input when the range selection icon is tapped.

[▶ 观看视频：Switching from a modal date picker to a modal date input for selecting a single date](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwhksla9-GM3-Components-DatePickers-Guidelines-4-2-v01.mp4?alt=media)

> 图像说明：Animation of a modal date picker switching to a modal date input when the edit icon is tapped.

### Compact breakpoint

On compact [breakpoints](/m3/pages/breakpoints/overview), such as mobile, a full-screen modal date picker is recommended to increase readability and touch target size. It can cover the entire screen.

![A full-screen view of modal date picker on a mobile device.](https://lh3.googleusercontent.com/xuk85BQyM2_6f8w_jEHkeEWLpPJOQpdfs8Cs0OOD1W61Wi40vK17fUKYQzx6UJQmDt31qaAGJIK_bM0UeXFcFPjgIGRri83gF79JqA4QKjk=s1352)

*A full-screen modal date picker on mobile*

> 图像说明：A full-screen view of modal date picker on a mobile device.

### Medium and expanded breakpoints

The docked date picker works best for medium and expanded breakpoints. It displays a date input field by default, and a dropdown calendar appears when a person taps on the input field. A person can interact with either form of date entry.
Docked date pickers are ideal for navigating dates in both the near future or past, and in the distant future or past, as they provide multiple ways to select dates.

![A docked date picker displaying a full calendar view on a large screen device.](https://lh3.googleusercontent.com/yrhYIQoQFTSlxZbpVUA8ADuplQXBQEboOaAUON6Sqn3XEC2JWN2q8KN09nciw4ijE5l5lk-QsDdSNYa2EvdWBvZMRMlVIOAnaQzR0cqfkE8=s1352)

*A docked date picker with a full calendar view is best used on larger devices*

> 图像说明：A docked date picker displaying a full calendar view on a large screen device.

### Selection

Selection is indicated through color, drawing visual attention. In date ranges, start and end dates are selected, while dates in-between appear connected with a subtle highlight.

[▶ 观看视频：Differences between selected the selected date range (August 17–23) and today's date (August 5) are shown through color and fill](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwhkykpc-GM3-Components-DatePickers-Guidelines-5-v01.mp4?alt=media)

> 图像说明：Animation of a modal date range picker showing visual differences between selecting a date range and today's date.

### Appearing and disappearing

Like other kinds of dialogs, modal date pickers use an enter and exit transition pattern to appear on the screen.
To exit a date picker, the input can either be confirmed (**OK**) or dismissed (**Cancel**). Interacting outside of the dialog will also dismiss the time picker. Unless one of these actions is taken, a time picker will continue to retain focus. Mobile full-screen pickers also have an additional close affordance (x) icon button and **Save** confirmation.
Docked date pickers appear just below the input field.

[▶ 观看视频：Modal date pickers can be dismissed through interacting with content outside the dialog, or with the action buttons in the lower right](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwhl1ir9-GM3-Components-DatePickers-Guidelines-6-1-v01.mp4?alt=media)

> 图像说明：Animation of a modal date picker's enter and exit transition.

[▶ 观看视频：Interacting with the input for a docked date picker makes the calendar view appear below](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwhl2xgp-GM3-Components-DatePickers-Guidelines-6-2-v01.mp4?alt=media)

> 图像说明：Animation of a docked date picker's calendar icon being clicked making the calendar view appear for date selection.

### Responsive layout

The sizing of the docked and modal date picker components don’t scale responsively to different breakpoints.

![Docked date picker enlarged on a large screen responsively.](https://lh3.googleusercontent.com/y901iCWyI4rL4SsTOzyYelVU9tIPMaeG2I3FOFTbStfBqZdUEAIX2MK5SNEzKHNS2F-eUO6Z9Atw87hQkhiU4ALoQgcUqQU6n0MJw2gOy-50=s1352)

*Don’t scale the date picker responsively to a larger size*

> 图像说明：Docked date picker enlarged on a large screen responsively.

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/date-pickers/accessibility -->

## Use cases

People should be able to:

- Enter dates manually by inputting text, without using the picker
- Use multiple input methods, making it accessible to those using assistive technology

On the docked date picker, the text field can be used for input.
On the modal date picker, the date input option should be available using the edit icon.

## Interaction & style

The edit icon indicates the ability to switch to the modal date input.
Interactive targets for all elements meet Material's 48x48dp minimum touch target requirement. Increasing density would negatively impact accessibility by limiting tappable/clickable targets.

![Date picker with the edit icon focused.](https://lh3.googleusercontent.com/v45tCrZsOcAKDxAMg9Q06_dEAQc_h7hMtjq78aBTYyzKyf9HeyoCxP-tMGpJe6c1qF2EEAol4jVX1Q4mv-Ympf0k2kuFl-4DSF5yfzPsDN7_Kg=s656)

*The edit icon indicates the ability to switch to the modal date input*

> 图像说明：Date picker with the edit icon focused.

![Touch target used to select September 17 to 23 on a date picker.](https://lh3.googleusercontent.com/rn1sm2ru1x0gdP3in3UYZnnixe4o9lTxAuXFgRxeLW5qgmVfClt0kk8IvJysu7eb-SpoHJN5xqeqpZyJL5tkNUewLJwWFKmfla8OHKLNhak=s656)

*Touch targets are 48x48dp*

> 图像说明：Touch target used to select September 17 to 23 on a date picker.

## Date entry methods

The date entry component offers two ways to enter a date:

- Direct text entry into a text field
- Through the date picker

The calendar icon is the exclusive entry point for the date picker.
This improves efficiency for a screen reader and other keyboard users, as it makes interaction with the date picker optional and reduces the amount of key presses required to input a date.
Each input is a separate tab stop, which improves discoverability of the control.

![Text input field next to a date picker icon provides a choice of how to enter the date.](https://lh3.googleusercontent.com/fMVY80tfh9dFbolQuIgI_D9Ad9reHgsd2lZn8kSDlNPp1MU9OcRsVzspYL3wkugnH0B2eerAPMWXB_rN8Eu-q6dmo-93_AGkLotE25NRe50=s1353)

*Entering a date either through direct text entry or the date picker*

> 图像说明：Text input field next to a date picker icon provides a choice of how to enter the date.

## Accessible date input

Automatically format the date after the user hits “Enter“ or navigates out of the text field. Don't automatically format the date by adding slashes or other special characters while the user is typing (also known as input masks). This can cause confusion for people using screen readers because it changes what they typed.

To reduce errors, accept a range of formats including dashes, spaces, slashes, dots, and 0 to the left of a single digit month/day. This is especially helpful for assistive technology users who might be more prone to errors when interacting with complex inputs.

![Numeric entry 08172323 automatically formatted to 08/17/2023.](https://lh3.googleusercontent.com/5i5KQ8j_3-Jv7JXHQWZfjEUt_OVsRX6XK3lZ9qzf8LeE7USnF_iWbHmAV3CIvb5O4qvjy9_PbRlB3RRnZ0QdNtOvov_pQGEMXN9rAkyX-WGzfw=s1352)

*The text field's logic can adapt to the user's actual input format, applying the correct formatting after the user has completed their text entry*

> 图像说明：Numeric entry 08172323 automatically formatted to 08/17/2023.

## Optional **Clear** button

If it's not needed for your use case, remove the **Clear** button from the screen to reduce the number of tab stops for keyboard users.

![Optional clear button on lower left corner of a date picker.](https://lh3.googleusercontent.com/wjFwTpkKd0a93b1RE9T6Fuk2Ph3atCSX5LziMDHE_jrsAOtJBHFTPXFXVqZXDJaG7sR_UW5w3uDBNNTdZz1QuYvLFxlBqcjLqSIX3AAZL_hQ=s1352)

*Remove non-critical actions to reduce the number of tab stops for keyboard users*

> 图像说明：Optional clear button on lower left corner of a date picker.

## Affordance for keyboard shortcuts

Ensure keyboard shortcuts are readily available for keyboard and screen reader users by providing the shortcut key in the tooltip. It should be included in the hint description to be read out by the screen reader.
As shown here, the previous year button is interactive and can therefore be focused via the keyboard. Upon focus, the tooltip explains the behavior of the button and shows the shortcut key.

![Shift + Page up is the keyboard shortcut to go to the previous year on a date picker.](https://lh3.googleusercontent.com/X9hQVQmU5Ye_AnFdUdTg2d7LWWnPgzE8JDbJa0OK143PkSh1bb2QojOtUhOC8dI4D_lZxTAWA2easKG5ftiAvbf0ibsElmquAHwPZUXy8EjbzQ=s1352)

*Keyboard tooltip example for date picker*

> 图像说明：Shift + Page up is the keyboard shortcut to go to the previous year on a date picker.

## Truncated labels & tooltips

Truncating labels isn't ideal, but tooltips allow the full text to be shown on hover or keyboard focus.
Days of the week are not interactive and are therefore not focusable via keyboard, yet the tooltip is available on hover. The date picker relies on the conventionality of these abbreviations for some assistive technology users.

![A pointer hover over the “T” day on a date picker produces the tooltip “Tuesday.”](https://lh3.googleusercontent.com/1cLbgmIT7zmMdWA4zzbcyda38RPEfNHNIYpW_ygExW-aYEPfe3bA88zjh-OKHv4_3t68hw9QvdHc0aj1Scpm0WNIJ8kqKAhDzmVspzn3CN5NZQ=s1352)

*Days of the week are not navigable via keyboard, so the tooltip is shown only on pointer hover*

> 图像说明：A pointer hover over the “T” day on a date picker produces the tooltip “Tuesday.”

## Color contrast between dates

Dates should have contrast of at least 4.5:1 between the link text colors and the background.

![A date picker’s label text passes the color contrast minimum of 4.5:1.](https://lh3.googleusercontent.com/JsvqnZSQ-v8NTjvMybmihL0-mQ-1ePqXpcHPrDgUwezY1QxcdI2gb8J-3PfWsWi2AoFfwIKEKWnhGi0AsjCYeMBz2Y5YMhMmq31GdZRLcRUE=s1352)

*Dates pass the 4.5:1 contrast minimum*

> 图像说明：A date picker’s label text passes the color contrast minimum of 4.5:1.

## Keyboard navigation

| Keys | Actions |
| --- | --- |
| Enter/return | Enter/return |
| Enter/return | Closes the calendar and saves the selected date |
| Page up/down | Move to the same date on next/previous month |
| Home/End | Move to the first day of the month |
| Shift + Page up/down | Moves to the same date in the next/previous year |
| Shift + M | Moves to the month list dropdown |
| Shift + Y | Moves to the year list dropdown |

## Labeling elements

The text field's accessibility label should clearly state the purpose of the input (for example, event date or reservation date) and should match the placeholder text when the field is empty.
The helper text (below the text field) should specify the date format (for example, MM/DD/YYYY or YYYY/MM/DD) and act as a description for the text field. The default helper text is "MM/DD/YYYY," but this can be customized.

![Text field accessibility labels.](https://lh3.googleusercontent.com/-lPhs9eCHmy5zS-_CHz-fTF1PlUO1zKilYYRLxNXXqJLYlS6GMOoV1nlWNbN38R6ZU4hVYiBvQ5nAmX1BMx7EVye-2OrpX2clG-0-QtJIRPZnA=s1352)

*The accessibility label clearly states the kind of input as an event date*

> 图像说明：Text field accessibility labels.

| Element | A11y label | Role |
| --- | --- | --- |
| Previous / next month and year | “{label}” | Button |
| Month and year dropdowns | “{label}” | Button |
| Days of the week | Column header | |
| Month grid | Grid | |

## Screen reader verbalizations

To support screen reader users, labels are used to enumerate the complete date. This allows screen reader users to hear the full context of "Monday, August 17” instead of just part of the date.

![Current date label providing day, month, and year for screen reader accessibility.](https://lh3.googleusercontent.com/4gGnDF9gFAQDQZmaLM1vo5CMW08QZCWH3UDWe58r_Q6LYPDe-T4DWoF6nt_-h-W725S0BuEK8-5VtvZgc1VpQy-7fjHWLmQURlIjliUn9q1e=s1352)

*Screen readers will state the full day, month, date, and year instead of just the number 17*

> 图像说明：Current date label providing day, month, and year for screen reader accessibility.
