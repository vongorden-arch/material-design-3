# Tooltips

> 来源：https://m3.material.io/components/tooltips ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-12-03T22:59:37.700Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/tooltips/overview -->

- Use tooltips to add additional context to a button or other UI element
- Two variants: plain and rich
- Use plain tooltips to describe elements or actions of icon buttons
- Use rich tooltips to provide more details, like describing the value of a feature
- Rich tooltips can include an optional title, link, and buttons

![2 variants of tooltips.](https://lh3.googleusercontent.com/Sqe6OtXJRKuy1E6YepSNZKMlgFv6_ZyFLWz9g4BQQwgFk2sQrW6GktTU_DrNOTPmL4avyf4X01q1OumpwARuKfPRfGOPmHk_ldQp0Tv7qnuD=s2048)

*Plain tooltip Rich tooltip*

> 图像说明：2 variants of tooltips.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Android / MDC | Android Views (MDC-Android) | Unavailable | — |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |
| Jetpack Compose | Jetpack Compose | Available | [打开](https://developer.android.com/develop/ui/compose/components/tooltip) |
| Flutter | Flutter | Unavailable | — |
| LIT_IMPLEMENTATION | Web | Unavailable | — |

## Differences from M2

- **Color**: New color mappings and compatibility with dynamic color
- **Shape**: Rich tooltips have more rounded corners

![M2 rich tooltip.](https://lh3.googleusercontent.com/eJToL16cXcvuWuH7Ajb0sRtM7yFr6qMf_tbIdsR5hAfrIRinT4UfyLsr2Me5goaDHO1RAXuagPp28FvTXNegY6hZ64NOupwt14CTLHZZjsKk=s1004)

*M2: Rich tooltips have slightly rounded corners*

> 图像说明：M2 rich tooltip.

![M3 rich tooltip.](https://lh3.googleusercontent.com/183dOUjp60pM-KTiqX9Gi4_AD1FBQ04zBLvRbtjxgMzGrth6kqM2-v0LSkvFw3ZyMpbcXRwHEppBcs3rwoZ6GtEodUzyX-waxvc9uEkIGD9k=s1004)

*M3: Rich tooltips have more rounded corners and support dynamic color*

> 图像说明：M3 rich tooltip.

## Specs

<!-- canonical tab URL: https://m3.material.io/components/tooltips/specs -->

## Tokens & specs

Select a component variant below to see its attributes, tokens, and values.

_Interactive component token table (Tooltip - Plain, Tooltip - Rich) archived as `raw/source/dsdb/TOKEN_TABLE.37697297db0555a6.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Plain tooltip

![2 elements of a plain tooltip.](https://lh3.googleusercontent.com/zHG-py73NpfFfT9V5YL21rpv8EdODG2H97qgSjjGF4IaiQlAmma5D47553mD-KCljwP7WL8j8lbyEr2zOU4jNeT5uIu4ySegOvopalEVZxQ1=s2048)

*Supporting text Container*

> 图像说明：2 elements of a plain tooltip.

### Plain tooltip colors

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview)

![2 color roles of a plain tooltip.](https://lh3.googleusercontent.com/Vf161JCMtFZVXhyzhmfRoDmGW_vYVmOm5QdZOy8djJu0aEPo-gylreVY1ooQuFsAy-VFBqzRHbt1Qp6eF6znt5fJM98s4F43QbuZlmm_NHqR=s2048)

*Plain tooltip color roles used for light and dark themes: Inverse on surface Inverse surface*

> 图像说明：2 color roles of a plain tooltip.

### Plain tooltip measurements

![Measurements of a plain tooltip.](https://lh3.googleusercontent.com/abK2uBeEApgbWbQQrMibCEslnADu90AFpFRPbT9RVSeKZfO8baP5s6myVNJKPIUtmc_S-X99Pt046jQuk_MyMPv4IvvtWrRWieaqNLxR0SQ=s2048)

*Plain tooltip padding and size measurements*

> 图像说明：Measurements of a plain tooltip.

| Attribute | Value |
| --- | --- |
| Container height | 24dp min |
| Padding | 8dp |

## Rich tooltip

![4 elements of a rich tooltip.](https://lh3.googleusercontent.com/IP6aFfF9CPT86pHLyDQsPlpgpwRfiWWm4SrvrDszC_Mu_Y6iKdMcOlLuBrITk7y8afU-PxXvO26X0iRNTyF4uqvJjw6qmmyI2t7zUCsKbCUbEA=s2048)

*Subhead Container Supporting text Text button*

> 图像说明：4 elements of a rich tooltip.

### Rich tooltip colors

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview)

![4 color roles of a rich tooltip.](https://lh3.googleusercontent.com/WodvJBwtv0NFdfsgMkOfxWI698jM_8D6CP7cqU4CmxliBFAtsYOv1CqBQTgkHIP1gkYYLWMaTB9kISoEVnKcS3BCWCtOkm9pIkmmK91Z9yA=s2048)

*Rich tooltip color roles used for light and dark themes: On surface variant Surface container On surface variant Primary*

> 图像说明：4 color roles of a rich tooltip.

### Rich tooltip measurements

![Measurements of a rich tooltip.](https://lh3.googleusercontent.com/pWZE_wQc3sD5MfnKWOQ1zSkmWFK-kLD9AHIu7iUz7DPUnF9xsNdzNhcOLz6f3jTBP-8BSkD-sKs32u3KB-9ButLnL3l_p4DJw-je_waZCy2cZw=s2048)

*Rich tooltip padding and size measurements*

> 图像说明：Measurements of a rich tooltip.

| Attribute | Value |
| --- | --- |
| Top padding | 12dp |
| Bottom padding | 8dp |
| Leading and trailing padding | 16dp |

### Rich tooltip configurations

Rich tooltips can have a headline, body, and up to two buttons. The headline and number of buttons can be configured.

![5 common configurations of a rich tooltip.](https://lh3.googleusercontent.com/ugboOBv4d02ZjiINyFUTI_S1IvPfMXxkgoCqYcmns1a23omQzQaAHWU5NzrwD7G96VQpAU3oi6sx14qtL_RTAIbZJXwCS9VAWV7m6NpCLlFm=s2048)

*Subhead, supporting text, and two buttons Subhead, supporting text, and one button Subhead and supporting text Supporting text and one button Supporting text and two buttons*

> 图像说明：5 common configurations of a rich tooltip.

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/tooltips/guidelines -->

![A plain tooltip labeling a button, and a rich tooltip announcing new settings available.](https://lh3.googleusercontent.com/vZgamBwfKGD-vs7F0wiVQJi_q4XAspNiv0sc84suAFeJ9-Ix-tZby3f3F6RukhMiSIImJZm4i4rB7ymz59rtJoTFvcOqUo2KmqBDrcXqWC8=s2048)

*Plain and rich tooltips serve different purposes*

> 图像说明：A plain tooltip labeling a button, and a rich tooltip announcing new settings available.

## Usage

A tooltip provides additional context for a UI element.

**Plain tooltips**
Plain tooltips briefly describe a UI element. They're best used for labelling UI elements with no text, like icon-only buttons and fields.

**Rich tooltips**
Rich tooltips provide additional context about a UI element. They can optionally contain a subhead, buttons, and hyperlinks.

Rich tooltips are best used for longer text like definitions or explanations.

![2 variants of tooltips.](https://lh3.googleusercontent.com/O3XIKxx_pwPasNdrHiPLmh-TwRsnp_anAu-I_5KY1KwmmF9JKCyXkURY8gdPcv92DcgzCmG9jQxLC-e9edmETsPRzMwlyqaFCpqKHYt1EAG6=s1352)

*Plain tooltip Rich tooltip*

> 图像说明：2 variants of tooltips.

![Plain tooltip labeling an icon-only button in Google Meet as "Present now".](https://lh3.googleusercontent.com/iBN_uw9GSapNIAQlRPRQweKJHju8E7y0Cd92c2v3P9PhTYUUwygRKhn_eYEpoUOWksOGFjTQkobw3s8Yn_q7uI6CKiFNSy0tW2-5EXyAuo1E=s1004)

*Use plain tooltips to label icon-only buttons*

> 图像说明：Plain tooltip labeling an icon-only button in Google Meet as "Present now".

![Button with an icon and label text saying "Edit". It has a plain tooltip on hover that also says "Edit".](https://lh3.googleusercontent.com/CYpfECg4D4VQ8qW03yWB8wQit-4oRhkwbjupoTz7gkXjGxiPm-X26DQKP8fAa-3W5JCsO0tMvas9TIn2sWnP9O8bavPu1ZNWjZzMWdlPDMMZ=s1004)

*Plain tooltips aren't needed when the UI element already has label text*

> 图像说明：Button with an icon and label text saying "Edit". It has a plain tooltip on hover that also says "Edit".

![Rich tooltip describing a new button for adding people. It has a subhead, description, and a button to learn more.](https://lh3.googleusercontent.com/gIlb38f9bDpuJEQF6Loz1XrlbQbAgVJE-knEc2QxP0ezxeE4XOaezbAhtwC9VHXf57xNOxMpDTIkU2m3IQCo6MkoTwOEUtf_vWMZaSReDi6F=s1004)

*Use rich tooltips to provide extra information and actions about a UI element or new feature*

> 图像说明：Rich tooltip describing a new button for adding people. It has a subhead, description, and a button to learn more.

![Rich tooltip explaining that an action is destructive and permanently deletes files.](https://lh3.googleusercontent.com/TfHXvaAcEoTGEw3ajtI9pvWLIQCstev_MXfOU0w53zloXHNPprhMspCHjOiTd2IeI9n6TMRlxPzda0ZK6GhvyaYgOpW4XtMqeHbaQh0HtM6K=s1004)

*Don't hide critical information within tooltips as it’s easy to miss. Use an interruptive dialog instead.*

> 图像说明：Rich tooltip explaining that an action is destructive and permanently deletes files.

## Anatomy

### Plain tooltip

![2 elements of a plain tooltip.](https://lh3.googleusercontent.com/iJ4q55TG-oWP9x37DV3gr_u5GZ63pPdVpptN4H7lBEUMWALkULoVMk-ksRcKiwKjquFyQ2cao7p2o3v-wqczhDZ_6hgwaqhko90cAPVtAVkq=s2048)

*Container Supporting text*

> 图像说明：2 elements of a plain tooltip.

### Supporting text

![Plain tooltip for an icon-only button shaped like a gear. The tooltip text is "Settings".](https://lh3.googleusercontent.com/lRK1O_-zFsc7hViQAFFyWihjrvIXPebEARlbkJc3jd2gzOoQ6XCOvT5ttY-Bu0KgycCsk9FKSjwZxK-JKEFnAcCgPc80DA32V4qWhThFZVA=s1004)

*Briefly describe a UI element*

> 图像说明：Plain tooltip for an icon-only button shaped like a gear. The tooltip text is "Settings".

![Plain tooltip for the account switcher. The supporting text includes the user's name and email address on new lines.](https://lh3.googleusercontent.com/m44bwATx8YDrgZY9zOqFp3ew9jkxpqhZUpFqrV5ZtChO4t3rnEMQyr-Ryg9uxHqO-SitJbhOB-B2gdt-Q24X6bQzxFLTUda5FzN_29U5XWyT=s1004)

*Avoid wrapping text to multiple lines or including many pieces of information*

> 图像说明：Plain tooltip for the account switcher. The supporting text includes the user's name and email address on new lines.

### Rich tooltip

![4 elements of a rich tooltip.](https://lh3.googleusercontent.com/1o6DHJjQXcRCW8C-UAW8IvHZG-vrDMUj80RLDOOLtA2TvMZxWkJwfYqNEBt-pI-HWDqbdQ4eRozOQzWKFxSbEFZOTnWEDC9-mFPm-3fh_kl6=s2048)

*Subhead (optional) Container Supporting text Text button (optional)*

> 图像说明：4 elements of a rich tooltip.

### Subhead (optional)

Keep subheads brief, ideally to one line. They should summarize or describe the message of the rich tooltip.

Subheads are important to include when the rich tooltip appears automatically, like when the page loads.

![Rich tooltip with a brief subhead, supporting text, and a text button.](https://lh3.googleusercontent.com/RggSEqF0gw8fT8MKrl0Mg3GRd-xgTNTy7bWyNPlKWtyaGWDuLBip5pjsS3j9nGaiCM6rmnJQylj2aC9S4LNX72yFm88RCBGKCm9Utp5TC8TUiA=s656)

*Summarize the message in a few words*

> 图像说明：Rich tooltip with a brief subhead, supporting text, and a text button.

![Rich tooltip with a subhead wrapping to multiple lines.](https://lh3.googleusercontent.com/CnaycHU9DqUqmZ-bNh_39DPUZWSOxNbEeFglSDhPvZvg5AC9EqQw_bsWuneoIx-j5Y45xNMR8Fm_Os5d-Z5YrBh55jhWYcfcwI9MI7Vpfezj=s656)

*Avoid wrapping to more than one line*

> 图像说明：Rich tooltip with a subhead wrapping to multiple lines.

### Text buttons (optional)

Rich tooltips can have up to two text buttons. These should be brief and relevant to the message in the supporting text.

Keep buttons short so they can be side by side. Avoid stacking them when possible.

![Rich tooltip with 2 buttons stacked on each other.](https://lh3.googleusercontent.com/jciHHZLA2KT1ikkR80lPvxg4KRxH4ovuPOoRYTbM__bygxoUU5mK86JuRpnThSzkyJWDo9MD4Xw4Hd3HYpmO_cbrR4GLKMmjmG7hYXirgkY=s1352)

*Avoid stacking buttons*

> 图像说明：Rich tooltip with 2 buttons stacked on each other.

## Placement

### Plain tooltips

By default, plain tooltips are positioned directly above the parent element.

- If there's a visual boundary, like a button, the distance is 4dp
- If there's no visual boundary, like with text baselines, the distance is 8dp

If the element is in an app bar, the plain tooltip appears below the element at the same distance.

![Plain tooltip appearing 4dp below a button with a clear visual boundary.](https://lh3.googleusercontent.com/UldYTZT8_mYK5jncK_JYnYnxMktvRaeStIDP91K_EBnx_xUByxUUfOLo_1A8vfLL8C_4GzXT-CYa_NbRH-XyktleCXfuv_1Lx77aH6zJVEw=s1352)

*Plain tooltip with a 4dp distance between the target and tooltip*

> 图像说明：Plain tooltip appearing 4dp below a button with a clear visual boundary.

### Rich tooltips

By default, rich tooltips are positioned to the bottom right of the parent element. They adjust position to avoid going off screen.  Tooltips shouldn't cover the parent element.

**Dynamic positioning**
The position of the tooltip adjusts in increments of 8dp to avoid going off-screen.

**Desktop placement**
On desktop, tooltips may appear centered below the parent element and remain visible while moving within the target region.

![A rich tooltip in 4 different corners. It changes position to remain fully on screen.](https://lh3.googleusercontent.com/JTOLL_H2yedX0ouKKPRByRodtqXrf-qCxXFg1mXTEuUgpBE7zADJPIF8w5UQERQ-D6TVgknYlf0QgY6S_knmToAThyUWa8dBFsJpyXmZFXw=s1352)

*Four different rich tooltip locations based on dynamic positioning*

> 图像说明：A rich tooltip in 4 different corners. It changes position to remain fully on screen.

## Behavior

To show a tooltip, hover on the parent element on desktop, or tap and hold the element on mobile. Persistent rich tooltips only appear when clicked or tapped.

### Transient by default

Both plain and rich tooltips disappear 1.5 seconds after navigating away from the target region.

Triggering a new tooltip immediately closes any other open tooltip.

[▶ 观看视频：Tooltips disappear after a 1.5 second delay when no other element is hovered](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmx854eqx-GM3%20-%20Tooltips%20-%20v1.mp4?alt=media)

> 图像说明：Hovering and moving from a button with a plain tooltip.

![2 buttons both showing plain tooltips at once.](https://lh3.googleusercontent.com/qbJsFpZPAeD-G8JR8rG3do9VKybIMXPb2e2jLqolcA55l7wC1CRsOxzv5tT-NmQKruqol_ZhW5pqPTHl6fU61jcu6C4j7diuU914V7FQ0qGN=s2048)

*Only display one tooltip at a time*

> 图像说明：2 buttons both showing plain tooltips at once.

### Persistent rich tooltips

Persistent rich tooltips appear when either:

- The parent element is clicked
- The page loads and a new feature is being explained

Persistent rich tooltips remain active even when leaving the target region. They only disappear once a person interacts with another UI element. Hovering doesn't trigger the tooltip.

When appearing on page load, the tooltip can introduce and explain new features on various parent elements.

Avoid using persistent rich tooltips on icon buttons.

![Persistent rich tooltip about a new sharing feature in the Photos app. The button says "Learn more.”](https://lh3.googleusercontent.com/UWb42Zb2e59NpwZIgKT_5BOhrfps8D6gM1_uuzW5F2-pbbqwrp3Xcu_rGyi8HaPu_SR_PvYL7X_HvhcFl0QiQYb2CfVXEga_Vaq_NeIqAsRs=s1352)

*Don’t use a persistent rich tooltip on icon buttons*

> 图像说明：Persistent rich tooltip about a new sharing feature in the Photos app. The button says "Learn more.”

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/tooltips/accessibility -->

## Use cases

People should be able to do the following using assistive technology:

- Receive a tooltip message
- Activate a tooltip with a keyboard or switch input

## Interaction & style

Plain and rich tooltips without required actions should remain on screen long enough for people to receive the information without disrupting their existing flow or task.

[▶ 观看视频：Plain tooltips should remain on the screen temporarily after the cursor moves away](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmx859hvx-GM3%20-%20Tooltips%20-%20v1%20(1).mp4?alt=media)

> 图像说明：A cursor hovers over an icon that identifies it as a star, which remains after moving away.

Tooltips can appear when an actionable element, like a button or navigation rail, is hovered or focused. However, this tooltip shouldn’t hide crucial information.

Rich tooltips can also appear by selecting an element instead of hovering or focusing on it.

![A cursor hovers over a favorite button producing text about finding this item later in favorites.](https://lh3.googleusercontent.com/ThQiHWxaX-NQRB3QrPnZgNDZE3pqmjZo-AcWQgcEZ5Qfehw9A5VhB8-IEIodnDUKMKFfpl4LZBR7YnuRSiyQvooif99W3p75S5LYYLdiP8aT=s656)

*Tooltips can appear on hover or focus to explain actions*

> 图像说明：A cursor hovers over a favorite button producing text about finding this item later in favorites.

![An information button in a selected state produces text about finding this item later in favorites.](https://lh3.googleusercontent.com/89EcLUgoTbRk6yRpil9Dk_jD7yZpRej7Kprhjw61m3NgvD8_5cgTsXULf1Bz9dOO8fpNHwB9i-WTgbDdlZB4rYnfp9pI_JXbYMRs0rvUm9__=s656)

*Rich tooltips can appear when an element is selected*

> 图像说明：An information button in a selected state produces text about finding this item later in favorites.

## Focus order

Tooltip containers should not block important information or prevent a person from completing an action.

Focus order within the rich tooltip moves top to bottom between interactive elements.

Avoid trapping screen reader and keyboard focus on rich tooltips.

People should be able to move linearly through the rest of the page.

![Different elements of a rich tooltip are given a focus order, moving from parent element to inline link to text button.](https://lh3.googleusercontent.com/q7ObKcH_6wJLgz_MXgTJRXxtSFyJ28X8gxHmWZc-jg3aMBGgx4McPX7ENPYAjNZHt0C-B0b14VLXTzxGDTGFgitcxuxvXQlX7M0KouljPmD9=s1352)

*Parent element Inline link Text button*

> 图像说明：Different elements of a rich tooltip are given a focus order, moving from parent element to inline link to text button.

## Keyboard navigation

| Keys | Actions |
| --- | --- |
| Tab | Focus lands on button, if available |
| Space or Enter | Activates the focused element |

## Labeling elements

Tooltips should have the **Tooltip** role, or similar.

Label all elements in the tooltip according to their own accessibility guidance.

![A rich and plain tooltip with all elements matched to accessibility labels.](https://lh3.googleusercontent.com/6ftPJP652xkdoqQObAx5ctx4MSPUr59IhsJixqBbx4XbqnXbPYVTPlkp5oBIucWV_7i_ytaVJvJsUkwWo9rOFI0lzgyU1kYukuN4MlU-F5A=s1352)

*The tooltip container should have the Tooltip role*

> 图像说明：A rich and plain tooltip with all elements matched to accessibility labels.
