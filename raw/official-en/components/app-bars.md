# App bars

> 来源：https://m3.material.io/components/app-bars ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

_Updated: 2026-07-24T06:22:00.032Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/components/app-bars/overview -->

- Focus on describing the current page and provide 1–2 essential actions
- Displays labels and page navigation controls at the top of the page. (Use a toolbar to display page actions)
- Four variants: Search app bar, small, medium flexible, large flexible
- On scroll, apply a fill color to separate from body content
- Can animate on and off screen with another bar of controls, like a row of chips

![4 configurations of app bars stacked vertically to show differences.](https://lh3.googleusercontent.com/ERboD_qwHKZYSOBl7zDyjU9xmq88oOtL29ouv5MpFY2RSg4sxQTc9WWuCHOn48nRAxvg_sUYjIcG0guOIOhQ4fOuoBO4Dxjk0wl6qhtIwVg=s2048)

*Search app bar Small Medium flexible Large flexible*

> 图像说明：4 configurations of app bars stacked vertically to show differences.

## Availability & resources

**Implementation status**

| Type | Resource | Status | Link |
| --- | --- | --- | --- |
| Android / MDC | Android Views (MDC-Android): Expressive | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/TopAppBar.md) |
| Android / MDC | Android Views (MDC-Android) | Available | [打开](https://github.com/material-components/material-components-android/blob/master/docs/components/TopAppBar.md) |
| LIT_IMPLEMENTATION | Web | Unavailable | — |
| Jetpack Compose | Jetpack Compose: Expressive | Available | [打开](https://developer.android.com/reference/kotlin/androidx/compose/material3/package-summary#AppBarRow(kotlin.Function1,androidx.compose.ui.Modifier,kotlin.Function1)) |
| Jetpack Compose | Jetpack Compose | Available | [打开](https://developer.android.com/develop/ui/compose/components/app-bars?hl=en) |
| LIT_IMPLEMENTATION | Web: Expressive | Unavailable | — |
| Flutter | Flutter | Available | [打开](https://api.flutter.dev/flutter/material/AppBar-class.html) |
| FIGMA | Design Kit (Figma) | Available | [打开](https://www.figma.com/community/file/1035203688168086460) |

## M3 Expressive update

**May 2025**
The new **search app bar** supports icons inside and outside the search bar, and centered text. It opens the [search view](/m3/pages/search/overview) component when selected.
The new **medium flexible** and **large flexible** app bars come with significant improvements, and should replace **medium** and **large** app bars, which are no longer recommended. The **small** app bar is updated with the same flexible improvements. 
[More on M3 Expressive](https://m3.material.io/blog/building-with-m3-expressive)

Variants and naming:

- Renamed component from **top app bar** to **app bar**
- Added **search app bar**
- **Medium** and **large** app bars are no longer recommended
- Added **medium flexible** and **large flexible**app bars with:

  - Reduced overall height
  - Larger title text
  - Subtitle
  - Left- and center-aligned text options
  - Text wrapping
  - More flexible elements for imagery and filled buttons
- Added features to **small**app bar:

  - Subtitle
  - Center-aligned text option
  - More flexible elements for imagery and filled buttons

![4 total app bar configurations.](https://lh3.googleusercontent.com/bbLqGJTxixHvVEzHDIy9AA1lH_ASYuxTgwKDuEkXtF9Nz9qRSiziWRsOaXIaPCQqez8mS1K9A0gj-tYDdgkV7Ho5S22DE3Z-6l4IYPlS_t4=s1352)

*Search app bar Small Medium flexible Large flexible*

> 图像说明：4 total app bar configurations.

## Differences from M2

- Color: New color mappings and compatibility with dynamic color
- On scroll: No drop shadow, instead a color fill creates separation from content
- Typography: Larger default text
- Layout: Smaller default height

![M2 top app bar with elevation to separate it from main content.](https://lh3.googleusercontent.com/cBekWt7xDa8xEu5XXaem1OHo1sbSYkWtpPf8V_6QeBgGzxia-Ba6WoZDfUkaUvywiflh3J89oatLV3Zpqv4DupaDfVyy41vXxkxpDAnEqvaGtw=s1004)

*M2: Elevation and a drop shadow raise the top app bar when content is present underneath*

> 图像说明：M2 top app bar with elevation to separate it from main content.

![M3 app bar with subtle color difference from main content.](https://lh3.googleusercontent.com/_HBnaGMe3cYWghmvGpt2vNXLh8VxBs1p6Y6_CA7GMu4jWJZM5YzpfLJnjsxHMwv-_XgPBP287BIJOBkm6m9m88MjgqxRn1EPScKzdCgQIpk=s1004)

*M3: On scroll, a color fill overlay separates the app bar from the content beneath*

> 图像说明：M3 app bar with subtle color difference from main content.

## Specs

<!-- canonical tab URL: https://m3.material.io/components/app-bars/specs -->

## Variants

![4 variants of app bars.](https://lh3.googleusercontent.com/MgtUMHWDy00vUnks39ztFGEG28QfDRkbQeSEcmqqCBT0K5FWc4uP_-7g3LLkrMJC-g76aUQW1xsZQ9AyyGhpc5G3-_Cs_d-CCP7HTCk6LlVi=s2048)

*Search app bar Small Medium flexible Large flexible*

> 图像说明：4 variants of app bars.

### Baseline variants

The baseline M3 **medium** and **large** app bars are no longer recommended in M3 Expressive, and should be replaced with **medium flexible** and **large flexible** app bars, which are similar visually, but have multi-line support, a shorter height, and can contain a wide variety of elements, like images. [Jump to baseline app bar specs](/m3/pages/app-bars/specs#faec9baf-140f-41dc-8b88-2792e90d9d5d)

![2 baseline app bar variants, medium and large.](https://lh3.googleusercontent.com/4jbnUGWxs16YDyExE7HfAtikzuBERI0C_O6PT00TGtEezDt5SyYIv-V3mUOU_fOoUYk9hJ4uowBcG1c5bR86ChJqq1RQIhbX8Yp4YTMNnBP7CA=s2048)

*Baseline variants Medium Large*

> 图像说明：2 baseline app bar variants, medium and large.

| Variant | M3 | M3 Expressive |
| --- | --- | --- |
| Search app bar | -- | Available |
| Small | Available | Available |
| Center-aligned | Available | Merged into small . Use centered-text configuration. |
| Medium (baseline) | Available | Not recommended. Use medium flexible |
| Medium flexible | -- | Available |
| Large (baseline) | Available | Not recommended. Use large flexible |
| Large flexible | -- | Available |

## Configurations

### Text alignment

![4 variants of app bars with different left and center aligned text headlines.](https://lh3.googleusercontent.com/BOvvsqx3bdHcU0IHwgEXTkgiwJuhU9DOQ6kiQLIdTQ8qiU9YfauXCNFb6HxOTs-PbX7r-OTeqQBlOav0aNXzUSe6JfDHP8zw2jDorA65wQo=s2048)

*Text labels, including supporting text, can be aligned to the leading edge or centered*

> 图像说明：4 variants of app bars with different left and center aligned text headlines.

| Category | Configuration | M3 | M3 Expressive |
| --- | --- | --- | --- |
| Text alignment | Leading edge (default) | Available | Available |
| Text alignment | Centered | -- | Available |

## Tokens & specs

Select a token set to view in the table's menu. App bar token sets are organized into a common token set, and size-specific tokens. [Learn about design tokens](/m3/pages/design-tokens/overview)

_Interactive component token table (App bar - Common, App bar - Size - Small, App bar - Size - Medium Flexible, App bar - Size - Large Flexible) archived as `raw/source/dsdb/TOKEN_TABLE.3ec622835c7987b5.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

### Search component tokens & specs

The default search component tokens are used in the search app bar.

_Interactive component token table (component tokens) archived as `raw/source/dsdb/TOKEN_TABLE.07341534518f78d0.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

## Anatomy

![5 elements of the component.](https://lh3.googleusercontent.com/UCS56fBRH7I7KiKUuK_vBKPDUCV85-8G25OIOM9PxyVN3dgUEozWDPgj2liGjw8OI7X5PTD6n2Icr1V7sZOS-nxTjMPTIth4wlj9KfX7kUth=s2048)

*Container Leading button Trailing elements Headline Subtitle*

> 图像说明：5 elements of the component.

App bars can be customized to include:

- An image or logo
- A subtitle
- A filled icon button

Avoid customizing the size of the heading and subtitle, or adding too many actions.

![3 app bars: 1 with a newspaper logo, 1 with a subtitle, and 1 with a filled icon button.](https://lh3.googleusercontent.com/Fwsip8AL-32WvFsouymOxtfDAK9nsgZu6JggbrZsEe1uIQ8Tm8E48NLKY4SPX1C687pcmu65V9xyHu3pme-1kwEyl5YsC1OFfJAKZlLlAGmI=s1352)

*The app bar can have different layouts depending on which elements are shown*

> 图像说明：3 app bars: 1 with a newspaper logo, 1 with a subtitle, and 1 with a filled icon button.

### Search

The search app bar can include trailing actions inside and outside the search bar. When the search bar is selected, it should open the search view component.

![5 elements of the search app bar.](https://lh3.googleusercontent.com/OCgIkeJ9Mk6ibxz6tz0uSYOLL4zgYINQJdBhE0uqKG_KivTrv_i-4wbgiz0sNLxmAymZPsvXyPnH2i49hWvgI39jvCv0yra8PF-vnxPR3xFt=s2048)

*Container Leading icon button Hinted search text Trailing icon or avatar Search container*

> 图像说明：5 elements of the search app bar.

![3 layouts of icons in the search app bar.](https://lh3.googleusercontent.com/T7dF8lnMsgF-ctH-bJxhvlTFNYfNCtaKFJ3_kWhNeWOT70jVcz5e2K6dcCMdvyTEMMwCh0VusP7U_cQT5PbY5eBTpwClU8jQPYWIUhRPfLImPA=s2048)

*A leading element and a trailing element outside search A leading element, a trailing element inside search, and a trailing element outside search A leading element and two trailing elements outside search*

> 图像说明：3 layouts of icons in the search app bar.

### Image

An image can be placed in the app bar. In small app bars, this can replace the label text.

![Graphic replacing text headline content.](https://lh3.googleusercontent.com/rM0ncqi1MU1B-iUCqpNvS1r6GIsPwybXwHKtPEB0hAo1k3NMLM3dqUpH_NK-k9vOlihsEFSneMWwVTYCaF5nWJOEPpRUupcrtmDHCB0C3d8a=s2048)

*Images can be added to app bars and can replace label text on small app bars*

> 图像说明：Graphic replacing text headline content.

### Filled trailing icon button

The app bar's trailing icon buttons can be replaced with a single, primary, or tonal filled icon button in default or wide sizes.

![App bars configured with filled trailing icons.](https://lh3.googleusercontent.com/-4xgb9ld5H8Q6HnmK-ld1O5qM0mfNJy_2WtE_WggmW1lbxjvzZp6GwimCbCZ92GiXuzdak-pBH-hlzbZ-oyphKRiho2Myrlsaal8-7UtKjqa=s2048)

*The trailing icons can be configured to be a single filled icon button*

> 图像说明：App bars configured with filled trailing icons.

### Subtitle

![App bars configured with subtitles below their headlines.](https://lh3.googleusercontent.com/v37338PXuQO2QKzvv6eDPG3ATToEprV5f1RbgAP6J85Kkk5uUpqPb3M3U7L3YgKxNTDd_UlhkKMBrpc3PYRL8WgyTS5aax6L2gOQWYwxfsRo=s2048)

*The medium flexible and large flexible app bars hug the text contents, so they are taller when a subtitle is visible Small Small with subtitle Medium flexible Medium flexible with subtitle Large flexible Large flexible with subtitle*

> 图像说明：App bars configured with subtitles below their headlines.

## Color

Color values are implemented through design tokens. For design, this means working with color values that correspond with tokens. For implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview)

All app bars share the same color roles. On scroll, the container changes color to **surface container**.

![4 color roles of the leading edge app bar in light and dark scheme.](https://lh3.googleusercontent.com/xpRALH4p7nwRTCrQbJRWXJjjKyr6SI9Lcz7DShFjgvTK8Zsvl45I69Y-m1OfJcWkp9Cc3cOV4UyCqZzo60kRaRSgGeatz80PbrGnGv1DQpXO=s2048)

*App bar color roles used for light and dark themes: Surface On surface On surface variant On surface On surface variant Surface container (on scroll)*

> 图像说明：4 color roles of the leading edge app bar in light and dark scheme.

![4 color roles of the center-aligned app bar in light and dark scheme.](https://lh3.googleusercontent.com/VsxxC6080HgD_QsQ6TLzafi0UFXVHAU3R4k2NDE144aZQBU9CYNjEOCd7tPTV3ur_gcYzZJO3LezRLYaNLoPcQnYpyuyQyH-C8KLRv1eIC2C=s2048)

*Search app bar color roles used for light and dark themes: Surface On surface variant On surface variant On surface variant Surface container Surface container Surface container highest*

> 图像说明：4 color roles of the center-aligned app bar in light and dark scheme.

### Scroll states

![Color roles for app bars when flat and on scroll.](https://lh3.googleusercontent.com/tRaHBa-YYJoR3wAF4m6Sr9plFPu3juGtThHBYYsKPfs-6nHxwPrhg7vEpJfwSA6hfyjHrl6k4Tzh4Z6WC95kDllNp9Q5nYiRXO_KpYBKsrIqiQ=s2048)

*The app bar changes color when flat or on scroll. The search bar can also change color on scroll. Flat On scroll*

> 图像说明：Color roles for app bars when flat and on scroll.

## Measurements

### Search app bar

![Search app bar size and padding measurements.](https://lh3.googleusercontent.com/GLzA-Bs2FesMv8_iNKDnGK-rmtF4_QBlkamCvjO3g0PR4Ohvu51Whqg_8UDbMF2Be0V0fNt2yy_YIYhbkBa3RaH32GCEcE7CYs7Qk7aJDWg=s2048)

*Search app bar padding and size measurements*

> 图像说明：Search app bar size and padding measurements.

### Small app bar

![Small app bar size and padding measurements.](https://lh3.googleusercontent.com/ZwtGrnk6IwZVeEjENYgXaaBm1o78pMZeWbKEvSKrXMaC4EsY1x5d6AyMOmeP5xBxsEtomfWPfRQeyjo9aj5TUCZfqTZ6DExOrrf4lPD6skGwOQ=s2048)

*Small app bar padding and size measurements*

> 图像说明：Small app bar size and padding measurements.

### Medium flexible app bar

![Medium flexible app bar padding and size measurements.](https://lh3.googleusercontent.com/tO6HUsX_WzDWijRcUovy7YHYqXB9nFkpIdJ1rb9xRF1f53fb5lfigX2U4DhrYnf54WpJxf_VMpqs2fVNtnQwzv1gxreCwgyge4K5p9WC71BK=s2048)

*Medium flexible app bar padding and size measurements*

> 图像说明：Medium flexible app bar padding and size measurements.

### Large flexible app bar

![Large flexible app bar padding and size measurements](https://lh3.googleusercontent.com/LZMvu4Uh6hlTMMN4lXncpG5Pl1yEm5A90QCK9BFFHrKogTsNr1PAWKpJ0su8E4BmXMOdKMzH3jk2BGZJcqrSGZ1AFOK40R6D9QHkBuhtEqgI=s2048)

*Large flexible app bar padding and size measurements*

---

## Baseline app bars

The **medium** and **large** app bars are no longer recommended in M3 Expressive. Use the **medium flexible** and **large flexible** app bars in their place.

![4 elements of medium and large app bars.](https://lh3.googleusercontent.com/spB1ibTSmb0Q0vxy5WCz5hWULWcRYZTwf1gzkHBzBAOOx1kjBmF9_rN3rFooHw8wbZdYdo2piv_rickk6jDEeIefd5ZOWM6Gq7kaaLqNRZib=s2048)

*Medium and large app bars have the same elements: Container Leading button Trailing icons Headline*

> 图像说明：4 elements of medium and large app bars.

### Tokens & specs

Select a token set to view in the table's menu. Baseline app bar token sets are organized into medium, large, and older baseline token sets. [Learn about design tokens](/m3/pages/design-tokens/overview)

_Interactive component token table (App bar - Size - Medium (baseline), App bar - Size - Large (baseline), [Deprecated] Top app bar - Small, [Deprecated] Top app bar - Medium, [Deprecated] Top app bar -  Large, [Deprecated] Top app bar - Small, Center-aligned) archived as `raw/source/dsdb/TOKEN_TABLE.3ec622835c7987b5.json.gz`; normalized reference tables are in [`data/tables/`](../../../data/tables/)._

### Color

Color values are implemented through design tokens. For designers, this means working with color values that correspond with tokens. In implementation, a color value will be a token that references a value. [Learn more about design tokens](/m3/pages/design-tokens/overview)

![4 color roles of the medium top app bar in light and dark scheme.](https://lh3.googleusercontent.com/a4e5waYXECuiUcxK2FX7nimSG7veFWYYiISRWkojPDXodUOqnLT2npaBpJhmc1AUBfOr9G3hcZ4TmUi9jLCRUdP0IqDw5pTdSCFYgc-zXcs=s2048)

*Medium top app bar color roles used for light and dark schemes: Surface On surface On surface On surface variant*

> 图像说明：4 color roles of the medium top app bar in light and dark scheme.

### Measurements

#### Medium app bar

![Diagram of medium app bar padding and size measurements.](https://lh3.googleusercontent.com/iJPK4tOaZD9dNaqh6nZnimQR2kRKofGNS-fhCmjPY4mo8cyDKbIJg5nY8Osnxa7EVzTNNSIkA_3OqGAYWX8FJbOMxCThqTI6CocN1Ltci4sSaA=s2048)

*Medium app bar padding and size measurements*

> 图像说明：Diagram of medium app bar padding and size measurements.

#### Large app bar

![Diagram of large app bar padding and size measurements.](https://lh3.googleusercontent.com/JaHOGKnlXOrSArCuG_UGfPN8Muth2rZ_WwBu0ZlvUPFvU8HdVdkDWZoz1M3pm1GB7vw8o_IUE-So65otchOt2cHBpzKsOJTdm2N5uw2aBc-A=s2048)

*Large app bar padding and size measurements*

> 图像说明：Diagram of large app bar padding and size measurements.

## Guidelines

<!-- canonical tab URL: https://m3.material.io/components/app-bars/guidelines -->

![4 app bars with headlines and action icons.](https://lh3.googleusercontent.com/k1L_iGC34ewyElbWnlqwmw10ATNFJLd_oZ33iOYFtDllYSCMF4GFW2ji8ljn2GCa7N4p_LHDJDqcgBiWxVmOby2vECoK84YFCI9cCydDvLFBOw=s2048)

*App bars show information about the page, key actions, and navigation actions like Back or Menu*

> 图像说明：4 app bars with headlines and action icons.

## Usage

Use an app bar to provide content and actions related to the current page, such as page navigation actions, headlines, images, and 1–2 essential actions.

The information and actions in the app bar should be contextual and specific to a page, but can also include global product controls, such as search or notifications.

![App bar with navigation icon buttons and a 2-line title.](https://lh3.googleusercontent.com/IM3s_3XeTN-LdMKoCjh-mXhfpKaGpkEB17JKXmKgrxcNdl_CGK5H9Oe0yTC8J2xrwcgloG_QqldFcFFikk_Xmuolp2dJZfa1LUZyzXNMo56K=s1352)

*App bars provide content and actions related to the current page*

> 图像说明：App bar with navigation icon buttons and a 2-line title.

App bars should only have one action, two if necessary.

The primary action should alter or exit the entire page, like **Send**, **Save**, or **Edit**.

If the product has many actions, place those in a toolbar. Avoid placing an overflow menu in the app bar when possible.

![App bar with content below.](https://lh3.googleusercontent.com/Un1RR81pJ_2VS1Gc4_2mdnGakwvzfbSiFgldo-yQDBUv6ietdJAZuXdKs_FBJB04zCPLDOMvW5xPCh8DSnN56lrnK8uEjZI1SHonlunssAg=s1352)

*App bars can display one high visibility action to boost its prominence*

> 图像说明：App bar with content below.

To boost visibility of a primary action, change the style of the icon button to filled or tonal, and consider using a wide icon button.

Avoid using multiple filled or tonal buttons.

![App bar with 1 filled button.](https://lh3.googleusercontent.com/3Ult3hFQIy9amKBfQeBiuh3rkkpzsntRr9fo3o8pUh-QCPLx5S9zJbL3SfJZyoeLrbDUkgbkpNHlq0gD2vUt3Drw_fTMBY5CuHCF16MOGNI=s656)

*Use a filled or tonal button for important actions*

> 图像说明：App bar with 1 filled button.

![App bar with 2 filled buttons, side by side.](https://lh3.googleusercontent.com/dCn0r-Sq2rkOAPra_Qaf5IIS4tmgVgfeaw82HKeVoY3W-6gvQIilM9SFeF4fVwPz5qQX9GAAONTu8rEeefaCl3ZTMEeKmT0pOFtk8RD51iCi=s656)

*Don’t put multiple filled or tonal buttons in the app bar*

> 图像说明：App bar with 2 filled buttons, side by side.

The four variants of app bars are:

1. **Search app bar**
   Use on home pages when search is key to the product.
2. **Small**
   Use in dense layouts or when a page is scrolled.
3. **Medium flexible**
   Use to display a larger headline. It can collapse into a small app bar on scroll.
4. **Large flexible**
   Use to emphasize the headline of the page.

![The 4 app bar variants.](https://lh3.googleusercontent.com/ZlWK5adu6jL2UoTFswo19hXT8qaRAJhQZVDUKF3V5C9sItYvs_cTPAo0-pOt-u8nCC3jX5ReQ3_0OLYEFiKVCwbXnLJxUcOtxU5-W6vU0GE=s1352)

*Search app bar Small Medium flexible Large flexible*

> 图像说明：The 4 app bar variants.

### Baseline app bars

There are two baseline app bars that are no longer recommended:

1. **Medium**
   Replace with medium flexible.
2. **Large**
   Replace with large flexible.

![2 baseline app bars.](https://lh3.googleusercontent.com/3wCzTrNfq4JYFN1ketYo4do9hX2gZ-c3SNqH6deaaCPwy-_KuvmiX9os0xtphNfHYunfTKNWwCHhuYKlKmqWUZfxvYVbs12OvGh0TuMNZFnc=s1352)

*Medium Large*

> 图像说明：2 baseline app bars.

## Search app bar

Use a search app bar to provide an emphasized entry-point to open the search view.

![A search bar within an app bar.](https://lh3.googleusercontent.com/nenBgIOydWblz7r-xs1pUaC0Gpvs7Ihjt2b8QMQMqXDGFHivV-FB8hd3pkbMO7BiwWKYdLSEf1uIrUT5nVqqZIi4AxtOKASOLscf8fmP1vFP=s1352)

*Search app bars have a search field instead of heading text*

> 图像说明：A search bar within an app bar.

Search bars should always include the word **Search**. They can use various capitalization styles depending on the product.

1. **Search**
2. Searching a specific area
   Example: **Search inbox**
3. Search [Product] 
   Example: **Search Photos**

![3 examples of search text in an app bar.](https://lh3.googleusercontent.com/EsO1JzEdbRXJzj9fmK_UGTbPJnC9vbcYo3ovwYH_IU-9fPr1s5FHyuEd--kMw1G9SbTnXU0KrBK-7om6lsaTBEk3MeC5p2xRCd8q84BH376QZA=s1352)

*Use proper capitalization depending on what’s being searched*

> 图像说明：3 examples of search text in an app bar.

### Buttons in search app bar

In addition to a trailing avatar, search app bars can have up to two trailing icons on mobile.

Trailing icons can be placed inside or outside the search bar.

![2 icons placed in the search bar.](https://lh3.googleusercontent.com/TWSv8bY8sI4wieIw3C1RQXkv4pKFXsV4QQvaV_v-xoqR3z9tgH7RreRVJKDQ0p0Uwui3VM9Go0KxZMMHs1IYkJlQfihwsYrMTrInYXHM858o=s1352)

*Put the most used actions on the left and least used on the right*

> 图像说明：2 icons placed in the search bar.

The leading element of a search app bar can be used for a product’s logo to brand the app’s overall experience. 
This logo can be purely cosmetic, or can trigger an action like returning to the home screen or refreshing it.

Avoid using a logo to open an expanded navigation rail.

![A search app bar with a logo, search bar, and avatar.](https://lh3.googleusercontent.com/biHEA_-TMIkMxK7cTVZ-XdYYM7AHjdRZWYkP11iLm2UfI5yc6lDRN95MgFHaigULucg9-Wshu5Q3x1nIMdZcADt84dJSvQz90pr59FX9aX1J=s1352)

*The leading element can be a product logo*

> 图像说明：A search app bar with a logo, search bar, and avatar.

Don’t use more than two trailing icon buttons with an avatar. 
If more actions are needed, place them in a toolbar instead.

![3 icons placed in a search app bar.](https://lh3.googleusercontent.com/oPDER9DacI_HasNaSucXA0WP-spuyKMRMEaFh1xqb9zJ506OA8jzlc3yoPQOnLI523imagaAh7-IDYhxSp3Y8SrB-1a4rrcO_1RAjXr5YRb-Dw=s1352)

*Don’t use three icons and an avatar in a search app bar*

> 图像说明：3 icons placed in a search app bar.

### Large screens

The search app bar dynamically adapts to available width. There should be up to four trailing icons on larger screens.

![4 actions placed in a search app bar on a large screen.](https://lh3.googleusercontent.com/1TpoGTkb3YSDRyoBPOT-JlhRiWxB1_Ss9R6yYojuSk0_Daz-Z-P3Zt42Uyf2v7SBP8FdpkE7sBsGKZdNfP6sSVV3bjoUOIhZO7g8_tsi_EiK=s2048)

*Increased horizontal space on larger screens allows for up to four trailing icons.*

> 图像说明：4 actions placed in a search app bar on a large screen.

### Alternate color options

By default, search containers in app bars use the **surface container** color to distinguish it from the app background. If the background is darker, use a lighter container color on the search bar, like **surface bright**.

When choosing alternate colors, make sure the search text and container have at least 3:1 contrast for readability.

![App bar with a light search container color.](https://lh3.googleusercontent.com/s-5bBJavIt8ohwuLE6Qe7-6wId3BgmXilYmOelsOpP_be9TlVo7SDELVec_ak0RAl4q4So_wzeBotrbNnxLmopbUoxfv3MOQcqPLKRYBtnAJ=s1352)

*Search app bars can use different colors, like surface bright , for improved contrast with surrounding elements*

> 图像说明：App bar with a light search container color.

## Anatomy

![Diagram of app bar layout.](https://lh3.googleusercontent.com/3RbSYeQoVpzecgNUcGYfWcORuLrSLCHhFD6xc1kGF-Job0Or9hE06GzgX1lPfPxbmYOHJbsPQTr6hCnajrHZRbTuY_Izw3xOlOojWk6fXj5Z=s2048)

*Container Headline Trailing icons Subtitle Leading button*

> 图像说明：Diagram of app bar layout.

### Container

The app bar container holds all information and actions at the top of a screen, including navigation icons, headlines, and buttons.

Avoid changing the position or shape of the container.

![App bar with square corners.](https://lh3.googleusercontent.com/MPIEfms9hUv7UE4AMT-aRsy0Ufjd7wflBEVAh20ZhPcZbwQ32eeeb8mL9sYkIqRr7rBjZefKh0ujbYT5jUN2938nNXTTv46FBOLUI2noPLcf=s656)

*Use straight corners for app bars*

> 图像说明：App bar with square corners.

![App bar with curved corners.](https://lh3.googleusercontent.com/uumtT7L9U2O3y2CG03tqc238cfmqLbXeZcs0R7mBWSGyX65yUv57Rl36xWowP7SZZHmKD-HteGrqm7tquGivJdQ_tZwkg0V6N9lKEb8cudsh=s656)

*Don’t use curved shapes. This implies that the container can expand upon interaction.*

> 图像说明：App bar with curved corners.

Always use the default height of the app bar, and make it span the full width of the window.

![App bar at default height.](https://lh3.googleusercontent.com/f6x-pC1AuAif2CqaCLLUYryCH1XAzGX1iFUHWh21liRsrS5r-kWoHEVDOWifOOkqjmHe-CT90FXRa0II6Y0E5m38Fj0Fjf2DGY-0i_LmZxUa=s656)

*Default heights were chosen to ensure readability of on-screen elements*

> 图像说明：App bar at default height.

![App bar with reduced height.](https://lh3.googleusercontent.com/tSSaujqkk0tFYqoRAfmXr9sfl2va_ZuY7eMgsL_KbueyXCfC9cNey7g6grBDRnkAm2Yo6bnqkOvRtcYtkHIaHsu_Gh1NV2O5sUeLRMJ5UCk=s656)

*Don't make an app bar shorter than its default height*

> 图像说明：App bar with reduced height.

### Adding logos

Image logos can be used in app bars to bolster brand identity or visual appeal.

The image should be high quality and pertinent, and shouldn’t disrupt the app bar's functionality.

![A logo added to an app bar.](https://lh3.googleusercontent.com/u44L9SYPEb7FPyKRDO6is-864CecSE0vWISBs8VOljmwFtxdo56MuT1F__eBzdsrIAmJdOoO3zVv24md7YrocmqHc8E3DoMiAaFVpUXX51Jmcw=s1352)

*Image logos can replace all text in small app bars, and appear above the text in other app bars*

> 图像说明：A logo added to an app bar.

### Leading button

The leading button should be used for navigating the product.

It typically is one of the following:

- A menu icon, which opens a modal expanded navigation rail
- A back arrow, which returns to the previous screen

![Leading navigation icon aligned on left of app bar](https://lh3.googleusercontent.com/MBX6D1bpgzNhwMNGjTl9N-rEVDdgiE8reWMRoroA7GOgmbuQyDARGmKk6V8n4If0SGumLu_4kAkRIJvvREf3csGNGuJ0FZlLl0-O4kBENi6g=s1352)

*Leading Back button*

> 图像说明：Leading navigation icon aligned on left of app bar

### Headline

The headline can describe:

- The current page
- The current section
- The product

Headline text should be brief enough to easily fit in the app bar.

In medium flexible and large flexible app bars, the headline can wrap to a second line.

Don’t truncate the headline text.

![App bar headline text set in 2 lines.](https://lh3.googleusercontent.com/5sSrPN01mZkFVUvOTrwbgj82sxsIUGRr48yt2PwVI3AKsc_7nxf0QvkAaErXZEhB5mXAGadDJlXRx4rRyOgWNFHEdakCD4oOXn_Oc7H0WWmexg=s656)

*If headline text is long, use a medium flexible or large flexible app bar and wrap the headline to two lines maximum*

> 图像说明：App bar headline text set in 2 lines.

![Small app bar headline text wrapped on 2 lines.](https://lh3.googleusercontent.com/XRXQQ-jTIK6R7gKt9-hu_j54HxD-6qVw9EpZeR58TUOul7SPI0n2Jih3xIe188uZbQh2Ubqk9ZJO3BmAQk8Q_1oAtFxkS6_0bwtbOeX6ytEA=s656)

*Don’t wrap text in a small app bar*

> 图像说明：Small app bar headline text wrapped on 2 lines.

Headlines can be aligned to the leading edge or centered.

The headline’s typography size and style change depending on the app bar variant.

![Search, small, medium and large flexible app bars with headline styles.](https://lh3.googleusercontent.com/SXSMu1u4OfJiBWFipnRAG3fpX_opXWP3ethsGcU38sAF9I0RJv8ljyZI--aFLCxW5bySqDTvchTwaGIBeo35kov8vt5Upqi0wAVXGoXQAOyiRA=s2048)

*Headline typography style for each app bar Search: Body large Small: Title large Medium flexible: Headline medium Large flexible: Display small*

> 图像说明：Search, small, medium and large flexible app bars with headline styles.

### Subtitle

Subtitles can add additional context to a page.

These can be leading-aligned or center-aligned with the headline text.

![Small to large flexible app bars with headline and subtitle styles.](https://lh3.googleusercontent.com/g0aS4eKCCMmC-pKbTkKR_jUosBYC_vaIOuKlOA0cmsLnUzbXPcwDjNf4ytOg0_alqzwjhyq-jxUrl5rYCkTfQZ8i5W0VfjsxyvyGEr5zxgVF=s1352)

*Subtitle typography style for each app bar: Small: Label medium Medium flexible: Label large Large flexible: Title medium*

> 图像说明：Small to large flexible app bars with headline and subtitle styles.

### Trailing icon buttons

Up to two icon buttons can be placed after the headline, aligned to the trailing edge of the app bar. Place most-used actions closest to the leading edge.

Avoid using these buttons to open a menu with more actions. If more actions are needed, place them in a toolbar instead.

If changing the icon button color style to filled or tonal, only use one icon button.

![2 icons placed to right of headline, from most to least used.](https://lh3.googleusercontent.com/qkfq92qBfuZtmieb5AyytWlSXFCRQI4ytl4RzT41aiDJH9xmioTGiZXkf8-JS0lRJLYhoii-WsaQDWkgSLsvCeiK94HHkDI0zrjEVxlutXI=s1352)

*Put the most used actions on the left and least used on the right*

> 图像说明：2 icons placed to right of headline, from most to least used.

Use filled icons when possible for the best visibility. Outlined icons can also be used, particularly for unselected toggle buttons.

![App bar with 2 filled icons, “save” and “download.”](https://lh3.googleusercontent.com/NIhq_jN95YDjeDiljBSw1tqZCzKaTPKULUMaWAtWd5yvd-XZ9V_Nai26UNSqTqYlkT-AHzkNqY2dmrc662i2r3SkjORZNEAftM2P3h6KkBIu=s656)

*Use filled icons for clear, visible actions*

> 图像说明：App bar with 2 filled icons, “save” and “download.”

![App bar with 2 outlined icons, “save” and “download.”](https://lh3.googleusercontent.com/5mACOqnPjQC8tZycEIR3gBKT2Y83trVv7AU4lzoNfFieFBB0btEElf6iY5BGCj-XIQmTnJE8YHrg4lILfZVYhWETLL9EAZ3ueUt7t5zthQSF=s656)

*Outlined icons can be used as needed, or when using toggle buttons*

> 图像说明：App bar with 2 outlined icons, “save” and “download.”

## Adaptive design

Adaptive design allows an interface to respond or change based on context, such as the user, device, and usage. [More on adaptive design](/m3/pages/layout-overview/adaptive-design)

### Resizing

The width of the app bar container responds to the view or device width.

It should always span 100% of the window width.

[▶ 观看视频：The app bar’s container responds to always fill the window width](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlp67nmz-GM3%20-%20Top%20App-Bar%20-%20Responsive%20-%201P%20-%20v01.mp4?alt=media)

> 图像说明：App bar resizing to wider view.

Resizing may cause actions at the trailing edge of the app bar to collapse into an overflow menu at smaller breakpoints.

These actions become visible again at larger sizes.

[▶ 观看视频：Actions at the trailing edge collapse into an overflow menu](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmaco62fo-GM3_Adaptive_AppBar_Guidelines_25_IA_V01.mp4?alt=media)

> 图像说明：Trailing icons in app bar collapse into overflow when screen size shrinks.

The search container of the search app bar should fill 100% of the space between leading and trailing app bar elements until it reaches 312dp. Then, it should only grow further to fill 50% of that space.

[▶ 观看视频：The search field adapts to the amount of space between other elements in the app bar](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlp6cznn-GM3%20-%20App-bar%20-%20Guidelines_31%20-%20IA%20-%20v05.mp4?alt=media)

> 图像说明：Search app bar resizing to wider view.

### Presentation

The app bar automatically supports right-to-left (RTL) languages by aligning the layout of elements to the leading and trailing edges of the container.

This means that in RTL languages, the layout of the app bar is mirrored.

![App bar in RTL with Hebrew text.](https://lh3.googleusercontent.com/GazHx4BSwGNuTHGU6trUFXHaCzJKGRj234QuE4d85--c7cI1NUA4NLGPDrx_5TjV-LlkMdSpxaaazhACbQPM6Asz3No2FfC17RxVujSbHUAA=s1352)

*The app bar’s layout is mirrored for right-to-left (RTL) languages*

> 图像说明：App bar in RTL with Hebrew text.

## Behavior

### Scrolling

App bars should initially be the same color as the background, then fill with a contrasting color on scroll to provide visual separation from the background.

The app bar can remain on a page at all times, or can hide and reappear when scrolling.

[▶ 观看视频：Upon scrolling, an app bar container fills with contrasting color to create a visual separation](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlp6geio-GM3%20-%20App-bar%20-%20Guidelines%2033%20-%20v01.mp4?alt=media)

> 图像说明：Scrolling app bar container fills with contrasting color.

To focus more on body content, consider setting the app bar container to be transparent on scroll. This allows the buttons to float above the content.

Make sure icon buttons have a container fill.

Consider using narrow-width icon buttons for actions, like **Back**, to reduce the amount of space they take up.

[▶ 观看视频：Upon scrolling, an app bar container remains transparent and actions inside become filled icon buttons](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlp6hnuc-GM3%20-%20App-bar%20-%20Guideline%2034%20-%20IA%20-%20v03.mp4?alt=media)

> 图像说明：Medium flexible app bar compresses to transform into transparent small app bar.

Selecting the search bar should open the search view component.

[▶ 观看视频：When selected, a search app bar opens a search view](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlp6jluz-GM3%20-%20App-bar%20-%20Guidelines%2034%20-%20IA%20-%20v01.mp4?alt=media)

> 图像说明：A search app bar opening the search view component when selected.

When scrolled, **medium flexible** and **large flexible** app bars can transform into **small** app bars. They should remain small until the page is scrolled back to the top. Don’t transform app bars into a **search app bar**.

[▶ 观看视频：The app bar can hide when scrolling up and reveal when scrolling down](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlp6o2a1-GM3%20-%20App-bar%20-%20Guidelines%2036%20-%20v01.mp4?alt=media)

> 图像说明：Scrolling top app bar compressing to scroll upwards or downward.

[▶ 观看视频：Medium and large flexible app bars can use the compress effect to transform into small app bars when scrolled](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlp6pkl9-GM3%20-%20App-bar%20-%20Guidelines%2037%20-%20v01.mp4?alt=media)

> 图像说明：Medium app bar compresses to transform into Compact top app bar.

## XR

<!-- canonical tab URL: https://m3.material.io/components/app-bars/xr -->

> Note: star Note: This is a rapidly changing space. Guidelines are primarily intended for designers at this time. Find what’s implemented in code in the design kit .

Extended reality (XR) interfaces have special design requirements, like showing apps in 3D space. Material has an XR-specific app bar with custom specs and guidance. See [XR developer documentation](https://developer.android.com/design/ui/xr/guides/foundations) for more details.

## Types & configurations

There is one app bar orbiter. It closely aligns with the small app bar. It can be configured to be center-aligned or left-aligned.

![Center and left-aligned app bar orbiters.](https://lh3.googleusercontent.com/PYHwyx3K5m9cJiev6I-MKCs6A60Tc5AZcpBzBcqqGQLSQMnOmNCuR1s8uzfsiZI_Yh3_LoLN1rFIo5dUEv89LWBnr3n7Qobo3yHChEb5_MJK_A=s2048)

*Center-aligned app bar Left-aligned app bar*

> 图像说明：Center and left-aligned app bar orbiters.

## Anatomy

![Diagrams of app bar orbiters identifying 4 internal elements.](https://lh3.googleusercontent.com/O1YVMPmvL54Qi15A17QmKNzQhv18CgDcmtGdGFtfK60IHEQNqSPp3BAdAJjZugpdBhS_ZoF3t3xcuyZcTP9McxR1FEaLkkluyBbkYPRVDnLduQ=s2048)

*Container Headline Trailing icons Leading icon*

> 图像说明：Diagrams of app bar orbiters identifying 4 internal elements.

## Color & elevation

XR uses color to communicate the elevation of UI elements and orbiters. With [spatial elevation](https://developer.android.com/design/ui/xr/guides/spatial-ui#spatial-elevation), the app bar displays above the spatial panel on the Z-axis. Elevated app bars can use any of these color options:

![3 versions of app bar elevation color strategy.](https://lh3.googleusercontent.com/7PoV7x7SsxMju6tTGEHlmT5PdcZ8VVSnzTFYcEIZlLBeIUXbp9RB9T0zphIoaYJFyzQfZyOa2AOpYIANWae0FLpDv1_lqMawI9R0TgXvjcA5=s2048)

*Surface container Surface container high Surface container highest*

> 图像说明：3 versions of app bar elevation color strategy.

## Measurements

![Diagrams with measurements and padding for app bar orbiters.](https://lh3.googleusercontent.com/_ROPguXE9EGmEjUSfBAPGksGu_cWhxmyKG7GLSG_qlgGQIpuD8cgrumMEgAPKdaXuxLWFZOqfUEnu6WAqapCHjBPbx1ytlUpSG7_nD0LgA2Z=s2048)

*Measurements and padding for app bar orbiters*

> 图像说明：Diagrams with measurements and padding for app bar orbiters.

## Usage

An app bar can appear in an orbiter for a more immersive experience. Currently, this spatial capability is only available in full space. In home space, use a regular app bar on the same plane as the body content to mimic a 2D experience.

[▶ 观看视频：An app bar’s behavior and placement changes from a 2D to a 3D experience](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmagty4xv-XR_Top-App-Bar_Usage_01_IA_v03.mp4?alt=media)

> 图像说明：Animation showing an app bar changing from 2D to 3D.

## Behavior

### Global context

When placed in global context, the orbiter is centered at the top of the app it controls.

It stays anchored to the app during layout or content changes.

This ensures navigation elements are always easy to find and use.

[▶ 观看视频：Global app bar orbiters should be centered and anchored to the top of the app](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmagu23jp-XR_Top-App-Bar_Behavior_01_IA_v03.mp4?alt=media)

> 图像说明：An app bar orbiter placed in global context.

### Local context

When placed in local context, the orbiter is centered at the top of the spatial panel it controls.

It repositions in response to layout or content changes.

[▶ 观看视频：Local app bar orbiters should be centered and anchored to the top of the panel. However, this is less common, so make sure that it contains actions that only affect its anchored panel.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmagu4hwu-XR_Top-App-Bar_Behavior_02_IA_v03.mp4?alt=media)

> 图像说明：An app bar orbiter placed in local context.

### Additional app bars

In most cases, apps should only have one app bar orbiter, placed in global context.

[▶ 观看视频：Limit the use of multiple app bars to rare cases when additional spatialization improves usability](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmagu3r6g-XR_Top-App-Bar_Behavior_03_IA_v03.mp4?alt=media)

> 图像说明：An app switches between 1 and 2 app bar orbiters.

## Placement

### Offset and inset positioning

![App bar orbiter with offset positioning.](https://lh3.googleusercontent.com/cSISe1mv2StyUPgfd4lREKmY3zrLPjhC6H2I80I4d_dVFZCLG4DqIoFgx2lOTNZA7bLGTuqTS1H7YmF91o0Wa8UJ7gy9K_oQ6z7MWhvxfprC=s1004)

*Include a 20dp margin. This visually separates the app bar orbiter from the spatial panel, and prevents content obstruction.*

> 图像说明：App bar orbiter with offset positioning.

![App bar orbiter with inset positioning.](https://lh3.googleusercontent.com/hcHytOPeMUxG-xy45Il-Tce7ta6JGHsDORML_wvOciJoFrMbQR3zY0sZMLgPOC5A12Q2ggt5rcZu-yJOHTxxFQFh7knIw1qHPVWs1nwF1-wOjQ=s502)

*Don’t overlap the app bar orbiter and spatial panel*

> 图像说明：App bar orbiter with inset positioning.

### Horizontal alignment

![An app bar orbiter placed within the bounds of its spatial panel.](https://lh3.googleusercontent.com/gMXPeTv_lKKwN7sZKy2YgboCGn5Zg8NVJ01IHvsZ0vMxC1743hijab7HSXRk_H8ajadkvVK39Pg3EzOt1_gQIQpZkFD52L2uqn5vwmHKpY5_=s1004)

*Always align the app bar orbiter within the bounds of nearby spatial panels*

> 图像说明：An app bar orbiter placed within the bounds of its spatial panel.

![An app bar orbiter that extends beyond the width of its spatial panel.](https://lh3.googleusercontent.com/rYMnBvD81LHl1qlBdDD7XnTkI_RaBHL1n-RuSTSpxnoUhJItTOPgF88wWhrzBpyTt2T8IbiQJ3h4yvewfFLK2ODMcHaYLSjc_sw3fs-UY8ro=s1004)

*The app bar orbiter shouldn’t exceed the width of adjacent spatial panels*

> 图像说明：An app bar orbiter that extends beyond the width of its spatial panel.

### Spatial panel alignment

By default, app bar orbiters are center-aligned to the spatial panel. Their width and placement can be adjusted to accommodate specific user needs, such as improved ergonomics or right-to-left (RTL) languages.

[▶ 观看视频：App bar orbiters can align to the center, left, or right of the spatial panel](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmaguagfz-XR_Top-App-Bar_Spatial-pane-alignment_01_IA_v03.mp4?alt=media)

> 图像说明：App bar orbiter alignment options in relation to spatial panels: left, center, and right-aligned.

### Width boundaries

An app bar orbiter’s width should adjust to stay in a person’s [field of view](https://developer.android.com/design/ui/xr/guides/spatial-ui#where-place).

This makes crucial navigation elements easy to find.

![An app bar orbiter with a width that fits in a person’s field of view.](https://lh3.googleusercontent.com/rIm6OB1UX3v8hPxnUbVp6lcsXce7dWwRjLpF0YCAkGwiWtgYTRTrv9r1zPk0DezKNvpdP-loYtNPzPYU3xflgJu1Uayt1EtI3gfWG2YC5U8t=s2712)

*Adjust the width of the app bar orbiter to fit in a person’s field of view*

> 图像说明：An app bar orbiter with a width that fits in a person’s field of view.

It’s not recommended to increase the width of an app bar orbiter beyond a person’s natural [field of view](https://developer.android.com/design/ui/xr/guides/spatial-ui#where-place).

This creates a visual imbalance and makes it difficult to find navigation elements.

![An app bar orbiter that exceeds the panel’s width and a person’s field of view.](https://lh3.googleusercontent.com/9SP1WGhm5vpypI5VtUUuEWMryPE9XoDUpnxdAO0IgszrnMc3ghmeOFeamPJqb_Vke13vpfxZroiJKiy8eG0m1z372OZOJD1X8_fq2vwnXjX3=s2704)

*Avoid expanding the app bar orbiter beyond the adjacent panel’s width and a person’s field of view*

> 图像说明：An app bar orbiter that exceeds the panel’s width and a person’s field of view.

### Adaptable width

When placed in a local context, an app bar orbiter can expand to the width of its adjacent spatial panel.

Be sure the orbiter stays in a person’s field of view, and test for usability.

[▶ 观看视频：Use caution before expanding the app bar’s width to match its spatial panel. The orbiter may not fit in a person’s primary field of view.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmagv6fky-XR_Top-App-Bar_Adaptable-width_01_IA_v03.mp4?alt=media)

> 图像说明：2 app bar orbiters with the same width as their adjacent spatial panels.

## Accessibility considerations

[XR accessibility](https://developer.android.com/design/ui/xr/guides/get-started#make-app) guidelines are still evolving. XR app bars should follow applicable Material [app bar accessibility standards](/m3/pages/app-bars/accessibility).

## Accessibility

<!-- canonical tab URL: https://m3.material.io/components/app-bars/accessibility -->

## Use cases

People should be able to do the following using assistive technology:

- Understand what page they’re currently visiting
- Take actions or navigate to a new page destination
- Maintain access to app bar actions when the content is scrolled

## Interaction & style

### Touch

When tapping on an icon button, a touch ripple appears, indicating interaction feedback.

[▶ 观看视频：Touch: Tap](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlosdik1-GM3%20-%20App-bar%20-%20Accessibility%2001%20-%20IA%20-%20v01.mp4?alt=media)

> 图像说明：An animation of the user tapping on an action item and the ripple effect being shown.

### Cursor

When hovered, the hover state provides a visual cue to the user that the element is interactive.

When clicked (in both active and inactive states), a ripple appears to indicate feedback.

[▶ 观看视频：Cursor: Hover, Click](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlosc4c9-GM3%20-%20App-bar%20-%20Accessibility%20-%2002%20-%20IA%20-%20v01.mp4?alt=media)

> 图像说明：A mouse hovering over a button in the app bar, then clicking.

### Keyboard or switch

When navigating to an interactive element, a focus indicator appears to show that action can be taken.

When the element is selected, an action is then performed.

[▶ 观看视频：Interactive elements should have focus rings](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmlosad0z-GM3%20-%20App-bar%20-%20Accessibility%20-%2003%20-%20IA%20-%20v01.mp4?alt=media)

> 图像说明：An example of how to navigate the app bar using a keyboard.

### Initial focus

Focus should initially land on the leading button, since it’s the first interactive element of the app bar.

![The tab button is used to navigate from the first button to the second button in the app bar.](https://lh3.googleusercontent.com/-4bF4hO0-_6f2kthhqnzrUh6KRqViowQeHIk3nxWLVxsSvF8uoyedyBWkh34sUAAT1GS0Myj3HmFnlO8QPimSJY9UROJEGa2xe4ymFXgblw=s656)

*Use Tabs to navigate through interactive items*

> 图像说明：The tab button is used to navigate from the first button to the second button in the app bar.

![The space or enter button activates the second action.](https://lh3.googleusercontent.com/WZ92qnjOxf65MWEBo-py5xF8rKHMV_5GgpasEUP6c6K5QFPP5ChG08Fh_1hkwiF8xgLav-VWgc6bhVWViblgD2qaQZBl95laJqZDa89AiKUO=s656)

*Use Space or Enter to activate actions*

> 图像说明：The space or enter button activates the second action.

## Color

On search app bars, use the default color roles when possible.

- Search container: **surface container**
- Search label: **on surface variant**

On darker backgrounds, search bar containers can use the **surface bright** role to maintain strong visual contrast.

If mapping to other color roles, make sure the text and container have 3:1 contrast to ensure readability.

![A search app bar with default dark text on a light container background.](https://lh3.googleusercontent.com/93lXRZLIzCMvXry7dB5y9WOZ6uqdhICypyLfspapa8tz5Kl8Jeb9gZhxQs8RUPXbp7NVqR0E7PUhk2D6aJZTJPDL654gg3W35hXJzDqu96k=s656)

*Make sure search bars and their labels have at least 3:1 contrast. Use the default colors when possible.*

> 图像说明：A search app bar with default dark text on a light container background.

![A search app bar with custom light text on a light container background.](https://lh3.googleusercontent.com/pTSZzCqy5KbICsPv6wzPwOw3yEi91Q0n1WIgbPDFwiYAyUOG5NrYcOVuRxoQVhrEcF4jxuLv3g0uH4PXliv9Sd792cS2JuCtii--iWtv0NsM=s656)

*Avoid using custom color roles for the search bar container and search label text. If custom roles are necessary, make sure they have contrast of at least 3:1.*

> 图像说明：A search app bar with custom light text on a light container background.

## Keyboard navigation

| Keys | Actions |
| --- | --- |
| Tab | Move focus to the next interactive element |
| Space or Enter | Activate the focused element |

## Labeling elements

The accessibility label for a title should be the same as the content within the title. If needed, add additional context to the accessibility label to ensure users understand what page they’re on or what content is being shown.

Screen readers will read the UI text followed by the component’s role.

![The headline has accessibility role “Title”.](https://lh3.googleusercontent.com/bZtKDYOIhbmbACeAFmWF7Nfaa8wF-CJZXXUJBAitmR9mQS-XvRs_uJd47cv49jk3MB8I7q_-B7nWynCfHLmyh3lhWMGZpTnnTOdLnOWNPnU=s1352)

*An app bar’s accessibility label can incorporate its UI text as well as additional context*

> 图像说明：The headline has accessibility role “Title”.

Label icon buttons according to their [accessibility guidelines](/m3/pages/icon-buttons/accessibility).

![The app bar icon button has the accessibility role “Button”.](https://lh3.googleusercontent.com/KcXSfn52pj7I6DxOMTmaLRIoJf423FSVgvPickG9iRSX4cRJTN8W8aqmQnR6uMSZ9NWKmfF9Iqn0V_IIT7y3wqJb8tKTgXCiGXjSxHWowI-G=s1352)

*An icon button should be clearly labeled on the action it takes, like View on map*

> 图像说明：The app bar icon button has the accessibility role “Button”.
