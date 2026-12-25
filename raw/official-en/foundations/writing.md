# Writing and text

> 来源：https://m3.material.io/foundations/writing ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

Ensure text is helpful, clear, and resilient to change

_Updated: 2026-07-17T05:36:26.485Z_

## Best practices

<!-- canonical tab URL: https://m3.material.io/foundations/writing/best-practices -->

## Accessibility text

Accessibility text refers to text that is used by screen reader accessibility software, such as Google’s TalkBack on Android, Apple’s VoiceOver on iOS, and Freedom Scientific’s JAWS on desktop. Screen readers read aloud the on-screen text and elements (such as buttons), including both visible and nonvisible alternative text.

### Adjacent text

To make an image more accessible, the text in and around images should consider presenting key information about the image.

![Stacked card with image, caption, and adjacent text identified.](https://lh3.googleusercontent.com/CWvfnxgLq6jYfB88oqOU3SFq2IWofToeLLv_ZJQsICB0QUxkVvYRJghwG_n1Ni4YtPONK9diVgs_tfjZU84TB-pN7BVKkBsbvvyswPK5qBffmw=s1352)

*Image Caption Adjacent text*

> 图像说明：Stacked card with image, caption, and adjacent text identified.

### Captions

Captions are the text that appear below an image. They explain contextual information about the image to help the reader understand how it relates to the content. Both sighted and screen reader users rely on captions for descriptions of images.

![Stacked card with image, alt text as caption, and adjacent text identified.](https://lh3.googleusercontent.com/Lw2XWCMMz3Wkj8QDi2kCGWyvYK3VBq4IPN6uGWfRH7Tu-5AMMMUHbftRVrf3O_EEynpnVfZK-LIpoV9zmQWVKk3lNehLBDkUSQGsgrO8H06v=s1352)

*Use captions to help readers understand how the image relates to the content*

> 图像说明：Stacked card with image, alt text as caption, and adjacent text identified.

### Embedded text in images

Screen readers are unable to read text that is embedded in imagery. If there is essential information embedded as text in the image, include the essential information in the [alt text](/m3/pages/alt-text).

![Stacked card with image, caption overlayed on image, and adjacent text.](https://lh3.googleusercontent.com/vXN2aw92WnlmB8rV6obTsXr3u85S27zAQDjqfKOJwFdZw2pcnRdbCYYrBQamD25gH5xVtJFTetlFEkFR4Q1gCVX3vyek981ECBMK7wNdM3nxew=s1352)

*Take caution when embedding essential information anywhere a screenreader can't access, like text inside an image*

> 图像说明：Stacked card with image, caption overlayed on image, and adjacent text.

### Alternative text (Alt text)

Alt text helps translate a visual UI into a text-based UI. Alt text is a short label (up to 125 characters) in the code that describes an image for users who are unable to see them. Since alt text is only for images, there is no need to add “image of” or “picture of” to the alt text. A screen reader will read the alt text aloud in place of the image.

Alt text is valuable for sighted users, as well, because alt text appears if an image fails to load. Include targeted keywords to help inform the user about the image. Keywords can also improve search engine optimization (SEO).

[Learn more about writing alt text](/m3/pages/alt-text)

![A DJ standing in front of music equipment with alt text underneath describing image.](https://lh3.googleusercontent.com/t3tFhLevEw65iO79_PoTla9X5XFVbrDYxs-t636rSXM5t5P4_bVTNy-B9DJ6ak-OsmxS0e8xveyBaPOMDQqm5vMKQLVdGzOkdgwBuaj4T6Jb=s1352)

*Use alt text to convey what the image is showing in an informative, short phrase.
Alt text example: A DJ performs a set under lights and lasers*

> 图像说明：A DJ standing in front of music equipment with alt text underneath describing image.

## Text color

### Essential and non-essential elements

Informative images have essential and non-essential elements. Essential information should have a 3:1 minimum color contrast for large text and 4.5:1 for small text.

![SIM card installation with essential and non-essential elements.](https://lh3.googleusercontent.com/aLtFr4RcRtd_ZtSsFw_92hseQtZgzGfhniyzvV4pyIMqoM6MxVzayLl2rzmMz1BVT3vm_q3nQDYzQGJ4N2tUF_la7lWmdvqD2OXayXFWDKE=s1352)

*The illustration contains both essential and non-essential information: Essential: The text meets all contrast ratios and size requirements Essential: An illustrative visual representation of the instructions that follows color contrast guidelines Non-essential: The decorative elements create background and personality for the illustration. They do not relay information and do not have to meet Material's contrast requirements.*

> 图像说明：SIM card installation with essential and non-essential elements.

## Text truncation

<!-- canonical tab URL: https://m3.material.io/foundations/writing/text-truncation -->

## Text truncation

Information should always be available to readers, even if text is truncated or wrapped.

### Background

Increased size of text, increased spacing between text, and translation into longer languages shouldn’t result in losing content. This requires designing for text truncation and creating designs flexible enough to accommodate any viewport size or increase in zoom. Some common methods of designing for larger text include text wrapping, increased height or width of components, and truncation with ellipses and hover or link.

### Requirements

Content, understandability, and functionality must not be lost when users modify their type settings. There may be exceptions to these requirements for non-Latin alphabet languages.

### Text wrapping

- “Wrapped” text extends from one line to another, increasing the height of the text container
- Text should be wrapped when it’s critical, to ensure understandability, or when there’s space in the component

![Body copy text wrapped inside a dialogue with an option to expand content.](https://lh3.googleusercontent.com/0CJAoN7oSpeug_gZG3QGQuzmUnqhdSdhoQm5lF8o8_iOTozizvyBXwwE8Becuap9U4fT7geYa3_Hdm7EMy1oGNOpsGINITfJIYrnfyz8U33d=s672)

*Wrap text, and if it still doesn’t fit, provide a way for users to see more*

> 图像说明：Body copy text wrapped inside a dialogue with an option to expand content.

![Body copy text wrapped inside a dialogue, cut off at the bottom, without an option to expand.](https://lh3.googleusercontent.com/_FIxkSfTskz6JUVchDGqKHoaPSrHfWVSS6sUlGjnxBIygpJnI29lNZ2dpy1uit6YVvL2TX0Clge4xqbtxwIY6fG-driSY9SWiBQFuUNy_pvb=s672)

*Don’t cut off text without providing a way for users to view it*

> 图像说明：Body copy text wrapped inside a dialogue, cut off at the bottom, without an option to expand.

### Height and width of components

- Some components can extend vertically or horizontally for more text

![Layout of UI- cards of different sizes organized in a stacked grid.](https://lh3.googleusercontent.com/4nHnWGvrVpiErMOf-WDMUBY0WEoiZov91utAL5UCR5AZ2CSbPpMq0KaeosJ0XZpHamjkbXbyXycS3Hi0S2LkQqa6TJEl7koiF0yUGwJeGQw=s672)

*Use flexible component containers that change size to fit their content*

> 图像说明：Layout of UI- cards of different sizes organized in a stacked grid.

![A stretched UI card with a small headline and a large photograph.](https://lh3.googleusercontent.com/DTwwU0HRZ896XYF6VH41g9JdfaXdkMlHHkQPUnl_Y4lV6qmM6IuNnFtSS9geGSkMwrExJqCLeFD4USlpiThoXAept5rsM0Js2RFhkJP4Fjny=s672)

*Avoid setting text size limits that don’t fit the space in a component. Use all space available.*

> 图像说明：A stretched UI card with a small headline and a large photograph.

### Ellipses with hover or link

- Truncated text can be replaced with an ellipsis if the text is available through a tooltip or link
- Links can be used when they’re contained in the text that’s truncated, and when the link displays what's been truncated
- If there's an ellipsis, but no way to show the truncated text, it is not accessible
- Note that this option can add difficulty for some people

[▶ 观看视频：Use links to reveal truncated text when space is limited, such as the ability to click a linked card to see an expanded view of its text](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwj5e7k2-GM3-Foundations-WritingAndText-Accessibility-1-v01.mp4?alt=media)

> 图像说明：A calendar with a cursor hovering over a day of the week displays a tooltip that reads “Tuesday.”

![On a multiple selection list, the marked checkbox’s label is truncated by an ellipsis.](https://lh3.googleusercontent.com/CwHej2EpGlIaELcffxD9ELKKHqflnMu-U2SqtWb3Uzi8Q-pKtFNH_JRCHsz0OhSP-x612Oohm8WGbjGw8LTmRmeB5eB8lxuXaxgVMBTzsZgMkg=s672)

*Don’t truncate content without providing users another way to see it*

> 图像说明：On a multiple selection list, the marked checkbox’s label is truncated by an ellipsis.

## Text resizing

<!-- canonical tab URL: https://m3.material.io/foundations/writing/text-resizing -->

## Text resizing

### Background

People with low vision or those who prefer large text must be able to scale up the size of text in a UI. This adjustment is often performed through a device OS setting or in-app option.

UIs should support a minimum text increase of 200%.

Most components behave the same when text is resized:

- Text and line height scale up proportionally, multiplied by scale value
- Padding remains constant at 1x the default size
- Spacing between elements in a component remain constant at 1x the default size

![Padding is the same on the top and bottom edges of the buttons.](https://lh3.googleusercontent.com/3BaPnc_1F05fVsfmqsAZF1ePjhkkPAZYB16DM5c8CupMFT_f1ycg8DI-hUhipTXup95dijbn2PCUWTjqqCjVWj7_s6boFkEvSVqHp0sCNzgI=s656)

*Button text displayed at 1x, 1.3x, and 2x scales. All have top and bottom padding of 8dp.*

> 图像说明：Padding is the same on the top and bottom edges of the buttons.

![Button text displayed at 1x, 1.3x, and 2x scales. All have left and right padding of 24dp.](https://lh3.googleusercontent.com/hroi1QBNFOZ-_6H2re7eLLTfrEAG2WBqM-XRMXlJgXKd0BU4gLWrFaIamCgSRzFvUjm6iLw0Eq51K9swK6gwKzfMDE9xBHlHwdbioXH6i448=s656)

*Left and right padding remains constant at 24dp as the text size increases.*

> 图像说明：Button text displayed at 1x, 1.3x, and 2x scales. All have left and right padding of 24dp.

When text resizing isn't controlled by the device OS, offer multipliers such as 1.5x or 2x to allow users to increase the text size. Using multipliers to scale text can result in values with decimals, but this approach is more feasible for implementation.

To calculate a font's size using multipliers, take the **default****font size** (density = 0) and **multiply it by the scale value**.

![Button with label text at 1x and 2x scale.](https://lh3.googleusercontent.com/N2ceZgFmUZw8XmPbgVryl7xrpilo1FO3uItn2iEDgG-pulCzCiD8N946ss46JbBZf_RGCuSvyNBYM9rDL599pL5mLNnVgTGyiLb43Ye_poaZ=s1352)

*For example, if a font is 14pt at 1x scale, then the font size should be 28pt when enlarged to 2x scale: (14pt) x (scale value 2) = 28.*

> 图像说明：Button with label text at 1x and 2x scale.

Components that don't include text, like progress indicators, checkboxes, or radio buttons, aren't affected by text resizing.

![Icon button with the icon shown at 1x scale and incorrectly at 2x scale.](https://lh3.googleusercontent.com/u2-9xS4ZnVWX7VYnWV3tRkwQ4ciHTLAWUmlSD2l-vcFW1g4cHcu7pqxl1PipdwTPICW98jDl2CIqf3QqMXVDbdtPDGM2JDNtBbOrIMsr1o8vCQ=s1352)

*When designing for text resizing, don't resize components without text*

> 图像说明：Icon button with the icon shown at 1x scale and incorrectly at 2x scale.

![Menu with labels at 1x scale.](https://lh3.googleusercontent.com/q6pOBwfozUeV7GJIzMO1_d58VqcmKBbxtYETIll4e-W_huVs5XE8QG-0rq7xXIeNcnv9pFO7AVSymKMgsX_XR35oaTZhoDrSGWH1dYQDTuu6sA=s1004)

*UI text displayed at 1x*

> 图像说明：Menu with labels at 1x scale.

![Menu with labels at 2x scale.](https://lh3.googleusercontent.com/VzM_T029jM0zajQ4bnwEz1HGERk-9htrEe2fX1h7-l_-sKpyQpPOU1n8TxGD-PBOTTT4JIC0JxZ1gMGSoz1ZOzVYMWwMxqIQIY_Xti7zh9k=s1004)

*UI text displayed at 2x in which only text and line height is enlarged; the padding between components remains the same as in the 1x UI.*

> 图像说明：Menu with labels at 2x scale.

### Designing for large type

Large type is used regularly by people with low vision and those with difficulty processing written words. They tend to increase text size:

- To make it easier to read
- To limit interruptions and focus on one task
- To avoid overwhelming their senses

Use these methods to design a product to handle large type properly.

![Menu with labels at 2x scale.](https://lh3.googleusercontent.com/6TPclHPCmE9DpKmpnGE7GOlb4FTVeWyjegnDe27VqPqfhY0fwx_YTEI1kUEa_q7ZlcZsTlDvOjDyKKAZmM3fBysZJ2W34Mjgc56Gc3DBHOEJ=s1004)

*Text that is too small and dense can appear overwhelming and difficult to read*

> 图像说明：Menu with labels at 2x scale.

![Menu with labels at 1x scale.](https://lh3.googleusercontent.com/4zRl5Pfuj9Kf3V3Zv-6yzvJ6ZSIZFKuZdpLVp7cQY2eygYnhQwLTjuCUWEoNNKJod5cjaHj_jmdir5t_CYtthw_s0e4c5LgZavBgVtqLK93Q=s1004)

*Larger text can help people focus on one decision at a time and improve understanding*

> 图像说明：Menu with labels at 1x scale.

### Methods

Avoid common text resizing issues by increasing container size, reflowing layout, enabling scrolling, and adding tooltips.

![Side by side of 4 commonly found issues when resizing text up.](https://lh3.googleusercontent.com/303USmALV832X7MmKKLlUAXRg0orDqUnSrPeOF2Z0xj5sdarhh_oI7OB-GQRLcsW7_53fzVVIxgIctdnENzk3G9zg8WNODdwDYOyetfLhlA=s2048)

*Unresponsive container; unintentionally clipped text Unresponsive text Overlapping elements Unwanted truncation*

> 图像说明：Side by side of 4 commonly found issues when resizing text up.

#### **Increase container size**

Resizing containers can prevent text from overlapping, clipping, or truncating.

Consider how text might reflow in a way that allows the eye to follow the end of one line to the beginning of the following line.

#### **Reflow the layout**

Consider reflowing the layout, especially when components grow very long. To accommodate larger text, components can be stacked on top of one another, rather than fixed side-by-side.

![left: buttons placed side-by-side. Right: buttons stacked on top of one another.](https://lh3.googleusercontent.com/Hm0fXWfK06D5FUl3srTTR0y3TI9OkCPMN_Q06ZJ402c52lFS1J_4jFHKe1Zz8NRh5_B4BKlEB4sInbLHVpwIBkpQaLGaNerOVsar2WfId4o=s1352)

*UI displayed at 1x: buttons positioned side-by-side in a standard layout UI displayed at 2x: buttons stacked to fit the limited horizontal width after text is resized*

> 图像说明：left: buttons placed side-by-side. Right: buttons stacked on top of one another.

#### **Enable content to scroll**

When long strings of enlarged text don’t fit on one screen, consider adding a scrollbar to provide access to more content.

Vertical scrolling is preferable to horizontal. Users should only be asked to scroll in one direction, rather than both vertically and horizontally.

![Dialog with a lot of text at 2x size. The text is cut off but accessible when scrolling.](https://lh3.googleusercontent.com/Q-PwrfShhW0xdZ4lKFdrsMbvURSfJkqF3yHcNmRFeU9Um7day8FQHLZRFhpFW1ZJjaqsekc2dYtBl6MjDu53kuXeqU3CbkldA1AAhv6TwK4=s1352)

*Some screens may not be able to resize and display necessary content. In this situation a scrollbar can be used to access more text.*

> 图像说明：Dialog with a lot of text at 2x size. The text is cut off but accessible when scrolling.

#### **Use touch & hold tooltips to provide enlarged labels**

Some components, such as app bars and navigation bars, position text in spaces with stricter space and character limits. In these situations, you can add a tooltip to display enlarged content in the UI.

In this case, the text size in the component remains displayed at 1x while the scaled up text is displayed in a tooltip on touch & hold.

Tooltips are the best choice for displaying enlarged text in:

- Top app bar
- Navigation bar
- Navigation rail
- Tabs, when fixed to the top of a screen and don’t move off-screen upon scrolling

![Tooltip on navigation rail displays scaled up label text.](https://lh3.googleusercontent.com/XZBNIbqYCUfJ8mqQbXPSVwIQIVRkYFWoYTGc-71yaeFXpIpRep0WFl-uyY-LKHoy-yNymGtmZkhQMG4-MAcYyx1SyDlgCiYLc-NUMh_NgQUD=s1352)

*Scale up text in an adjacent tooltip to maintain space in a UI for consuming content.*

> 图像说明：Tooltip on navigation rail displays scaled up label text.
