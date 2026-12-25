# Segmented buttons

> 来源：https://m3.material.io/components/segmented-buttons ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-09-16T18:16:25.985Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/segmented-buttons/overview -->

> Note: star Note: Segmented buttons are no longer recommended in the Material 3 expressive update. For those who have updated, use the connected button group instead, which has mostly the same functionality but with an updated visual design.

- Segmented buttons can contain icons, label text, or both
- Two variants: single-select and multi-select
- Use for simple choices between two to five items (for more items or complex choices, use chips)

![Two variants of segmented buttons.](https://lh3.googleusercontent.com/7xfCdoBfBIMHr36NZ877wSRX9YClKmwFf2edQgsXK2z2Ge24a9ZafIGHvHRjxcWIW3xHJZKXu23-JGhE3tbgDgkA9J7cv8ZRMdvirOuesBcTfA=s2048)

*Single-select segmented button Multi-select segmented button*

> 图像说明：Two variants of segmented buttons.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Android / MDC | Android Views (MDC-Android) | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/Button.md#toggle-button) |
| LIT_IMPLEMENTATION | Web | Unavailable | — |
| Flutter | Flutter | Available | [打开](https://api.flutter.dev/flutter/material/SegmentedButton-class.html) |
| Jetpack Compose | Jetpack Compose | Available | [打开](https://developer.android.com/develop/ui/compose/components/segmented-button) |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |

## M3 Expressive update

**May 2025**

The segmented button is no longer recommended. Use the [connected button group](/m3/pages/button-groups/overview/) instead. [More on M3 Expressive](https://m3.material.io/blog/building-with-m3-expressive)

## Differences from M2

- **Color:** New color mappings and compatibility with dynamic color
- **Icons:** Optional check icon to indicate selected state
- **Layout:** Taller container height of 40dp
- **Name and variants:** Segmented buttons were previously known as toggle buttons. They now have two official variants: single-select and multi-select.
- **Shape:** Fully rounded corners
- **Typography:**Labels use sentence case instead of all caps

![Diagram indicating the fully rounded corner radius of a segmented button.](https://lh3.googleusercontent.com/z-G34vEIQoF-2D1E4o2X_v5l0MR2DyusgvzeN9ieVoThVIKycfgtgVfBEzablYvIQflP-qSdb-gMw93splOLn5uO6rhMO4AAwPD-BfFfO51n=s1352)

*Segmented buttons now have a container height of 40dp*

> 图像说明：Diagram indicating the fully rounded corner radius of a segmented button.

![Segmented buttons with M2 color mappings, all caps text labels, boxy shape, and shorter height.](https://lh3.googleusercontent.com/q4kGxGFodsnrDKrr0in9yAaormKFG_S5SxffyF4dUbDJFMnCrAC7R1NNJZUWfCx913PpD6jmWhMeF4KwcU059IkNdVd7QRMDHUP18oUkvv07Lw=s1008)

*M2: Segmented buttons had a small corner radius and label text in all caps*

> 图像说明：Segmented buttons with M2 color mappings, all caps text labels, boxy shape, and shorter height.

![Segmented buttons with M3 color mappings, sentence case text labels, fully round shape, and taller height.](https://lh3.googleusercontent.com/pNOgddgyJ3bxWVFg6tanjPn0jiZwcfPoHsdodUA5gIvp4eCTRvZVMhdPUYzf8AOl3fZqsaPWVsRh8s85-DfwYOrNfYHDpT7Kp75DPHJ2-p9x=s1009)

*M3: Segmented buttons have fully rounded corners, sentence-case text, different height, and new color mappings*

> 图像说明：Segmented buttons with M3 color mappings, sentence case text labels, fully round shape, and taller height.

## Specs

<!-- canonical tab URL: https://m3.material.io/components/segmented-buttons/specs -->

> Note: star Note: Segmented buttons are no longer recommended in the Material 3 expressive update. For those who have updated, use the connected button group instead, which has mostly the same functionality but with an updated visual design.

![Diagram of segmented button indicating 3 parts of its anatomy.](https://lh3.googleusercontent.com/C6AHlXtNzhGMs8gghgCKSba6mwIpYO0fiDnecohrFF3YJraSvBsQL-eXZnCvQJIU9AqRNgtrrvetX0I4UXwI1JyPxy4_rLYmSlkmsr73D_o=s2048)

*Container Icon (optional for unselected state) Label text*

> 图像说明：Diagram of segmented button indicating 3 parts of its anatomy.

## Tokens and specs

Browse the component elements, attributes, tokens, and their values. [Learn more about design tokens](/m3/pages/design-tokens/overview)

_Interactive component token table (component tokens) archived as `raw/source/dsdb/TOKEN_TABLE.67e2613d87ca6f98.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview)

![Diagram of segmented button indicating its color mappings](https://lh3.googleusercontent.com/YDundjWkMlYTm9ZC1RERNdV1PS0i86yel8Qe8OjWM7OEoMRC2frzBJzmqAywQu1BSW2eAP2ITtJk4A5aKZTS8GtaMqkR4uipO8VZMqGvMzAg=s2048)

*Segmented button color roles used for light and dark schemes: On surface Outline Secondary container On secondary container*

> 图像说明：Diagram of segmented button indicating its color mappings

## States

States are visual representations used to communicate the status of a component or interactive element.  [Learn more about interaction states](/m3/pages/interaction-states/overview)

### Unselected

![Side by side view of segmented buttons with 5 unselected states.](https://lh3.googleusercontent.com/-uNJiGxEkqwavKi0rqCcQ6_NTV7HdAQ9_eZ9b40fw_6Ij00V60BU3iLu88EgzvFUO0prwPdmKRKoc6KiuVmTZLUTsStYc8PArd4Y2C6G6ts=s2048)

*Unselected button states: Enabled Disabled Hovered Focused Pressed*

> 图像说明：Side by side view of segmented buttons with 5 unselected states.

### Selected

![Side by side view of segmented buttons with 4 selected states.](https://lh3.googleusercontent.com/PMYMRAaXu4kiEdyI_9iuWFzh9CDRnmy7VqZ7H34w8Y2jeJy0KUUZekkTUR35ISHPJxnChOXSeLwkG2VHsL8vT3CayNNfqNbNr1ptUwhBbG4=s2048)

*Selected button states: Selected Hovered on selected Focused on selected Pressed on selected*

> 图像说明：Side by side view of segmented buttons with 4 selected states.

## Measurements

![Diagram indicating layout values, paddings, and target size for segmented buttons](https://lh3.googleusercontent.com/0shX8UYtu_19Pa79pXEjmEc2GW6UOTINXPAw9K9HoaRUWiUqDJsLbSBiPTvL3Nd315qjZapICkjO0AaTXM93Vx9H_0EOocZddx1YsbmzG38_=s2049)

*Padding and container size Target size*

> 图像说明：Diagram indicating layout values, paddings, and target size for segmented buttons

| Attribute | Value |
| --- | --- |
| Container width | Dynamic based on labels |
| Segment width | Container width / total segments (Example: 1/3) |
| Height | 40dp |
| Outline width | 1dp |
| Label alignment | Center |
| Left/right padding | Min 12dp |
| Padding between elements | 8dp |
| Target size | 48dp |

### Density

Density can be used in denser UIs where space is limited. Density is only applied to the height.

![Side by side view of segmented buttons with 4 different density heights](https://lh3.googleusercontent.com/gaOReQpJgFqk-nmLLFHu7hpIFV9BQ6hqnVt8oSC0ZsgpMaeDzc9y-FIcDnkTciniAxMCpPfWD4RMFaEsz33-jSVweXp8mTxgiiL1tPiAATSUWw=s1352)

*Each step down in density removes 4dp from the height*

> 图像说明：Side by side view of segmented buttons with 4 different density heights

## High contrast

High contrast mode is an accessibility feature that aims to maximize legibility by using a limited color palette.

![Side by side view of segmented buttons in high contrast mode](https://lh3.googleusercontent.com/-uwWm7CjTlWXCcMBqm78wd4vIsq9kPWr90b6Lq06IVUuejN_KLmjvXil514E2P5wCZr8X2G6k-sHNsfV39zOWwkqWFC7dw-smjpwT7oR1b0=s1352)

*Enabled Selected Focused*

> 图像说明：Side by side view of segmented buttons in high contrast mode

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/segmented-buttons/guidelines -->

> Note: star Note: Segmented buttons are no longer recommended in the Material 3 expressive update. For those who have updated, use the connected button group instead, which has mostly the same functionality but with an updated visual design.

![Two types of segmented buttons.](https://lh3.googleusercontent.com/Qj6HbInOcPD5FvnG9b8YTASg3cNytUpyfhr1T5vjG9FY13gzl3BwTq_O1weC7ZYwzS_SIPwglGbgDGNRwQapmpt7Ld6Z7J7BjwgL4MBVvEjD=s2048)

*Single-select Multi-select*

> 图像说明：Two types of segmented buttons.

## Usage

Segmented buttons help people select options, switch views, or sort elements.

![A segmented button for switching between restaurants and bar options.](https://lh3.googleusercontent.com/DA2wCavqGFc14abeSs6-CBSC57V_XJ43O7Pc9TDwkMDWLJpBLOcF9E7j4nI1ACl7rGkiEXwPp7wNXsXsvNINxGHLhW2fY5xRcKrdXNr2OIHy=s1352)

*A segmented button can help switch between viewing restaurant and bar options*

> 图像说明：A segmented button for switching between restaurants and bar options.

There are 2 variants of segmented buttons:

1. Single-select
2. Multi-select

![Side by side view of single and multi-select segmented buttons](https://lh3.googleusercontent.com/sF8GjqcX1qyJouWQ93yM5xfc06QPUg9j4h8tVJO-b6uF_VyEL_jFZ_AAf6b2p0Ooaa2fe0O5CWZ_icpQFkeNC6X3uz2Rey1Cc90r2JBvjhQ=s1352)

*Single-select segmented button can only have 1 segment selected Multi-select segmented button can have multiple segments selected*

> 图像说明：Side by side view of single and multi-select segmented buttons

## Anatomy

![Diagram of segmented button indicating 5 parts of its anatomy](https://lh3.googleusercontent.com/dzptBEq8WIRu4NWreAsSR1MD403JP7xShEP3rYbY3KdoinVCaJqP8yQ4fVsZBHzOqLrYF0-iQ54a5i6eDrCe74JgrAVR5wF-b_61rf_qI97uZg=s2048)

*Segment Container Icon (optional) Label text (optional) Selected icon*

> 图像说明：Diagram of segmented button indicating 5 parts of its anatomy

### Segments

Segmented buttons can have 2-5 segments. Each segment is clearly divided and contains label text, an icon, or both.

![Side by side view of segmented buttons each with additional segment starting from 2 to 5](https://lh3.googleusercontent.com/hKM5UIQijMMiF1b85vPoqLuh7emOwTluKqITyzNtebIZu7SHtDvrLtan7irlJl4jXnHso0_erESGgWJAxRtyOhT-ZW5gs3wYzabqVo_WjpJ_HQ=s1352)

*There can be anywhere from 2 to 5 segments in single-select and multi-select segmented buttons*

> 图像说明：Side by side view of segmented buttons each with additional segment starting from 2 to 5

![Mobile UI of data usage screen with segmented button](https://lh3.googleusercontent.com/6bWLHxbpdcbzHjCNkuNAVh7xYAr0Lvzguj2-ZHWx4xRPdAgJYtr0dDmb7fiLmC2Qqnml5J33qrJpbEy7ggwJhyzhd0IBUeH3UXSSXgI_PeOP=s1004)

*Segmented buttons are best used for selecting between 2 and 5 choices*

> 图像说明：Mobile UI of data usage screen with segmented button

![Incorrect use of segmented button with 6 segments](https://lh3.googleusercontent.com/koJLMk-gaI3vBe2Jof-Oziii0V03UC4vgKCvcctx53wtCoXjQIBIxPIBIWgqkrNGGo9ML6_vdmLN42nM1qxZKn8RePZnCJ5GVqwd8LptI7Qm=s1004)

*Don’t use more than five segments in a single segmented button. Choices should be scoped. If you have more than five choices, consider using another component, such as chips.*

> 图像说明：Incorrect use of segmented button with 6 segments

### Container

Like common buttons, segmented buttons have fully rounded corners by default.

![Close up detail of segmented button with fully rounded corners](https://lh3.googleusercontent.com/Z8G175puwdyF0dVQL2dHFOvNQo4cyjAhe-QQDhTayAx4k851mwdMIyN57LmOWixNsWaw3341oEVEB5IZ1YHf5vDzc_Ih4iCaMCIW4rXrojg=s1352)

*Segmented buttons have fully rounded corners*

> 图像说明：Close up detail of segmented button with fully rounded corners

### Icons

Icons may be used as labels by themselves or alongside text.

If an icon is used without label text, it must clearly communicate the option it represents.

![Side by side view of segmented buttons with different configurations of icons and label text](https://lh3.googleusercontent.com/S-_up8v6GHVbmpkHf3Eb2N7EQBT5cQgFpfF4VeFNv1oJ94oo_7WMlvUa_QR9XYWPs0WWz-dUsRRgFMIxA3c9y6lrWW7jh9z9MuqKR-7PoUFhdA=s1352)

*Segmented buttons can include icons*

> 图像说明：Side by side view of segmented buttons with different configurations of icons and label text

### Label text

Labels should be short and succinct. If a label is too long to fit within its segment, consider using an icon alone.

![Mobile UI of music app showing a segmented button with options for music, albums, podcasts](https://lh3.googleusercontent.com/wE3bvf3o1sw-AZG349YKF2N8Risn7AdVT4SKk6TDPiMqyTU-zZuYfuN6WRPA--qOxw68yUmmGYGQb-G0__8tb4zMG-UMpK9U4R3tal8V_AEK=s1352)

*Use labels that are as clear and short as possible*

> 图像说明：Mobile UI of music app showing a segmented button with options for music, albums, podcasts

![Segmented button with options for day, week, month](https://lh3.googleusercontent.com/jL5Ews3jt6vulbjnMpHupw7NoJZog-VH5llp_lbtFIqXZdOT4ZW5KyKo_81xu6YTqcc3AWFW05pU5yO2HhG-FGoLmt5z2BeZ0FNxQKWNhoY4=s1008)

*Keep labels short and consistent in length*

> 图像说明：Segmented button with options for day, week, month

![Segmented button with 4 segments. 3 are next to each other. The 4th is wrapped on a new line.](https://lh3.googleusercontent.com/uN_0nBSWp6h-cJl4InUkzvlRyggf6VnSa-XToSFwq67Z_n-BbbkLhcERvb6Sjf2rNN97bZPuvSv-djwWCJnSaegVldn6XEh0TYDsfFRWb3O4=s1004)

*Don’t allow segments to wrap onto a new line*

> 图像说明：Segmented button with 4 segments. 3 are next to each other. The 4th is wrapped on a new line.

![Segmented button with text labels reading day, week, month](https://lh3.googleusercontent.com/Y2bACRMFfEqMpqvu74L9zEi7krblwwtKrFd3jRUnwx9PdYJNypQHThnWQy0iJcssIyiAuSAzaxMr2YDkBvnS3uU9KRToXHPkeLgy-YhPMBUqTg=s656)

*Use consistent label types*

> 图像说明：Segmented button with text labels reading day, week, month

![Segmented button with icons only labels for walking, transit, driving](https://lh3.googleusercontent.com/dd5iCEMj5UGXwXfuQoQh3E-E9a_6kfCkJpH113zPeBTEOqXlrwq04jhEiZVj1merCcZ31fP7-xeqjMnBtOwLQ5GgAawNInoYVjta-PAc5OwQ=s656)

*Icons can be used in place of labels, but they must clearly communicate their meaning*

> 图像说明：Segmented button with icons only labels for walking, transit, driving

![Segmented button with 2 icon only options indicating favorite and bookmark and 3rd option with text label reading recent](https://lh3.googleusercontent.com/RZW253PRVNdYP7pZPeOrWOJc8ZAh26ZTZsuFE-bkv30C-l9dhXmzwYa245bHQIihcrqe99BEXIyq8eI9AcYYzagxO51MIVBL9SUEMj4xZ9MH=s656)

*Avoid mixing icon-only labels with text labels. Choose one label type and use that type for all segments.*

> 图像说明：Segmented button with 2 icon only options indicating favorite and bookmark and 3rd option with text label reading recent

## Single-select

Use a single-select segmented button to select one option from a set, switch between views, or sort elements from up to five options.

For example, use a single-select segmented button to choose one of a set of sizes, such as this beverage size selector.

![Mobile UI for ecommerce app with segmented button with 3 beverage size options](https://lh3.googleusercontent.com/pRZJP-0JCkb5xsWtdFhACGucZC_AvbPbCuT-8-5MKtUpRzCJpbrIrVWO-wnF2dz873OpsXPUgjSN4uoZUOYwJs6k0VyEPuPOkPFCcDjcSqE=s1352)

*A single select segmented button for choosing beverage size*

> 图像说明：Mobile UI for ecommerce app with segmented button with 3 beverage size options

## Multi-select

Use a multi-select segmented button to select or sort from two to five options. Unlike single-select, selection is not required and a user may concurrently select anywhere from all to none of the options.

For example, multi-select segmented buttons can be used to filter by price range when searching for a restaurant.

![Mobile UI for ecommerce app with multi-select segmented button with 4 price range options](https://lh3.googleusercontent.com/hFazDCDzMCb0Z1COQAlMiBe3ny-1IP_9u0h5ZyT_HfyAy1drxrc8Z2_r2Z9s34wCz327QbSYT6SbffT41eFBrRPFn06oUzjNCMwrJ0JiYyDY=s1352)

*A multi-select segmented button for filtering restaurant search options*

> 图像说明：Mobile UI for ecommerce app with multi-select segmented button with 4 price range options

## Placement

Segmented buttons should have adequate margins from the edge of the viewport or frame.

On larger screens, set a maximum padding for all button segments so the set doesn't fill the screen.

![Mobile UI with 2-segment segmented button and 4-segment segmented button each with same margins to the viewport edge.](https://lh3.googleusercontent.com/5lmh6ERSjOovCDESrCWubhHwFn9rkYGhhMkOwhZ5GnfdwG50hJIzoGdjZNHge6F1yACPZ-7BbSFMaAwiLs-WsFzKkbmIa_98Ld3eqNCuL0Yy=s1352)

*Allow adequate space for margins. The button container shouldn’t reach the edge of the viewport.*

> 图像说明：Mobile UI with 2-segment segmented button and 4-segment segmented button each with same margins to the viewport edge.

![Game store UI with a segmented button the proper width](https://lh3.googleusercontent.com/KGwTnX4ZArDIGYnRASD_taoa-qI_0aH5kW1F8b97U44FYk6Yh26_ttvbezB5BK4QhnChm-ZmVOaWzznvdwFmSbIjF9Dak08KhbSuUzIYewm0=s1009)

*Set a maximum padding within the segments to ensure usability on larger screens*

> 图像说明：Game store UI with a segmented button the proper width

![Game store UI with a segmented button improperly spanning the entire width of the screen](https://lh3.googleusercontent.com/BGJbABgek7iau6T0yFnjBPHaSEpjVldfT66za2tVv7WJKa0OEcM1lQiDzrJtKjr-_1_NaDDsZGVB8wuQef1XuCADgmwh4Mwn9FyLozSedn1q=s1004)

*Don’t allow segmented buttons to span the full width of larger screens or panes. This can leave too much padding on either side of the segment label, making the button less usable.*

> 图像说明：Game store UI with a segmented button improperly spanning the entire width of the screen

Segmented buttons can be placed on other components, such as bottom sheets or full-screen dialogs.

![Mobile UI with segmented button in bottom sheet](https://lh3.googleusercontent.com/Ni6MOStMlQp_6nWaXVvkVHQPThJxblGo9XuQhwDpyQnXIst7dRpGiCB2o56ajvXlwKnu3VxIFN6_44MbCXzE6T4cS1dfZxRkujs6adIaxm09=s1352)

*A segmented button can be placed on a bottom sheet*

> 图像说明：Mobile UI with segmented button in bottom sheet

## Behavior

When using both icons and label text in segmented buttons, the icon label is replaced by the checkmark icon when the segment is selected.

[▶ 观看视频：Icons become checkmarks when selected in buttons that also use label text](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fm3%2Fimages%2Fmq6a9huq-GM3%20-%20Buttons%20-%20Segmented%20Buttons%20-%20Guidelines%2001%20-%20IA%20-%20v02.mp4?alt=media)

> 图像说明：Segmented button with icon and text labels with checkmark icon in selected segment

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/segmented-buttons/accessibility -->

> Note: star Note: Segmented buttons are no longer recommended in the Material 3 expressive update. For those who have updated, use the connected button group instead, which has mostly the same functionality but with an updated visual design.

## Use cases

Users should be able to:

- Navigate to and activate segmented buttons with assistive tech
- Understand what each segment selection will do

### Interaction & style

For keyboard navigation, **Tab** navigates to the button, and arrow keys navigate between the individual segments.

For single-select segments, **Space** or **Enter** will select or unselect the focused segment.

For multi-select segments, **Space** or **Enter** will:

- Select an unselected segment
- Select all of the segments
- Unselect a selected segment

![Tab moves the focus through segments of a segmented button. Space or enter selects and unselects segments.](https://lh3.googleusercontent.com/QFG63zF4wt7bfkOJswOfO5QCPPVTauI8l4NWDynru1MXnFDxIDvbZsNoFhgFbkpXuEZd_I0vWkrS9g0T9hPpDxrJvIEVvLkEoiiER0ud1U8=s1352)

*Use Tab to navigate through segments, and Space or Enter to select and unselect*

> 图像说明：Tab moves the focus through segments of a segmented button. Space or enter selects and unselects segments.

### Color contrast

Segmented buttons are clusters of similar components, so the outline should have at least a 3:1 contrast ratio with the background or surface. This helps distinguish each button.

Both a checkmark icon and a color change are used to distinguish selection. Make sure color isn’t the only way to show selection.

![The outline of segmented buttons on the surface passes the minimum contrast of 3:1.](https://lh3.googleusercontent.com/3Ht8f6fNZ-JwtWfwGLhAP_WkwZFepVHT4CAUJVPLIGQ6fAP2Nsbe2tvDOTYFMDHNlOHZVzsv2ZmPif4MTOfgJ12k0tM7NJh_D0762vlTfSk=s656)

*Use an outline with a surface contrast of at least 3:1*

> 图像说明：The outline of segmented buttons on the surface passes the minimum contrast of 3:1.

![The outline of segmented buttons on the surface fails the minimum contrast of 3:1.](https://lh3.googleusercontent.com/ocSJZHyIRD0L3LKmkyu7IPtpEFCsOQ9X8_n1kIg7oaxNOUhSJil4yx3ucaTC7nGplNWppgFunmxjZUnPybxu7fG7DIEbYJM7PL_V6Jev0lh8=s656)

*The segmented button shouldn't have a contrast outline less than 3:1*

> 图像说明：The outline of segmented buttons on the surface fails the minimum contrast of 3:1.

### Initial focus

Focus will start in the first segment. Depending on the direction of the language, it is either the most left or the most right segment.

For single select and multi-select, the first segment will be focused regardless of selection state.

![Segmented button focus starts on the left for left-to-right languages and on the right for right-to-left languages.](https://lh3.googleusercontent.com/tSA0rdxKMXw2XG-80alV5-LxObCmk_OdgjAf9W8YtjnSg-8rSxaCWMA2fmzPZ1gdt7Q-ASSjkRhT6GK7BYcijQNOusTm0h5Ze4GGBQV3pZxN=s1352)

*Focus begins on the left for left-to-right languages and on the right for right-to-left languages*

> 图像说明：Segmented button focus starts on the left for left-to-right languages and on the right for right-to-left languages.

### Keyboard navigation

| Keys | Actions |
| --- | --- |
| Tab | Navigate between buttons |
| Arrow keys | Navigate inside the component |
| Space or Enter | Activate a focused button |

### Labeling elements

The accessibility label for a segmented button comes from the visible label text on such as **Relevance** and **Distance**. 
If the segmented button displays icons without label text, the accessibility label describes the action that the button is expressing, such as **Inexpensive** for one currency symbol.

![The the text and accessibility role for the left-most section of a segmented button following “sort by” is is “relevance.”](https://lh3.googleusercontent.com/0vyggnZ9Qd16Uox2o8iMv7uZxh_EWH2kV0WfEJ15b2DVCwjcyjavLXN2d2QkNktw61uLc0OUJpqjue1yHr0CFw88-GHJphnWG5j-jVjfh6_MuQ=s1352)

*The label for segmented button matches the text label*

> 图像说明：The the text and accessibility role for the left-most section of a segmented button following “sort by” is is “relevance.”

Single-select segmented buttons behave like radio buttons: only one option can be selected at a time. The label is **Radiogroup**.

Multi-select buttons behave like checkboxes: more than one option can be selected. The label is **Checkbox**.

![Selected price range segmented buttons range from $ to $$$$. The accessibility label of the $ button is “inexpensive.”](https://lh3.googleusercontent.com/BcEDcX_ZlSyDW3qjtHqhzYpIp9qmOP_b4W4ovTq0AJAx9frlYwnWUs_dY-Kmx5zEfYYCi4SLFRFKnWIetk5iDAf7r9JQ1sbgNjlS6qxRmmr5=s1352)

*The role for the multi-select segmented button is Checkbox*

> 图像说明：Selected price range segmented buttons range from $ to $$$$. The accessibility label of the $ button is “inexpensive.”
