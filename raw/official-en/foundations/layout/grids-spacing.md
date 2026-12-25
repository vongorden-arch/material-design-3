# Grids & spacing

> 来源：https://m3.material.io/foundations/layout/grids-spacing ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

Grids and spacing organize content and actions for any layout

_Updated: 2026-12-14T16:57:21.448Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/foundations/layout/grids-spacing/overview -->

- Grids create a consistent foundation and adapt across breakpoints (previously window size classes)
- Use spacing to group related information and direct people’s attention to key actions
- Density helps people see and compare more information in data-heavy views

![Mobile and desktop UIs with grid lines.](https://lh3.googleusercontent.com/w9tg_YTxtXdpCn3ppCX2KgohVDa9R5Lmt3ipIFo0vwKU42OQZCk4qfitGcMmGjs9jOf8yDyHFCkDHc7qdimfFcLr-Jf7QbCWVsSSS6B1j7s=s2048)

*Layouts in Material are based on a grid that adapts across all screen sizes*

> 图像说明：Mobile and desktop UIs with grid lines.

## Availability & resources

| Type | Resource | Status |
| --- | --- | --- |
| Design | M3 Design Kit (Figma) | Available |
| Design | Spacing system & tokens | Available |
| Implementation | Jetpack Compose: Rulers | Available |

## What’s new

##### **May 2026**

- How to use grids and rulers to adapt layouts across devices
- Expressive spacing guidelines

![Tablet with content divided into 8 columns. Each pane of content is 4 columns wide.](https://lh3.googleusercontent.com/ImuQ8V5_b6bWmrtiiqeZWauazCr1QTE2EcEzUtGX6SE0Wt6n7SGLv9WHDyBFObIVI8MgzQTKGm7Mp1x5QaNj2iHhm82YHH_NkIW6nyhsDfoQ=s1004)

*As screen size increases, additional columns allow for a richer layout*

> 图像说明：Tablet with content divided into 8 columns. Each pane of content is 4 columns wide.

## Grids

<!-- canonical tab URL: https://m3.material.io/foundations/layout/grids-spacing/grids -->

- Layouts in Material are based on a grid that adapts across all breakpoints (previously window size classes)
- Parts of the layout scaffold like rails and panes are positioned on this grid to create consistent adaptive layouts
- The structure and spacing values used in a grid can add personality to a product’s layout

## How to use grids

### Start with placing grid columns

Grids adapt across breakpoints. As the size increases, column count, width, and spacing change as well.

![A mockup of grid columns, showing compact, medium/expanded, and large/extra-large breakpoints.](https://lh3.googleusercontent.com/XkgBBxdT-YgMdl5yZYZZXCXKlobxlXhUESEcGAVKnQaO31DDCRQZtR3bQvC4-ytK_pMi8S2OUz_2Lv42d2zOTn-bzSTnTvhf5VK8WsZpgdjtgg=s2048)

*The number and size of columns changes based on breakpoints*

> 图像说明：A mockup of grid columns, showing compact, medium/expanded, and large/extra-large breakpoints.

When moving between sizes, column count may increase to show more content or controls.

![A course listing on a compact screen, with 4 columns.](https://lh3.googleusercontent.com/e8Ifb5M6Bu3h8tBBpWeYFYZMbAJu4Yawr55XVFYX0WU6SVkT7JWmrBwRefuSQvDUFpykrKYy9VgIBRjk_LJAY2KZASrlFRmH--OZ_CjglSw=s1004)

*On compact screens, fewer columns are used to create a focused layout*

> 图像说明：A course listing on a compact screen, with 4 columns.

![A course listing on a foldable screen, with 8 columns.](https://lh3.googleusercontent.com/_f3KFD56uUMgwigY3F47XTR8ecWGlL9aWoRjrr2kDfOtZohQo8yPXx1DmgYGpiB2JhxgGBnhYmbHGW1DBmoGlmn0bCUWF-3PJr45huyh0qtO=s1004)

*As screen size increases, for example when a foldable screen is unfolded, additional columns allow for a richer layout*

> 图像说明：A course listing on a foldable screen, with 8 columns.

### Place bars & rails

Populate regions of the layout scaffold that are closest to the edges of the screen’s usable space first. This may include:

- Bars like the navigation bar and rail
- Components like toolbars and app bars

![A compact screen with a toolbar highlighted.](https://lh3.googleusercontent.com/4eDdiYRmjePal0HaLaKsRjoAzuAGFmmeCf3fEayJt2ReY0TRfxwQRvRd_Z24029r3jhMsFFPehK-57cshMt59h7lY9gFBBwg4BSiv2pYNfM=s1004)

*The bar region can contain a toolbar*

> 图像说明：A compact screen with a toolbar highlighted.

![A large screen with a leading navigation rail highlighted.](https://lh3.googleusercontent.com/e3KLiQ9QbeVQFS9qwm1n-nRknk92VaXQbaEKf5batEpqvzq1fkeVUKoOa66Az65yJm4pJv6dV7MX1L-CpP8Ri-lZM6P20CGHKNitG5IKi6Y=s1004)

*The rail region on larger screens usually contains a navigation rail*

> 图像说明：A large screen with a leading navigation rail highlighted.

### Place panes

Next, populate the main region of the screen with panes with content and components, based on available space and structure.

See the [canonical layout examples](/m3/pages/canonical-examples) for ideas on which panes are appropriate for a product.

![Mobile UI with 1 pane. Foldable UI with 2 panes in a supporting pane layout.](https://lh3.googleusercontent.com/YCLOGBABVosMKuFGzYy2ZFimlXcziHYkWB_c4OnGJEbWCE1MgI36Ql_qTTB6yzABrZvXzJk4WVCBs0MRgiKocIyjrh4_6Xb8dDAhPxpBMfE=s1352)

*Primary pane Supporting pane*

> 图像说明：Mobile UI with 1 pane. Foldable UI with 2 panes in a supporting pane layout.

## Rulers & alignment

Rulers are a set of recommended global alignment lines that help create consistent focal points in a product, while keeping content and components consistently aligned.

[How to implement rulers in Compose](https://developer.android.com/reference/kotlin/androidx/compose/ui/layout/Ruler)

![1 compact and 1 desktop UI mapping rulers.](https://lh3.googleusercontent.com/FgWrgFi4HLC7By72I6yHpZySTuenvxBGQMsa8Ap2_3z3X50IYnV8pfJtCHtDcNe_BLwmCcSiguJywShAH628NvVCzoX408uAJ-KmuZYQobwB=s2048)

*Margin Bar or safety region Title Content 1 Content 2 Content 3 Content 4 Bar or safety region Rail*

> 图像说明：1 compact and 1 desktop UI mapping rulers.

### Bar & safety rulers

Bar and safety rulers reserve space for [system UI](https://developer.android.com/training/system-ui) elements like the status bar and gesture navigation.

They ensure actionable content like app bars aren’t covered by system UI.

![2 mobile UIs showing bar and safety rulers at the top and bottom.](https://lh3.googleusercontent.com/1fiZoM4ya5hMAJGlR8ZwAiX8HbdekgtSjTT79ySnWbW6pIlLvowQuWtyqOo05uzYljkHI5o8IuKPAiKciQg5826I1TmNbrkbCaQb_FEIRYo=s1352)

*Bar and safety rulers align to the edges of a screen’s usable space, providing a reference for where system UI like the status bar or gesture navigation appear*

> 图像说明：2 mobile UIs showing bar and safety rulers at the top and bottom.

### Title rulers

The title ruler creates consistency for the screen’s title, aligning the text, icons, and other components in an app bar.

[▶ 观看视频：The title ruler aligns with the title in an app bar](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmxnidymt-Gm3%20-%20Layout%20-%20Grid%20%26%20Spacing%2011%20-%20IA%20-v01.mp4?alt=media)

> 图像说明：1 mobile and 1 desktop UI showing title rulers.

### Content rulers

Use content rulers to align and anchor key content, such as headlines and carousels.

- First content ruler: Emphasizes major blocks like hero images, headlines, or primary components
- Secondary rulers: Determine where supplementary text or actions begin

[▶ 观看视频：Content rulers offer flexible alignment options to help create a consistent layout across a product](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmxnifjnf-Gm3%20-%20Layout%20-%20Grid%20%26%20Spacing%2012%20-%20IA%20-v02.mp4?alt=media)

> 图像说明：1 mobile and 1 desktop UI showing content rulers.

[▶ 观看视频：Realigning primary components or content to a content ruler can create strong hierarchy and visual rhythm across a product](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmp5778zb-GM3%20-Layout%20-%20Grids%20%20-%20Spacing%20-13%20-%20Ruler%20Hero%20-%20IA%20-%20v02.mp4?alt=media)

> 图像说明：Carousel and text resizing to align with content rulers, creating a structured layout.

### Ruler options

Margin rulers come with some wiggle room to determine how tight or loose a product’s content feels on-screen. The standard ruler can be adjusted to the left or right.

Choosing a narrower or wider margin can create or remove negative space, or create expressive moments in a content-forward product.

[▶ 观看视频：Margin rulers can adjust to create more or less negative space](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmp578joa-GM3%20-Layout%20-%20Grids%20%20-%20Spacing%20-14%20-%20Ruler%20Options%20-%20IA%20-%20v02.mp4?alt=media)

> 图像说明：Mobile UI showing a recipe layout where text margins narrow while the hero photo expands.

Rulers can also be used to create more immersive experiences. For example, a photo grid can take the full width of the screen, while components like search use wider margins.

![Mobile UI for a photo app showing a full-width image grid and a search bar with wide margins.](https://lh3.googleusercontent.com/XaIfUtrDMwHNIuSnGpuzkcD01x7UI1QCPD9u-SkrBjj4aJLKZwnzRB-rfbY4Y3prgNPNSnUfAvyowfKbbnz7O1dhGvcrP19ulPnbFSjqAVQ=s1352)

*Rulers allow components and media to use different margin widths*

> 图像说明：Mobile UI for a photo app showing a full-width image grid and a search bar with wide margins.

## Spacing

<!-- canonical tab URL: https://m3.material.io/foundations/layout/grids-spacing/spacing -->

- Spacing helps group content, direct attention, and shape the personality of a product
- A denser layout can feel more serious and focused, while a more spacious layout can feel calm and open
- Material’s spacing system can adapt to breakpoints and density settings. [More on the spacing system](/m3/pages/spacing/overview)

![2 screens: 1 mobile with tight spacing, 1 desktop with wider spacing.](https://lh3.googleusercontent.com/rIJI7TtVIA7664cLSoMblzigvI9D26MW5UKJUehezdHm1q43qG1OkujfSp7EuWxY6GcLsct35NoLVgQAqvmp3L2Q-9UcscfkzsZayaCcJqA=s2048)

*Desktop layouts can use more generous spacing than mobile layouts*

> 图像说明：2 screens: 1 mobile with tight spacing, 1 desktop with wider spacing.

## Spacing to group content

Grouping connects related elements that share context, such as an image and its caption. Use spacing to visually tie elements together and establish boundaries between unrelated items.

![Photo of dumplings with a caption reading “restaurants in the area”.](https://lh3.googleusercontent.com/dvRqnmGuDNZY0PZnfrl0I84SqI2vf8HtUFj0FH2NBfdhV85V9E5PCq8T80Io4ntNkzE0vSjVwWiScoxUnbjWO_43ZqazFNGjtHNNsIk-g8SLKg=s1352)

*Placing a caption under an image creates an implicit group*

> 图像说明：Photo of dumplings with a caption reading “restaurants in the area”.

**Explicit grouping** uses visual boundaries like outlines, dividers, and shadows to group related elements in an enclosed area.

It can also indicate that an item is interactive, such as:

- List items between dividers
- A card displaying an image and its caption

![A contact grouped in an outlined card with a photo and caption.](https://lh3.googleusercontent.com/i7b5TK0Xm87UHLYYLXboDstfIGWyyKJlR53y7kQhjAU57utSoO1k3L3gu4s7vnQ5EPTcMU5Q1V572FFIujBwLkGUpswa0ZNg3WSdfGR0U2XjAQ=s1352)

*Outlines define clear boundaries to explicitly group elements*

> 图像说明：A contact grouped in an outlined card with a photo and caption.

**Implicit grouping** uses close proximity and open space (rather than lines and shadows) to group related items.

For example, the items in a carousel are placed close together, with space around the composition to separate them from other content.

![Carousel of food-related photos.](https://lh3.googleusercontent.com/JDb9ml0VIT5QIKcm9zvJwr1uv3324kVYyLG3VT6b-NMp5in5KzHj7KaycuO95EX8Yo3lfS6ellCvYhdT6lVktpK1MtMZjJCSqgIRVbjNhpA=s1352)

*Close spacing implicitly groups carousel images*

> 图像说明：Carousel of food-related photos.

## Spacing to direct attention

Use rhythm, similarity, and other grouping principles to distinguish and highlight important elements.

### Rhythm

Consistent spacing between related elements or groups makes them easier to navigate with the eye.

![4 art courses in a row of cards with consistent horizontal spacing and different heights.](https://lh3.googleusercontent.com/h7CbXKZuhbD_wkxvtbDhABa4KOxAGqutZkNfLVGwtD6TpUU3aGmFMgj6dp2VRIajMYE4WCqy34j4oISUKMuUDsAslqcG5pYkXnelipHMeLxt9Q=s1352)

*Cards should maintain consistent horizontal spacing to establish a strong rhythm when their height varies*

> 图像说明：4 art courses in a row of cards with consistent horizontal spacing and different heights.

### Similarity

Similar elements should have the same spacing and sizing in a layout to show they’re related.

Leading elements like thumbnails, avatars, or icons should always be aligned.

![3 shopping basket list items with the same thumbnail sizes and text styles.](https://lh3.googleusercontent.com/vWQ7gfW9K-uAmBBd-JxJq5Pvi-P4XsOVmfuBVRA9n2A8R6Y8MOg_vMYkTUwY7MPQguWh0ouve292kNOFrN_Rx0_ZRduDgsGQMwEIvRMbM4A=s1352)

*Thumbnails in a shopping basket should use identical sizes and styles to signal that each one represents a product, even if the original photos have different aspect ratios*

> 图像说明：3 shopping basket list items with the same thumbnail sizes and text styles.

### Proximity

Place components near each other to create cohesive groups. This helps people understand the relationships between information and actions.

For example, buttons should be close to the content they’re affecting.

![Email message with Reply and Reply all buttons positioned close together.](https://lh3.googleusercontent.com/HM8zdh4D3h64xjDEpF1I4MAsT9p8s_CG9SK8AG0zO082jtWCUROtwgCZGJx5yndBHZF4o3LCd74rUn0OPfRWzMa__cOr9h81LsZ44d73bPSazw=s1352)

*Placing two buttons as a group near content implies they’ll both affect it in similar ways*

> 图像说明：Email message with Reply and Reply all buttons positioned close together.

### Continuity

Place related elements in a container, row, or column to establish a clear group or relationship.

![Clothing product page with a horizontal row of size chips, with 6 selected.](https://lh3.googleusercontent.com/fVaIjjw5FwdzeDUlMZwW-s6H5NjqtnQHusdcDPPybwctrkqOZnLhhgc-467AJMI6OeIRf8aYi2pKBPp3LEiobAL3qxsiALxYGkPscHJ3Yzo=s1352)

*Use a row of chips to signal a single, unified control*

> 图像说明：Clothing product page with a horizontal row of size chips, with 6 selected.

## Spacing as expression

Give the most important content, tasks, or actions visual prominence with generous spacing and the brightest surfaces.

### Focal points

Consistent placement of key actions and information helps build recognizable focal points across a product.

![2 mobile screens showing carousels with identical layouts and title placement.](https://lh3.googleusercontent.com/hJtaYFTVZDLKqnrRXEIdyXxDQ--2eqKFBss6DAMBtdjwPiqGi1BwtmhPhPpWzWxwLbpyp1lzu4GvUSL84tkiQXxrwNSKXUzBVC2gf3rvHF7u=s1352)

*Carousel images, categories, and titles should appear in a consistent location across pages*

> 图像说明：2 mobile screens showing carousels with identical layouts and title placement.

### Negative space

Allow negative space to give form and meaning to elements on screen. Framing important actions or content with generous spacing creates emphasis.

![A mobile screen shows generous negative space around carousel images.](https://lh3.googleusercontent.com/Iemyy_coxfzn3sJ1ciGc_bGfcq_ELLA6MUilJRkHkDb-x51N_eBgKOxaVJGw8txu1ZCH2aQqS2fieiOFt9H7LMHvbg3NvLqb30IMBooOLAU=s1352)

*Negative space gives shape and emphasis to the course header*

> 图像说明：A mobile screen shows generous negative space around carousel images.

## Density

<!-- canonical tab URL: https://m3.material.io/foundations/layout/grids-spacing/density -->

- Information density is the consideration of the amount of information visible on the screen
- The default target size should be at least 48x48 CSS pixels
- People can change density as long as the density controls are accessible
- Apply density thoughtfully; not every layout needs it
- Layout and component scaling (component adaptation or component density) can allow people to scan, view, or compare more information at once

[▶ 观看视频：Information density can change based on context and preference](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmp5c4fqq-m6fec25z-GM3-Components-Density-2-v03.mp4?alt=media)

> 图像说明：A website design with a denser arrangement of text and graphics.

[▶ 观看视频：Consider whether components should scale](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmp5c5sj5-m6fedlg1-GM3-Components-Density-1-v02.mp4?alt=media)

> 图像说明：5 components scaling with multiple size examples.

**Information density**

- Information density can be achieved through layout and design decisions without using component scaling
- Some people may not benefit from increased density

**Component scaling**

- Components can adapt and change dimensions to help people scan, view, or compare different amounts of information
- Don't apply component scaling by default if it would result in a target below 48x48 CSS pixels

[▶ 观看视频：Information density and component scaling can be used together to provide more information and additional user control](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmp5but2k-m6feg3jn-GM3-Components-Density-3-v02.mp4?alt=media)

> 图像说明：An email app with “Appearance settings” open to change information density between cozy, comfortable, and compact.

## Information density

Information density refers to the amount of content (such as text, images, or videos) in a given space.

A layout’s spacing dimensions, including margins, spacers, and padding, can change to increase or decrease its information density. High density layouts are useful when people need to scan, view, or compare a lot of information, such as in a data table. Increasing the layout density of lists, tables, and long forms makes more content available on-screen.

Consider density settings in the context of a device. Although a person may prefer a denser layout for desktop, they may not for mobile. Density shouldn’t automatically change across breakpoints or orientation unless a person changes it.

![2 layouts: 1 with low density and 1 with high density.](https://lh3.googleusercontent.com/p1dFq6snVQvFvTaqCtVTUBg8O3ow3tK75NhzN16atkyVeqi9tMp3PJWLRRnkp9f_TbwT3y89GJZ7mkIjyWqmmtKilP0OumY4PLBCcYwe6KjQ=s1352)

*Consider using higher density information design when people need to scan lots of information*

> 图像说明：2 layouts: 1 with low density and 1 with high density.

![News website on desktop displaying a high information density.](https://lh3.googleusercontent.com/sSCQV9nWdk6PrhtZphdvTLXQyb0s-t3-_tctrzLRsojR-_gCrryCHZzUM0_AofDkx9pYSqhkrTMfOGCP5ImKqXrENcfrFofflj_XnDX3mtzB=s1004)

*Consider the amount and priority of information on-screen. Higher density can be useful for data-rich products where people expect to scan lots of information quickly. Examples: News, financial portals, dashboards*

> 图像说明：News website on desktop displaying a high information density.

![News website on desktop displaying a low information density.](https://lh3.googleusercontent.com/se393MbCZffwA87LBovIsvy0zPqwM2a73KpoE2Am_mH39I6F7a153yjCKBMAEf2cHx9ejERpnPwNkhXEhRruJ6RERkPDke8CcOwWECJg6VND=s1004)

*Lower density can be better for sites prioritizing aesthetics, a focused message, less information, or easier navigation*

> 图像说明：News website on desktop displaying a low information density.

## Component scaling

The component density scale controls the internal spacing of individual components.

The density scale is numbered, starting at 0 for a component’s default density. The scale moves to negative numbers (-1, -2, -3) as space decreases, creating higher density.

Higher density is typically applied by decreasing the top and bottom padding or overall height by 4dp.

![3 buttons with densities of 0, -1, -2.](https://lh3.googleusercontent.com/L85G1ErtgOsoW2NKskLAJ5HQoaxfGdQTIAf8e9n6sMC4KKkqH9CKvV_7EsmLIuw_OvdEz_TO0-jJGs5teLOxeXdNrJ9IxXOQH2qdOkpDJQji=s1352)

*Apply component density based on the needs and layout of a design*

> 图像说明：3 buttons with densities of 0, -1, -2.

Center the grouped element within the component container.

Text size shouldn’t change as the container size scales.

![Text field showing 20dp between label and input](https://lh3.googleusercontent.com/UhXo0iHyOt20QZ6H1kfT8azXbqboUSXRfvXv263fvW_hZxJkcaT1zTqPBPJDrVYUGx3x8aPPiH5kkudRGiQmmi17jhzYML5JhsY2LfILqUUSdA=s656)

*The measurement between the label and input is 20dp*

> 图像说明：Text field showing 20dp between label and input

![Parent container showing label above input.](https://lh3.googleusercontent.com/OM9hGaDPbJkmkRexFzgsFVyLf2nnnOG2zqx0BxKXFA0JAvuIO_jmhvkXGsVM4uDp6eF0PA9e-zUku8m0dipfdQqlUxccL1goOcONoxsJFQ7G=s656)

*The label and input are centered within their parent container*

> 图像说明：Parent container showing label above input.

![Dropdown menu with high density items and selectable space height of 38dp.](https://lh3.googleusercontent.com/mIUDFc4EFYty_RvLkXDgty6znX-i0uACRBSpTpn8zJuR5Re9tOLTBFGdVs0NKdtxQDvYwtWlypcs6B-HO97oXXcPRt2pQi7G45784tQa4iog=s1004)

*Don’t increase density in UIs that involve focused tasks, such as selecting from a menu. It reduces usability by limiting selectable space.*

> 图像说明：Dropdown menu with high density items and selectable space height of 38dp.

![Single-line snackbar with high density.](https://lh3.googleusercontent.com/2B56Rst54rNfO5La7TRK8rC4_3X_vR1UEbd-4dKztpwlLtFgtyajTFgciyJ51QfK_8iCPP_ckH5KXI3dBYhZYdxPrJXfW6AlkZdn2WgMJQMn=s1004)

*Don't increase the density in components that alert a person of changes, such as snackbars or dialogs*

> 图像说明：Single-line snackbar with high density.

### Avoid applying component scaling by default

People should be able to **opt in** to dense layouts and components.

To ensure density settings can be easily reverted, settings interactions must use default target sizes (48x48 CSS pixels).

Don't scale layouts below 48x48dp by default.

[▶ 观看视频：People can opt in to dense layouts in settings](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmxnic7lk-Gm3%20-%20Layout%20-%20Density%20-%20IA%20-v02.mp4?alt=media)

> 图像说明：A density menu with large, medium, and small options to customize the screen layout of a table on desktop.

## Targets

Dense components can be less accessible because interactive elements are smaller, so use caution when increasing information density.

![Selectable target of only 40dp.](https://lh3.googleusercontent.com/aDdkzC9WAf9V9p6JTXpImhIKxerHJ8ZFiFrkaKXWKRSI0W4piNV-AtunC0KFU0HEwoAWdHaZL1Mq9KbNjyK61EzAnk_tt-s26qFGozJ-tZaF=s1352)

*Use caution when applying component scaling where selectable targets will be reduced to less than 48x48dp. Only apply density where it provides a better experience.*

> 图像说明：Selectable target of only 40dp.

Use caution when applying density to interaction targets. Accessible targets should retain a minimum of 48x48dp, even if the visual element, such as an icon, is smaller.

![Settings button icon is 24x24dp, but has interaction target of 48x48dp.](https://lh3.googleusercontent.com/AzX07L00-6yXVILz_vdCr6TRnmGcSrFYEIcr4Sswnvuxprnz5dq3m4Gte0G9MPeedF3_6gEf6kvgaeryTA7PidA5Gv0PXdu7kyoc3_oCr1ZT=s656)

*The target should remain 48x48dp, even if the icon is smaller*

> 图像说明：Settings button icon is 24x24dp, but has interaction target of 48x48dp.

![Button with height of 36dp and interaction target of 48dp.](https://lh3.googleusercontent.com/gWVa550sIq3mhnNh6sGqY0_MAaL7vrw0jJSoau4KdgAR2DEKPwCxkDa8tRRJc3YO9eWFHX_EQRDaqzaPgVcAn-ALS_dIMlfiWFhv8HZQN7Iz9A=s656)

*The interaction target of a common button can be larger, as long as it meets the 48x48dp minimum size*

> 图像说明：Button with height of 36dp and interaction target of 48dp.

## Pixel density

Pixel density is the number of pixels per inch. High-density screens have more pixels per inch than low-density ones. Elements with the same pixel dimensions appear larger on low-density screens and smaller on high-density screens.

To calculate pixel density:

Pixel density = Screen width (or height) in pixels / Screen width (or height) in inches

![Magnified UI element showing a high number of pixels in the focus area.](https://lh3.googleusercontent.com/OuIy9CZwsBVnZNBhQL1U1HrbOj_Ux9q3cs8eM5skNA_X1iJBUREwIEV50N_9vAY7CHIcNj84gBJ0MuttbIl02BA1zUwI6AuUb7X76xeh778oSw=s656)

*High-density elements have more pixels per inch*

> 图像说明：Magnified UI element showing a high number of pixels in the focus area.

![Magnified UI element showing a low number of pixels in the focus area.](https://lh3.googleusercontent.com/yiX2NH7BTK83m7sgJNjZYGm9NAmPO5lfzmBPQSwBNdiDN9mhetqfxAsbCTbGAcTPa7krU9azx6KsK6GgFjD8q6mPfZ6C7IwHvANcp8o_HRk=s656)

*Low-density elements have fewer pixels per inch*

> 图像说明：Magnified UI element showing a low number of pixels in the focus area.

### Density-independent pixels

Density-independent pixels, written as dp, are flexible units that scale to have uniform dimensions on any screen. They provide a flexible way to accommodate a design across devices. The Material design system uses density-independent pixels to display elements consistently on screens with different densities.

A dp is equal to one physical pixel on a screen with a density of 160.

To calculate dp:
dp = (width in pixels * 160) / screen density

![Screen with grid representing a low number of pixels.](https://lh3.googleusercontent.com/Kt5Ls7BVoDngWmBbKrebj532_MBavQCqinvBuUd2QlUvEdY8LiK07io0DlEbXBTYdt-vlPRDSglgzyW_4nN64TgE4YGeOJ72lcMJn8jUmTJu=s656)

*Low-density screen displayed with density independence*

> 图像说明：Screen with grid representing a low number of pixels.

![Screen with grid representing a high number of pixels.](https://lh3.googleusercontent.com/jYmHKS4qAWde1H-3jDuCrJTfuTUhSCKGSkYKrKez0ddGcHOhtnixkoT2sXK-Jfnfp2G-hz1smYRbcEfqyJVB5l79gVjM1Gv-xzslfe7mK88=s656)

*High-density screen displayed with density independence*

> 图像说明：Screen with grid representing a high number of pixels.

| Screen physical width | Screen density | Screen width in pixels | Screen width in dps |
| --- | --- | --- | --- |
| 1.5 in | 120 | 180 px | 240dp |
| 1.5 in | 160 | 240 px | 240dp |
| 1.5 in | 240 | 360 px | |
