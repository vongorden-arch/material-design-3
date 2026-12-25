# Color roles

> 来源：https://m3.material.io/styles/color/roles ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

There are 26 standard color roles organized into six groups: primary, secondary, tertiary, error, surface, and outline

_Updated: 2026-07-27T13:48:17.896Z_

## Tab 1

<!-- canonical tab URL: https://m3.material.io/styles/color/roles -->

## What are color roles?

Color roles are like the "numbers" in a paint-by-number canvas. They're the connective tissue between elements of the UI and what color goes where.

- **Color roles are mapped to Material Components**
  You'll use these color roles whether you're using the static baseline scheme or dynamic color. If your product contains custom components, they'll need to be properly mapped to this set of color roles.
- **Color roles ensure accessibility**
  The color system is built on accessible color pairings. These color pairs provide an accessible minimum 3:1 contrast.
- **Color roles are tokenized**
  Roles are implemented in design and code through tokens. A design token represents a small, reusable design decision that’s part of a design system's visual style.

![Example color swatches for all 45 color roles including Primary, Secondary, Tertiary, Error, Surfaces, Inverse roles, Scrim and Shadow roles.](https://lh3.googleusercontent.com/8hj_UweseNAZxUy53ahqt9RSXlz3HwQUj9z8cyFvBvnYOX5vCLIBg6Ti3hSU0utxnC59-rqmf_OxTpna74DQ_3JdmBkjgZHrm1oo47m0jf6E=s2048)

*Diagram of all Material color roles, including optional add-on roles for surface colors and fixed accent colors*

> 图像说明：Example color swatches for all 45 color roles including Primary, Secondary, Tertiary, Error, Surfaces, Inverse roles, Scrim and Shadow roles.

## General concepts

Here are helpful-to-know words you'll see in the names of color roles:

- **Surface**– A role used for backgrounds and large, low-emphasis areas of the screen.
- **Primary, Secondary, Tertiary** – Accent color roles used to emphasize or de-emphasize foreground elements.
- **Container** – Roles used as a fill color for foreground elements like buttons. They should not be used for text or icons.
- **On** – Roles starting with this term indicate a color for text or icons *on top* of its paired parent color. For example, **on primary** is used for text and icons against the **primary** fill color.
- **Variant** – Roles ending with this term offer a lower emphasis alternative to its non-variant pair. For example, **outline variant**is a less emphasized version of the **outline**color.

### Pairing and layering colors

To ensure accessible visual contrast in your app, apply colors only in the intended pairs or layering orders described in the following sections.

Combining colors improperly may break contrast necessary for visual accessibility, particularly when colors are adjusted through dynamic color features such as user-controlled contrast.

![Pair of buttons shown at three different contrast levels. At every level, the text on the button is legible because the color roles are properly applied to the buttons.](https://lh3.googleusercontent.com/9-XcL3IjGrPREx_SNtEgWvAlcwqi17map6HDtFVmKjirzgLRSmopPh5rEja5A6POnOYP_nuBM3rKRhUAbgwDpetYqKbZP8VvXiNTELC768xK=s656)

*Pair and layer color roles as intended to ensure expected visual results and accessibility. In this example, the two buttons mapped with (1) primary , (2) on primary , (3) secondary container , and (4) on secondary container stay legible as the contrast level changes.*

> 图像说明：Pair of buttons shown at three different contrast levels. At every level, the text on the button is legible because the color roles are properly applied to the buttons.

![Pair of buttons shown at 3 different contrast levels. The text on the button becomes illegible because the color roles are improperly applied to the buttons.](https://lh3.googleusercontent.com/3cASo6GsveuKbdPbd7_Qw_uchwyYmHpQrMnC9kcFfSo17IMeILmXl_5sWPIbxxe3S8Bk0mLg11U_CkhuOg06w2s5RpCWn1SRltCDYzG3XFJ-=s656)

*Improper color mappings can produce unintended visual results and break accessibility. In this example, the two buttons mapped with (1) primary , (2) primary container , (3) secondary container , and (4) on surface become illegible as the contrast level changes.*

> 图像说明：Pair of buttons shown at 3 different contrast levels. The text on the button becomes illegible because the color roles are improperly applied to the buttons.

## Accent color roles

Accent color roles include primary, secondary, and tertiary. Assign them to elements in the UI based on importance and needed emphasis. Use caution when changing color roles for visual effect.

- **Primary roles** are for important actions and elements needing the most emphasis, like a FAB to start a new message.
- **Secondary roles** are for elements that don’t need immediate attention and don’t need emphasis, like the selected state of a navigation icon or a dismissive button.
- **Tertiary roles** are for smaller elements that need special emphasis but don't require immediate attention, such as a badge or notification.

![A mail app showing a mix of primary, secondary, and tertiary accent colors used across the screen.](https://lh3.googleusercontent.com/zBAGamdJZfsDyiTUOll5jETI5pAQCimbOVfWX3IOqit-JKa_213YRHjLwhlcDDFt5CE5ACu6NDc_jAO3EWPiQ0hhV_jAnipweoAiUcZ8OyU=s1352)

*Primary colors are used for the most important elements, like a starred message and FAB to start a new message Tertiary colors are used for smaller emphasized elements, like a badge suggesting a follow up Secondary colors are used for less urgent elements, like the background of an inactive star icon and the selection state of an inbox icon*

> 图像说明：A mail app showing a mix of primary, secondary, and tertiary accent colors used across the screen.

## Primary

Use primary roles for the most prominent components across the UI, such as the FAB, high-emphasis buttons, and active states.

- **Primary:** High-emphasis fills, texts, and icons against surface
- **On primary:** Text and icons against primary
- **Primary container:** Standout fill color against surface, for key components like FAB
- **On primary container:**Text and icons against primary container

![4 color swatches: primary, on primary, primary container and on primary container.](https://lh3.googleusercontent.com/02A53IDRf3aPKb2P20NnT9G_a1dPCPtoeH1c7A5s5Faku4M4xr-i1-mEGVdOMf6vCo9a1sihTs2ZKnaK0WIK4mWYIBv8v2wHSkwQ5CJfNiU0=s1004)

*Primary color roles include primary and primary container , with their respective “On” colors*

> 图像说明：4 color swatches: primary, on primary, primary container and on primary container.

![Primary color used for filled button, and "on primary" color used for the text within that button.](https://lh3.googleusercontent.com/JyaJJddxkK-SGZaTbKGTXVFmFweVZSODoG6xdCR3WF-OVqitt6RGoXG-FONJ__JbSB2XL3p8pUcdayGpGTlD9b94NF6RCQ7okHTmXGH-FNXZAA=s1004)

*On primary Primary*

> 图像说明：Primary color used for filled button, and "on primary" color used for the text within that button.

!["Primary container" color used for FAB and "on primary container" color used for the text and icon within.](https://lh3.googleusercontent.com/fXoAD_XNdmDyIxmPktHjFW1OYc60mX7NKec5Wvz5rOwrsSfz8WKWneLtJuHtzePoqSaC3uptfnLOp3jg-NlStjJMFWGNj24zJomPzcBrsjndQQ=s1004)

*On primary container Primary container*

> 图像说明："Primary container" color used for FAB and "on primary container" color used for the text and icon within.

## Secondary

Use secondary roles for less prominent components in the UI such as filter chips.

There are four secondary roles:

- **Secondary:** Less prominent fills, text, and icons against surface
- **On secondary:** Text and icons against secondary
- **Secondary container:** Less prominent fill color against surface, for recessive components like tonal buttons
- **On secondary container:** Text and icons against secondary container

![4 color swatches: secondary, on secondary, secondary container, and on secondary container.](https://lh3.googleusercontent.com/TteAwZ-mq3hCLx5-QZCVvQuoeZTZW6vZQaod3-105FmpfHytutSXSZ1-gmPxCTNVpFAdi8XYHuUtSc-5nqBiWVmiA9HDd1uzNwXhon6WyWQ=s1004)

*Secondary color roles include secondary and secondary container , with their respective "On" colors*

> 图像说明：4 color swatches: secondary, on secondary, secondary container, and on secondary container.

![An icon button using "secondary container" color, and an icon using "on secondary color."](https://lh3.googleusercontent.com/-YmBqkHR4DfQsfMYbZBEdEA2UOPJDTctkzEllmcXgTGLFWADnZLs6jHR41TM055jT3smhad9UUYyUbgfJ-BFRN8TVMmIN-maY85PL7Z2hUFT=s2048)

*Icon: On secondary container Button: Secondary container*

> 图像说明：An icon button using "secondary container" color, and an icon using "on secondary color."

## Tertiary

Use tertiary roles for contrasting accents that balance primary and secondary colors or bring heightened attention to an element such as an input field.

There are four tertiary roles:

- **Tertiary:** Complementary fills, text, and icons against surface
- **On tertiary:** Text and icons against tertiary
- **Tertiary container:** Complementary container color against surface, for components like input fields
- **On tertiary container:**Text and icons against tertiary container

![4 color swatches: tertiary, on tertiary, tertiary container, and on tertiary container.](https://lh3.googleusercontent.com/ms8lti9UB_lumGdy_UVLz_YYK1gv3YO_dPRIz2xhJgNjN0PSGl3KMBqk_o7lB1Sgr_7NWAs021pzrco5qooaX8MuydSZVBy6GjbrhXlx8UkOuQ=s1004)

*Tertiary color roles include tertiary and tertiary container , with their respective "On" colors*

> 图像说明：4 color swatches: tertiary, on tertiary, tertiary container, and on tertiary container.

The tertiary color roles can be applied at the designer's discretion. They're intended to support broader color expression.

![A selected element using Tertiary Container as a background color and On Tertiary Container for text.](https://lh3.googleusercontent.com/e4oKtqCT2cjOlMXAv6ZtaT4ZBz0j5nBOF7B4L8icuW-7avxqpgUw13gqF72aHKvxXUsRniiy5aWej5iyznsVUsC30zJD7pRq8UYVPFoDXMo=s2048)

*On tertiary container Tertiary container*

> 图像说明：A selected element using Tertiary Container as a background color and On Tertiary Container for text.

## Error

Use error roles to communicate error states, such as an incorrect password entered into a text field.

There are four error roles:

- **Error:** Attention-grabbing color against surface for fills, icons, and text, indicating urgency
- **On error:** Text and icons against error
- **Error container:** Attention-grabbing fill color against surface
- **On error container:** Text and icons against error container

Error is an example of a static color (it doesn't change even in dynamic color schemes). Error color roles are made static by default with any dynamic color scheme. They still adapt to light and dark theme.

![4 color swatches: Error, On error, Error container and On error container roles.](https://lh3.googleusercontent.com/sPkE30HFyWi1ECcOC4wIMnYpVajQJ_ScF66PWRHtmtkvFriWv5YZAT5VbIkEfdAVquB2dvro6Ge_tdW3Dq_bP4N4KZ9TcDt9SiG6BpHfflOH=s1004)

*Error color roles include error and error container with their respective "On" colors.*

> 图像说明：4 color swatches: Error, On error, Error container and On error container roles.

## Surface

Use surface roles for more neutral backgrounds, and container colors for components like cards, sheets, and dialogs.

There are three surface roles:

- **Surface:**Default color for backgrounds
- **On surface:** Text and icons against any **surface** or **surface container**color
- **On surface variant:** Lower-emphasis color for text and icons against any **surface** or **surface container** color

![3 color swatches: Surface, On surface and On surface variant.](https://lh3.googleusercontent.com/-H4h2QjBNCzfQ7l8yHtVM0Dur1qMgo-0ouLFkAWwMnsG2PnfcViP1MA7AxP22eR4Tti9m--dn3_XTY7Ic-1kV0KYwGPpvK6YKtm_IS1eQfPHpA=s1004)

*Surface and on surface roles in light theme*

> 图像说明：3 color swatches: Surface, On surface and On surface variant.

There are also five surface container roles named based on their level of emphasis:

- **Surface container lowest:** Lowest-emphasis container color
- **Surface container low:** Low-emphasis container color
- **Surface container:** Default container color
- **Surface container high:** High-emphasis container color
- **Surface container highest:** Highest-emphasis container color

**Surface container** is the default role, but the others are especially helpful for creating hierarchy and nested containers in [layouts for expanded screens](/m3/pages/breakpoints/expanded).

[▶ 观看视频：The five surface container roles, shown in light and dark theme](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fly2njabe-GM3-Styles-Color-Color_roles-1-v01.mp4?alt=media)

> 图像说明：4 color swatches in light and dark theme: Surface container lowest, Surface container low, Surface container, Surface container high and Surface container highest.

The most common combination of surface roles uses **surface** for a background area and **surface container** for a navigation area.

Text and icons typically use **on surface**and**on surface variant**on all types of surfaces.

![Email app using Surface for the main background color and Surface Container for the navigation bar background](https://lh3.googleusercontent.com/L4y-FpDaBev8Q2h_Km45xH-gf6oD5CdsvT11jQas_NJPlHz4FcZM2rDDKE0GQc2ZM8CPIaVRdDzXD6IZ3kawPSnQpH32H7luLFaF2QaFXoWd=s1352)

*Surface Surface container*

> 图像说明：Email app using Surface for the main background color and Surface Container for the navigation bar background

All color mappings – but especially surface colors – should remain the same for layout regions across breakpoints. For example, the body area will use the **surface** color and the navigation area will use the **surface container** color on both mobile and tablet.

![Mobile and tablet screens both using Surface for main background and surface container for navigation background.](https://lh3.googleusercontent.com/v8IpfPcS8w7sX6Knavi2FJFyrdgltukcSYBqn_yg8jdggGKonsRv8i_m0bGfrurbSWj4skoDyKQ6LJOyghBXVNbbRAkhk1k4AkW3CviajMf0=s2048)

*Surface Surface container*

> 图像说明：Mobile and tablet screens both using Surface for main background and surface container for navigation background.

Depending on necessary hierarchy, feature area, and design logic, you can use [add-on surface colors](/m3/pages/color-roles/tab-1#63d6db08-59e2-4341-ac33-9509eefd9b4f) in larger window class sizes as long as colors are consistently applied.

[▶ 观看视频：In this example, the body and navigation regions have the same color roles across breakpoints ( surface and surface container , respectively) with the addition of other surface container colors at larger sizes.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fly2nit0j-GM3-Styles-Color-Color_roles-2-v01.mp4?alt=media)

> 图像说明：Mobile, foldable, and tablet screens showing how the body and navigation regions have the same color roles across window sizes.

By default, neutral-colored components such as navigation bars, menus, or dialogs are mapped to specific surface container roles, but these [roles can be remapped](/m3/pages/advanced/overview) by makers to suit user needs.

![Surface container low applied to an elevated button and card, surface container applied to the top and bottom bar, surface container high applied to the FAB and basic dialog, surface container highest applied to an input label and off switch.](https://lh3.googleusercontent.com/XYeBPwivyYnjBfG0aG8n9cOpf550FHWtxaplyKIbg_F0cLDGP5THBN-70EJoGmXa1pQY5aDa4zWKefSO-OpJsuCRs8SS8QyTQTv16W7W1TqK=s2048)

*Default surface container roles applied to components: Surface container low Surface container Surface container high Surface container highest*

> 图像说明：Surface container low applied to an elevated button and card, surface container applied to the top and bottom bar, surface container high applied to the FAB and basic dialog, surface container highest applied to an input label and off switch.

### Inverse colors

Inverse roles are applied selectively to components to achieve colors that are the reverse of those in the surrounding UI, creating a contrasting effect.

- **Inverse surface:**Background fills for elements which contrast against surface
- **Inverse on surface:** Text and icons against inverse surface
- **I****nverse primary:** Actionable elements, such as text buttons, against inverse surface

![3 color swatches: Inverse surface, inverse on surface and inverse primary roles.](https://lh3.googleusercontent.com/0AB0OmUkDpBZOe4SvvlVvzxf6ZX8QcvdPLlDyZ-SXQQsl49DRocefrl2voGaEl4kk-YAwC2CcfmXmM_OULQ5h0h1jXNhngVPclOZ38fhZnoA9g=s656)

*Inverse surface , inverse on surface , and inverse primary roles in the color scheme, shown in light theme*

> 图像说明：3 color swatches: Inverse surface, inverse on surface and inverse primary roles.

![Snackbar component using inverse surface for its background, inverse on surface for its text and inverse primary of its text button, shown in light theme](https://lh3.googleusercontent.com/5lKKl3cgcnygRH9qaEMsUvYFUN8IubPAU_ncit-z3NLUM5wJ_g_mfHDMLicnZmlf9Kv08eNTrbECBahQF_dlrpMn6cUbsoT7iZ_H0yVOo2c=s656)

*A snackbar which uses: Inverse surface for its background Inverse on surface for its text Inverse primary for its text button*

> 图像说明：Snackbar component using inverse surface for its background, inverse on surface for its text and inverse primary of its text button, shown in light theme

## Outline

There are two outline colors to be used against a surface:

- **Outline:** Important boundaries, such as a text field outline
- **Outline variant:** Decorative elements, such as dividers, and when other elements provide 4.5:1 contrast

![2 color swatches: Outline and outline variant](https://lh3.googleusercontent.com/L_1dUmQhkX_Bvoe0tijTb5SiZ6y2eQJAH0sAeYZXQYyPAIHemmKKYhJ3m33XSrLT5bzQ5in9f4tet-h8QBlB-Z_ppAX7VOInDx0p4M62Rcbz=s656)

*Outlin e and outline variant roles in the color scheme, shown in light theme*

> 图像说明：2 color swatches: Outline and outline variant

![Diagram comparing used of outline and outline variant.](https://lh3.googleusercontent.com/pxyiIA-bM5bKJJVUk6rt0I2gcgE5ciAoV-6QRXbBqVkhFfSFmdF2WpnA1YjaKl6LH1Y7UKZhYrjS2C-9R1r9d-uyB6yHYdSjnbi4PqF8Mwk=s656)

*A text field which uses outline for its container border A list item which uses outline variant for its divider line*

> 图像说明：Diagram comparing used of outline and outline variant.

![Outline color incorrectly used for dividers](https://lh3.googleusercontent.com/ggM7Ao2SD2La8oWQ048tT16NTiZKsqMbZsbv-9PwGcPPKHnGJKo08KYmm2cc_F60hHA-Ay8SC7HpwihOrym-rMomLj5xoAhTA-o4tmGJIK21mw=s1004)

*Don’t use the outli ne color for dividers since they have different contrast requirements. Instead, use outline variant .*

> 图像说明：Outline color incorrectly used for dividers

![Outline color incorrectly used for cards.](https://lh3.googleusercontent.com/IW4fKbwwOHk3uks-k-OqeC6tzPLWf_tQxzxBNaAF17Kh-wzb43S3dpBW8FzG_U8quo9QWfcHhg4255IjayfC9OnlbP7Ta70n9Q1jptCfTiPMRA=s1004)

*Don’t use the outline color for components that contain multiple elements, such as cards. Instead, use outline variant .*

> 图像说明：Outline color incorrectly used for cards.

![Outline variant color incorrectly used for input and filter chips.](https://lh3.googleusercontent.com/_dPsznjP4bCpMYmwQqh8K3PzoO43gW8sZSe3iXq5M7pdk8Kj-01K49VICnkjL1GxZI3lPII1sHjbOAj8a3JNaweiZwLlOwwhflqqUl5h8-qq=s1004)

*Don’t use the outline variant color to create visual hierarchy or define the visual boundary of targets. Instead, use the outline color or another color providing 3:1 contrast with the surface color.*

> 图像说明：Outline variant color incorrectly used for input and filter chips.

![Outline variant incorrectly color used for chips.](https://lh3.googleusercontent.com/YyvjdkWvD-AXqtR50PTWWDedUPviRsKhGhrPiBRDpBhYBzgBg2AqI8EQ0JlTChnBn9lDfbLHvcow6y9u0pvht4iUtEKBZoxpdPgVqipC5gg=s1004)

*The outline variant color can be used for the border of targets like chips and buttons, provided that those targets contain elements inside them that provide visual contrast. In this example of chips and buttons, the icons and text inside the targets meet 4.5:1 contrast.*

> 图像说明：Outline variant incorrectly color used for chips.

## Add-on color roles

Most products won't need to use these add-on color roles. However, some products require the greater flexibility and control that add-on roles provide. If you aren't sure whether your product should use the add-on roles, it probably shouldn't and you can ignore them.

### Fixed accent colors

**Primary fixed, secondary fixed,**and **t****ertiary fixed** are fill colors used against surface. These colors maintain the same tone in light and dark themes, as opposed to regular container colors, which change in tone between these themes. The fixed color role may be used instead of the equivalent container role in situations where such fixed behavior is desired.

The **primary fixed dim**, **secondary fixed dim**, and **tertiary fixed dim** roles provide a stronger, more emphasized tone relative to the equivalent fixed color. They may be used where a deeper color but the same fixed behavior is desired.

![6 color swatches: Primary, secondary and tertiary fixed swatches, along with their darker Dim counterparts, shown in both light and dark theme.](https://lh3.googleusercontent.com/ZTTt8qrGPr_rA7mbXYjkxpSHqRasgM1-tIXPE3mOEU3pnbdvESBUb9tjhWz3zI6_A1DcXbEhw1zsyqh-MXb8MK80eTTDPBAbDWK1lWn_0Bo=s1352)

*Fixed and fixed dim color roles for the primary , secondary , and tertiary color groups, shown in both light and dark themes. Note how the colors stay the same between themes.*

> 图像说明：6 color swatches: Primary, secondary and tertiary fixed swatches, along with their darker Dim counterparts, shown in both light and dark theme.

![FAB in light and dark theme, using the primary fixed role for its container fill color.](https://lh3.googleusercontent.com/ZgURpxOUbu-C7y3peE3hzRZYPOf8-xLq_vPoqQ6GBt2bNNV7_gdjs13LMbGlsNU3Ym0PV2k5fT0w2w8JkPEIJULqOV38QPvQRBJXE6ROqSZEYA=s1004)

*A FAB which uses primary fixed (1) for its container fill color, shown in light and dark themes. Note how the container color stays the same between themes.*

> 图像说明：FAB in light and dark theme, using the primary fixed role for its container fill color.

![FAB in light and dark theme, using the primary container role for its container fill color.](https://lh3.googleusercontent.com/e65fH9937dYAOyljcyMICJE1qv8bjswseOEYUpHo2SH3NuqJ-g4yULL72yhYaucV6pZOp22CVywpoez-gC38MFOY3ReBQU3fqw9XPyDYCvJ4bg=s1004)

*For comparison, a FAB which uses primary container (2) for its container fill color, shown in light and dark themes. Note how the container color changes tone between themes.*

> 图像说明：FAB in light and dark theme, using the primary container role for its container fill color.

![2 email app screens using primary fixed and primary fixed dim.](https://lh3.googleusercontent.com/LzCXAZMpFEY1_gb8ONVy-CGJUiQpruuQqDIKOpEgEzYdw5rrsW7uzISl-shFjpWI-SBrB2tc3H3rigNqOmA5EIeOKhRIFVjtH51pKSOKSgRh=s2048)

*Examples of fixed and fixed dim colors in use: Primary fixed for a FAB container color Primary fixed dim for an icon button container*

> 图像说明：2 email app screens using primary fixed and primary fixed dim.

![Permissions screen with Surface used for the background and Primary Fixed incorrectly used for the button fill.](https://lh3.googleusercontent.com/ljB5_MVyyAaXQJ5wzSu89YOo9WuM1VtpP3mT-ASidX5DM1BP8IPQXblX0OGZiyaUT2SZ_rxmzx5qHt6ngiLi9vxjYB3BxfeX_VFPe-RegEP9=s1004)

*Fixed colors don't change based on light or dark theme, so they're likely to cause contrast issues. Avoid using them where contrast is necessary.*

> 图像说明：Permissions screen with Surface used for the background and Primary Fixed incorrectly used for the button fill.

![Permissions screen with Surface used for the background and Primary correctly used for the button fill.](https://lh3.googleusercontent.com/4ex1VH7FGwqa7A7BhSIMndeUXX696ZpNg-Eto0WjpHMjpRvM9Ih--e4IkivowvytAZHxWxKbOWJhME6WH0_6YXP8SpKa0sGswqvi8wIm-gp-=s1004)

*Use primary , secondary , and tertiary roles for accent colors where contrast is needed*

> 图像说明：Permissions screen with Surface used for the background and Primary correctly used for the button fill.

### On fixed accent colors

**On fixed** colors are used for text and icons which sit on top of the corresponding Fixed color. For example, **on****primary fixed**is used for text and icons against the **primary fixed**color. The same usage applies for the equivalent secondary and tertiary colors.

**On fixed variant** colors are used for text and icons needing lower emphasis against the corresponding fixed color. For example, **on primary fixed variant**is used for low emphasis text and icons against the **primary fixed**color. The same usage applies for the equivalent secondary and tertiary colors.

![6 color swatches for on fixed and on fixed variant](https://lh3.googleusercontent.com/JXHzJ1Wd8kFUdwVzBJTDMgZ30DmkCzuHDgkJQMAVUfPHwUOWtGhyEjuQAak_FXiPSYR4QwasGzTjf265faaUAiP2yckzooiPOApkdvQnQ_R5=s1352)

*On fixed and on fixed variant color roles for the primary , secondary , and tertiary accent groups, shown in both light and dark themes*

> 图像说明：6 color swatches for on fixed and on fixed variant

![Banner in a news app using on primary fixed variant and on primary fixed](https://lh3.googleusercontent.com/VrMAanYnE2usPwoU2cePpyUKvpotv-rxHFlUasdt7QDT6PQviX-hvjz-YxcEMggi2xVHW43UJyC_ktCuDZkGoaARzYSK-a9p69vSfCHolPdI=s2048)

*A customized banner which uses on primary fixed variant (1) for its deemphasized text and (2) on primary fixed for its emphasized text*

> 图像说明：Banner in a news app using on primary fixed variant and on primary fixed

### Bright and dim surface roles

There are two add-on surface roles:

- **Surface dim:** Dimmest surface color in light and dark themes
- **Surface bright:** Brightest surface color in light and dark themes

![3 color swatches: Surface dim, surface, and surface bright](https://lh3.googleusercontent.com/UL5wZMf3R9ms3ahjDFm1FofRgsJqmE7pQO7AxU5mbOTgm3UJ9svrNMIrm13LXbXd_5LgQLH6k4hqaXlRv4_ssyda67Bb6l0rFzuxghIN7fJX=s2048)

*Surface dim , surface , and surface bright in light theme*

> 图像说明：3 color swatches: Surface dim, surface, and surface bright

![3 color swatches: Surface dim, surface, and surface bright](https://lh3.googleusercontent.com/Qg48sPfjYtF55vjh2mjxLTrz-0nrA711ucAcsoNf3NFU2pvoKbcmgclZTSL25linweTOEurTmoQrJiefWI27V9b6qpI4dIBm0lv-lVGL5RYzug=s2048)

*Surface dim , surface , and surface bright in dark theme*

> 图像说明：3 color swatches: Surface dim, surface, and surface bright

While the default **surface** color automatically inverts between light and dark themes (it’s a light color in light theme and it flips to a dark color in dark theme), the **surface bright** and **surface dim** colors invert in a slightly different way. More precisely, they keep their relative brightness across both light and dark theme.

For example, in an interface using the default **surface** role, the mapped area is the brightest in light theme and the dimmest in dark theme. In an interface using the **surface bright** role, the mapped area is the brightest in both light and dark theme.

![UI with surface role applied to the body area and surface container applied to the navigation area, shown in light theme.](https://lh3.googleusercontent.com/55Nf85SPQYhJiKQxgnVc4gmB8hdw7HgiKaixp0XZfMvmK_LyLsmlSZC1Oyl_WzluhU2fgDmFw9zP27Y3EHPiZl3f-7EW-o__pavzHUNmCyzClw=s1004)

*Light theme Surface Surface container*

> 图像说明：UI with surface role applied to the body area and surface container applied to the navigation area, shown in light theme.

![UI with surface role applied to the body area and surface container applied to the navigation area, shown in dark theme.](https://lh3.googleusercontent.com/lh8lCOZpuwNy9kSaejEwnr0Fx24XPM43fO_zlQbpWzVOCVEiixEOLDEFLJjYQsYMwrci00qNixSOXIbRhQrY7U0udL9L66LJqMvPVoZ6iNk9=s1004)

*Dark theme Surface Surface container*

> 图像说明：UI with surface role applied to the body area and surface container applied to the navigation area, shown in dark theme.

![UI with surface bright role applied to the body area and surface container applied to the navigation area, shown in light theme.](https://lh3.googleusercontent.com/-ruUGOHpkCJRy23fW_lWQCTkzJuvIzGlUwGKaWIYrHixEkAI4FDTqPf0zicIh-u0v0nj2cBQ2KYcI0wo0Sfa2bT_s3QTJefUz7j1PU4QxY2Y=s1004)

*Light theme Surface bright Surface container*

> 图像说明：UI with surface bright role applied to the body area and surface container applied to the navigation area, shown in light theme.

![UI with surface bright role applied to the body area and surface container applied to the navigation area, shown in dark theme.](https://lh3.googleusercontent.com/SCaOlbU5dJZWQ8eAXNUcyGVKXWolDaG3GE4AgpPwbTsrwx5f32YhBtHM33ByC-31cA7PtxkOXhIEyPVpXZvl3T1rqLYJAhjUj5JMOjhcU8c=s1004)

*Dark theme Surface bright Surface container*

> 图像说明：UI with surface bright role applied to the body area and surface container applied to the navigation area, shown in dark theme.

![Large screen chat UI. The surface dim role is applied to the left navigation rail and the surface bright role is applied to the chat window.](https://lh3.googleusercontent.com/9uiBXnefqGoofxLvobrn3J644XyC1wFuTiv2I4SsHdtTLehPTmHH3ZqWdS16518TBE6APdKtcpo3E30M4jVMmeIZMx_gM87__5ax8D0BEKA=s0)

*Navigation rail with surface dim background Chat window with surface bright background*

> 图像说明：Large screen chat UI. The surface dim role is applied to the left navigation rail and the surface bright role is applied to the chat window.
