# Color system

> 来源：https://m3.material.io/styles/color/system ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

Create accessible, personal color schemes communicating your product's hierarchy, state, and brand

_Updated: 2026-09-25T15:27:44.928Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/styles/color/system/overview -->

**The Material color system includes:**

- Built-in set of accessible color relationships
- 26+ color roles mapped to Material Components
- Built-in dark theme colors
- Static baseline color scheme with default colors assigned to each color role
- Dynamic color features including user-generated and content-based color

[Learn how the system works](/m3/pages/color/how-the-system-works)

[▶ 观看视频：Learn about the value and function of Material 3’s dynamic color system and how it differs from past color systems](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgm3sandbox%2Fimages%2Flinbli4g-MAT020.01-v4.mp4?alt=media)

> 图像说明：Introduction to color guidance

View transcript

![Primary, on primary, primary container, and on primary container roles shown in baseline light theme color scheme.](https://lh3.googleusercontent.com/5J0Ys6e-vzMeQPCfAMQcY147g2yFpXFrJEZK-AB8x8wGKMzdeQX3_GxE-xCOwuBANbYWr-g29epip05CF7fTGVz5gTc7wTBzFNp7AzXmdCVX=s656)

*The baseline color scheme doesn't dynamically change*

> 图像说明：Primary, on primary, primary container, and on primary container roles shown in baseline light theme color scheme.

![Diagram showing an input color resulting in a simplified illustration of four roles of a color scheme. Shown in green and yellow in light theme.](https://lh3.googleusercontent.com/gmWPI9g8pRhVC3L2Uefz-IZgJnD7OQ0UROYTvZYWjQV9WkxDNgldXuvNoJtYcn4HcqVP0njTn5iypE3qUw5TpVsEF7zZyeTBU1KfhAFgGe-9=s656)

*A dynamic color scheme changes the UI's colors based on different inputs, like a wallpaper*

> 图像说明：Diagram showing an input color resulting in a simplified illustration of four roles of a color scheme. Shown in green and yellow in light theme.

![Diagram showing an orange input color generating a static orange color scheme for an auto heating UI element.](https://lh3.googleusercontent.com/iaHY4cafw9dXVE2ASp0Y340cokvz_nLHarzkCpNn6Y080BkRo5SeKQWNNWG86z8lV3gzqT7nJm2h_nBeCVutpkmZ6f_VCLr6YxVempmReCnI=s656)

*Specific colors, such as semantic colors, can be set to not dynamically change*

> 图像说明：Diagram showing an orange input color generating a static orange color scheme for an auto heating UI element.

Products with dynamic color can automatically generate and assign colors to each element in the UI.

This provides:

- Personalized UI
- Accessible contrast
- User-controlled contrast
- Automatic dark theme

[▶ 观看视频：The UI colors change dynamically](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0ob8aeg-Untitled%20video%20(1).mp4?alt=media)

> 图像说明：Screen of an email app changing color from red to green to yellow

## Resources

| Type | Link | Status |
| --- | --- | --- |
| Design | Design Kit (Figma) | Available |
| Implementation | Android Views (MDC-Android) | Available |
| Implementation | Jetpack Compose | Available |
| | Flutter | Available |
| Tools | Material Theme Builder | Available |

## What's new

May 2025

### Three levels of contrast

Color roles support three levels of contrast so people can select the one that best suits their vision needs. Contrasts also are tokenized.

![Email app in standard contrast.](https://lh3.googleusercontent.com/Ml6XeShCK2tldVzU0aH0yu_w3q1bYERb_VBlEbMwlQwwnAC2WF-Sw8AqeiOqN1b6ltsPC8JDNIre2zqDFsGZwjmTdL6eGiWZgaBCDjqCnBc=s656)

*Standard contrast*

> 图像说明：Email app in standard contrast.

![Email app in medium contrast.](https://lh3.googleusercontent.com/dBXiWhZ9xAybw7fOE6c-3fidxQg8fs3KuAd5j1TVWd6MhakhrpBEZbPPPhIkBPe48MqCYXL6HDqSqofhlENy28-luK-eSTJRC_ZfElVYArWd=s656)

*Medium contrast*

> 图像说明：Email app in medium contrast.

![Email app in high contrast.](https://lh3.googleusercontent.com/cpl66SlXbjxKM1aJ77zHNF_lsK606UEwDEyGP6l6L2yW5OIaw5RdaDDK4ItNoTvbUBhhKpUDq8VFJ5YhPAbNoeCzMEGY6cssAjRg8TEjurU=s656)

*High contrast*

> 图像说明：Email app in high contrast.

August 2024

### More colorful text and icons

The following color roles are updated in light theme to be more colorful while still having accessible color contrast:

- On primary container
- On secondary container
- On tertiary container
- On error container

Affected components:

- Badges
- Buttons
  - Buttons
  - Extended FAB
  - FAB
  - Icon buttons
  - Segmented buttons
- Chips
- Lists
- Menus
- Navigation bar
- Navigation drawer
- Navigation rail
- Switches
- Toolbars

![Comparison of the color before and after the update, with FAB and button examples.](https://lh3.googleusercontent.com/gMUYQrNzkAwg4pI18IgEb-CBIjHrzN28vOm6Hzd4HhmASfxEpUM4jDwuA5ZDZc_EOVg-Dq44O3l2lIce0PVC953Tpzh2YcGOyNFalxEhSyyjcw=s1352)

*Colors used for text and icons now appear more colorful*

> 图像说明：Comparison of the color before and after the update, with FAB and button examples.

Oct 2023

### Reorganized guidelines

Same color system, explained in a new way. Updated sections include:

- [How the system works](/m3/pages/color/how-the-system-works)
- [Advanced customizations](/m3/pages/advanced/overview)
- [Color resources](/m3/pages/color-resources)

![Diagram illustrating guidelines being reorganized](https://lh3.googleusercontent.com/URTn9nnaQAIoZ_RxKMQeNT-uRFO-O8VPWfV2AnIIdojHxF1rwFW99pgjd8I2uCa21XeHkCJx48teUTJN1FaG0woXQfBKtJbd9vdiaKbzNhY=s1352)

*The guidelines have been reorganized and updated*

> 图像说明：Diagram illustrating guidelines being reorganized

Feb 2023

### Tone-based surface colors

[Tone-based surface color roles](https://material.io/blog/tone-based-surface-color-m3) have replaced the previous approach of surfaces at +1 to +5 elevation.  The new color roles are not tied to elevation and offer more flexibility and support for color features, such as user-controlled contrast.

![Simplified tablet UI showcasing the application of surface roles, shown in light theme](https://lh3.googleusercontent.com/dbjx2YRrk_hh1VdxcjT0RXBH9F9L2WgnxEL1YlGJ_X4D4pm0_OKST9oAkmffxVc6xdCvLbu91SA64lH00K0AadKtbN_eeK4ZpcRrrgFTWeSS=s1352)

*New tone-based surface colors offer more flexibility and support*

> 图像说明：Simplified tablet UI showcasing the application of surface roles, shown in light theme

Technical changes were made to align the color system with Android SysUI:

- Updated the default light theme surface from tone 99 to tone 98
- Updated the chroma for the neutral palette, increasing it from 4 to 6
- Slightly darkened surface roles in dark theme

![Before and after swatch of the default light theme surface, showcasing the difference in chroma and tone](https://lh3.googleusercontent.com/6edigp9zGtvf0e4wqPybt-XsxtZ43M38T9lTvEw5K4gHhTM8k9M-nJ8P3UmvffE787eqA5du8KHbRnXCrkDIbS8WG8BFF0CM7JmcJxcK0Dv7CQ=s1352)

*Changes in tone and chroma in the default light theme surface*

> 图像说明：Before and after swatch of the default light theme surface, showcasing the difference in chroma and tone

Feb 2023

### Additional accent colors

Additional accent colors in the scheme provide more flexibility and choice for color application. In particular, a new set of fixed colors for the **primary**, **secondary**, and **tertiary** accent groups provide colors which stay the same across light and dark themes.

![Fab and star icon show in fixed and fixed dim roles, in both light and dark theme](https://lh3.googleusercontent.com/YQ367QGI5ewMMZmn0NWwP5D2rdkf7Na43Os561cwyh6EWXynz2kIQ70gRk-ha0OHmualYRzQo0JNayN6oQVQQPB6lDRDtiL9P50sP7E4l0zzSg=s1352)

*Additional accent colors provide more choice for color application*

> 图像说明：Fab and star icon show in fixed and fixed dim roles, in both light and dark theme

## How the system works

<!-- canonical tab URL: https://m3.material.io/styles/color/system/how-the-system-works -->

## It's like paint-by-number

Imagine your product screen as a paint-by-number canvas:

- Each element on the screen has a number
- Each number is assigned a color

![UI in "x-ray" view where each element has a number instead of a color](https://lh3.googleusercontent.com/HQsiYPYeDR0TXYHdJhUU9JdJl7F1DzTPyCV0vsihMCN9Mwx-X69NwmVRDMHv3l8zZkdUJWNMheayTp4bjwCWiRL8AYTLmA1jHZUB_Qc0GJCp=s1352)

*Each part of a UI is assigned a "number," and each "number" is assigned a color*

> 图像说明：UI in "x-ray" view where each element has a number instead of a color

You can hand-pick a color for every "number" to create a static color scheme.

![Green icon button in the UI, assigned a hand-picked color using a color picker](https://lh3.googleusercontent.com/jtkirLIV_u_5UU8jNqcFNvBYNaUP8ISPZQav4S7aLTBOLIYNWdgXRnluS0l6a0zfmWSrCPJZ0WyND-0s3Oow06pYYkCWkBJzRG_QyEqdACZ1=s1352)

*Static colors are hand-picked, like this green icon button*

> 图像说明：Green icon button in the UI, assigned a hand-picked color using a color picker

But now, you can also use Material's dynamic color system to automatically generate an entire palette of accessible colors for each "number" from a single source.

This source can be a user's wallpaper, or in-app content like imagery. If the source changes, the product colors update to match.

![Image showcasing how a source color is automatically applied to each "number"](https://lh3.googleusercontent.com/5d_Xzzzh6lyn8lACod_U6cGZ0daHnDrDxws1-LWuZhqsPZCSXR2__cYO87fmnu55F85-qw8JKwc9WfSR42rHq8n7ZKq-pjyR7I_r1BnocA8=s1352)

*Colors are generated dynamically from a user's wallpaper or in-app content*

> 图像说明：Image showcasing how a source color is automatically applied to each "number"

You can customize how dynamic color appears in your product by:

- Setting the color source
- Adding static or harmonized colors
- Changing which "numbers" are assigned to which elements

[Learn about advanced customizations](/m3/pages/advanced/define-new-colors)

![Image showing a color wheel where a light red color is picked, which then populates the UI. In this example, some UI elements have been mapped to different "numbers"](https://lh3.googleusercontent.com/XFH3EKvZEY4EBjjSuTOXXQTkhbjvrOkkZk-ZviPMy-ccE8IvFsdOxzjJ1Ghn0P45h30EEsmeW_LBrWFl2eiIbU0g7DfUfnhmv9YFGeDuBoCL=s1352)

*The color source can be changed, automatically changing the color scheme. The UI elements can have other "numbers" assigned to them.*

> 图像说明：Image showing a color wheel where a light red color is picked, which then populates the UI. In this example, some UI elements have been mapped to different "numbers"

## Essential terms

### Color role

Like the "numbers" on a paint-by-number canvas, color roles are assigned to specific UI elements. They have semantic names like **primary**, **on primary**, and **primary container,** and matching color tokens. [See all color roles](/m3/pages/color-roles)

### Dynamic color

Dynamic color takes a single color from a user's wallpaper or in-app content and creates an accessible color scheme assigned to elements in the UI. If the user's wallpaper or the in-app content changes, the colors in the UI will change to match.

### Static color

UI colors that don't change based on the user's wallpaper or in-app content. Static colors can be hand-picked or generated in design tools like the Material Theme Builder. Once assigned to their respective color roles and UX elements, the colors remain constant.

#### **Baseline static color**

The default static color scheme for Material products. [See the baseline color scheme](/m3/pages/static/)

![Diagram illustrating the steps from source color to key colors to tonal palettes to color roles to the UI](https://lh3.googleusercontent.com/ibP7DHtPqoyDSVmI_x66E7_hKYrh_fNyW0uPK85kJouXLR34y9tUXKILJxcbn5EohBKWYOVthhrFVwZg5sO6outYHDavE-pTncpxNSg0wdH2=s2048)

*The dynamic color process is automatic. A single source color is used to generate five key colors, which are used to make tonal palettes. Tones from the palettes are then assigned to color roles, which are in turn assigned to elements of the UI.*

> 图像说明：Diagram illustrating the steps from source color to key colors to tonal palettes to color roles to the UI

[▶ 观看视频：The system generates dynamic color schemes using colors from images like wallpapers and in-app content](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgm3sandbox%2Fimages%2Flinbo537-MAT020.03-v3.mp4?alt=media)

> 图像说明：How dynamic color schemes are created.

## How dynamic color generates color schemes

### 1. It starts with a source color

There are three ways to get a source color.

#### **A. Generate it from a wallpaper**

User-generated color is sourced from a user's personal wallpaper. The wallpaper is digitally analyzed through a process called quantization, and a single color is selected as the source color.

![Red source color is extracted from a wallpaper](https://lh3.googleusercontent.com/ALKEu561c4-gFWQoM9_dPuMM3pzeizLTO2d4ZslLMhslXcOx5yybqcHrgYHZuAWCQHLPOgA0WicIMg-QL222pWKn7VktvLvvVzr8Ev-ecrFg=s1004)

*Source color from a user's wallpaper*

> 图像说明：Red source color is extracted from a wallpaper

#### **B. Generate it from in-app content**

Content-based color is sources from in-app content, like an album thumbnail image, logo, or video preview.

Like user-generated color, the image is digitally analyzed through quantization, and a single color selected as the source color.

![Blue source color is extracted from an podcast cover](https://lh3.googleusercontent.com/a3_49wT0tINDoUistRfvXVpTxA2PfRZRWwoGFHrJfX6GR4TpQoeUDYr4HZvBu0Fh9rmG1GcmJ3DmxbEMqd5aftxSGN5dqRi_izFKVPzrpLE=s1004)

*Source color from in-app-content*

> 图像说明：Blue source color is extracted from an podcast cover

#### **C. Pick it by hand**

A hand-picked source color is deliberately selected by a designer.

**Did you know?**The baseline static color scheme uses a hand-picked source color.

![Green source color selected from a color picker](https://lh3.googleusercontent.com/-3pxqMqzONMQu6rVWTOoMf4vcALZr8o44b30XLQBHcNHDS0mQZLTazoh9H5_oNBDC-qA0HI4UewyJYfYNAnJ6JAKeOsJDU_mGNMnpEV_rafL=s1004)

*Source color hand-picked by a designer*

> 图像说明：Green source color selected from a color picker

### 2. Feed the source color into an algorithm

Dynamic color is powered by the [Material Color Utilities](https://github.com/material-foundation/material-color-utilities) (MCU), a set of color libraries containing algorithms and utilities that develop color themes and schemes in your app.

There are many color algorithms, but the most common ones are:

- **User-generated color algorithm**Uses personal wallpaper to identify source color. Maps colors of specific tones (lighter or darker) into the scheme according to a combination of system design choices and user preferences.
- **Content-based color algorithm**
  Uses image for source color. Tones are adjusted to match the appearance of the source image, while maintaining accessible contrast.
- **Custom colors**
  Colors closely match the chosen input colors, such as those representing brand or semantic meaning.

![Color palette made by the user-generated algorithm](https://lh3.googleusercontent.com/VWhzREO5HXBna9606F1NzY1-95y1mhTrz-czwv9C9a_47HX9NySHpq-H43ME16KUnhzG-5nW8A5mgZgxYGIupJJEhXi_pqlF82MReviIey8=s656)

*1. When run through the user-generated color algorithm, the source color is turned into a full color scheme*

> 图像说明：Color palette made by the user-generated algorithm

![Color palette made by the content-based algorithm](https://lh3.googleusercontent.com/IBgxChiZ_oUgoVET5Ti1JBlb0b6GWW034xKHxcPLTyZEy9jQ-oR9RagTHBflYu4nwvVF49JhjRXI07lqjsmDTxkZeRaL37KTMhDHx6xd0WA=s656)

*2. When run through content-based color algorithm, the same source color creates a slightly different color scheme. Some tones are adjusted to better match the appearance of the source image.*

> 图像说明：Color palette made by the content-based algorithm

![Color palette made by the custom color algorithm](https://lh3.googleusercontent.com/gm7MPR_ddNdX5O87SxD5OtkIKiDep6SIzvpe6UfdOb80nMDlnHkF9G76PK22XhnD2ItjocC1mtlZ4a3aqYn9OobPEtOpwpIxocJNdCc5O_zw=s656)

*3. Custom colors, such as brand colors, can individually run through the algorithm to create a custom scheme that matches the brand*

> 图像说明：Color palette made by the custom color algorithm

### 3. The algorithm generates key colors

Material's color algorithms manipulate the source color's hue and chroma to generate **five complimentary key colors**.

1. Primary
2. Secondary
3. Tertiary
4. Neutral
5. Neutral variant

![Diagram of a source color generating five key colors: primary, secondary, tertiary, neutral and neutral variant](https://lh3.googleusercontent.com/2Po_cGhvsoWpQ2KDxQtxVrJ9mDofjxy-7UuuTm7Az2OBi9ezqR-YgAu1FJo_eGRlrZ6_1fIZQ1q0nwgSA2d7BvGBy0zgaEm7fvP10EmUz5U=s1352)

*A source color generates five key colors*

> 图像说明：Diagram of a source color generating five key colors: primary, secondary, tertiary, neutral and neutral variant

### 4. The algorithm creates tonal palettes

The system then manipulates tone and chroma values to create a **tonal palette** for each key color. Colors in these palettes are given a number from 0 to 100 in increments of 10, as well as 95, 98, and 99. Some palettes include more values.

![Primary, secondary, tertiary, neutral and neutral variant tonal palettes, consisting of 13 tonal steps](https://lh3.googleusercontent.com/s98A3kpD0koamx5-sXJDNChMttQys58-JXXnt1CfEDf_T-ihoIO9lv70kcCEfVzUypFCkauO-OQXTCS_MiuRh3O95knRD3NupOEyd_gEWwtb=s2048)

*The smaller the tonal value, the darker the color*

> 图像说明：Primary, secondary, tertiary, neutral and neutral variant tonal palettes, consisting of 13 tonal steps

### 5. The algorithm assigns tones to color roles

The algorithm uses accessible color relationships to **assign specific tones to the 26****color roles** in both light and dark theme.

For example, the algorithm assigns the color tone primary40 to the **p****rimary** role and the tone primary100 to the **o****n primary** role.

[See all color roles](/m3/pages/color-roles)

![Diagram mapping color tones to roles](https://lh3.googleusercontent.com/UCO2M1mj4Wxz2Ry7IJavYzMED79IK-sSaNL3KGgr_AIMSX8MUZoJayH3joHCbCtgAgHfbU5al342s2DBci8zXLuy0dZhiVs7s33A5I15cQAV=s1352)

*Tones from the tonal palette are assigned to different roles*

> 图像说明：Diagram mapping color tones to roles

![Diagram of tonal palettes mapped to all color roles across light and dark themes](https://lh3.googleusercontent.com/mOXZqrJ3QNT-8iz7C2Jg1FIYgEwgiGKtvKvPzZP_DLfxknbwvLQH-A1g0yXbplfpf9KXyU9NLLwDhMmbEZC3DEQywoXTEHhAjjY1n6IMCSk=s2048)

*Colors from the five tonal palettes are assigned to color roles. For example, primary roles are picked from the primary tonal palette, while surface roles are picked from the neutral tonal palette.*

> 图像说明：Diagram of tonal palettes mapped to all color roles across light and dark themes

Dark theme colors are also automatically assigned so that apps receive both light and dark themes through a single set of color roles.

![Diagram of dark theme colors](https://lh3.googleusercontent.com/P6JFEafkqmi5Qea1kEfV8o4qNwQge2tzcgtsTVOnxaqpeHDmXKfUFqJiw5ZGrxC8u0sXFwWX35TSLwb--bj-lNKoy5Zk_A69Xxm-ZqFLVHrU=s1352)

*The same color roles are used in light and dark themes*

> 图像说明：Diagram of dark theme colors

### 6. The new colors are applied to the UI

The 26 standard color roles are already assigned to elements of the UI. When a new source color is picked, the UI dynamically changes color.

![Diagram of all the color roles with an example of how it would look applied to a UI](https://lh3.googleusercontent.com/6XCMSgkZ574teqCdHu4v3W3Tn8b7YBQ_3QwUZbOh4jGdol2Uh073tHOE_wf0L0UMEOBmIqhIHV1-GL4QNernCxYuoTST8az9swAAb744g0XD=s2048)

*Color roles assigned to the UI*

> 图像说明：Diagram of all the color roles with an example of how it would look applied to a UI

## Color roles support three levels of contrast

In addition to light and dark theme, color roles also support three levels of contrast. This helps people select the contrast setting that best suits their vision needs:

- Standard (default)
- Medium
- High

The standard contrast emphasizes visual hierarchy using high and low contrast elements. People with vision disabilities may choose medium or high contrast options for better support.

![Email app in standard contrast.](https://lh3.googleusercontent.com/7fxRa7Mix-5_820gGaAYb9W_YZqmnK3mLk9ZoIraBWXXXqZX_s-W3ixHHvMlD9SaM45KQy_S_luf_lsnOc9WETMUY4z5zJ6NmAGCO2uEqAsU-w=s656)

*Standard contrast The baseline color scheme already uses mixed levels of contrast to reduce cognitive load*

> 图像说明：Email app in standard contrast.

![Email app in medium contrast.](https://lh3.googleusercontent.com/2Ru_xmu_vW1n2tPlgcAn8FqKnJOhjQ3IE-ockOrYDh_u5brJ9koS_Vy5V0bgBr1JVAEk68SzWMIjHGTeVciz-EyovWqg2arvtOWmVEdTvxkZ=s656)

*Medium contrast Provides a minimum contrast ratio of 3:1 for those who need more contrast, but may experience visual discomfort with higher contrasts from effects like halation.*

> 图像说明：Email app in medium contrast.

![Email app in high contrast.](https://lh3.googleusercontent.com/A6qBA8LRm-jc_p1_GYAc3rpzYGXWtlDCeto2C3wkRnOIxLOatmQyPWw44KUMHkt0Zf16B1XPwwv-BqRhekpmjdC9pY4jXu1iaI_jRKUam-WB=s656)

*High contrast Further emphasizes essential elements with a 7:1 contrast ratio to reduce visual distractions and enable users to focus. For example, high contrast is applied to the content in a card but not the card container.*

> 图像说明：Email app in high contrast.

The contrast settings are automatically applied to both light and dark themes.

![The same mail app at three contrast levels, all in light theme.](https://lh3.googleusercontent.com/zLUnUXvklEVJrLmHD9J0NzXaoCR2DdUlQpemd3nxkOcMABp0C4lgfuF9wpKBX7WhEt1OYXW0U81B4_UBTdVg1w_Y0g6N1XnTYvQjx9u9Vkxf=s1004)

*Light theme*

> 图像说明：The same mail app at three contrast levels, all in light theme.

![The same mail app at three contrast levels, all in dark theme.](https://lh3.googleusercontent.com/NcwGubIScnv6Kb9DrvP52lWgUF0DkWkHdBfcHh8d_3j1_afZXap9ehLquqYs6iaMO_zsq0QOMiaYt8Rhu42o8_3AaPtnAbx1XwLmH5eEfdOQ=s1004)

*Dark theme*

> 图像说明：The same mail app at three contrast levels, all in dark theme.

Custom components can support contrast levels by using Material's appropriate color roles. For example, use **primary container** and **on primary container**.

Use design tokens to apply color roles to custom components.

![Custom volume slider component using Primary Container and On Primary Container roles, whose colors change automatically at standard contrast.](https://lh3.googleusercontent.com/52m_hFercPMiBn8AyLdD4hianrBpPGAfaPGZFyd4cqIHdgkIYrd6Jr0hOvN57r_55cVV-WuHTr5BNZHYt1iRljJBl6JxpMtWGNnueI74VCCu=s1352)

*A custom volume slider can use p rimary container and on primary container color roles to support contrast levels*

> 图像说明：Custom volume slider component using Primary Container and On Primary Container roles, whose colors change automatically at standard contrast.

![Custom volume slider component using Primary Container and On Primary Container roles, whose colors change automatically at standard contrast.](https://lh3.googleusercontent.com/8hGsc48E9Sk47tiJ5TlvbHmC_mndx1ewOCjnhZ50qg1RqSf5fIgo7OOEX_WMdQGgwa9FewvobR6HY0f3bfwbqsyrRgLswuKkzFbc2x7wcy0O=s1352)

*At medium and other contrast levels, those color roles apply the necessary new color values*

> 图像说明：Custom volume slider component using Primary Container and On Primary Container roles, whose colors change automatically at standard contrast.

## Pairing accessible tones

The system manipulates hue, chroma, and tone (HCT) values to **create a tonal palette for each color** with tones ranging from 0 to 100.

Color has physical limitations—whether it's actual physics, our own biological visual limitations, or the limitations of on-screen color rendering. For example, some hues cannot exist with certain chroma or tones. Color limitations are the reason colors such as bright light blue or bright light red are not quite possible. This is why the chroma value may increase or decrease for some tones in a tonal palette.

![13 tones derived from a key color.](https://lh3.googleusercontent.com/BheUeZxZeGwCljEioqChbWWZkQxz8QcDmam2jRysCLoNpQ6wxM8P8qoY2VT2UbUsRTvcr8l0NTbn2HZijr3Qr_toE6_yAx8oehbMmZaUnUVu=s2048)

*Tonal values range from 0 (black) to 100 (white). The smaller the tonal value, the darker the color.*

> 图像说明：13 tones derived from a key color.

Material's color algorithms use these palettes to find and **pair contrasting tones,**creating accessible color combinations.

Because tone can describe the lightness or darkness of a color, it's used to define accessible color relationships. Those relationships are built into Material's color algorithms.

For example, the algorithms assign a dark tone to a button's container color and a light tone to its label color, ensuring that the colors have a 3:1 contrast.

![Colors of tones 50 and 98 used for button fill color and background fill color, which create a contrast greater than 3:1 between a button and its background.](https://lh3.googleusercontent.com/qJFIMYh8igAMsS7_wdFR75B4qnXTOW-sFL32nCR6nJmdA_UkoZCNuEyNqGj5hCpWPRdCJF6DrTj5Fu-NB21Gw_icntHzkqUgs7_3zCBYK7fCig=s1352)

*Using tones 50 and 98 for a button and its label creates an accessible 3:1 contrast*

> 图像说明：Colors of tones 50 and 98 used for button fill color and background fill color, which create a contrast greater than 3:1 between a button and its background.

For even more contrast, the algorithms assign tones even farther apart, achieving a 7:1 contrast.

This is the concept powering **user-controlled contrast** features.

![Colors of tones 30 and 98 used for button fill color and background fill color, which create a contrast greater than 7:1 between a button and its background.](https://lh3.googleusercontent.com/7T8NHm6L88tlTPSgCZdukm6Z1g68VSMPG9nnZ8JwUUcSyOO0JTCfY2LvykfM2SOFNlBa0YhQGPvYXlB-6kjgQKFzVWhX9Vwg6StvfogRj1bo=s1352)

*Using colors of tones 30 and 98 for a button and its label create a 7:1 contrast*

> 图像说明：Colors of tones 30 and 98 used for button fill color and background fill color, which create a contrast greater than 7:1 between a button and its background.

## Defining colors with hue, chroma, and tone (HCT)

**The system uses a color space called HCT**, which defines all colors using three dimensions: hue, chroma, and tone.

Changing HCT values lets you manipulate colors in flexible but predictable ways. Unlike other color spaces (like HSL or RGB), HCT allows the manipulation of a color's hue and chroma without affecting its tone. Watch to learn more:

[▶ 观看视频：Hue, chroma, and tone are the three color dimensions used to create accessible color schemes](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Four-fake-design-system%2Fimages%2Flfmpm0pq-MAT020.02-v3.mp4?alt=media)

> 图像说明：Animated video explaining the three color dimensions (hue, chroma, and tone) and how they relate to accessible color schemes.

### Hue

Hue is the perception of a color as red, orange, yellow, green, blue, violet, and so on. Hue is quantified by a number ranging from 0-360 and is a circular spectrum (values 0 and 360 are the same hue).

![The hue spectrum looks like a rainbow circle.](https://lh3.googleusercontent.com/Q6NU1KuKkJtxK-4tgiMwp4nyfKojmaMJ43IbDjEi0f4dv2bUo0qjVUqmkM0MoYYixvFe-DNKhf_oK1f6UOMY5cYzw1KouiPITb-ixOoJ19o=s1352)

*360 degree hue spectrum*

> 图像说明：The hue spectrum looks like a rainbow circle.

### Chroma

Chroma is how colorful or neutral (grey, black or white) a color appears. Chroma is quantified by a number ranging from 0 (completely grey, black or white) to infinity (most vibrant), though Chroma values in HCT top out at roughly 120.

Because of biological and screen rendering limitations, different hues and different tones will have different maximal chroma values.

![Diagram showing chroma range from 120 (maximum intensity) to 0 (pure grey). A second diagram shows how pure black and pure white also correspond to 0 chroma](https://lh3.googleusercontent.com/dBLGdCjlmffWmQmcmdN2R-PQeARa5pdTmlhRF_mze3OTKsjJo-a_a4L4oB8hwKLdQV7sk2JaanqhS5EEq5vq5y4xHMrkadpOw_ymUyLGKyI=s1352)

*The higher the color purity, the higher the chroma Note how lightening and darkening a hue also affects its chroma value*

> 图像说明：Diagram showing chroma range from 120 (maximum intensity) to 0 (pure grey). A second diagram shows how pure black and pure white also correspond to 0 chroma

### Tone

Tone is how light or dark a color appears. Tone is sometimes also referred to as luminance. Tone is quantified by a number ranging from 0 (pure black, no luminance) to 100 (pure white, complete luminance).

Tone is crucial for visual accessibility because it determines contrast. Colors with a greater difference in tone create higher contrast, while those with a smaller difference create lower contrast.

![Gradient showing the range of tones from 1 (black) to 100 (white)](https://lh3.googleusercontent.com/aZqbHm3QeXNPvdbU36mY0I8KhUXAWMBidk_XjLlk0QCTDBIkucrIn_vVSB2P3iaafLvySYn1GBzmc1NVd0hKqt6jsba4lJ2t2G4o3bjtsyceJw=s1352)

*The 100 tone is always 100% white, the lightest tone in the range; the 0 tone is 100% black, the darkest tone in the range*

> 图像说明：Gradient showing the range of tones from 1 (black) to 100 (white)

### HCT isn't interchangeable with other color spaces

Values from models like hue, saturation, and lightness (HSL) won't perfectly map to Material's hue, chroma, and tone (HCT). Don’t conflate color spaces when inspecting or adjusting colors.

For example, colors with the same perceived brightness share the same tone value in HCT, but can have different HSL lightness values.

![3 color dots with the same HCT tone of 78, and varying HSL lightness values of 83, 65, and 77.](https://lh3.googleusercontent.com/jPhjnA_rr0r7tnSOjV7ZOta0UzgoPWwbpjZn6BSKvnfoYgkxVHy68dALbrHtnF0_P-oCS8PZw58cdlyQzVMibau_MgLGPUt4PGDZ4dbsgSF9=s1352)

*HCT tone values remain constant when they have the same perceived brightness, while HSL lightness values can vary*

> 图像说明：3 color dots with the same HCT tone of 78, and varying HSL lightness values of 83, 65, and 77.
