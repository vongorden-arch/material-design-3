# Notifications

> 来源：https://m3.material.io/foundations/content-design/notifications ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

Notifications help people see information they need or want at the right time

_Updated: 2026-07-17T05:27:18.520Z_

## Tab 1

<!-- canonical tab URL: https://m3.material.io/foundations/content-design/notifications -->

Notifications should:

- Be about the user, not the product
- Be precise, timely, actionable, contextual, and relevant
- Give users easy controls to opt out
- Not be used to send unsolicited ads

![Material Design illustration](https://lh3.googleusercontent.com/fRphOnwf-IOvP7u8gZePGccZ4RpT4HTSXTP_3_9YJF5RvouaUK6OrBxwIaJpPCrYLCwaqAdYFE32YReAQx6IRzi0rdZqiicBKoAAGBE1n20Q=s2048)

### Put important information at the top

Put the most important info at the beginning and make it easy to understand. People skim rather than read, often in an F shape. When it makes sense, try to move the most critical information to the front of sentences, rather than the end, where it may get overlooked or truncated.

![Three notifications from Google apps that include the point of the notification in the header.](https://lh3.googleusercontent.com/6F_1WhvsnfQaMLkOGlrtnxQSdMAP885Yg1l5YI4Ij6vcairWkyY2YR7OJARbybsFqu8N6N5UE07-O0xXMm0HEWSEhm1ygf7LTdPSFojfNEs=s656)

*Prioritize the most important information*

> 图像说明：Three notifications from Google apps that include the point of the notification in the header.

![Three notifications from Google apps that include app names repeated in the header, instead of important information.](https://lh3.googleusercontent.com/oWaLFfRyU5W1wGMrk62ym_kKOnXr6evluu8FJB7jZzWdz_7lItEsc-HMRieWZ8MyCmcVZg_aIKo59x0t0ubo_FzN31m1vykFj_MPGSVuSdI=s656)

*Don't waste characters on app names, niceties, or unimportant information*

> 图像说明：Three notifications from Google apps that include app names repeated in the header, instead of important information.

### Tell users what they can do

If you’re prompting someone to take action, make that clear. CTAs should be concise, specific, and actionable. If you know what motivates people to take action, add it.

![Two notifications from Google maps that include actionable information in the header.](https://lh3.googleusercontent.com/LJittFnfuMGfGD6g8jdt0SUXHP-v51PNeCB6VAi5YC5x7Cb62j_RsnN_7gcSxBsEQQg8ZSD7FwcfvaZVl1s6rHDPzUDesUD7yirdaRF-U34=s656)

*Clearly guide the user to their next action*

> 图像说明：Two notifications from Google maps that include actionable information in the header.

![Two notifications from Google apps with non-actionable headers.](https://lh3.googleusercontent.com/nLve0HVwMyptBhd0vsdoIRaUkTyenbTKRD5lrXzs3OJbVDDYI0OiaJf01tx97kCndgmf8PPFyaxBXZoxf3OwrIVEeEl4uhJRqEdkZruo5aulDA=s656)

*Don't bury next steps*

> 图像说明：Two notifications from Google apps with non-actionable headers.

### Make it relevant and personal

A notification shouldn’t be sent to everyone. The more you broaden the audience and the message for a notification, the more you risk being irrelevant. Consider user segments, in-app behavior, and personalized information to make sure notifications go to people who will benefit most from them.

![A Google maps notification in Memphis, TN that’s personalized to the user’s location downtown.](https://lh3.googleusercontent.com/tdAbT8W3s1hV_4RCS6Fsf1reBlgTOL5RbyPr6FWaAvobRkaKpWmbXgHQHhD_K1DBMWdV0PW9KEk7O5DxiQTSwjMu9iv-eCdfY02utWQxUFL7=s656)

*Be specific to capture user attention*

> 图像说明：A Google maps notification in Memphis, TN that’s personalized to the user’s location downtown.

![A Google maps notification in Memphis, TN that’s generic to the city, rather than the area.](https://lh3.googleusercontent.com/XvaLHdzSuI0onsef3WFY7RhZptXzMBi-2EXqf3kqgbuCoDGbZX4KLJKCt3NwMpLVnpYaKndBs8lVbvpVpUPA1cq5RWw-q3sm9DqhLjBGyA0Y=s656)

*Don’t be so generic as to lose value*

> 图像说明：A Google maps notification in Memphis, TN that’s generic to the city, rather than the area.

### Avoid dynamic text

Dynamic text are words that are implemented by engineering to change based on the user or context, like adding a user’s campaign name to headline or “good afternoon” when users log in at certain times.
Try not to use dynamic text in notifications. It often breaks character limits, especially in headlines when translated. Text that gets truncated in the headline will not expand, even in expandable notifications. If you must use dynamic text in the headline, try to pair it with no more than one additional word. Create a backup notification that fits the character count when your primary notification won’t.

![Two notifications, one with dynamic text in the body, and the other with dynamic text in the header that’s formatted to always be short.](https://lh3.googleusercontent.com/5y_0gUjR_y608XWWz2eSSUevD9PeqKZR9CKmon-S4R4_c_O2nXNr6HhGAOjSwt2c4aPCRTnKnCf_5KDXCz_V-zkq0ZWcVS9kyz1X55SuCbJKFQ=s656)

*Place dynamic text in the notification body, where there is more space. If you place dynamic text in the title, keep it very short.*

> 图像说明：Two notifications, one with dynamic text in the body, and the other with dynamic text in the header that’s formatted to always be short.

![Two notifications with dynamic text in the header that’s too long and truncates.](https://lh3.googleusercontent.com/_46t5fU-ciwAuyyN6UfHjcNqqpI8uv8abG16kUNO1dOH3wvpPTVH3sIIQcbUTpzgJ5051QVZKbwYcp_sTQqMFWthokOQcuzu-9vZ_I066u0Z6w=s656)

*Don’t place dynamic text in a long notification title*

> 图像说明：Two notifications with dynamic text in the header that’s too long and truncates.

### Mind your characters

Stay within these suggested character counts so text doesn’t get cut off:

- Title: <29 chars
- Collapsed body: <40 chars
- Expanded  body: <80 chars; start with collapsed body and add to it
- Button: 1-2 buttons (1-2 words each)

There’s more room for text on later versions of Android, but these limits are still recommended to prevent truncation on smaller devices.

![A short, relevant, and informative notification.](https://lh3.googleusercontent.com/uSWVotBxXxJeY7QBhxAfxTxPRHqCaTAzkSiadSMr0hbPQbkK_K71QWQnEKbWFjKMeByPalvxNTxOKaP2NNGFV0jp2ZP8Wfsh0hUf3AKX4e7X=s1352)

*Keep notifications short and information-dense*

> 图像说明：A short, relevant, and informative notification.

### SMS messages

SMS helps users get messages when they might not have access to their Google Account. It’s used for important or urgent communication only. 
SMS breaks into multiple messages after a certain number of characters, resulting in increased costs. To avoid this, stick to the following character limits:

- Latin languages:  <160 characters
- Non-latin languages: <134 characters

If translation is needed, let translators know about the character limits in the message description.

![An SMS notification that’s brief and truncates sensitive information.](https://lh3.googleusercontent.com/jod9D_j3_iB1BmkyG7TrbetoGuqHzFXlCM8XHbMRUh0V3yU9gEVIeoGpzYgBjjhcS3QNuSjNCTyZtuW3q1Z7oBhHc8cvUkjjzjazEBiswfi3_Q=s656)

*SMS messages should be brief and important*

> 图像说明：An SMS notification that’s brief and truncates sensitive information.

![An SMS notification that’s too long with too many links.](https://lh3.googleusercontent.com/u_zYwVsztVB7XlG0-Pg7pClbCurzrXOTtwIUMH2muTPQ4WKZrjJg6-CTjShURS8jw2vCRXnqdMDBZJHKLm2nU1JOR9Z-SzSwk4M4UhhlOSE=s656)

*Don’t use full emails or website links for text length*

> 图像说明：An SMS notification that’s too long with too many links.

### Emoji with caution

Use emoji sparingly. Many don’t translate and aren’t universally understood across cultures. Experiments show that face and hand gesture emoji perform better than generic emoji because they tell a better story. Emoji should enhance content, not replace it.
Since it’s not clear to users whether emoji mean we’re sympathizing with them or attempting to project our feelings onto them, don’t use emoji to accentuate bad news. In experiments, there was a strong negative reaction to negative emoji, such as frowning face, anguished face, and weary face.
Gen Z adds another cultural nuance to emoji by [inventing new meanings](https://www.textnow.com/blog/the-next-generation-of-emojis-gen-z-explained/) that go beyond the official or literal [definitions](https://emojipedia.org/).

![A notification about coffee with a coffee emoji at the end of the header.](https://lh3.googleusercontent.com/vWSQfHnuMmc-11G3YvIoukk8QAQHUEcQ6U_D3tBo8KlFWpR59Yg9ewiUdcOH2djvHWcyZnCPTfI8GpJXLeCcdQeWbCsH6567fgLOjZbVtEs=s656)

*Use emoji only to enhance a message*

> 图像说明：A notification about coffee with a coffee emoji at the end of the header.

![A notification about high traffic volume on a route to work that uses upset emoji. A notification about coffee that substitutes a coffee emoji for the word “coffee.”](https://lh3.googleusercontent.com/Xnx-Bi_spVZncnN2RcORW6GMzMdIMWXOXfyE7QrDiXDwyiHH8-lWwp1pI44bNPApWQMst6uIVq1EKcJCBYWlIPg0hA2phEd1Ok7B5APKNzgx=s656)

*Don’t add negative emotions to a message. Don’t replace words with emoji.*

> 图像说明：A notification about high traffic volume on a route to work that uses upset emoji. A notification about coffee that substitutes a coffee emoji for the word “coffee.”

### Don’t overdo delight

What seems funny or cute may not come across that way. When vying for limited user attention, be useful. Don’t focus on delight: delicately added and tested polish can better support Google’s brand.

![A notification that’s short and effective](https://lh3.googleusercontent.com/RHbsjtWeqcq8Vl9XDjjF98TxhAUeUHRtdRWcupbuiQYt0a3DdGtGkVQNZ_KsrL-ATfbwWTYZEuPZIN4fEobm5XZkKeCUPDWoKEj8BynKeGnR=s656)

*Prioritize straightforward and useful messages*

> 图像说明：A notification that’s short and effective

![A notification that’s meant to be funny, but comes across as creepy where the application calls the user “human.”](https://lh3.googleusercontent.com/o23j73By0da-ao1n-o6CHpy8w7zh4zwHNk5pXHm52k-0K_Fov52wsEw9pWXPT4zb3DG7ifcy6N0cUznb-STaE53a2gDaRCV4KnubcfcKf3s5=s656)

*Jokes aren’t appropriate for notifications*

> 图像说明：A notification that’s meant to be funny, but comes across as creepy where the application calls the user “human.”

### Be day-specific

Use the days of the week. Don’t use “today,” “tomorrow,” “tonight,” or similar words. About 20% of users don’t see notifications on the day they’re sent, so “tomorrow” might be read when it’s “today” for the user.
An exception is when a notification auto-dismisses at a specific timestamp.

![Specify the day of the week so that it makes sense if someone reads it the following day](https://lh3.googleusercontent.com/AjdtHS1a90BhBePuJ-4-LempJWC05b0V2UaY_S8eFngBcUCAItv5fpB82WpPSvTn6oGIZ9qCw0xCAsUvXQ-MI-51RaD5gAvhyIEIlSzD42Cc=s656)

*Specify the day of the week so that it makes sense if someone reads it the following day*

![Don’t use relative terms like “today” or “tomorrow”](https://lh3.googleusercontent.com/08wSC5XNChwgMXiYim73F7qAfF-9ZB9zkpkcjPHfPZo15pzOXPp4JQQ7uZBjxk1eccJb9In0KFZD6tqpeaTRkRLXl2l9OHi5QXMvSxSr0ks8qw=s656)

*Don’t use relative terms like “today” or “tomorrow”*

### Don’t interrupt the flow

If you have notifications or emails related to the onboarding process, make sure they don’t trigger during onboarding.

![Don't prompt the user with a notification or email that might interrupt an important moment](https://lh3.googleusercontent.com/RILcX228Bcm0c8g4tvurWZS4IjE0HWSRS4ODL4wYjdj2K7Lnvrci2-cBFRH843jnOD-faur2p7cKhrDDoPJPqkS2WDz399vU9eqOM1_K699S=s1352)

*Don't prompt the user with a notification or email that might interrupt an important moment*

### Don’t name the product (again)

An app’s name or logo is already included in a notification’s design. Use the limited space for other information.

![Use the available space for useful information](https://lh3.googleusercontent.com/i3nYOJVAFmeLTfMkjoEvTxfBnWbjO4cPMW2M5ljJLj4D947tmrrL4vpvoGane8FOXgK1rntA2CKdkyls6RlpYsaBBe1YXHX7XOIY_CXTsdJn=s656)

*Use the available space for useful information*

![Don’t waste space repeating information that is already included by the OS](https://lh3.googleusercontent.com/68xKitmRBmlttBHYw4cyE-qNH4KVN1dilOUyUuUSY5SrnBWn7oOXCNpltz-eJsr4c_0CyqwVzBq5Tb4zRmQzOKKJXmaAPVwhOy6LQntdaal0BA=s656)

*Don’t waste space repeating information that is already included by the OS*

### Opting in and out

Give users a way to opt-out of notifications in context. If you don’t, they’ll have to dig into settings and may get frustrated. If you do offer opt-outs or opt-ins, make it clear what benefit the user is getting or losing.

![Make it easy for users to start or stop receiving notifications](https://lh3.googleusercontent.com/v89iO3FDWXgi8Oip_h9updstduALGLQSyzZPPwLAshV3GftANkE4MPpJD8xrqjLdjIte7tLnGZqollfgV4rOXQNYn0T6YrvtaiwNbe3zK4Sa=s1352)

*Make it easy for users to start or stop receiving notifications*
