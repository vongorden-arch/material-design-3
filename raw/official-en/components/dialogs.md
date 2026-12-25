# Dialogs

> 来源：https://m3.material.io/components/dialogs ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-07-28T07:11:26.061Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/dialogs/overview -->

- Use dialogs to make sure users act on information
- Two variants: basic and full-screen
- Should be dedicated to completing a single task
- Can also display information relevant to the task
- Commonly used to confirm high-risk actions like deleting progress

![Basic and full-screen dialog.](https://lh3.googleusercontent.com/6kWyLPu-M7uuqJv2DLtnQd6MuRy2S5Pu5MzM-Q54y9MiOOFlX-2CLU9r1lATTgQLiUR7hUB2pBSVzT5qyoe9A3T1TWQ-3WOG9V50IM33Jkt3fg=s2048)

*Basic dialog Full-screen dialog*

> 图像说明：Basic and full-screen dialog.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Android / MDC | Android Views (MDC-Android) | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/Dialog.md) |
| LIT_IMPLEMENTATION | Web | Available | [打开](https://github.com/material-components/material-web/blob/main/docs/components/dialog.md) |
| Jetpack Compose | Jetpack Compose | Available | [打开](https://developer.android.com/develop/ui/compose/components/dialog) |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |
| Flutter | Flutter | Available | [打开](https://api.flutter.dev/flutter/material/ThemeData/useMaterial3.html) |

## Differences from M2

- Color: New color mappings and compatibility with dynamic color
- Layout: Greater padding to account for the increased corner-radius and title size
- Position: Option for custom basic dialogpositioning
- Shape: Increased corner-radius
- Typography: Larger and darker headline

![Basic dialog with rounded corner, larger headline.](https://lh3.googleusercontent.com/q8W8RpwCCScus4cQl-dtCeOGIWywtLjjCh3cFLmwYvEpaaKbny2HwDpi7qmX4qLlO9nOlnP5F0TYG8TozuGaZNbIis9Nu2zoaa806nkO-Wo=s1352)

*New updates to color, layout, position, shape, and typography*

> 图像说明：Basic dialog with rounded corner, larger headline.

## Specs

<!-- canonical tab URL: https://m3.material.io/components/dialogs/specs -->

## Tokens & specs

Select a component variant below to see its elements, attributes, tokens, and their values.

_Interactive component token table (Dialog - Basic, Dialog - Full screen) archived as `raw/source/dsdb/TOKEN_TABLE.0b1e39a67d5bafdc.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Basic dialogs

![Anatomy diagram numbering dialog elements.](https://lh3.googleusercontent.com/8zwGCq50u42Pisi3XIhquY9uN3sTnFAYcLYzdMcQ-7RGPou4Uyy5QzWjN3NWXlHALJhtxMM-lECAxX1_duYupPka9gdFn-THeTzCdggkOUit=s2048)

*Container Icon (optional) Headline (optional) Supporting text Divider (optional) Button label text Scrim*

> 图像说明：Anatomy diagram numbering dialog elements.

### Basic dialog color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview)

![Color mapping diagram labeling 6 color roles across the dialog and scrim.](https://lh3.googleusercontent.com/OaqvzKCkUteypP4OIa5ABlelFupDNk5XXyc8cxl0SYBNXCJPqROSqNWKjvxWk1FJpSzOwqADZvwMhPgqsgj5tbMKKdvS8L1YWWmSvJ-sDi2K=s2048)

*Basic dialog color roles used for light and dark themes: Surface container high Secondary On surface On surface variant Primary Scrim*

> 图像说明：Color mapping diagram labeling 6 color roles across the dialog and scrim.

### Basic dialog measurements

![Annotated diagram showing padding values.](https://lh3.googleusercontent.com/0b11O-Tlquj7LEzCkk4IOw1EuhHgUI6KmNyMozEEr2aANs_Q3FshFNUhXzUkn2c3occn1_9y1XSndIceqhSPiMyAT4g5lr6xwcWZtqCvpNdnHw=s2048)

*Basic dialog padding and size measurements*

> 图像说明：Annotated diagram showing padding values.

| Attribute | Value |
| --- | --- |
| Container shape | 28dp corner radius |
| Container height | Dynamic |
| Container width | Min 280dp; Max 560dp |
| Divider height | 1dp |
| Icon size | 24dp |
| Minimum width | 280dp |
| Maximum width | 560dp |
| Alignment with icon | Center-aligned |
| Alignment without icon | Start-aligned |
| Top/Left/right/bottom padding | 24dp |
| Padding between buttons | 8dp |
| Padding between title and body | 16dp |
| Padding between icon and title | 16dp |
| Padding between body and actions | 24dp |

## Full-screen dialogs

![Diagram numbering 6 full-screen dialog elements.](https://lh3.googleusercontent.com/DkDLF7N_cYRseSctPY0mcn5UU3s5M37UtbNZCMovSLfZacqNP1ZR-1ur4muZ0RXpZAxdcqi65q7Uc7GRZiLumQhf54hpWiUNMxgJbJNEIzc8RQ=s2048)

*Container Header Icon (close affordance) Headline (optional) Text button Divider (optional)*

> 图像说明：Diagram numbering 6 full-screen dialog elements.

### Full-screen dialog color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value.

![Color mapping diagram shows 5 callout markers across the dialog.](https://lh3.googleusercontent.com/i7xYaPoPLi48zudMGabAj82oZQLxetMFg4YojUXfY9GlrVVdonnVQurEssQzX0LHqABfe9QcTts3lMtKa_-jYDektbV8HGkmAIKkiDuF573F8g=s2048)

*Full-screen dialog color roles used for light and dark themes: Surface container high On surface On surface Primary On surface variant*

> 图像说明：Color mapping diagram shows 5 callout markers across the dialog.

### Full-screen dialog measurements

![Diagram noting layout measurements for padding values, title, height, and action regions.](https://lh3.googleusercontent.com/5vPLkkKzW-CnlkhE29h4YwG8QzCsM7QdxQpOS0hRO82Ox4D7VqBbZgPWKd2nHnj916gkB29tjl7k_fnuuffRyMGOmS9Xg_MJpMIsMWY-Meo=s2048)

*Full-screen dialog padding and size measurements*

> 图像说明：Diagram noting layout measurements for padding values, title, height, and action regions.

| Attribute | Value |
| --- | --- |
| Container shape | 0dp corner radius |
| Container height | Dynamic |
| Container width | Container width; Max 560dp |
| Header height | 56dp |
| Header width | Container width |
| Headline text alignment | Start-aligned |
| Divider height | 1dp |
| Icon (close affordance) size | 24dp |
| Bottom action bar height | 56dp |
| Bottom action bar width | Container width |
| Top/left/right padding | 24dp |
| Padding between elements | 8dp |

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/dialogs/guidelines -->

![Basic dialog in isolation](https://lh3.googleusercontent.com/qZg6P0BsJ6dVjhFEekAVMzOzqOD8CxAYfZQ4p7F1dHuJcOXFDtxwAzYa-8Yxp3_8d3nvSZOE2gTx3vkpFK5Feruq7VY8nRglznv0qm3ljd-U=s2048)

*A basic dialog*

> 图像说明：Basic dialog in isolation

## Usage

A dialog is a modal window that appears in front of app content to provide critical information or ask for a decision. Dialogs disable all app functionality when they appear, and remain on screen until confirmed, dismissed, or a required action has been taken.

Dialogs are purposefully interruptive, so they should be used sparingly. A less disruptive alternative is to use a dropdown menu, which provides options without interrupting a user’s experience.

![Diagram of basic and full-screen dialogs.](https://lh3.googleusercontent.com/HrRdpnEdmdFM16kpbR6tjpcUgGY0gog_cJXy5jCALRRQhinsC9MCaAJ-aUamFvJX6fxfOFPzjx4-Tkk-y9BdQSju4v61eWUhnr46-G3QXqUcRw=s2049)

*There are two variants of dialogs: Basic dialog Full-screen dialog*

> 图像说明：Diagram of basic and full-screen dialogs.

![Dialog in front of app content.](https://lh3.googleusercontent.com/2WRmfv52FmTg7fW8E_Xc17gDmcns91xl_TfgS7sgtd5kkloyg4rJM2Nxqrv867IAnkRKCTWqqsGmJ9-48RSw7pWf60_C01dyRcFoo12gRpQ=s1005)

*Use dialogs for prompts that block an app’s normal operation, and for critical information that requires a specific user task, decision, or acknowledgement*

> 图像说明：Dialog in front of app content.

![Low-priority dialog in front of app content.](https://lh3.googleusercontent.com/ZfkRzJaHTYMZ2TxW2wxTC2EZx9bSd8htpOOL4rvt-O8oy7I6mYlrb10JNatHsL6Zf6-Iam8q07_Rg1Mv11_udGY82SSLQ28DQ1xLqScwN-tW=s1004)

*Don’t use dialogs for low- or medium-priority information. Instead use a snackbar, which can be dismissed or disappear automatically.*

> 图像说明：Low-priority dialog in front of app content.

### Similar components

Snackbars are also designed to show important messages.

Choose the right component based on the importance of the message. This component messaging strategy helps avoid overusing dialogs.

![Snackbar on a phone saying that new photos were synced to the device. No buttons exist.](https://lh3.googleusercontent.com/XLiUu7mOltTNoUojZheRl95_BXn_O9vc9-PwyzL2W_vZPBccPC1bntpTZ6KwgzKDMDt8UGih90E9GPDGd-uyGWZz0eqLMZOItywMT-yiDxS7=s1352)

*Snackbars can disappear automatically*

> 图像说明：Snackbar on a phone saying that new photos were synced to the device. No buttons exist.

| Component | Importance | Action needed |
| --- | --- | --- |
| Snackbar | Low importance | Optional: Snackbars may not have a button , and can disappear automatically |
| Dialog | High importance | Required: Dialogs block the main content until an action is confirmed |

## Anatomy

### Basic dialog

![Diagram of 7 elements of basic dialog.](https://lh3.googleusercontent.com/3n0BAoItd_nJpFqq-lkurzlU9mFn3XiCPryeSqKYVEDyJlgV5D09MWBle42t56Wjw-tBvj4UzyuJfkzUX5GUZUjtduel5ArHst9g04AT3l01=s2048)

*Container Icon (optional) Headline (optional) Supporting text Divider (optional) Buttons label text Scrim*

> 图像说明：Diagram of 7 elements of basic dialog.

### Full-screen dialog

![6 elements of full-screen dialog.](https://lh3.googleusercontent.com/P15H2TTjb8bMWh0JeAAdjhx4oGd_vWHfFsXTK6KSm79V8QzzqzHgKn9ftJeDZfTkjn2jFinBr3itgwlWlRcB0y33SkDNngMqzAXyvzRNY2k=s2048)

*Container Header region Icon (close affordance) Headline (optional) Button label text Divider (optional)*

> 图像说明：6 elements of full-screen dialog.

### Container and scrim

Dialog containers appear above other screen elements and hold the dialog’s headline, text, buttons, and list items.

To focus attention on the dialog, surfaces behind the container are scrimmed with a temporary overlay to make them less prominent.

![Basic dialog shown above a scrim overlay that reduces the prominence of the background elements.](https://lh3.googleusercontent.com/g7TlqvvLLn7WEICWj-vSdMstO8sTKwXEM9_1M5a_TQB8ZBhPHc-P3R7d6h-Uuj2rnqQ1cb4rpxmkJl3kStUH4mOo7ViHNWIowxvDyGbV2GftBA=s2704)

*Basic dialogs appear over a background scrim*

> 图像说明：Basic dialog shown above a scrim overlay that reduces the prominence of the background elements.

### Headline (optional)

A dialog’s purpose should be communicated by its headline and buttons or actionable items.

Headlines should:

- Contain a brief, clear statement or question
- Avoid apologies (“Sorry for the interruption”), alarm (“Warning!”), or ambiguity (“Are you sure?”)

![Dialog title asking “Use location service?”](https://lh3.googleusercontent.com/DEjYZLCRL-hielCjbW5JB8gxm4oqHUXo1t5N89TRcUJT_cyhmZdOZRN4TcnFHzUpLJWPzb4mZIXU4ZRlNyHgjRgfhkk_WpfHS5eXKwbQVF4=s1304)

*This dialog title poses a specific question, concisely explains what’s involved in the request, and provides clear actions*

> 图像说明：Dialog title asking “Use location service?”

![Dialog title asking “Are you sure?”](https://lh3.googleusercontent.com/cNn7kqvUqrs360LVYz_STz3gYxCMQF5NhCnfhQV3G8KO_FandkQ6_HWY8iSEeZvJEb9ORvPR8IdVrFtjeBIGP-UACVUE8JhvKFjkvhU0W-Q=s1304)

*Don’t use dialog titles that pose an ambiguous question*

> 图像说明：Dialog title asking “Are you sure?”

Headlines should always be succinct. They can wrap to a second line if necessary, and be truncated.

In full-screen dialogs, long headlines or headlines of variable lengths (such as translations), can be placed in the content area instead of the app bar.

![Example full-screen dialog with truncated long headline.](https://lh3.googleusercontent.com/GkAyV0y3bt8t4r98PRvUKYGIbLx0AiqzOojOjwVyG9mN4jNyy9NNlyoV2qcuuT-H_NGCoXmzxLdiJjKg4IU4zrCLjaMrzWmeSInCAk-cpFog=s1304)

*Avoid placing long headlines in a full-screen dialog’s app bar (1), as the truncated text may lead to misunderstanding*

> 图像说明：Example full-screen dialog with truncated long headline.

![Example full-screen dialog with short headline, and longer text in content area.](https://lh3.googleusercontent.com/R4FcwaOAR0o3CNgLbiSJeE8gPHcXhYhKCcpLA6gMlyK7RK8_VIsLqe2-MKYEjdBYQtHgrSt0po4piv6O2H-2aDhK-h-ep_hWhHmGvTBtVqQX=s1304)

*Find ways to shorten app bar text, and place longer headlines into the content area (1) of a full-screen dialog*

> 图像说明：Example full-screen dialog with short headline, and longer text in content area.

### Buttons

Dialog actions are most often represented as buttons and allow users to confirm, dismiss, or acknowledge something.

Buttons are aligned to the trailing edge of the dialog for easier interaction. The confirmation button is always closest to the edge.

Button alignment responds automatically for right-to-left languages, where the confirmation button is aligned to the left edge.

![Dialog with the confirmation button disabled because a required radio selection is missing.](https://lh3.googleusercontent.com/G_LYU6gXkF0enkWq7P_4BGpTupfQeMUM9Wm3Wrn-XylZTCgy64a_eCMNI9cxsufP5UBcvaxdHH_LZ4SVkUYq4BSKpZp2KvdbYzxmQ6r0UbPiEA=s1304)

*Disable confirming actions (1) until a choice is made. Dismissive actions are never disabled.*

> 图像说明：Dialog with the confirmation button disabled because a required radio selection is missing.

![Dialog with the dismissing action "Cancel" on the right of the 2 buttons.](https://lh3.googleusercontent.com/u6Ql3jpsQV_x4cbIjCXDsfs2oX1RX0SIUgAhv_v_OM7JGN5B1O48n2ZRjReHkg3hHhLVxnXiwhnNcTjPYiv5XaEzL6Wv0iHr2hQoaHroIqGiPw=s1352)

*Don’t place dismissive actions (1) to the right of confirming actions. Instead, place them to the left of confirming actions.*

> 图像说明：Dialog with the dismissing action "Cancel" on the right of the 2 buttons.

![Dialog with a single-action button: “OK”.](https://lh3.googleusercontent.com/WZNTERiAfGjZaM48UpEHrFf6TNlwg-ksKVFfRNuvFhHEMTHlChLsRmN9yrKd6cH7xr3nxtH7rNgrvqV2dHwiiyfbUPYFg84bP56ImfQ_5JuL=s1004)

*A single action may be provided only if it’s an acknowledgement*

> 图像说明：Dialog with a single-action button: “OK”.

![Dialog with 2 button choices: “Cancel”, “Got it”.](https://lh3.googleusercontent.com/JyD_2vt7JBtkTq4-NWBSJ4zk9CLuk7NyTE3E0_Oysf1R7oTFRveNKTWO17MiZXYI4BnYKGzkj5R9QHBIAR0lEZsmRfxQkIxU_njZaEy8NWwm=s1004)

*Avoid presenting people with unclear choices. Cancel doesn't make sense here because no clear action is proposed.*

> 图像说明：Dialog with 2 button choices: “Cancel”, “Got it”.

Dialogs should contain a maximum of two actions.

- If a single action is provided, it must be an acknowledgement action
- If two actions are provided, one must be a confirming action, and the other a dismissing action

![Dialog with 2 buttons side-by-side: “Disagree”, “Agree”.](https://lh3.googleusercontent.com/GI0hg7I52eof6cNUYt3FGOK1uVmLdltd70JPfDt3r_PmzlBFR36gzqlzyilTZWH3AwRiEtqwEWIGHvXOtq8IObcajlYV8w0qmvToaLYy5J5H1g=s1304)

*Display two text buttons next to one another*

> 图像说明：Dialog with 2 buttons side-by-side: “Disagree”, “Agree”.

![Dialog with 2 stacked buttons: “Turn on speed boost”, “No thanks”.](https://lh3.googleusercontent.com/VMIIq0kS8jQrHm-y1-lC6Nt1JGCm0zgES5d3cD3EsYj496-QaCD2SCsXv_jP9y-ZeSQZx3GVZXyd8FoFN70pEKxoFyEmvH4K7XlsrBTEemh6=s1304)

*Stacked buttons accommodate longer button text, but take up more room. Confirming actions appear above dismissive actions.*

> 图像说明：Dialog with 2 stacked buttons: “Turn on speed boost”, “No thanks”.

Providing a third action, such as **Learn more**, is not recommended as it navigates the user away from the dialog, leaving the dialog task unfinished.

Rather than adding a third action, an inline expansion can display more information. If more extensive information is needed, provide it prior to entering the dialog.

![Dialog with 3 text buttons: Learn more, Disagree, Agree.](https://lh3.googleusercontent.com/ATKU4x_zIMDUYk-DBznIJx9NJPN81Dzc7qH3rZsd7xmySMDtMBLjxKymORvlJ8oL9FLJjNgZLyehmFn1z48VtnDMww8gChVE0F-ZPFP9Qw91=s1352)

*The Learn more action (1) navigates away from this dialog, potentially leaving it in an indeterminate state*

> 图像说明：Dialog with 3 text buttons: Learn more, Disagree, Agree.

## Basic dialog

Basic dialogs interrupt users with urgent information, details, or actions. Common use cases for basic dialogs include alerts, quick selection, and confirmation.

![Example of basic dialog action request.](https://lh3.googleusercontent.com/afJtb6oCKWDv2jTqzlNqmiGNIoFXrUL4KDutSM4PejIi-ICJLkBGPo3hEO26jn5nDVzAajzJTllzTWPceV285ecqH8gDtMKwnfCo_Vl7YwJC=s1004)

*Basic dialogs require a person to take action before it will close*

> 图像说明：Example of basic dialog action request.

![Example of basic dialog confirmation.](https://lh3.googleusercontent.com/k-Q1zp4izBaOYPUcogURV4Ic6E6zTbm9fRXKIRDrMYU6V6yQq_yUaWoBHq0YXQ0e4CQIyGgi5LIUpmaMPvyjrynIpKO24f6M6lKkbgg17rg=s1004)

*Basic dialogs can give people the ability to provide confirmation of a choice before committing to it*

> 图像说明：Example of basic dialog confirmation.

Basic dialogs most often appear as alerts or lists, but can have a variety of layouts and component combinations, including lists, date pickers, and time pickers.

![Date picker dialog.](https://lh3.googleusercontent.com/3wKqhGR5aY0f9StQ4GDQMhoL6sF-0800pTjV78DBXbnkBfWWDfcv2roFSWB9JjLAizd1ehvUZSJ4K3UTqn0FNcQim173t9-Wp0jtDTEjZE8B=s1304)

*Date picker dialogs allow people to tap a date, then confirm it by tapping OK*

> 图像说明：Date picker dialog.

![Time picker dialog.](https://lh3.googleusercontent.com/1vrUjo73isiX3v39Gj3kDS8cSF9yybwFCZ8V1VFxfZakdRr9-6tf964yYzNHJQWufyNxTuR1j3ogG7LRS_V4RGVe2iyvfZV0KugXXP_TdN8=s1304)

*Time picker dialogs allow people to move the clock hand and then confirm by tapping OK*

> 图像说明：Time picker dialog.

## Full-screen dialog

Full-screen dialogs fill the entire screen, containing actions that require a series of tasks to complete. One example is creating a calendar entry with the event title, date, location, and time.

Because they take up the entire screen, full-screen dialogs are the only dialogs over which other dialogs can appear.

Use a [container transform](/m3/pages/motion-transitions/transition-patterns#b67cba74-6240-4663-a423-d537b6d21187) pattern to transition a FAB into a full-screen dialog.

[▶ 观看视频：Full-screen dialogs contain actions that require a series of tasks to complete](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fm3%2Fimages%2Fmbh08c2v-GM3_Dialogs_Guidelines_25_IA_v02.mp4?alt=media)

> 图像说明：A FAB transitioning into a full-screen dialog.

When a full-screen dialog is closed without being saved, a basic dialog appears in front of it to confirm selections should be discarded without saving changes.

[▶ 观看视频：A basic modal dialog appears when a full-screen dialog is closed without being saved](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fm3%2Fimages%2Fmbh098mh-GM3_Dialogs_Guidelines_26_IA_v01.mp4?alt=media)

> 图像说明：Closing a full-screen dialog triggers a basic dialog asking to discard the changes.

Full-screen dialogs may be used for content or tasks that meet any of these criteria:

- Dialogs that include components which require keyboard input, such as form fields
- When changes aren’t saved instantly
- When components within the dialog open additional dialogs

Full-screen dialogs are for compact breakpoints only, like mobile devices. For medium and expanded breakpoints, use a basic dialog.

### Saving selections

To save a selection in a full-screen dialog, use **Save**.  The close icon or dismissive action, such as **Cancel** or **Back**, should close the dialog.

### Confirmation

The confirmation action should be clear about what happens next, like **Send** or **Create**. Avoid using vague terms like **Done**, **OK**, or **Close**. Only trigger an additional basic dialog if the action fails. Don’t disable the confirmation button.

![Full-screen dialog with create button as confirmation action.](https://lh3.googleusercontent.com/Tl7Lx9IzwM8wJknMqkMi6QcShxexR2p2Pp0nEd84HNSIj_4gokkIWHE4L5dl5Vz0xLTBDhwcAxM068FyZvw3xxXZT8VK2nFiCJ4VulAfWxk=s1004)

*A Create button is clear that the event will be created*

> 图像说明：Full-screen dialog with create button as confirmation action.

![Full-screen dialog with an additional basic dialog asking if you want to create this event.](https://lh3.googleusercontent.com/nC_8ZgUBN6oSBWY6t3a0xBmGhgZzgOPf8B9hVHT4R9geGmaKsAIDSJeRhKLcHF0GE0cv6QbJm67WF9p86vO1hMBICY6wAMowtdLuJo15PvQ=s1004)

*Don’t trigger a basic dialog when the confirming action is selected*

> 图像说明：Full-screen dialog with an additional basic dialog asking if you want to create this event.

### Dismissing

When someone dismisses a full-screen dialog, a basic dialog should appear to confirm that they want to discard the unsaved changes.

![A basic dialog with options to either keep editing or discard unsaved changes.](https://lh3.googleusercontent.com/2NtcWVRXFkDb7sZXYsk-4hwnkf27gmwA5QjPlNHBYxy4Q7xADPEAT717BT6qVWy_pqU-1dAdQSldWnpH0aZ0z4jjSMgW7_eLOSx_bb5jwiY=s1004)

*Use a basic dialog to confirm that the user wants to discard unsaved changes*

> 图像说明：A basic dialog with options to either keep editing or discard unsaved changes.

![A full-screen dialog with a Close button as the confirming action.](https://lh3.googleusercontent.com/hYcvolxy_BkMFo5B2L4ineVPrzc9OZuAnYp9_zR412QKYp7SAjLZ1qXlNI3ws1FToQulnihiS7m8kBU97-ztQlstEDShu4ULx3BvH-Et2pzm=s1004)

*Don’t use the confirming action to dismiss the full-screen dialog*

> 图像说明：A full-screen dialog with a Close button as the confirming action.

### Error messages

Errors about the dialog fields should always appear inline where they occur. Some components like text fields have built-in error messaging, while others like checkboxes and radio buttons need error messages to be added next to the fields.
General errors such as network issues preventing saving or submitting should appear in a basic dialog when the confirming action fails.
Error messages should clearly but briefly explain the source of the error and how to fix it. Show all errors on the page at once so people can fix everything before trying again.

![A full-screen dialog with inline error messages for text fields.](https://lh3.googleusercontent.com/lndMK_9l8DU8G0p1tDQuxDq3V52lyzQPyC8vRE3_5gIYOsLv8iczKTRqNAj5u_qcJ7H60SlzwmWHAKU_WjzLQ5L6LrEiyBsu-jkZww4hqA7j=s1004)

*Error messages related to the fields should be displayed inline*

> 图像说明：A full-screen dialog with inline error messages for text fields.

![A basic dialog mentioning that entries were not saved due to a connection issue.](https://lh3.googleusercontent.com/0ZZ3coSdwFsXQnImzBziV2AR5bn8oTPlJaYLRRwp_3lzxDniqwEUByEW94VD2u72fuD7wUgNIXiMrSvZI_v5ToUvbNitncsn94rS9MD2bY8=s1004)

*Errors unrelated to the fields can be displayed in a basic dialog*

> 图像说明：A basic dialog mentioning that entries were not saved due to a connection issue.

### Dialog windows

Launching a full-screen dialog temporarily resets the app’s perceived elevation, allowing simple menus or dialogs to appear above the full-screen dialog. They cover the screen and don’t appear as a floating modal window.

### Navigation

Because full-screen dialogs can only be completed, dismissed, or closed, the close “X” icon button should be the only navigation option in the app bar.

## Adaptive design

Dialogs can swap variants as the breakpoint changes. For example, a full-screen dialog can change into a basic dialog at larger breakpoints.

![Example of full-screen dialog on left, simple dialog on right](https://lh3.googleusercontent.com/e5fpu8Sd4MBBDwI5fDMI1o48Gq34n6H7DvNWUI_awtZxvmd18CbetceEwmNoFsqyxxzNyM5FuMJnp8QTYX72inIwVbZaoH3ueb9KnTHqrmjD=s0)

*Full-screen dialog on mobile Dialog on a tablet*

> 图像说明：Example of full-screen dialog on left, simple dialog on right

### Medium breakpoint

Basic dialogs appear in a center position by default.
Their position can be overridden to provide a more ergonomic experience.

![Basic dialog on tablet photos app.](https://lh3.googleusercontent.com/P2WMgNlImW1Q1uo2slAaHV-mHkSP5g1aw9X7B0KkYIQH_W2JW9MoxiNAHsTlo5ZpkYVaAGcD_ZUx1xxyeibtGaMsCECSMGlwoOKP91tKo5w0=s2704)

*Dialog custom positioned on the right side of the screen*

> 图像说明：Basic dialog on tablet photos app.

### Expanded breakpoint

Dialogs on expanded breakpoints, like desktop, are modal windows above a scrim. This puts the dialog at the forefront of a person's view, calling attention to the action prompted in the dialog.

![Example of desktop dialog.](https://lh3.googleusercontent.com/P5epj8qr5m5z9lhm7SHG5lSxDa2ufBNbBn79FnX1AhT-8ZongJTHjq8CJKcYfEf4jNu4sRLcqv9xzjLf35_-_OiooxhYNqdF5nke5SANslsh=s2704)

*Desktop dialogs call attention to the required action*

> 图像说明：Example of desktop dialog.

Basic dialogs can be custom-positioned anywhere on larger screens, respecting margins to prevent edge collision.

![Basic dialog position diagram.](https://lh3.googleusercontent.com/AY3rEUiawawRBWaLXVL5uUQyVPsuQFACEFvZ7qbK8bgr67erVsOy88oFJJGmNtYNVAIjLKWM05h6VrzzenMfGr9xl9NlNzkmG9duJNQ2jPZ5=s2704)

*Custom placement area for basic dialogs that respects a 56dp margin from the edges of the screen*

> 图像说明：Basic dialog position diagram.

## Behavior

### Appearing

Dialogs appear without warning, requiring users to stop their current task. They should be used sparingly, as not every choice or setting warrants interruption.

Dialogs use an [enter and exit](/m3/pages/motion-transitions/transition-patterns#e1c2a650-d7a4-4a6d-9025-e6b7845291ed) transition pattern to appear on screen.

[▶ 观看视频：A dialog appears with an enter and exit transition](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fm3%2Fimages%2Fmbh0yk3u-GM3_Dialogs_Guidelines_37_IA_v01.mp4?alt=media)

> 图像说明：Dialog entering and exiting screen using fade transition.

### Position

Dialogs retain focus until dismissed or an action has been taken, such as choosing a setting. They shouldn’t be obscured by other elements or appear partially on screen, with the exception of full-screen dialogs.

![A basic dialog covering a full-screen dialog.](https://lh3.googleusercontent.com/xtsZ1VHQ0Ja2_WFtwYzXgGWen1GZf-5eLXpy7qbJIa5klXMHOpdgVBxz6NON_Jfww6HoCIKCryNaYKRoo64P91JEDVXLZGinNPNX1y4off0=s1352)

*Dialogs shouldn’t be obscured by other elements except for full-screen dialogs*

> 图像说明：A basic dialog covering a full-screen dialog.

### Scrolling

Most dialog content should avoid scrolling. Even when scrolling is required, the dialog title is pinned at the top, with buttons pinned at the bottom. This ensures selected content remains visible alongside the title and buttons, even upon scroll.

Dialogs don’t scroll with elements outside of the dialog, such as the background.

[▶ 观看视频：When viewing a scrollable list of options, the dialog title and buttons remain fixed](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fm3%2Fimages%2Fmbh0z34p-GM3_Dialogs_Guidelines_39_IA_v01.mp4?alt=media)

> 图像说明：Example of fixed dialog title and buttons.

### Dismissing

To close a dialog used as an alert, one of its actions must be selected.

Other dialogs may be dismissed by:

- Tapping a **Cancel** button, if one is shown
- Selecting an actionable list item
- Pressing the keyboard **Esc** key
- Tapping the scrim (Android, iOS)
- Tapping the Android system **Back** button
- Using another standard cancel or escape action, such as iOS VoiceOver escape gesture

If the user’s ability to dismiss a dialog is disabled, the user must choose a dialog action to proceed.

![Example of dialog alert](https://lh3.googleusercontent.com/B7aiYo5IM932EzqTfX7bkS08Ebciat0LGJWQg8PM6ZD1tl7iIqXm2lmUyfQ56VoXLoaTaNmMuVgsSg5QLBA6q67v88RUwONUL0LfX01m5LU9=s676)

*Dismissing a dialog alert involves selecting an action*

> 图像说明：Example of dialog alert

When a dialog box is dismissed, the following transitions occur:

- The dialog box fades out
- The background scrim fades out

![Example of dialog box fading out](https://lh3.googleusercontent.com/B7aiYo5IM932EzqTfX7bkS08Ebciat0LGJWQg8PM6ZD1tl7iIqXm2lmUyfQ56VoXLoaTaNmMuVgsSg5QLBA6q67v88RUwONUL0LfX01m5LU9=s676)

*When dismissed, a dialog box fades out along with the background scrim*

> 图像说明：Example of dialog box fading out

## XR

<!-- canonical tab URL: https://m3.material.io/components/dialogs/xr -->

> Note: star Note: This is a rapidly changing space. Guidelines are primarily intended for designers at this time. Find what’s implemented in code in the design kit .

Extended reality (XR) introduces spatial capabilities, such as using depth to make dialogs stand out from the background. Currently, spatial dialogs are only available in full space. For home space, follow Material’s general [dialog guidance](/m3/pages/dialogs/guidelines#b33988d3-88e6-432c-acb1-4461a84171c9).

## Color & elevation

XR uses [color roles](/m3/pages/color-roles/tab-1#89f972b1-e372-494c-aabc-69aea34ed591) to communicate the elevation of UI elements. Dialogs can use two color options: **surface container high** or **surface container highest**.

> Note: star Note: Color and elevation for spatial dialogs can be customized by makers and are not available in Jetpack Compose yet.

![2 spatially elevated dialogs with surface-container-high and surface-container-highest color roles.](https://lh3.googleusercontent.com/U8ru72wkyiSvzWy1y-npuQelcvHDdGcI1Vl7Xgqc_aWt4IUs9oV4OWehS7OmyV02GUXJtr4AecKrDRvQouwJ5IU5uZCLsn0JZ3hLdN-Gc50=s2048)

*Surface container high Surface container highest*

> 图像说明：2 spatially elevated dialogs with surface-container-high and surface-container-highest color roles.

For effective visual hierarchy, a dialog should be the most prominent element. 
Add a scrim behind a dialog to improve its visibility. Scrims prevent other content from being selected until the dialog action is complete.

![Dialog with surface-container-highest color and a scrim.](https://lh3.googleusercontent.com/UbfenXJcmu7EicBwP5t7vLK-_9MtCoLkTyK5F8ymjYpGivp0AC72Od_07R3T5LAJoNbfKJEjekcjCEwcpkD6f0dpZNNe2-clKr4EqMr_WN2G=s1506)

*Make sure a spatial dialog’s color is higher than all other UI elements, and use a scrim*

> 图像说明：Dialog with surface-container-highest color and a scrim.

The dialog should have the highest elevation in the product.

For example, if a dialog is **surface container high**, don’t use **surface container highest** for any other elements.

![Dialog with surface-container-high color and no scrim. An orbiter is at a higher elevation than the dialog.](https://lh3.googleusercontent.com/uJQx6_YXe-_Z0MiBZZ2qGdoidQ8CCUrsVGhmD1ta9wRV0HESD-TgVPnxz_LHTFI2aOElt4PxTd8Am9oUBQTWt4TAlIeuy7SLbxkzkY3Jw1z3=s1506)

*If a dialog’s color is surface container high , don’t use surface container highest for any other element*

> 图像说明：Dialog with surface-container-high color and no scrim. An orbiter is at a higher elevation than the dialog.

## Usage

[Basic dialogs](/m3/pages/dialogs/guidelines#97ac3858-3932-4084-ae8e-73e42b7cb752) are recommended when designing for XR’s expanded window sizes. This keeps the required action in the person’s [field of view](https://developer.android.com/design/ui/xr/guides/spatial-ui#where-place). Limit use of [full-screen dialogs](/m3/pages/dialogs/guidelines#007536b9-76b1-474a-a152-2f340caaff6f) to compact window sizes, like mobile devices.

![Basic dialog in XR.](https://lh3.googleusercontent.com/iPVnCKMXohmWOpI_B62M7TRX6cqvUdZLnKTy3r4tM0asNlXtjpE41XWQtu33dLyYVFuEpyUZ6mYrgcJe9vKiTEJkz1pkSVTRs3KVrkdL_hvE=s0)

*A basic dialog elevated above an app in home space*

> 图像说明：Basic dialog in XR.

![Full-screen dialog in XR.](https://lh3.googleusercontent.com/URl0PKleOcNcBJBbQu2ewo_DmGxXV0sq34YoS1G4xPPZjXSDQHO0LHVw2BqLIfqXR8VgIcWNmDeJd0SLXx31f0XZsIO-YubLo03By2z6BCQVzQ=s0)

*Avoid using full-screen dialogs in XR. Required actions could appear beyond a person’s field of view.*

> 图像说明：Full-screen dialog in XR.

## Spatial dialogs

In full space, dialogs can be elevated spatially via [overrides](https://developer.android.com/develop/xr/jetpack-xr-sdk/material-design#use-enablexrcomponentoverrides). This helps dialogs stand out from their background in XR.

![Side view of basic dialog showcasing spatial elevation.](https://lh3.googleusercontent.com/mbwSlqGmt9yy86cdnvMqbz8pihoi-lmCU0qTf8EAFyOTTk3ClB8oc_6dMeZag0MdjIvZ1kquo1hDg5FSpX8wizNsEzfUxPp0z1YUItOgGLGt=s0)

*Side view of a basic dialog with spatial elevation in full space*

> 图像说明：Side view of basic dialog showcasing spatial elevation.

## Behavior

### Effect

The spatial dialog should scale uniformly. It also fades in when appearing, and fades out when disappearing. 
The dialog's scrim only fades in and out.

[▶ 观看视频：Front view of a spatial dialog in motion in full space](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fm3%2Fimages%2Fmadfydkq-XR_Dialog_Behavior_01_IA_v02%20.mp4?alt=media)

> 图像说明：A direct view of a spatial dialog appearing and disappearing.

### Movement

When activated, the spatial dialog rises from the app to the highest resting level on the Z-axis.

When the action is complete, it returns to a normal resting level.

The dialog's scrim stays at the app content level at all times. 
To prevent motion sickness, use [standard easing](/m3/pages/motion-easing-and-duration/tokens-specs#601d5552-a6e6-4d74-9886-ff8f24b9ec35) and [long duration](/m3/pages/motion-easing-and-duration/tokens-specs#48bf653e-46f9-48f5-87e0-eaf8ea3fe716) motion tokens.

[▶ 观看视频：Side view of a spatial dialog in motion in full space](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fm3%2Fimages%2Fmadg0a4h-XR_Dialog_Behavior_02_IA_v02%20.mp4?alt=media)

> 图像说明：A spatial dialog elevating on the Z-axis, as seen from a side angle.

## Placement

Consider factors like field of view, viewing distance, and possible interactions when deciding where to place dialogs in XR.

### Elevation: highest resting level

Display spatial dialogs at the highest resting level. When setting the depth value of the highest resting level, make sure the elevated dialog is at a comfortable viewing distance from the person. [More on spatial elevation](https://developer.android.com/design/ui/xr/guides/spatial-ui#spatial-elevation)

[▶ 观看视频：A spatial dialog moves to the highest resting level in full space](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fm3%2Fimages%2Fmadg3ndl-GM3_XR_Dialogs_Motion_Placement_01_IA_v03.mp4?alt=media)

> 图像说明：An animated side view of a dialog moving from the lowest to the highest resting level.

### Center spatial dialogs in field of view

Spatial dialogs should be centered in a person’s [field of view](https://developer.android.com/design/ui/xr/guides/spatial-ui#where-place). If the dialog **can't** track head movements, position it in the center of the app’s content.

If the dialog **can** track head movements, configure it with a lazy follow behavior. This keeps the dialog anchored to the center of a person’s field of view until an action is taken.

[▶ 观看视频：A dialog in full space stays centered in a person’s field of view](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fm3%2Fimages%2Fmadg6ja9-GM3_XR_Dialogs_Motion_Placement_02_IA_v05.mp4?alt=media)

> 图像说明：A dialog follows a person’s head movements, remaining centered in their field of view.

## Accessibility considerations

[XR accessibility](https://developer.android.com/design/ui/xr/guides/get-started#make-app) guidelines are still evolving. Spatial dialogs should follow applicable Material [dialog accessibility standards](/m3/pages/dialogs/accessibility).

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/dialogs/accessibility -->

## Use cases

People should be able to use assistive technology to:

- Open and close a dialog
- Provide and submit other inputs if the dialog is interactive, such as a text field or selectable list
- Scroll the dialog to access all of its contents if that content extends beyond the container of the dialog

## Interaction & style

### Use sparingly

Dialogs are purposefully interruptive. This means they appear in front of app content and disrupt the flow of content for people who may, for example, be using a screen reader to navigate the page.

As such, dialogs should be used sparingly and only to provide critical information. Less critical information should be presented in a non-blocking way within the flow of app content.

![An inline tooltip doesn’t block a photo app’s content on a mobile screen.
A modal dialog blocks the content of a photo app on a mobile screen.](https://lh3.googleusercontent.com/4XXWH6JgyvoMkJskpqwhOYyfvMr4mcVbHrmb-o5ZvTc1vEWl-piE3lUgj9kFPZHsLPgeiD_UV_Z9t3_W6bhumV3jP14110nSrD7F1COeKfo=s1352)

*Present non-critical information using other UI within the flow of app content*

> 图像说明：An inline tooltip doesn’t block a photo app’s content on a mobile screen.
A modal dialog blocks the content of a photo app on a mobile screen.

![A modal dialog blocks the content of a photo app on a mobile screen.
A modal dialog blocks the content of a photo app on a mobile screen.](https://lh3.googleusercontent.com/sqITi8DnfeQaXbrP83n4V533b0SIlxtjvOUjIIUk3Z6q-ZQz_we3PxarY0IN3RNGapC2J2CBwvgmqhliZFWRfXJ7L29Db0cDUdElkqltKntK=s1352)

*Avoid putting non-critical information in a dialog*

> 图像说明：A modal dialog blocks the content of a photo app on a mobile screen.
A modal dialog blocks the content of a photo app on a mobile screen.

### 200% text size

Avoid excessive text wrapping or truncation by choosing concise strings.

On Android, headlines should be kept concise enough to fit within **four** lines after the text size is increased to 200%. If a headline exceeds this limit and gets truncated, provide an alternative way to access the full content in a single tap.

![A dialog with 200% text wraps multiple times in the header and description. It covers most of the mobile screen.](https://lh3.googleusercontent.com/yrt6POsBMUt_72LtoEi_F_SectCOskKmozZxQXMs93Kb4hbt3Yy2jsp4PhWsMaBd-iJMzNytIzQ0hQN7XFDIVqDJncRvIZea0EGi9Vce630lTQ=s1352)

*Avoid excessive text wrapping or truncation by choosing concise strings*

> 图像说明：A dialog with 200% text wraps multiple times in the header and description. It covers most of the mobile screen.

### Elements within dialogs

Because dialogs can contain various elements within them, refer to the relevant accessibility guidelines for each element. 
Some common examples include:

1. Text fields
2. Typography
3. Buttons

![3 elements of a full-screen dialog.](https://lh3.googleusercontent.com/CYHDKdQyW-08oMO6I-9Ki4nk_Tt2sCuVDwM3D5xDs_7UdYeZAWTxMQLhZUadO4MIPQctoL2_0BksSoT4KDvlrR9Gi-hBU8HI_YombYzG47-7cw=s1352)

*Full-screen dialogs can contain various elements such as (1) text fields, (2) typography, and (3) buttons, which each may have their own accessibility guidelines*

> 图像说明：3 elements of a full-screen dialog.

## Initial focus

When a dialog appears, focus should automatically land on the first interactive element within the dialog.

![A modal dialog titled “Permanently delete?” whose second interactive element is focused by selecting the Tab key.](https://lh3.googleusercontent.com/kYnW36DSxVM_fpSzM8vvokvn_EPgozPfU-bhOKyWss-M1KVKGGBzeckJJRUBvztBdJQpSc9AZTua_w6yyVZQQXmKO8FFnrKvPPuA_SBy-ZE=s1304)

*Initial focus lands on the first interactive element within a dialog. The tab key moves focus through the next interactive elements in a cycle.*

> 图像说明：A modal dialog titled “Permanently delete?” whose second interactive element is focused by selecting the Tab key.

![A modal dialog titled “Permanently delete?” whose previous interactive element is focused on by selecting both the Shift and Tab keys.](https://lh3.googleusercontent.com/Ab1wYWOkUsw4_co69HkGQauEBuqcG_wd6nEGpSEcRxShdX2LD4fD8Zc7a4FbYwkDM4lv9_iYA016MDYK8_7mX5fp0efN_9KCoHxJAwKl3ham=s1304)

*The shift and tab keys together move focus in the opposite direction. The space or enter key triggers or commits the action of the focused element.*

> 图像说明：A modal dialog titled “Permanently delete?” whose previous interactive element is focused on by selecting both the Shift and Tab keys.

## Keyboard navigation

| Keys | Actions |
| --- | --- |
| Tab | Focus lands on the next interactive element contained in the dialog, or the first element if focus is currently on the last element |
| Shift + Tab | Focus lands on the previous interactive element contained in the dialog, or the last element if focus is currently on the first element |
| Space or Enter | Triggers or commits the action of the focused element |
| Escape | Closes the dialog |

## Labeling elements

The accessibility label for a dialog is typically the same as the dialog’s title or headline.

On web, basic dialogs should have the **alert dialog** role.

![An alert dialog with a title “Set up traffic updates?” Its label is “Set up traffic updates?” and its role as “Alert Dialog.”](https://lh3.googleusercontent.com/lBX7M9XMiL98P1lM9cobZ7GLCzqaLJANo3iKDKkfG_RQRKbKZepzwsjLHXEDveGR3zjduX9QaCz-UIsW7qyHc2TqlHp_B-4RSR1BrYnZAPh-iw=s1352)

*Basic dialogs are known as alert dialogs on web*

> 图像说明：An alert dialog with a title “Set up traffic updates?” Its label is “Set up traffic updates?” and its role as “Alert Dialog.”

Components contained within the dialog, such as buttons, should be labeled according to the guidelines specific to those components.

For common examples, see:

- Buttons
- Text fields

![A full-screen dialog titled “New event” containing a “Save” button and a text field, both with their own accessibility labels.](https://lh3.googleusercontent.com/XhxNfz1cPdhx_FBTjgzNKRYc047mN_rLn5N3jQsdL7OCeMe61us_nf42-JVISOD0ZDkjPuXfKLMkPbfxfxPVEBmDdG_L2P1TvSx72RXXkGUV=s1352)

*Elements within a dialog should be labeled according to their guidelines*

> 图像说明：A full-screen dialog titled “New event” containing a “Save” button and a text field, both with their own accessibility labels.
