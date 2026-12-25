# Design for watches

> 来源：https://m3.material.io/foundations/watches ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

Watches have special design considerations and interaction patterns

_Updated: 2026-07-17T05:36:26.485Z_

## Overview

<!-- canonical tab URL: https://m3.material.io/foundations/watches/overview -->

## Resources

| Type | Resource |
| --- | --- |
| Design | About M3 Expressive |
| Design | M3 Expressive on Wear OS |
| | Figma Design Kits for Wear OS |
| Implementation | Android Developers: Wear OS |
| Implementation | Jetpack Compose for Wear OS |

## New in GM3 Expressive

Design expressive layouts for watches with harmonious shape, animation, color, and typography treatments. All examples shown here are based on Material for Wear OS. [More on M3 Expressive on Wear OS](https://developer.android.com/design/ui/wear/guides/get-started)

### Designed for round screens

A new shape system with edge-hugging containers and buttons creates variety and visual balance on round screens.

[More on shape system for Wear OS](https://developer.android.com/design/ui/wear/guides/get-started/apply)

![Watch screenshots using rounded buttons, progress bars, and page indicators.](https://lh3.googleusercontent.com/iFHcTKgSUjhAuZJ7pUMwBaLpUk3wNxxr4JLPrTxOgDiRosnsGpTlWMKVGY8Oqta1H-On6wgsqfJy8v3G6aS9sd-YnMiRNzZxvqOMJIe4QG_CzA=s1004)

*Controls for smartwatches can adapt to the form factor*

> 图像说明：Watch screenshots using rounded buttons, progress bars, and page indicators.

### Expressive motion & springs

A new physics-based system makes interactions and transitions feel more alive, fluid, and natural.
[More on M3 motion physics](/m3/pages/motion-overview/how-it-works)

[▶ 观看视频：Use motion to make interactions intuitive](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmq5i6utk-Platforms%20-%20WearOS%20-%20Overview%2002%20-%20IA%20-V01.mp4?alt=media)

> 图像说明：A settings screen scrolling through options.

### Shape morphing

With shape morphing, controls respond to show interaction. Containers change corner radius.
[More on M3 shape morphing](/m3/pages/shape/shape-morph)

[▶ 观看视频：Selected buttons change shape to show interaction](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmq5i6n4r-Platforms%20-%20WearOS%20-%20Overview%2001%20-%20IA%20-%20v01.mp4?alt=media)

> 图像说明：A number pad with buttons morphing from rounded to squared as they are pressed.

### Rich color

Dynamic color and deep tonal palettes are applied in a system of color roles to create depth and variety.

[More on color for Wear OS](https://developer.android.com/design/ui/wear/guides/styles/color)

![A media player on a smartwatch displaying a song title, artist, and playback controls.](https://lh3.googleusercontent.com/LYoxZOkQLEtMnTkcRGPANIQLnYKt-TwT8YZJPMqJ9zlCtGayqDifESfCBAuLnSILkDoiBRs3Oe1ENywBS1DIgmKOG86a8i4mjG3x8X85P5C0=s1004)

*The color system includes three main colors and specific color roles to create depth and variety*

> 图像说明：A media player on a smartwatch displaying a song title, artist, and playback controls.

### New type roles

Along with an updated and optimized [type scale](https://developer.android.com/design/ui/wear/guides/styles/typography/type-scale-tokens), new styles serve specific use cases for watches:

- [Arc](https://developer.android.com/design/ui/wear/guides/styles/typography/apply#arc-styles) text for curved titles
- [Numeral](https://developer.android.com/design/ui/wear/guides/styles/typography/apply#numeral-styles) text for bigger, stylized text

[More on typography for Wear OS](https://developer.android.com/design/ui/wear/guides/styles/typography)

![3 smartwatch screens showing a fitness tracker, a timer, and a calendar notification using Roboto Flex.](https://lh3.googleusercontent.com/iiFryWABagzLZK6P7qJNEy1n7ra5OKz5wyvYLasO3ruVwPAxfIPPI5F8xVTdEoYO2NtO2bw3KX4aQJij2meb44X2Y-o2gp7Pal_LFVa3kqpPMA=s1004)

*The baseline type scale is optimized for round screens to keep text legible in a compact space*

> 图像说明：3 smartwatch screens showing a fitness tracker, a timer, and a calendar notification using Roboto Flex.

## Foundations

<!-- canonical tab URL: https://m3.material.io/foundations/watches/foundations -->

## Resources

| Type | Resource |
| --- | --- |
| Design | Get Started with M3 Expressive |
| Design | UI Design for Wear OS |
| | Figma Design Kits for Wear OS |
| Implementation | Android Developers: Wear OS |
| Implementation | Jetpack Compose for Wear OS |

## Anatomy

### The watch face

Watch faces display the time, as well as  other information and can provide access to other functions through apps and tiles.
They can also include complications, self-contained details that can show contextual info like heart rate or progress.
Ongoing activities on the watch face show in-progress actions, like a stopwatch countdown or a workout timer.

![A watch face with hands showing analog time readout, and complications showing the date in a calendar, heart rate, water consumption, and weather.](https://lh3.googleusercontent.com/QynUNAdCCr-QLmW-koib5luifjwTbEqkZ9x8Vp38trWRWi-LrYe4uj6VO-YhVHBAbSD-CU0N6gZnNLVoszmJUMuE7-uCq319dYgRl7L0RCaJpQ=s656)

*Complications are details on the watch face that can be customized for style or function*

> 图像说明：A watch face with hands showing analog time readout, and complications showing the date in a calendar, heart rate, water consumption, and weather.

![A watch face with an entry point for an ongoing exercise activity.](https://lh3.googleusercontent.com/4W6SUkNORrRMj6GcGU5co6IfvitfgvBveWtx8KL5z_1OuAwJgZ_NBGvPmFxiQvZCVldJ3tCiOq5GXG3ivcpVGg0wu8X-R8hINT0vPngPdjA=s656)

*1. Ongoing activities , like timers, media players, or workouts, can be accessed from the watch face*

> 图像说明：A watch face with an entry point for an ongoing exercise activity.

### Physical buttons

Wearable devices can have a variety input surfaces, which include physical buttons and controls.

![3 watch faces with indications showing the locations of a rotating side button, system button, and multifuction button.](https://lh3.googleusercontent.com/au6PeHicfQAYIrdAZp9_3IvSn1uRENiW2zoAjLB100TU2SYhErwt1zFcQUWClZDUTVfFRZphnnLTPv4-Fe8dW5uAnZQsJNizH-9wSZLQs8o=s1352)

*Rotating side buttons: Used for volume control, or to scroll through options or lists System buttons: Dedicated to OS functions like powering on and off, and cannot be customized Multifunction buttons: Used by apps for custom actions like starting and stopping a stopwatch*

> 图像说明：3 watch faces with indications showing the locations of a rotating side button, system button, and multifuction button.

## Design principles

- Tailor layouts for different screen sizes with [adaptive design](https://developer.android.com/design/ui/wear/guides/foundations/adaptive-design)
- Design for short interactions to conserve battery
- Focus on one or two tasks at a time rather than a full app experience
- Test designs in situations that involve movement to make sure the design is usable at a glance

![Calendar screen with date, time of dentist appointment, and more button.](https://lh3.googleusercontent.com/my9JF4qsThdrS7MZ680cUOpmtNBSEEvefcEvxvB_cm781MeDevx0KdxBJzfSq49XhKFjAzqU1egasQBAoEzT528mdu0IU4iLbknAvl2kx7WQ_Q=s1004)

*At-a-glance views allow people to quickly see calendar events*

> 图像说明：Calendar screen with date, time of dentist appointment, and more button.

![3 columns with times, dates, and appointment names cut off.](https://lh3.googleusercontent.com/m0CHcXlps6h09EtPv-nefK3so127iNU2KeruVg-eoTks7wXfFvjjEzFcr62xPyl5eSB0m8XMiYcmLaWPLYSCiWSSBpKnIFDFLBa904pKwL2wiw=s1004)

*Don't create complex and detailed apps such as a calendar grid*

> 图像说明：3 columns with times, dates, and appointment names cut off.

### Always relevant

Watches are always with people. Consider how to update app content based on context, such as time, place, and activity.

![A map search for a garden’s location on a watch and on a phone.](https://lh3.googleusercontent.com/yEtE6sF0dyXu3Pg4a1lU_kU3LpaJZ3a9CT16LNKZGcCi5afFOMuPdNbVU25EJYvxmuYYo_nlBYdeHpqH5FidGJAFEkD27pRCye6OXj43nQBm=s1352)

*Navigation on a watch complements the experience on a phone*

> 图像说明：A map search for a garden’s location on a watch and on a phone.

### Works offline

Design for slow connections and offline use, such as exercising and commuting.

![2 watches: 1 with offline music downloads list. 1 with a dialog about no internet connection with dismiss and accept buttons.](https://lh3.googleusercontent.com/U9wu3zQA5hPEojgyKGCC31u3GFP0CUVLnkD5ucK1oNJCJs6S_-NszIW-uIREC8ScDyk01gUQVLQXaZXZU2ipkreiaT-eeW6bJSEFGtAQpwLF7Q=s1352)

*The network state can be communicated through: An offline icon A dialog*

> 图像说明：2 watches: 1 with offline music downloads list. 1 with a dialog about no internet connection with dismiss and accept buttons.

## Interaction patterns

### Cross-device experiences

Watches are often dependent on connected phones for functionality or complex interactions. In some cases, a watch and a phone are used together to accomplish different parts of the same task.

Consider how experiences can be consistent and complement the strengths of each device.

[More on multidevice development for Android](https://developer.android.com/multi-device-development)

![A contact entry shown on a phone and a watch, with options to call or message.](https://lh3.googleusercontent.com/Lalk8n7Zn-H8mFydQB9vB-2NecTTSpvelf0b4SjE2G0QL70UupMTKoJiNy37rBL-MToG2oPOlacuKDkzfFZhWf57Qo49e0ImNo9-NbZkePPP=s1352)

*Consider which actions are appropriate for each device*

> 图像说明：A contact entry shown on a phone and a watch, with options to call or message.

### Always on displays

Watches can have always on displays, which allow ambient content to be shown when the watch isn’t in use.

This are especially helpful for ongoing experiences like a timer or a workout that should remain in view. Because they remain on the screen for long time periods, consider limiting the number of pixels that are illuminated.

[More on always-on apps and system ambient mode in Wear OS](https://developer.android.com/training/wearables/always-on)

![A watch face showing progress through a task and the current time.](https://lh3.googleusercontent.com/rDOkPlDT7UvclfWblyXEijiDgrVyLNPz3WEuqpPaO8tJs50AbgjmhsLOdmrajkLa6hclYuSdCIdBaSZrSyILqtMmB4Ee84oRcDu-K_2rFb6tlQ=s1004)

*Limit the number of illuminated pixels for a display that's always on*

> 图像说明：A watch face showing progress through a task and the current time.

## Styles

<!-- canonical tab URL: https://m3.material.io/foundations/watches/styles -->

## Resources

| Type | Resource |
| --- | --- |
| Design | M3 Expressive on Wear OS |
| Design | Typography for Wear OS |
| | Color for Wear OS |
| | Motion for Wear OS |
| Implementation | Android Developers: Wear OS |
| Implementation | Jetpack Compose for Wear OS |

## Typography

GM3 Expressive adds two type styles specially designed for watches. [More on the type scale for Wear OS](https://developer.android.com/design/ui/wear/guides/styles/typography/type-scale-tokens)

### Numerals

Numeral text styles display numbers, usually only a few digits at a time. This text can take on more expressive properties at larger display sizes without the accommodations usually required by text that must be localized.

![A watch face with an indication for the numeral text style used to show the time.](https://lh3.googleusercontent.com/F-RdZvNZGUPqBxtszqvkoUmCwC2cNaB1HYrSWmfNYw8IBb3pjivLf18gKR2Ax51JLWKl942YzSndMk53WaYxA1lM4DS85uD6hqK3DYP7GAc=s1004)

*Numeral Large*

> 图像说明：A watch face with an indication for the numeral text style used to show the time.

### Arc text

Arc text is specially designed for text following a curved path on a round screen, such as page titles, confirmation overlays, or a call to action. It optimizes character spacing for text displayed along a curve at the top or bottom of a round screen.

![A close-up of a watch face with arc text showing “check your phone” hugging the bottom bevel of a round screen.](https://lh3.googleusercontent.com/DuGiGWGRA5rc1iqJYkgEVYy0VultosSTy6nvLHFAxMlaf5s9ITi18OlxKyD1esFlHxkE64Xk90ZHj7VJd0ljH9xXxxxUPlmJg8us1R9Ii9o=s1004)

*Arc Large*

> 图像说明：A close-up of a watch face with arc text showing “check your phone” hugging the bottom bevel of a round screen.

## Color

Material for Wear OS provides a custom [color system](https://developer.android.com/design/ui/wear/guides/styles/color/system) to create vibrant experiences and clear visual hierarchy.

### Build from black

Watches are designed with a black background, instead of the tinted background that phones use.

![2 watch screens showing sleeping app and a number picker.](https://lh3.googleusercontent.com/6qseJu2jlSnRMxlP64yQ2U_s0h2AUiN44W2cEdRZZE47OuXjC58HbwdJDlLQud7Y7sk2hhr6nWFzHmC-nJmAWMUDzT_E1r7f0H7Jy657eIXG=s1352)

*Watches use a black background to conserve battery*

> 图像说明：2 watch screens showing sleeping app and a number picker.

### Color roles

Since watches are used throughout the day, color tokens for Wear OS are specifically tailored for dark themes in low-light environments and light themes for daylight environments.

[More on color roles for Wear OS](https://developer.android.com/design/ui/wear/guides/styles/color/roles-tokens)

![3 examples of “Accept” and “Decline” buttons that are legible.](https://lh3.googleusercontent.com/vj9v5FJDOTjX-FlU_Komg286sbbtpeRk21kFgbJ1x6aOH1W6RNz8qb4Ib36ckZ9UowpbW-3VZXiDpc2nHVK_Puktw88eC2Nh1Sw5BXzRSmoc=s656)

*Buttons with (2) on primary on (1) primary and (4) on primary container on (3) primary container stay legible as the contrast level changes*

> 图像说明：3 examples of “Accept” and “Decline” buttons that are legible.

![Buttons with (2) primary dim on (1) primary or (4) primary dim on (3) primary container become illegible as contrast levels shift](https://lh3.googleusercontent.com/4AfYsOYHkxJzlEeFW7a946zC8ZfgobXuN_NhLhYhSSZcIlyPvFfp3NNPKiTmy6yNW1Mhhb65T6u6iyjY-OVaR5xP4g0zXP-tHybBScNoqnePow=s656)

*Buttons with (2) primary dim on (1) primary or (4) primary dim on (3) primary container become illegible as contrast levels shift*

### Recommended color combinations for Wear OS

Below are some common color pairings that can help establish priority, function, and elevation.

- Use **primary dim** to highlight important elements and **tertiary** to provide standout feedback, such as tap responses
- When the main action isn't clear, use **tertiary** and **primary** for main actions and **secondary container** for complementary actions
- Use **secondary** and **primary container** to show two equally important options or containers, while maintaining contrast

![Three buttons, with the center one in Primary and side ones in Primary Dim.](https://lh3.googleusercontent.com/TluyI6zn3-LaQA4FqwWXdpbCDyVQtYnIsfI2AWJiSX7XgU7iWi1wLn8-cNkZrl_fAdCb5f97Lnon8XVtqcHGavhjyY5G-6FGXLd2eIx8iwPF=s656)

*Primary Primary dim*

> 图像说明：Three buttons, with the center one in Primary and side ones in Primary Dim.

![A number pad with most keys in Primary Dim and the pressed key in Tertiary.](https://lh3.googleusercontent.com/5uOrjGrXKSeQo293ceopskdHB9tUHf7CQ935k51utGwY4t5exdsguDk7b5ze7xYmcV0HKXxviBn4c8viHWaG0VWMc4JN95op-m6Nu5m_x-31=s656)

*Primary dim Tertiary*

> 图像说明：A number pad with most keys in Primary Dim and the pressed key in Tertiary.

![Call button in tertiary color, open button in primary color and open on phone button in secondary-container.](https://lh3.googleusercontent.com/W2loByNiGs2eiEE3mKUtECU-84JkyDPkrrhmHW2WMwomOVRduznQ_xCYW4nEuGRBlmNW1yqU3bCbFPkKZYVZS11jkXlK43Yb1horuSzzvcUa=s656)

*Tertiary Primary Secondary container*

> 图像说明：Call button in tertiary color, open button in primary color and open on phone button in secondary-container.

![accept button in primary and delete button in primary container.](https://lh3.googleusercontent.com/4Na8d7tvS9Y5ktr7nPSTl8yO7s3O1QIL5gEC0I4-a8_rW6N-dFT7TeS4QFE9tF1B4lpaZVqE6pb9RWXGMyk3EUK8qSl1PdGZsnVq2nqOoGZw=s656)

*Primary Tertiary Primary container*

> 图像说明：accept button in primary and delete button in primary container.

![Plus button in primary color, date button is in tertiary color and appointment summary is in primary container color.](https://lh3.googleusercontent.com/AHy2sQipxco8t5DwjBRk37kn1Ua09nZSrzMK93D_BjUjt15NKTroi5qVflo6OTxFn9Ctr-y7AdpiatRNnQi1Te0JvM8jH_4-18r94Qw_ywpI=s656)

*Primary dim Tertiary dim*

> 图像说明：Plus button in primary color, date button is in tertiary color and appointment summary is in primary container color.

![Bicycle button in primary, weight button in tertiary dim.](https://lh3.googleusercontent.com/VBTJqQ7wtBP69HrMfSPICdJBHHdeCNLAlE1bXRto8Ya8-SwGEeNXbrJgIjJQaj7_zom90LRZvu_xlsTUicXB99PF8Yndezt5G_aqtCCtpQlO1Q=s656)

*Primary Tertiary dim*

> 图像说明：Bicycle button in primary, weight button in tertiary dim.

## Motion and transitions

Expressive motion makes interactions feel more alive, fluid, and natural. Use transitions give intuitive feedback to show how an app works, such as standard patterns for changes in state or hierarchy.
[More on shape and motion for Wear OS](https://developer.android.com/design/ui/wear/guides/get-started/apply#shape-motion)

[▶ 观看视频：Use expressive motion to show items selected](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fmq5ib9cq-Platforms%20-%20WearOS%20-%20Overview%2002%20-%20IA%20-V01.mp4?alt=media)

> 图像说明：A settings screen scrolling through options.

## Haptics

Haptics are tactile effects used to grab a person’s attention for something important, or add emphasis to an interaction on the screen. You can use haptics to provide responsive feedback to scrolling and selecting items from a list, or controlling volume.

Use system-defined patterns and tokens (when available) to reinforce interaction expectations. Synchronize haptics with UI motion and sound to provide richer feedback.

- Use stronger haptics for key interactions, such as a payment confirmation
- Use subtler haptics for precision interactions, such as scrolling through a list

[More on haptics for Wear OS](https://developer.android.com/develop/ui/views/haptics/haptics-principles)

![2 watch faces with lines indicating haptics for a payment being accepted and scrolling through notifications.](https://lh3.googleusercontent.com/ZxOEvNe7_s2ordVC5ug1uxc8C5hFOGG04gvQuXxYAYTAAfQ_P9lcpJ0IBJpeSGYtJDk2P8mDquEXb3DZjifq2hsxaQmc3H6CMz3CeZKQ-vQ=s1352)

*Use stronger haptics for key interactions and subtler feedback for precision interactions*

> 图像说明：2 watch faces with lines indicating haptics for a payment being accepted and scrolling through notifications.

## Layout

<!-- canonical tab URL: https://m3.material.io/foundations/watches/layout -->

## Resources

| Type | Resource |
| --- | --- |
| Design | Wear OS common design layouts |
| Design | Adaptive layout for Wear OS |
| | Figma Design Kit for Wear OS Apps |
| | Figma Design Kit for Wear OS Tiles |
| Implementation | Android Developers: Wear OS |

## Layout principles

![A social networking scrolling screen showing Followers, sorting and search.](https://lh3.googleusercontent.com/fmQJVXQLqEyqENJm3QfTvQPH4lG__0qSF3y8ggUEt9U6uWT25SAwMJtjVAHzKmYJd958W7Cp5GnkwKssYNkk1eNXEF3Rr_U0fjIj05PC2C4a=s656)

*Prioritize content Place the most important information at the top of the screen.*

> 图像说明：A social networking scrolling screen showing Followers, sorting and search.

![An audio interface showing headphones are connected with volume indicator and controls.](https://lh3.googleusercontent.com/ms73vosvY71JG7SnbYWcC4KBS7gXF3IP70bGrn5b54x0gfNA9WVqxCQB81iWqIY17sxCHhjRPDlHQkr0UaVSzvLoKITGHVU3uL1aVV0nuCc=s656)

*Limit choices Reduce the number of actions to prevent decision fatigue. Focus on critical tasks to help people get things done within seconds.*

> 图像说明：An audio interface showing headphones are connected with volume indicator and controls.

![A dialog confirming device access to call log and contacts.](https://lh3.googleusercontent.com/y-TqKdPQa4jZk2pxI2b8_Cs8C_9gsDOMUTUJyFHE4zTNfI062_vBtq9RpcbDu3oNLerf4VEaFXcOTGv--TRgwcQ56AvvgL7R9qF2x6iPCDAX=s656)

*Simplify navigation Use a clear, shallow hierarchy so people don't get lost in complex menus. Aim to display content and navigation inline.*

> 图像说明：A dialog confirming device access to call log and contacts.

## Standard layouts

For scrolling and non-scrolling apps:

- The time is shown on most app screens
- Edge-hugging buttons are used for round screens
- Show an indicator if more content is available on a scrolling apps

Wear OS offers [Figma Design Kits](https://developer.android.com/design/ui/wear/guides/get-started/design-kits) for standard layouts, with components, styles, and variables.

![A watch screen showing a social media app and a watch screen showing a timer with element indicators.](https://lh3.googleusercontent.com/U25sIU53E-mEpMxmFd7blmQ4qzxrNokrEZkqAt400lgD35FTzz4b8LaNmjIDNDt_bQTnn9RadL5kILe2Ssx3xB82OWO2u7vhM44pPXY2fQUT=s1352)

*Time text Page title Scroll indicator Action button*

> 图像说明：A watch screen showing a social media app and a watch screen showing a timer with element indicators.

### Non-scrolling layouts

Non-scrolling layouts are for focused tasks or single-screen interactions where all content fits within the display, such as:

- Media players
- Pickers and switchers
- Fitness tracking screens
- Confirmation dialogs

[More on non-scrolling layouts for Wear OS](https://developer.android.com/design/ui/wear/guides/surfaces/apps/layouts/scrolling)

![A non-scrollable timer with current time 9:30, timer set for 00:25:52, and a start button.](https://lh3.googleusercontent.com/5Skx1ib0dw_WG9CAJI4Ar02Y3IkJsbzdN-zjHMAnP0BZFuluc4gJW_klSLx5eDTdHnKKzKLcmeyKn7EcffZTJwWfuTNsmpzxKXoyPJMnL3Zf=s1004)

*Use non-scrolling layouts for focused tasks like a timer*

> 图像说明：A non-scrollable timer with current time 9:30, timer set for 00:25:52, and a start button.

### Scrolling layouts

Scrolling layouts can show content that exceeds the screen height, such as lists or dialogs. These might include:

- Message threads
- Contact lists
- Menu options

[More on scrolling layouts for Wear OS](https://developer.android.com/design/ui/wear/guides/surfaces/apps/layouts/scrolling)

![A scrollable layout with current time, search button, 1st follower and avatar on screen, and two followers off screen.](https://lh3.googleusercontent.com/AUila-e4IJkydgvDg48gaoYD3HOsJOBTgJaXwvmcrf3zZbrzFJd4TL4Ii2zFQ_b8RCvfDpDOFE-4JzKVfwTeuIj0KsNkh3BOaU5XM7p4L5ad=s1004)

*Lists use scrolling layouts to show additional options*

> 图像说明：A scrollable layout with current time, search button, 1st follower and avatar on screen, and two followers off screen.

### Tiles

Tiles (or widgets) are designed for glanceability. Use them to show timely updates or to help people perform frequent tasks quickly, such as checking progress towards a goal or viewing the weather.

Tiles are accessible with a swipe from the watch face. They have a fixed screen height and don't scroll.

[More on tiles for Wear OS](https://developer.android.com/design/ui/wear/guides/foundations/common-layouts/tiles)

![Icon buttons for meditation, running, cycling, and a More button](https://lh3.googleusercontent.com/_Jd9n5XMg8sU-mdGeU0QNGUl1735uUdHeCFcMe0XbnH0LGH3DENj-6FKtbw01hT7_QH2X_3_5_SgepeXqJGkw_qOdHRNYDULi3JC0zGdCFfC=s1004)

*Use tiles for quick access to to a few key options*

> 图像说明：Icon buttons for meditation, running, cycling, and a More button

### Notifications

Notifications can be expanded to offer more interactions, such as replying to a message, opening a location on a map, or playing a song.

Wear OS provides notification templates for instant messaging and calendar events.

[More on notifications for Wear OS](https://developer.android.com/training/wearables/notifications)

![A message notification shown in a drawer with dimmed notifications above and below.](https://lh3.googleusercontent.com/-7WNDY48mpCusaQwh__fng0PAkoG3lTHkqjdHjiJq6dcqmIBHUE6ADkk2-FJGA1DOsWBTM4Od27W-AfEW_eiOEzE-ZtDNLh7AHvcbzB8p-4F=s1004)

*Notifications should offer easy access to more interactions*

> 图像说明：A message notification shown in a drawer with dimmed notifications above and below.

### Adaptive layout

Adaptive design allows apps to adapt to different screen sizes and device contexts. On Wear OS, this means apps scale and reorganize to maximize the available space on both small and large round displays. [The Material 3 Compose component library](https://developer.android.com/jetpack/androidx/releases/compose-material3?_gl=1*1ntglil*_ga*NzMzMjg1Nzc1LjE3NDg5MTM2NjI.*_ga_QPQ2NRV856*czE3NjQ3MDkwMjUkbzc2JGcxJHQxNzY0NzEwNjAyJGo0MCRsMCRoMA..) has built-in adaptive behavior.

- Design for small screens first: Start by designing for the smallest common screen size
- Use percentages: Define margins and padding using percentages rather than fixed pixel values. This prevents clipping and ensures content remains centered and proportional as the screen size increases.
- Add value on larger screens: Use the extra space on screens larger to show more content, such as additional buttons, text lines, or data visualizations
- Test all font sizes: Font scaling and accessibility settings such as bold text may cause changes in the size of UI elements

[More on adaptive layout for Wear OS](https://developer.android.com/design/ui/wear/guides/foundations/adaptive-design)

![5, 10, and 15 minute alarm buttons plus an edge-hugging more button.](https://lh3.googleusercontent.com/t_A1YTarwog2kToGUsEdcdtZ5GQNvxtxQk6IpnoEKJjviDxdvDHqli9X-kRi8Bbx_FfwusLHRsl-8MrlhMugDgsklegjut1REzXjAEvpaSk5yg=s1004)

*Design for small screens first, starting with a 192dp size watch*

> 图像说明：5, 10, and 15 minute alarm buttons plus an edge-hugging more button.

![5, 10, 15, 20 &amp; 30 minute alarm buttons plus an edge-hugging more button.](https://lh3.googleusercontent.com/GyB7Va8FQKKFHFxVVduNRrESTxzJaWpIdLYd6kk8IA2bO2G1qSmoQEbDVGbKqcz8LbJGzea4Gi2rn1PGI-QKEheyHVey20T5pPRveLPRrs6E=s1004)

*Show more content on devices that are larger than 225dp*

> 图像说明：5, 10, 15, 20 &amp; 30 minute alarm buttons plus an edge-hugging more button.
