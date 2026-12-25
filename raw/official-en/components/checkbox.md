# Checkbox

> 来源：https://m3.material.io/components/checkbox ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-08-12T09:52:55.631Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/checkbox/overview -->

- Use checkboxes (instead of switches or radio buttons) if multiple options can be selected from a list
- Label should be scannable
- Selected items are more prominent than unselected items

![3 checkboxes in a diagram demonstrating all three states.](https://lh3.googleusercontent.com/exZiUNWF_PUvTrPNJGaWAWaeTXWZoUxtxyoOeXviCa3MJ6mhdKFRhug8_MPQ_3fg-zzJWLJVzE3aw2UOdnOKmEpSa9WcpUhYphrGu6oKXZr6aw=s2048)

*Unselected, selected (hover), and indeterminate checkboxes*

> 图像说明：3 checkboxes in a diagram demonstrating all three states.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Android / MDC | Android Views (MDC-Android) | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/Checkbox.md) |
| LIT_IMPLEMENTATION | Web | Available | [打开](https://github.com/material-components/material-web/blob/main/docs/components/checkbox.md) |
| Jetpack Compose | Jetpack Compose | Available | [打开](https://developer.android.com/develop/ui/compose/components/checkbox) |
| Flutter | Flutter | Available | [打开](https://api.flutter.dev/flutter/material/Checkbox-class.html) |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |

## Differences from M2

- Color: New color mappings and compatibility with dynamic color
- States: New indeterminate states as well as error states for unselected, selected, and indeterminate

![Color mapping of a checkbox in M2.](https://lh3.googleusercontent.com/gprzVc3B89_jyDaqUMuy3bzr5W1MYO2OCU39p_VfawTpq_L76MlnOWJBbvbIqaewE2YVrSnuXCUp_aXmNGRMja9ZDqVW0z95G6UHCU_h7ELI=s656)

*M2*

> 图像说明：Color mapping of a checkbox in M2.

![Color mapping of a checkbox in M3 with new color.](https://lh3.googleusercontent.com/X8BD4rEvANJ4RzS6bZObmpS-wqDr848jv7j2yWEqe3gjOTaZd7hfC6PMAqVzXcPXwjV0Gj4zMugIjhFazrDFe2UEecjcLEt5b2wHlOHPfjky-w=s656)

*M3*

> 图像说明：Color mapping of a checkbox in M3 with new color.

## Specs

<!-- canonical tab URL: https://m3.material.io/components/checkbox/specs -->

## Tokens & specs

Browse the component elements, attributes, tokens, and their values.

_Interactive component token table (component tokens) archived as `raw/source/dsdb/TOKEN_TABLE.31f16b44fe03b0c0.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Checkbox

![Diagram of checkbox indicating the 2 parts of its anatomy.](https://lh3.googleusercontent.com/o7Jd5nbugG-76fMDJwv-WD-ardrEfZF5Nxfq_8Pikz0V6pnzJXvDA6C4NPzOpZ3z39Rjb6tb1yxxQs8GBhn0L11_ozezB4FsTlSHGIQrRFcz=s2048)

*Container Icon*

> 图像说明：Diagram of checkbox indicating the 2 parts of its anatomy.

## Color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview)

![Checkbox color roles in light and dark themes.](https://lh3.googleusercontent.com/tRScc_0bS1gM7jai2Ojj3qDzyhE696wedzZNPry2Pson8ONvZ_S_IoRUO6RwZBC5-YQUmgqLKG0xWldIJ5y_DT6lfRcty3F0JPY7pJvbqkZG=s2048)

*Checkbox State-layer Icon*

> 图像说明：Checkbox color roles in light and dark themes.

### Adjacent text label color

Use the color role **on surface** for adjacent text labels. This remains the same even if interacting with the label or component.

![Checkboxes with text labels. The text color is the same for checked and unchecked checkboxes.](https://lh3.googleusercontent.com/712ygEoSMR9tGvygN9LKJ8DZ7BhOWkzxv1y86AilaXmqdTa30fz5WP68koUEZThkz30akxDDI3CUbIxJh6PeEKIj2HK48__RTspIhYMIFFeX=s1352)

*The text color remains the same regardless if the checkbox is selected or not*

> 图像说明：Checkboxes with text labels. The text color is the same for checked and unchecked checkboxes.

## States

States are visual representations used to communicate the status of a component or interactive element. [Learn more about interaction states](/m3/pages/interaction-states/overview)

![Side by side view of states in light and dark themes.](https://lh3.googleusercontent.com/Yor59BqmDg2qk4vgXtDVI9FzkAcqUFQZ4EjWrwLc_rYafcVTgirLkf-bt1t7JbvpRyPYQYvrP8ZM_ZgYUA17VWtk1h9UJcckiG_W0NPLDled=s2048)

*Enabled Disabled Hovered Focused Pressed*

> 图像说明：Side by side view of states in light and dark themes.

## Measurements

![Diagram of a selected checkbox with a container width and height of 18dp and a state-layer width and height of 40dp.](https://lh3.googleusercontent.com/CcUqIZiHlrkBXYmqL54pCjCjsNpVnHsMf6QdUXITGzV89PkHrNbV84_w9I5ZgcNPlMFcCVbTxYhZzVbMESebqg2wWiSlqbYaRNstFOLT5P-s=s2048)

> 图像说明：Diagram of a selected checkbox with a container width and height of 18dp and a state-layer width and height of 40dp.

| Attribute | Value |
| --- | --- |
| Container size | 18dp |
| Container corner shape | 2dp |
| Icon size | 18dp |
| Icon alignment | Center-aligned |
| Target size | 48dp |
| State-layer size | 40dp |

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/checkbox/guidelines -->

![A list of burger additions represented with checkboxes.](https://lh3.googleusercontent.com/-MDo_FoxVBOXIRmIYpFlWKFuIehdqI4-SSVAxgBu_uhUfSfqK0TUUUxajSTKKXVFnt1N0cH3aNE-qTeXtiVZalIWGjInJ1nXnJ7A0sP-Qlo=s2048)

*Checkboxes in a list of items*

> 图像说明：A list of burger additions represented with checkboxes.

## Usage

Use checkboxes to:

- Select one or more options from a list
- Present a list containing sub-selections
- Turn an item on or off in a desktop environment
- Visually group similar options together

![List of 80's songs indicating choice through checkbox selection.](https://lh3.googleusercontent.com/UywdFgmlnjI7NI5Oi7K4IHCof4MErXUx8Psc-FdxxDk85K_WgaFoF4jXFt-DgQtm0xXQaxuuJJFNcOppV6fnVmVtmXgb0fpwO4o2Yxh40ucI=s1352)

*Checkboxes select multiple, related options*

> 图像说明：List of 80's songs indicating choice through checkbox selection.

Checkboxes should be used instead of switches if multiple, related options can be selected from a list. Checkboxes visually group similar items effectively and take up less space than switches.

![List indicating choice with checkbox selection.](https://lh3.googleusercontent.com/pcrTWSekNmKgbbBYiHtX63kxG6JikS179SUg_QEmcuIKRRXN0dRVpMtQd2Hpy2wXv3INO86C68ZUQjVNWH-mHfI2DVsWwX6ThZb4SGkTwGxd=s656)

*Checkboxes let users select one or more options from a list. A parent checkbox allows for easy selection or deselection of all items.*

> 图像说明：List indicating choice with checkbox selection.

![A list with multiple switches selected.](https://lh3.googleusercontent.com/vRG6Wt7btTyrzCpGSTeBv5NWWzBxUxP1eLwKAEQLRHsYS3JXlhQyYdfV8Rv_GZRLaolf28nfVxEx6RWXhjPgRLbamE2CXjOEMI8iWFGwLII=s656)

*If a list consists of multiple options, don't use switches. Instead, use checkboxes. Checkboxes imply the items are related, and take up less visual space.*

> 图像说明：A list with multiple switches selected.

### Alternate selection controls

Checkboxes, radio buttons, and switches are the three main selection controls. They all help people make choices, like selecting options or switching settings on or off.

- Use checkboxes to select multiple related options in a list.
- Use radio buttons to select a single option in a list.
- Use switches to select standalone or more verbose options in a list, like settings.

![Diagram of 2 radio buttons, one selected and one unselected.](https://lh3.googleusercontent.com/zxNs4FI6T_OqcU7731SqF0wzdHAcg1TBm1wioS0ulaHInu4D5QVyrcPM9WuQV4dNXoTxMhZ7mZH7-nMGNhB85Ni_wdyBM9QzLLBrkC3Mx9x5=s656)

*Radio buttons*

> 图像说明：Diagram of 2 radio buttons, one selected and one unselected.

![Diagram of 2 switches, one selected and one unselected.](https://lh3.googleusercontent.com/Yc1wbjFZoEVIfQ5ddrJm_-OY6et0fb1UOUMFzpVbdOZC-kljk9Df13Qd-iPBIzdklQh-NjNDr0WVBD-7esVuJ_YwC_h3YfJFC_jbV2fZ9J4=s656)

*Switches*

> 图像说明：Diagram of 2 switches, one selected and one unselected.

## Anatomy

![Diagram of checkbox indicating the 2 parts of its anatomy.](https://lh3.googleusercontent.com/2LJbZd-4wyuuz1W6DpdYAlBUo3sPtxEKXiwE8CtgERxKKJhC2DmPHZmbPo5_RkjZliH3GjVeNWGdCAe-H6CfsKiw2vk8gcQT7wY_yXVEEXiV=s2048)

*1. Container 2. Icon*

> 图像说明：Diagram of checkbox indicating the 2 parts of its anatomy.

## Responsive layout

In expanded breakpoints, placing checkboxes within a contained region such as a side sheet can help group related controls and available actions.

![Desktop screen showing music albums and a side sheet containing checkboxes for filtering music genres.](https://lh3.googleusercontent.com/9GJtncV9qQ571r78-Su9HNTzQ3SjFsLz2INqgWGjRc309DxDnvWO04m-FeAZrb0VvoHlhuUDYIdoeHjtwyeFuu7_-r_nQPilSN3q8lc0bX4K=s1352)

*A side sheet can group related controls on larger screens*

> 图像说明：Desktop screen showing music albums and a side sheet containing checkboxes for filtering music genres.

## Behavior

Multiple checkboxes in a list can be selected.

[▶ 观看视频：Selecting multiple items in a list using checkboxes](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwj3f7ot-GM3-Components-Checkbox-Guidelines-1-v01.mp4?alt=media)

> 图像说明：Using checkboxes to select a list of extra ingredients, like pickles and tomatoes, to add to a meal.

Checkboxes can have a parent-child relationship with other checkboxes.

- When the parent checkbox is checked, all child checkboxes are checked
- If a parent checkbox is unchecked, all child checkboxes are unchecked
- If some, but not all, child checkboxes are checked, the parent checkbox becomes an indeterminate checkbox. Checking an indeterminate checkbox checks all child items.

[▶ 观看视频：Use a parent checkbox to make it more efficient to select many items](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwj3h4ri-GM3-Components-Checkbox-Guidelines-2-v01.mp4?alt=media)

> 图像说明：Checking parent checkbox also checks child items. Unchecking one child item makes parent indeterminate.

When selected, a checkbox clearly and instantly communicates its selected state.

If used to turn something on or off, the action should be immediately executed.

[▶ 观看视频：Turning an item on or off using a checkbox](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwj3iba1-GM3-Components-Checkbox-Guidelines-3-v01.mp4?alt=media)

> 图像说明：Selecting a checkbox for turning on dark mode immediately changes the phone theme.

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/checkbox/accessibility -->

## Use cases

People should be able to use assistive technology to:

- Navigate to a checkbox
- Toggle the checkbox on and off
- Get appropriate feedback based on input type documented under [Interaction & style](/m3/pages/checkbox/accessibility#6a2f55e5-2fa0-4204-b6d1-62362dda89c7)

## Interaction & style

Users should be able to select either the text label or the checkbox to select an option.

![In a list, checkboxes for 2 items are selected via their text labels.](https://lh3.googleusercontent.com/9KsTLtNZn4m7QmfabAg_t5XnHm0C8mTsOu1MvBly_286W-84jJ3sn-gFu2TktlL9ZNpRgC1CfeoBklTMQQxVXpXG93w1CEUyKVLNUJrA0QKO=s1352)

*A checkbox selected via the text label*

> 图像说明：In a list, checkboxes for 2 items are selected via their text labels.

The parent checkbox has three states: selected, unselected, and indeterminate.

Checkboxes can be selected or unselected regardless of the state of the other checkboxes in a group.

If some, but not all, child checkboxes are checked, the parent checkbox becomes indeterminate. Selecting an indeterminate parent checkbox will check all of its child checkboxes.

![In a list, a child checkbox for 1 item is selected and the parent checkbox is in indeterminate state.](https://lh3.googleusercontent.com/uxUGkBIVKxmyF1xEKsUigtX4zJGbPXzEkOwKQGbxWiqimn4vITrQ3kpyACXt7GK5Do6HmV3a9defSRJ4OC6tm26rZf-z0rWErM7aNmd2EV12IQ=s1352)

*An indeterminate selection indicating that at least one checkbox is selected within a group*

> 图像说明：In a list, a child checkbox for 1 item is selected and the parent checkbox is in indeterminate state.

## Avoid applying density by default

Don't apply density to checkboxes by default — this lowers their targets below our best practice of 48x48 CSS pixels. Instead, give people a way to choose a higher density, like selecting a denser layout or changing the theme.

To ensure that this density setting can be easily reverted when it's active, keep all the targets to change it at minimum 48x48 CSS pixels each.

## Keyboard navigation

| Keys | Actions |
| --- | --- |
| Tab | Moves focus to enabled chip or chip group |
| Space or Enter | Activates, selects, or deselects the focused chip |
| Backspace or Delete | Removes currently focused input chip |
| Arrows | Moves focus between chips |

## Labeling elements

If the UI text is correctly linked to the checkbox, assistive tech (such as a screen reader) will read the UI text followed by the component’s role.

The accessibility label for an individual checkbox is typically the same as its adjacent text label.

![Accessibility labels of a checkbox.](https://lh3.googleusercontent.com/pDyVDLcB1p4viTbA6zNJqvmv3u6QVQGLnGGetpijreNktrFv1mu3iupttqSHFjQv1bEoRkUJXnfKtSOFdEBdWKjf252RqspCtfyHrzYpOKAN=s1352)

*The accessibility label clearly states the text label of the checkbox*

> 图像说明：Accessibility labels of a checkbox.
