# Radio button

> 来源：https://m3.material.io/components/radio-button ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-08-04T10:48:45.543Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/radio-button/overview -->

- Use radio buttons (not switches) when only one item can be selected from a list
- Label should be scannable
- Selected items are more prominent than unselected items

![1 radio button is selected from a list of 4 radio buttons of different ringtones.](https://lh3.googleusercontent.com/cMXTa9KWiSiX2l0Euwld1AEjtBpWOwMkh12BH0tAxEe81uoLhCv5AGOlZ1jNLNAolhtKV-HtwsnLjcSjkgIVo5KC8pzaPrHpm6-z2AKBHg8=s2048)

*Radio buttons can be selected*

> 图像说明：1 radio button is selected from a list of 4 radio buttons of different ringtones.

## Resources & availability

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Android / MDC | Android Views (MDC-Android) | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/RadioButton.md) |
| LIT_IMPLEMENTATION | Web | Available | [打开](https://github.com/material-components/material-web/blob/main/docs/components/radio.md) |
| Jetpack Compose | Jetpack Compose | Available | [打开](https://developer.android.com/develop/ui/compose/components/radio-button) |
| Flutter | Flutter | Available | [打开](https://api.flutter.dev/flutter/material/ThemeData/useMaterial3.html) |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |

## What’s new

- Color: New color mappings and compatibility with dynamic color

![App screen with 1 active button selected from list of 3 buttons.](https://lh3.googleusercontent.com/n5Mdvj3_E--OVoz1Je7_JpH9Z54mU8nBPb6dn9u_cTpTKRrli4kx5QVg1s0X7IXvPfG91vl6P2XlxvDizdfhaYilIeqQjfAM1O_eN-iEpd5Z=s1352)

*Radio buttons feature new color mappings*

> 图像说明：App screen with 1 active button selected from list of 3 buttons.

## Specs

<!-- canonical tab URL: https://m3.material.io/components/radio-button/specs -->

![Diagram of enabled radio button.](https://lh3.googleusercontent.com/dhK9o6CpKl0rU0nNthzBHEz_WjPB264BCIZiXJisj5qoYSGwynygzLH2JUgl2RyYjyArXkZNMdlpDOC6MEm1gY36QdhZED-VFVcPsQuff1rHZg=s2048)

*Radio button icon*

> 图像说明：Diagram of enabled radio button.

## Tokens & specs

[Learn more about design tokens](/m3/pages/design-tokens/overview)

_Interactive component token table (component tokens) archived as `raw/source/dsdb/TOKEN_TABLE.6acb269a58d5f93f.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview)

![Diagram of selected and unselected radio button colors.](https://lh3.googleusercontent.com/AiZMdjDtHEF9acx935WgjONj_Kvnb5Zl00C7Q1pxV56QjHx29o9tmyo4ACyJzafBGMDlrnOQBqScIiZY2mk205cbNAtBBqmtDAQR2ya7bcny=s2048)

*Radio button color roles used for light and dark themes: Primary On surface variant*

> 图像说明：Diagram of selected and unselected radio button colors.

### Adjacent text label color

Use the color role **on surface** for adjacent text labels. This remains the same even if interacting with the label or component.

![Radio buttons with labels. The labels are the same color for both selected and unselected radio buttons.](https://lh3.googleusercontent.com/aFf7EK2cXKvdJegnbGx-u44UtDR9NZkQxw81UNCX4Q_D6_dvx_psq5rttJYfH9qytzYEkAxpFiNcej-7JO8Q0Mu6ySIq2h6sfDJN-BHFygZr=s1352)

*The text color remains the same regardless if the button is selected or not*

> 图像说明：Radio buttons with labels. The labels are the same color for both selected and unselected radio buttons.

## States

States are visual representations used to communicate the status of a component or interactive element. [Learn more about interaction states](/m3/pages/interaction-states/overview)

![Diagram of radio button states including enabled, hover, focus, pressed, and disabled.](https://lh3.googleusercontent.com/batG4K9NgonMPOe8NtbqKBf_5HbQhLrGbpIrPzKU2lPdbMfVm8nbualfdj3tFA5cfGE9OLgj4lxybNV6a8-d90gixbpw7mm11V6ky0s5-ik=s2048)

*Enabled Hover Focus Pressed Disabled*

> 图像说明：Diagram of radio button states including enabled, hover, focus, pressed, and disabled.

[State specs are in the token module above](/m3/pages/radio-button/specs#3eef19a6-cdcb-4ecf-b1af-2b8095d485ac)

## Measurements

![Diagram of radio button layout values.](https://lh3.googleusercontent.com/Mix21eJwewQUVsSEPZiI8V9QtuoPH_Fw_CYVBaXX1vwpGyYgkN0dC8tdrO6WXjS-ADSW8GMMsDP5MNkMUF1i4izhNjHk7lsA8tAHRlZZ-L8H=s2048)

*Radio button size measurements*

> 图像说明：Diagram of radio button layout values.

| Attribute | Value |
| --- | --- |
| Icon size | 20dp |
| State layer size | 40dp |
| Target size | 48dp |

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/radio-button/guidelines -->

![1 radio button is selected from a list of 4 radio buttons of different ringtones.](https://lh3.googleusercontent.com/AIoOqT0xbaa73hbXtmE6y2orE7DaeGCl9LDBQELNi9tu6n5rbugjNY0Nrd6lJl7CZ5eNyBba9uIloqXLnK_1yE6AturYH4oi_DQQHfVW4Hzy=s2048)

*Radio buttons*

> 图像说明：1 radio button is selected from a list of 4 radio buttons of different ringtones.

## Usage

Radio buttons are the recommended way to allow users to make a single selection from a list of options.

Only one radio button can be selected at a time.

[▶ 观看视频：Radio buttons should always be accompanied by clear inline labels](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmcelfjb2-GM3_Radio-button_Guidelines_02_IA_v01.mp4?alt=media)

> 图像说明：1 of 3 languages is chosen using radio buttons. Selecting a language deselects the previous 1.

Use radio buttons to:

- Select a single option from a set
- Expose all available options

![2 radio buttons are used for allowing or turning off notifications. 2 checkboxes are used for microphone and location access.](https://lh3.googleusercontent.com/0r7kTyyIPLuaJOtrrVY67tbKAHjWSo-x_fgsxzcuuwTR7XarGOfgrcHoADjyBbFOfhmD_QZY_Ulx5biKvlMf7idfyIXJ8hmF97KM68yuTnVr=s1352)

*Radio buttons are single-select, unlike checkboxes which are multi-select*

> 图像说明：2 radio buttons are used for allowing or turning off notifications. 2 checkboxes are used for microphone and location access.

![Filter page with 4 sort by options as radio buttons. Relevance is selected.](https://lh3.googleusercontent.com/KT2YyDVRgLAfh8mrGXjUvJYEPlTQd_BFuvknSzVXVd3apJoaEn_ttwBvo0HVUnLQxoRjRZF-wC_7GnA1qaiNKS_tRPAUmaLHqJS88qwDOjLd=s1004)

*Use radio buttons when only one option can be selected from a list*

> 图像说明：Filter page with 4 sort by options as radio buttons. Relevance is selected.

![Meal options page with the Additions item selected, along with 4 nested checkboxes for selecting various toppings. All checkboxes are selected.](https://lh3.googleusercontent.com/8AAyR18SbcweDmzBKRVoiu0dlGRrZlv9p65BK9SH1Y6OoEqv-BRIfgudxXczqOV0yfwMdN5cTH0xj967GTEEyo9Zf_HEGcJB_WbjxmgTFWbU=s1004)

*Use checkboxes when multiple options can be selected from a list*

> 图像说明：Meal options page with the Additions item selected, along with 4 nested checkboxes for selecting various toppings. All checkboxes are selected.

Avoid nesting radio buttons or using radio buttons to select multiple options.

![Selected radio button with 2 nested radio buttons.](https://lh3.googleusercontent.com/wUnSBHVi796gIIh7x-ngaCGk0eYmw8XZEuRs9C628Qooo0I73ZxLpJX-MnAaWihgROapfoDkxwjjp-i0Fj_gus8h9rkN7FBPFoVYJ1xPBwsvQQ=s656)

*Don’t nest radio buttons*

> 图像说明：Selected radio button with 2 nested radio buttons.

![2 radio buttons selected at once from a list of 3 buttons.](https://lh3.googleusercontent.com/ox7YqQJONJB9y-ZrjGQy1WJbxHIXsQeaudMYp3uBawg0JgUs9JyjtQllJAhMGcAWfA-hah2ZVmwMFQDC9tCcJC3ROJdPy0P1LLpMQslgql0=s656)

*Don’t allow radio buttons to select multiple options*

> 图像说明：2 radio buttons selected at once from a list of 3 buttons.

### Alternate selection controls

Radio buttons are one of several selection controls, which allow people to make choices such as selecting options or switching settings on or off.

Switches and checkboxes are alternative selection controls that can be used to change settings or preferences.

![A selected and unselected switch.](https://lh3.googleusercontent.com/KU6IBHzYnT-Nq8D8-ajY1eHGeujFZttS4vCqLLkvlGemdMq-tv_Ty4Q6rKuolU6MiOPPSXusbrhMugph28b2wIIpeidFiIbg_bmpV7pD6pzp=s656)

*Switches*

> 图像说明：A selected and unselected switch.

![An unselected and selected checkbox.](https://lh3.googleusercontent.com/4lOa1D3ypR42DWWOgj0eiRyzaOlvhQX7WJGqouRiXLNJlqG7zj80s7cEUQPOInPdb_pOSOWAriNWj6fXPi9WMwfc40M3MyKCAe6GZBD19yIdgg=s656)

*Checkboxes*

> 图像说明：An unselected and selected checkbox.

Use radio buttons when there are five or fewer options.

Consider using a drop-down menu instead of radio buttons when it’s important to save space on a screen. However, drop-down menus require additional steps for a person, both in the number of clicks and cognitive effort.

![A filter UI with 1 radio button selected from a list of 3 buttons.](https://lh3.googleusercontent.com/yGESb21jKBBy2orH3Px1olHeAkIrSGVyyjxO8hhkkuJBgCuhhmyoBMFvJsSa63P0JZCBA-_8YMwPelmoTxnbS5zwS1MLNV8iOpiAf96vCIlTfA=s656)

*Use radio buttons when there are five or fewer options*

> 图像说明：A filter UI with 1 radio button selected from a list of 3 buttons.

![A dropdown menu with a list of 4 options.](https://lh3.googleusercontent.com/zSX6M5djcjUWuf2Nyb7tHYbOQF2e5oFHYEdHmu8nFe-M-ZFXzRntmUNCVNxqlnBzJ3tdKpLMhIergamKty53u1Sq0J8tg_eLgVGnZxdmyH4_=s656)

*Consider using a drop-down menu instead of radio buttons when space is constrained*

> 图像说明：A dropdown menu with a list of 4 options.

## Anatomy

![3 elements of a radio button.](https://lh3.googleusercontent.com/XGorEYRYjQE1gDgMhBQa2_3IbSYRfLthImeh7D2nQxnDFpybrKCCuFyh3wbyEsIVcrYe_XOmyrjVdAePjgquRsrOe6vUHIbfrBDwB5ooledr=s2048)

*Selected icon Adjacent label text Unselected icon*

> 图像说明：3 elements of a radio button.

### Adjacent label text

Always pair radio buttons with an adjacent label describing what the radio button selects.

Because only one radio button can be selected at a time, each choice must have its own label.

[▶ 观看视频：Radio button always need label text](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmcelh3zd-GM3_Radio-button_Guidelines_13_IA_v01.mp4?alt=media)

> 图像说明：Checkout page with 2 radio buttons for home and office addresses. The labels are "Home" and "Office."

## Placement

Radio buttons are often arranged in stacked layouts.

![Settings page with 3 stacked radio buttons for selecting a language.](https://lh3.googleusercontent.com/cNik5uqvGxqqxNbmg8mFbU2QU3w28QjqGGYCuhhVVZrs6uZQbh44zQURKBWbUDxL8cyuaLneUDtrBLuPv_A7VkSAJSmt5hulLr2YUGL-i5I=s1352)

> 图像说明：Settings page with 3 stacked radio buttons for selecting a language.

Radio buttons should be vertically listed and have one option always selected.

![3 radio buttons with 1 option selected.](https://lh3.googleusercontent.com/PhoHt600a3VMwiu0fq9gYztml5MaL2jAeiSfdeAr1Wz6wMTObvylZE0ASn55rqIdfSJZqdCypmvSB839cNlLkoiZ8XPZZHGInDxqtXLJSAGD=s656)

*Radio buttons should always have one option pre-selected*

> 图像说明：3 radio buttons with 1 option selected.

![2 radio buttons side by side with 1 option selected.](https://lh3.googleusercontent.com/942AbOO0SxK9xysWzSbuLXLsEABo9nyese9f0PCH3XOCfpDuYYJ8EMnnTyy7ZcHOMpKi8M5rED6DHqhvsuQy8qYR8r5TBV_11OOtQgCUeV1G=s656)

*Avoid using horizontal radio button lists*

> 图像说明：2 radio buttons side by side with 1 option selected.

## Behavior

A radio button is successfully selected when a person clicks or taps either the radio button icon or the label.

[▶ 观看视频：Radio buttons should take effect immediately, unless they're in a dialog or page that needs to be saved](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmcelja73-GM3_Radio-button_Guidelines_17_IA_v01.mp4?alt=media)

> 图像说明：Selecting the radio button for dark theme instantly changes the screen to dark theme.

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/radio-button/accessibility -->

## Use cases

People should be able to do the following with assistive technology:

- Navigate to a radio button
- Select a radio button
- Get appropriate feedback based on input type

## Interaction & style

A radio button can be either selected or unselected. Selecting one radio button deselects any others. A radio group can start with one radio button selected, or none selected.

Once a radio button is selected, the group can’t be deselected. To let people opt out of their selection, either provide a **Not applicable** or **No option** radio button, or provide a separate way to deselect all radio buttons, like **Clear selection**.

People should be able to select either the text label or the radio button to select an option.

[▶ 观看视频：Only one radio button is selected at a time](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmcelaxg0-GM3_Radio-button_Accessibility_01_IA_v01.mp4?alt=media)

> 图像说明：Selecting between radio buttons for a home and office address.

### Avoid applying density by default

Don't apply density to radio buttons by default. This lowers their targets below Material's recommendation of 48x48 CSS pixels. Instead, give people a way to choose a higher density, like selecting a denser layout or changing the theme.

To ensure this density setting can be easily reverted when it's active, keep all targets to change it at a minimum of 48x48 CSS pixels each.

## Initial focus

When outside the radio group, **Tab** moves focus directly to the selected radio button, or the first one if none are selected.

**Shift+Tab** instead focuses on the last radio if none are selected.

Use the **arrows** to navigate between options.

![The Tab key focuses on the first of 2 stacked radio buttons.](https://lh3.googleusercontent.com/78kYREiJCSI7Bc93QgVXELRAPDq8g5WBlk9HWz6LCgWKs34-lKhZqeDfk27YY1c1-gq-E-jhQNn5u-z8vmLrxyd_dLfFHLadTSyzmfkPCG4=s656)

*Tab brings the focus to the initially selected item or the initial radio option*

> 图像说明：The Tab key focuses on the first of 2 stacked radio buttons.

![The up and down arrow keys move through a list of stacked radio buttons.](https://lh3.googleusercontent.com/00hhMiFnJ7HLhIaCfA3MpJw-xb4AajHvDum57BCv9YZoWPy24hOngrLPVZE0d444_Sr8vqT7BoEXbwdg42w8qgtBew9rX2YFnkNskA2_MhYaow=s656)

*Arrows move to next element in a list*

> 图像说明：The up and down arrow keys move through a list of stacked radio buttons.

## Keyboard navigation

| Keys | Actions |
| --- | --- |
| Tab | Moves focus into the group to the selected radio button, or the first if none are selected |
| Shift + Tab | Moves focus into the group to the selected radio button, or the last if none are selected |
| Arrows | Moves focus and selects the previous or next radio button. Wraps focus and selection between the first and last radio buttons. |
| Space | Selects a focused radio button. If already selected, does nothing. |

## Labeling elements

If the UI text is correctly linked to the radio button, assistive tech such as a screenreader will read the UI text, followed by the component’s role.

The accessibility label for a group of radio buttons is typically the same as its title. The role is **Radio group**.

![Accessibility tags for a radio button group.](https://lh3.googleusercontent.com/e3QxntKyM2li_xktowYocX6hYFkdxYRIbMCJJQNIBKKO-sGJwzSlTGhJSCuJ6hN-8eWnbBHMhJjHaaqbCjvbOdfSLZwjSEFnqVNKXxlD73U=s1352)

*Label the radio group based on the category title*

> 图像说明：Accessibility tags for a radio button group.

The accessibility label for an individual radio button is typically the same as its adjacent text label.

![Accessibility tags for a radio button.](https://lh3.googleusercontent.com/8XGdTEnYbummfKes6L2Fm5QX8XZCRdQRkE9dvteTKTMl5ilAP7_0e7y4FAZ74gHqoqiSKaWgFw4lCg7abJbnFEZxM8JWoqyCTkAS01KlayMf=s1352)

*Label the radio button based on its label text*

> 图像说明：Accessibility tags for a radio button.
