# Designing

> 来源：https://m3.material.io/foundations/designing ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

Implement intuitive, accessible layouts, considering structure, color, and flow

_Updated: 2026-07-17T05:00:37.465Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/foundations/designing/overview -->

Designing and implementing accessible product experiences involve a range of considerations. The framework Material uses draws on WCAG standards and industry best practices.

The three stages described in these tabs help **translate a visual UI into a text-based, linear user experience that maps to code**. Color and contrast also support accessible navigation.

### Accessibility markup

Accessibility markup is an integral part of creating documentation for design specs.

![Diagram of switches showing the Tab key changing the focus to the second switch and Space/Enter corresponding to changing the state of the switch.](https://lh3.googleusercontent.com/GzDtSjtin71VBdYAWRtjCOabjv5yGmQ6fCt8dxzsRIYaBedCH4LXj4YQPRsjKB87RBXtM9BRzeKwpZ9Dpt3cK4xlkLqrWXsKft3DKzraWTe0gQ=s1352)

*1. Switch in the on state with visible focus 2. Switch in the off state with visible focus*

> 图像说明：Diagram of switches showing the Tab key changing the focus to the second switch and Space/Enter corresponding to changing the state of the switch.

### Implementing accessibility

By using standard platform controls and semantic HTML (on the web), apps automatically contain the markup and code needed to work well with a platform’s assistive technology. Meeting each platform's accessibility standards and supporting its assistive technology (including shortcuts and structure) gives users an efficient experience.

![A dialog in a UI screen requesting user confirmation to discard calendar event](https://lh3.googleusercontent.com/AAwuhtsrFWfhht_6HvH4515-6aHXpOjpM2T8In1XK7PRil8kPfFZDfcGEMoPc56lLFkIvUSBGH7E0efHC61_tD1cd557zfvVEbEspU8b3-II2w=s656)

*Use native elements, such as the standard platform dialog*

> 图像说明：A dialog in a UI screen requesting user confirmation to discard calendar event

![A banner requesting user confirmation to discard a calendar event](https://lh3.googleusercontent.com/tjv97GdN2tPoaL-sJdwC48-fi1pUbPIjhScl8cMido5yTJIbNMB3Lxgl0dLvlJdt8w_rQGQDqn7WeJ5gkZFZImSe1jsKsSi1cnKwn1FOdSJg=s656)

*Be wary of using non-standard elements, such as a non-standard platform dialog to perform a standard dialog task. It requires extra testing to work well with assistive technology.*

> 图像说明：A banner requesting user confirmation to discard a calendar event

## Color contrast

<!-- canonical tab URL: https://m3.material.io/foundations/designing/color-contrast -->

## Color & contrast

Color and contrast can be used to help users see and interpret your app’s content, interact with the right elements, and understand actions.

Color can help communicate mood, tone, and critical information. Primary, secondary, and accent colors can be selected to support usability. Sufficient color contrast between elements can help users with low vision see and use your app.

![two colors applied to button container and UI surface with contrast that passes 3:1 minimum](https://lh3.googleusercontent.com/-e1v93DdqIxrmZ_QtV9E4QvmWiqZ1aFd8CsMm_r_3cbLZdeiVqdUGqfWnXWwe22zbC8crYJZWeLpYuTsNpw6jBYQk5P_loCT9B7WFATKjfH2Zg=s1352)

> 图像说明：two colors applied to button container and UI surface with contrast that passes 3:1 minimum

### Contrast ratios

Color contrast is important for users to distinguish various text and non-text elements. Higher contrast makes the imagery easier to see, while low-contrast images may be difficult for some users to differentiate in bright or low light conditions, such as on a very sunny day or at night.

Contrast ratios represent how different one color is from another color, commonly written as 1:1 or 21:1. The greater the difference is between the two numbers in the ratio, the greater the difference in relative luminance between the colors. The contrast ratio between a color and its background ranges from 1-21 based on its luminance (the intensity of light emitted) according to the World Wide Web Consortium (W3C).

**The W3C recommends the following contrasts for body text and image text**

| Text type | Color contrast ratio |
| --- | --- |
| Large text (at 14 pt bold/18 pt regular and up) and graphics | At least 3:1 against the background |
| Small text | At least 4.5:1 against the background |

Disabled states do not need to meet contrast requirements.

### Clustering elements

Some non-text elements, such as button containers, should meet a contrast ratio of 3:1 between their container color and the color of their background. Consider the following patterns for combining elements and tones, which are grounded in Material's research into contrast and functional changes when elements are combined.

[Learn more about color contrast for accessibility](/m3/pages/color/how-the-system-works#e1e92a3b-8702-46b6-8132-58321aa600bd)

Elements that are clustered with others, such as a group of buttons, require the user to distinguish each one from the group.

These elements benefit from 3:1 contrast between themselves and the background.

![Two colors applied to button container and UI surface with contrast that fails 3:1 minimum.](https://lh3.googleusercontent.com/plJD0hJJjRkNPNtowbaFI--lF6tzQSF2Ecb1Tu_ejrA14_WvRINuiLocnhfCJKO7cr2v_yWDQ_6yYkrqqoQ1BbMCeB-LOrMpJa2c7_G4J_A=s656)

*The contrast of the button container color against the background color is less than Material's required contrast of 3:1*

> 图像说明：Two colors applied to button container and UI surface with contrast that fails 3:1 minimum.

![Two colors applied to button container and UI surface with contrast that passes 3:1 minimum.](https://lh3.googleusercontent.com/AQHV16bNbPOfgyU_Jbvisan30QUhkg7R2SVx7FMIa38OEOfv1N7nBpyDG9BC40AM11eS4bgw81dXQVEL0Ie2-_01rmy1-xYDclfuo5tclbo=s656)

*The container color exceeds Material's required minimum contrast of 3:1 against background color*

> 图像说明：Two colors applied to button container and UI surface with contrast that passes 3:1 minimum.

Elements that stand on their own and apart from other elements on the screen, such as a FAB, are already distinguishable to users because of their prominence. These elements don’t benefit from 3:1 contrast between themselves and the background.

![Two colors applied to the FAB container and UI surface that fail the minimum contrast of 3:1.](https://lh3.googleusercontent.com/SsN_pfPkOzWJ06uFsIMP5kn6E8r5jW1F3YjWxbL9p8t0dkUMy9AaqZiXlRKGYV-wwoZUdug1MiSlSQBJ0nYGmYBJvQXzP8pnaScWyFQSBcAX=s1352)

*Standalone components, such as FABs, don’t need to meet Material's minimum contrast of 3:1 between the container and background colors because of their prominence*

> 图像说明：Two colors applied to the FAB container and UI surface that fail the minimum contrast of 3:1.

When placing components together in a cluster, use components or types of components that each achieve at least 3:1 contrast between themselves and the background.

![A cluster of three buttons with the same container color that fails the minimum contrast of 3:1 with the UI surface.](https://lh3.googleusercontent.com/naRoUk5p_eovjrHJczQuDjNYI4bkSl-8DBkV-JJU8w_ILfGo_-qA-qdSXDWSdbnu5QvkSRJ19oaZNQLhp0XhZhden40ablb2XKXMUIdy4DY=s656)

*Each button's container color has less than Material's required minimum contrast of 3:1 against the UI background, leading to poor contrast support for users with low vision*

> 图像说明：A cluster of three buttons with the same container color that fails the minimum contrast of 3:1 with the UI surface.

![A cluster of three buttons with the same container color that passes the minimum contrast of 3:1 with the UI surface.](https://lh3.googleusercontent.com/TJg5zFxJg_coDXaN06eWSKaASR2Hrznw1gW2g-vtna3-XtHfTHLSYOnM97rGI6gs9huhrCLHBPvnU2p_FNE7CfTzZC4171L3sBdaRKpAsd8=s656)

*Each button's container color has contrast of at least 3:1 against the UI background, leading to better contrast support for users with low vision*

> 图像说明：A cluster of three buttons with the same container color that passes the minimum contrast of 3:1 with the UI surface.

## Structure

<!-- canonical tab URL: https://m3.material.io/foundations/designing/structure -->

## Hierarchy

When navigation is easy, users understand where they are in your app and what’s important. To emphasize which information is important, multiple visual and textual cues like color, shape, text, and motion add clarity.

### Types of feedback

Visual feedback (such as labels, colors, and icons) and touch feedback show users what is available in the UI.

### Navigation

Navigation can have clear task flows with minimal steps, easy-to-locate controls and clear labeling. Focus control, or the ability to control keyboard and reading focus, can be implemented for frequently used tasks.

Every added button, image, and line of text increases the complexity of a UI. **Y****ou can simplify how your UI is understood by using:**

- Clearly visible elements
- Sufficient contrast and size
- A clear hierarchy of importance
- Key information that is discernable at a glance

### Levels of importance

**To convey an item’s relative level of importance:**

- Place important actions at the top or bottom of the screen (reachable with shortcuts)
- Place related items of a similar hierarchy next to each other

### Visual hierarchy

To enable the screen reader to read out content in the intended order, it’s important for designers to collaborate with developers – both for writing out the HTML in the correct order, and understanding how screen readers will interpret designs.

While CSS determines the layout and appearance of a page, screen readers rely on the top-down structure of HTML on any platform (mobile or web). This structure creates a map for the screen reader to follow when reading the content.

![Example of a mobile app using 4 content cards in a 2 by 2 grid. They reading order is top left, to top right, then bottom left, then bottom right.](https://lh3.googleusercontent.com/i7OvX8AuUWM7Z4AiqUP0xOcHfLtFLp-yxaZjcTo4TSQ03t15Yrt286OWZxlGsXPBy6Bxm7hVpgSa3oITGEVaBhI2a7PgqPZniS-alcnQ8MMw=s1004)

*An example of how content hierarchy in a screen can be identified in a logical reading order to optimize for the ways assistive tech, such as screen readers, may interpret information*

> 图像说明：Example of a mobile app using 4 content cards in a 2 by 2 grid. They reading order is top left, to top right, then bottom left, then bottom right.

## Web landmarks and headings

**Define content and UI layout to improve navigation and comprehension.**

Assistive technologies (AT) rely on clear, delineated structures to process page information, navigating primarily through the use of headings and landmarks. Many assistive technologies, such as screen readers, translate a design into a linear experience, which means that many users interact with content in hierarchical, predetermined order. Therefore, thinking through structural decisions in advance can improve the accessibility of a product.

**For web only**: Landmarks and headings help assistive-technology users orient themselves to a web page and allow for easy navigation and traversal across large sections of a document or page.

By **classifying and labeling sections of a page**, structural information that is conveyed visually through layout design can also be represented in code.

![Diagram of a website, showing different regions and their associated landmarks and headings.](https://lh3.googleusercontent.com/A7aKwhpK-yRLxJUzqaORNT7RkVcc4hi1be6hRwFOkzOvO2zUXS1SzmM7rtHa6WZI64VP3WYsFf2uI5D9PzCXdeQqaeQ4DWDkHrrWTKaAKGC-=s1352)

*Example of a page diagram mapping the areas for a UI in order to consider the relative landmarks and headings*

> 图像说明：Diagram of a website, showing different regions and their associated landmarks and headings.

### Identifying landmarks and headings

#### **1. Define landmarks**

Landmarks are large blocks of content that establish the high-level structure of your layout. They're a set of Accessible Rich Internet Applications (ARIA) roles that provide easy access to, and important meaning for, common content areas of a web page.

There are eight landmark roles: **navigation, search, main, banner, complementary, contentinfo, region, and form**.

The eight landmark roles in the W3C ARIA guidelines include:

1. **Navigation**: Contains lists of navigation links (there can be multiple, in which case you should differentiate in label)
2. **Search**: A search field
3. **Main**: The main content area as defined by UX. There should be only one.
4. **Banner**: Typically the header; content repeated from page to page, often contains navigation and toolbars. There should be only one.
5. **Complementary**: A sidebar or aside to main content that can stand alone without the main content
6. **Contentinfo**: Typically the footer; contains information describing the site and its content (for example,  copyright). There should be only one.
7. **Region**: Content regions are important content blocks. They can be nested inside the “main” landmark. Regions should be labeled with names that make the purpose of that region clear.
8. **Form**: Takes and stores user info.

#### **Add accessibility labels**

Add **clear and specific labels** to any landmark roles that appear multiple times (regions or navigation typically). This will help users differentiate information.

Labels should be added to **all regions**, as well as any landmark where a label will enhance meaning. For example, explaining the contents or purpose of a sidebar.

**Don't repeat the landmark role within a label**.

![Diagram labeling two regions with a navigation role with the labels primary and pagination](https://lh3.googleusercontent.com/sHIF5EVXeUuAPwJDYxZ8ExZu_N4Ym-RdskjXjtA1j79EO2y52bsrV_AK3kSO927nsdarSLB747C-IZ1-XzBlE0RUH0b8S87vq_JyP8DE4jcLfQ=s1352)

*This layout has two areas assigned the navigation role. Each landmark should get a unique label to help users tell the difference between elements.*

> 图像说明：Diagram labeling two regions with a navigation role with the labels primary and pagination

#### **2. Define headings**

Assistive technology users often navigate web pages with the help of headings. They create a clear hierarchy to help users navigate and take action.

- Identify headings based on content hierarchy, rather than visual styling
- Headings should not skip a level, for example, don't go from H2 to H4 without using an H3
- Map content on your pages to headings (H1–H6) in sequential order based on the hierarchy of your content
- A single H1 for the page title is recommended

![Diagram labeling different headings](https://lh3.googleusercontent.com/N2bdP7kp_bFC3Z3RU8Tuol4wdp8Z866Bmuf0aqE-Gg5vejB38FrCj_heOBkNfyvjpr9mLkeZxTwmOFHsPb7ApJxtpLi0dK_eMCaZns4hTO4y=s1352)

*Example of headings marked up in code*

> 图像说明：Diagram labeling different headings

#### **Consider hierarchy in addition to style**

**Ensure that headings correspond with meaningful titles**. If they don't, consider changing the titles in the UI to benefit the experience of all users or adding a label for assistive tech.

Heading levels are informed by the layout's information architecture—the structural hierarchy that’s applied to a set of items. The page’s visual styling does not need to match the heading levels in terms of prominence and visual hierarchy.

## Target sizes

Material Design’s target guidelines can help users who aren’t able to see the screen, or who have difficulty with small touch targets, to tap elements in your app.

![Target guidelines on buttons for easy accessibility.](https://lh3.googleusercontent.com/AnCaBr_imx7Z8fPDpBqGfnrTQ79_-zc7Fsu4O1itD-erqK1-GbhvP6kBf1CmfLnY81Ju6_LwmigpxfTkCBzIivAGoXicrPSDeStVvt_jt3pQ=s1352)

> 图像说明：Target guidelines on buttons for easy accessibility.

### Touch and pointer target sizes

Touch targets are the parts of the screen that respond to user input, extending beyond the visual bounds of an element. For example, an icon may appear to be 24 x 24dp, but the padding surrounding it comprises the full 48 x 48dp touch target.

For most platforms, consider making touch targets at least 48 x 48dp. A touch target this size results in a physical size of about 9mm, regardless of screen size. The recommended target size for touchscreen elements is 7-10mm. It may be appropriate to use larger touch targets to accommodate a larger spectrum of users.

Note: iOS recommends 44 x 44dp targets.

![A row of four 24dp icons and one 40dp icon](https://lh3.googleusercontent.com/OJu73pwC_gjcSquONPyOJaa433Sg5eljeD8C7EpxbofWSWt0sOt0pV-XQ8SanIuG3pvMB4x-Io7JWV-Li_ByV2KrbZCRT0fimgeAp4_saMY=s1352)

*Icons: 24dp Star icon: 40dp Touch target on both: 48dp*

> 图像说明：A row of four 24dp icons and one 40dp icon

### Pointer targets

Pointer targets are similar to touch targets, but are implemented by motion-tracking pointer devices such as a mouse or a stylus.

Consider making pointer targets minimums 44 x 44dp.

![A row of four icon buttons in the bottom app bar.](https://lh3.googleusercontent.com/wvTcd_E7fNaIj2qX_4EhdGsOQ_t2tly7tz349x8s9fryw_IAiPF2PQCCod5yf-qSEd3oVl5S8jIZ1Wf3j5QoX2rLU0XE_CxDQGpPhWQH3MlZ=s1352)

*Recommended target size for pointers: 44dp*

> 图像说明：A row of four icon buttons in the bottom app bar.

### Target spacing

In most cases, targets separated by 8dp of space or more promote balanced information density and usability.

![Three icons in a row with 48dp touch target size and three icons in a row with 8dp padding between icons.](https://lh3.googleusercontent.com/AUWvAPfoj50xktJ6IoLqPc8AT_ZRywX4c6EZfrJYdOmPi7GKMwYGVSziSdvREVi_RNvzNZvTbW4NuObzAt-ks3TMvzAIYCUwS429BZCsHFI=s1352)

*Two groups of icons showing their overall spacing and the spacing between each other Touch target size: 48dp Padding: 8dp*

> 图像说明：Three icons in a row with 48dp touch target size and three icons in a row with 8dp padding between icons.

## Flow

<!-- canonical tab URL: https://m3.material.io/foundations/designing/flow -->

## Focus order & key traversal

People should be able to navigate and interact with your app without the use of a traditional mouse or touch screen. To support navigation by keyboard, screen reader, or other assistive technology, goals should be achievable by using **tab**, **arrow**, **and other common navigation keys**.

Simplify your flows by:

- strategically ordering tab stops
- reducing overall page complexity

### Use defaults

Avoid adding more work for yourself by using **predefined tab ordering,** unless a user journey needs special tailoring. The **default order follows the DOM** (the order of content as it's written in the source code) and **generally flows from left to right**; **top to bottom**. Keyboard navigation (key traversal) may be pre-defined within common components. Use the defaults unless you have a UX pattern or custom component that breaks from the default pattern.

### Determining user flows

#### **1. Group product use cases**

Group product use cases into primary and secondary user journeys. The priority of your use cases should influence the decisions you make about the priority of user flows.

#### **2. Define initial focus and component-level focus**

Focus refers to which control is currently the active target of user interactions, such as mouse clicks or keyboard taps. Generally, the **tab** key moves focus between interactive elements.

Define the **initial focus** when a user loads a screen, as well as initial focus for components with multiple interactive elements, like a complex card or a dialog.

![A Google home screen showing the initial focus on the search bar.](https://lh3.googleusercontent.com/v3K-b0qM7BO7NrG0XM4EI5b3zFFDmVz9hM0vqjHRq3oP8TDFzcjyLW_Y99RKy8RrBwMWYmIRndqQijiAz546Y76DL5eeyS8rPXdrzNov2LDS=s1352)

*In the case of the Google homepage, even though there are links and buttons above and surrounding the search field on the page, it makes sense to put the user's initial focus on the element that supports the most common user goal*

> 图像说明：A Google home screen showing the initial focus on the search bar.

Focus is particularly important when an element is activated by the user or the user changes context.

For example, when a dialog is triggered, check for the following:

- Focus is set to the dialog component, likely to a specific interactive element within the dialog such as a text input field or edit button
- When the user closes or cancels the dialog, focus returns to the interactive element that initiated the action

![Diagram showing changing points of focus as a user opens and closes a calendar card.](https://lh3.googleusercontent.com/lo_iQq8go7VtnZif4u_LqEp7qWq78RigV7ZTfAaEnvcKxXSCmdVUCG806U-1t5-5vR8YD648w0zmxTbW8ZhpXmT-Lk3HrnFy-fHud7tIvDJT=s1352)

*Define initial focus and component-level focus*

> 图像说明：Diagram showing changing points of focus as a user opens and closes a calendar card.

#### **3. Define any atypical key traversal through the page and components**

Users should be able to complete the primary and secondary user journeys using tab, arrow keys, and other keyboard shortcuts.

![Card with three interactive elements in the top right corner.](https://lh3.googleusercontent.com/KtoughPgFhcptbIZtyBn8AMfCaNG-NL6BABup-j5OLMWPDO04Wzz8VlzISktUNAVDurUAWo2yZXO3LxpiFckOjd2TnoKFLV7CwIH26Z7IDJr=s1352)

*Navigating the interactive elements on a card via tab*

> 图像说明：Card with three interactive elements in the top right corner.

**Tab** typically moves focus between interactive elements and is often used as primary navigation. **Tab +** **Shift** reverses direction.

**Arrow keys** are typically used to navigate within components (for example, moving between cells in a form or traversing items in a menu.)

**Enter** activates a link or button, or sends a form when a form item has focus.

![Diagram showing a group of three sub-elements, with navigation within the group assigned to arrow keys.](https://lh3.googleusercontent.com/qIHn8TsVioesL9ZEc9haVvjgiIMUj5iQEn9LwQ_N9HLlbdbqzu9VJ6pEXoc8EiFL5fY8VOgCIZmykcdHITHObJbrlG_9ekHXvQ-Gwr6_vMZs=s1352)

*In the case of unique layouts and use cases, it can help to group a collection of interactive elements as one tab stop, and use arrow keys to traverse sub-elements Using Tab navigation to focus group Using arrrow key to traverse sub-elements*

> 图像说明：Diagram showing a group of three sub-elements, with navigation within the group assigned to arrow keys.

## Keyboard shortcuts

Keyboard shortcuts help users access menus and app functions without using a mouse on desktop apps and websites.

### Requirements

These requirements are important for helping speech users avoid activating multiple shortcuts at once and for keyboard-only users to minimize unwanted actions.

- Keyboard shortcuts should use a combination of two or more keys by default.
- Include a tutorial, list, or help center page of all custom keyboard shortcuts in your product. For example, Cmd+Z (Ctrl+Z) to undo deleting an event in Google Calendar.
- If a keyboard shortcut is activated with a single key, provide users with a way to take at least one of these actions:
  - **(Most preferred)**Remap the shortcut to include one or more non-printable keyboard keys.
  - **(Preferred)** Activate the shortcut only when a relevant component is focused.
  - **(Not preferred, only use as a temporary solution)** Turn off the keyboard shortcut.

## Elements

<!-- canonical tab URL: https://m3.material.io/foundations/designing/elements -->

## Labeling elements

Elements can be defined and labeled to enhance understanding of their function and reduce confusion for those navigating with assistive technology. Add accessibility labels to define roles and indicate decorative elements.

### Visual elements that need labels

- Interactive icons or buttons with no visible text or not enough context in the text (for example, an edit button with a pencil icon)
- Interactive images
- Visual cues (including progress bars and error handling)
- Meaningful icons (such as status icons)
- Meaningful images (for example, diagrams, substantive photos, and illustrations)

### Text elements need labels to add additional context

- Generic links (for example, "Learn more")
- Buttons with generic text (for example, "Save" when there are multiple such buttons on a page)

### Elements that do not need labels

- Non-interactive UI text, as this will be automatically read by the screen reader
- Buttons with sufficient text (for example, "Download image")

### Do not include the element name in labels

Do not use an element role (for example, button or menu) in your label. This identifier is automatically added when the element is assigned its proper role, typically by a developer.

### Label language style

This article uses the general term accessibility label to refer to several different types, including ARIA labels and alt tags. When accessibility labels are implemented in code, they'll be translated to the appropriate type for the intended platform. Additionally, the term **role** is used to cover both general component control types and ARIA roles for web apps. [Learn more about writing alt text](/m3/pages/alt-text)

### How to add labels

#### **1. Label elements**

[Accessibility labels](/m3/pages/alt-text) assist users who cannot rely on a product's visual interface. Thoughtful labels help make the text-based experience as usable as the visual experience. Labels should concisely describe an element's content, purpose and behavior.

![Diagram showing the labels and roles assigned to on-screen icon buttons.](https://lh3.googleusercontent.com/wl3yW4UTJayXDrs9_OAb7MiKp-PQfzMGT_dz54b8iSX-Qjr8fvcPz0Qw7h2EC8GYjyn276KuGNMKKWszbb-J6zjOL_CfH6BSQ9iEknXLVgSN=s1352)

*Example: The accessibility labels for these icons describe their purpose—NOT what the icon looks like (for example, "magnifying glass")*

> 图像说明：Diagram showing the labels and roles assigned to on-screen icon buttons.

#### **2. Add labels for meaningful images and interactive elements**

Add labels to visuals that convey meaning or enhance content.

**Labels should be concise, descriptive, and convey the content and context of the image.**

This applies to infographics and other instructive images found in support docs.

![A microphone icon with the accessibility label "Voice Search."](https://lh3.googleusercontent.com/4dIxztULmPULLiCiF0-Wce57WkncP7Shy1CwnUSqz5KebI_igXRygFFNKwe9zRMcXpa37VYSiQx1UzhWfnwUn-_yUVcwlVSrt_24O2XJujmT=s656)

*The label “voice search” describes the user task (search) paired with the input method (voice)*

> 图像说明：A microphone icon with the accessibility label "Voice Search."

![A microphone icon with the accessibility label "Microphone."](https://lh3.googleusercontent.com/vI7CvifzcwY5v-mnnTEYVNWZ8sJo4lSc2ZtGiBMTZD2dqqcctJb3y8eszOOj44gqsC8Fyw3jth2g3c6_0U9-CqGC3E0wTddhW_8X132jisQ=s656)

*Don't include the element type (button, menu, etc.) in your label. This will automatically be added by assigning the element the proper role.*

> 图像说明：A microphone icon with the accessibility label "Microphone."

#### **Hiding images**

Decorative icons and images that don't enhance the experience for a visually-impaired user should be annotated as decorative in order to hide them in code.

![Group of icons in a menu collectively described by the accessibility label N/A Hide Images.](https://lh3.googleusercontent.com/uGRgBP12Gnn3a99FlaS4WHq9hrmatbrJA_xGq9M0uIF29k0N5vhsoJb0UWvO7IoJI5oKYFSnFcHy_6U-S6bCsra_8kIIyKfJKJI9cac5t6iN=s1352)

*Mark decorative visual elements to "hide"*

> 图像说明：Group of icons in a menu collectively described by the accessibility label N/A Hide Images.

#### **3. Assign a role to interactive elements**

ARIA roles apply to web apps and specify how to increase the accessibility of web pages on top of HTML.

- For web, assign ARIA roles for all interactive elements
- For non-web, assign roles based on your design system components (button, slider, menu, etc.)

Assign ARIA roles (web) or component type (mobile) to communicate desired interaction patterns into engineering action. Note that some visual elements may look the same, but are intended to behave differently.

Defining an interactive element's category by assigning it a role helps users of assistive technology establish expectations for how to interact with that element and anticipate what is likely to happen upon interaction.

![Element with the label "Got it button" and the role "Button."](https://lh3.googleusercontent.com/40yyCuL-wkL_wlS7H5_VOqAuLGp8RhtRRVZRk3kCiXmMW5iPnorxc3rVKORk-02a0G7Ll1-2astiiaoB3URuNMEhS8oX3aMrqOiNxBa0VHyG=s656)

*Don't include the control type in the label. Screen readers automatically add the control, so you’d be having it repeat (for example, “Got it button button”).*

> 图像说明：Element with the label "Got it button" and the role "Button."
