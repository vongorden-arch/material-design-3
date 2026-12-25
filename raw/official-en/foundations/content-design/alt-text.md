# Alt text

> 来源：https://m3.material.io/foundations/content-design/alt-text ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

Effective alt text describes the meaning and context of images for screen reader users

_Updated: 2026-07-17T04:53:39.998Z_

## Tab 1

<!-- canonical tab URL: https://m3.material.io/foundations/content-design/alt-text -->

## How to write great alt text

### Overview

Alternative text (alt text) refers to off-screen text that is used by screen reader accessibility software. Screen readers read out visible content such as paragraph and button text, as well as hidden content, including alt text for icons and headings.

Alt text also displays when an image doesn’t load. It tells people what they need to know about an image if they can’t see it.

![4 tin mugs and appropriate alt text.](https://lh3.googleusercontent.com/FBoEysH6zvH2PbURhIZbBedwx1NImAhh18o-eJvs6bDftoMEV6sFeRtOYw4ODv-sDKUcPfFXBHD4QMDxPzZ1iN8w-JMnpnYRtvr9si7A3Rw=s657)

*Write alt text for images to provide context to screen reader users. Alt text: Two large and two small tin mugs.*

> 图像说明：4 tin mugs and appropriate alt text.

![4 tin mugs with file name as alt text.](https://lh3.googleusercontent.com/0vfYyUaeNTb2s6qDKN_MQLWtjA_kLqyRz2JiGvTLWMVIVrYz4dwv2i1lqHjd6KrCeg9fGpZWq_GA4tb68H9Mrxl4vaDrO_pqxgi68S70IjmU=s657)

*Avoid leaving the automatically generated file number as alt text. Alt text: jpg - 0223939-330*

> 图像说明：4 tin mugs with file name as alt text.

### When to use alt text

If you remove the image from the page and no information is lost, then the image is decorative and doesn’t need alt text or a caption.

An image can be marked decorative using a null alt attribute, such as **alt=””** in HTML, which will hide the content from screen reader users.

![A bitcoin decorative image in a crypto article.](https://lh3.googleusercontent.com/vz6B_fXKHodL7wCX-7WdIcrBxgbA-g2Wed9oJtx6Az64q9T8YVhpMAon8yWZdRtsqIbrgGYFdQRwwqzHTLEsthkhgWmB-B_ii6y5QEzTwo9f=s1354)

*Images that don’t add information don’t need alt text. Alt text: “”*

> 图像说明：A bitcoin decorative image in a crypto article.

### Focus on the meaning of the image

Describe the context and overall meaning, rather than focusing on the details. For example, in a shopping app, focus on the item for sale rather than the things around it.

Alt text can also help improve SEO, but its primary purpose should be to make sites usable for all.

![Watering can in a shopping app and good alt text.](https://lh3.googleusercontent.com/K_szJkuW61mGau_ztOzC-nz_7mZwsX-1_WAj82aTCTy4cN3NuItZg_RFjNgqNDBhTuZhmvC7aI1ymamMdej0c5p5eaePYI681ZDD1nzb348vtw=s658)

*Focus on the important part of the image. Alt text: A Scandinavian-style, copper-handled, cream-colored watering can.*

> 图像说明：Watering can in a shopping app and good alt text.

![Watering can in a shopping app and overly detailed alt text.](https://lh3.googleusercontent.com/xhJWFswx1deM_TyZ5jiHJovkEPJoYo-iN_n0WW15TIZdsweGS4NsXlQZs6f6VVI_VgdGX3ffu247bOLt7bmdbpyTTGOIcQjBo4dS1QMvV4kS=s658)

*Avoid detailed descriptions that don’t contribute to the image’s meaning. Alt text: On a window sill, a child’s hands pours from copper handled cream colored watering can into a phoenix plant in a grey pot.*

> 图像说明：Watering can in a shopping app and overly detailed alt text.

### Keep it short

The recommended length for alt text is 140 characters.

If alt text is too long, it may be cut off by some screen readers, which is a poor user experience.

![Relates idea of keeping alt text to a max of 140 characters.](https://lh3.googleusercontent.com/PRj_oYkwUTuzQUdGRjKqtfZ06uYy3M8Nql2VC6b06NAc25AnP4xAhLYDB4ygwCcFfjAbO7gxgQ7o100HwAtx3tXoJQvNTiAoz51wF8BJcYA=s658)

*Write brief alt text. Alt text: A small happy dog hanging out the passenger window of a vintage car.*

> 图像说明：Relates idea of keeping alt text to a max of 140 characters.

![Long alt text can be overwhelming and ineffective.](https://lh3.googleusercontent.com/SjjCRROpmvOai7hbb6xB8KkxbDqAtj4WysgXym1u1NAv0MmomIBNZuBU_Qj41hrWYZrCJIMNyedImnC0AO2JdIrwXlUODzQJkCkUZLQGuwXc=s658)

*Don’t write more than 140 characters of alt text. Alt text: An aqua colored vintage car is driven by a woman in a cowboy hat. A poodle-mix dog sits in the passenger seat with its tongue out and paws out the window.*

> 图像说明：Long alt text can be overwhelming and ineffective.

### Don’t start alt text with “image of”

Screen readers announce “image” when they come across an image. If your start your alt text with “image of” a screen reader will announce “image, image of.”

![Makes the point of not using “image of” to start alt text.](https://lh3.googleusercontent.com/j6qduaWa-xa6t3qrLmrgnui5wh5UUdKL1hU_lO5J2tg--dQDuEYY8mkaIFSnzP5jBs5PeFYJNkPcIjrO1zjFlsuqDIU75a-CkC2VftyZT8aiBA=s658)

*Describe the image, rather than the format. Alt text: A wooden box of artisan sourdough bread is carried by a baker.*

> 图像说明：Makes the point of not using “image of” to start alt text.

![Makes the point that poor alt text starts with “Image of.”](https://lh3.googleusercontent.com/kORyAQkOmLn1dygmTBQOi2GeMDCwMGPhdorg53O2SAIl3bR16TQ5fbqba469qvlOrdf8szr0pfPNbUM47n4wlv-aGltTXvUxm-6UUTTpJ0w=s658)

*Avoid writing “image of." The screen reader will announce it’s an image. Alt text: Image of a wooden box of artisan sourdough bread is carried by a baker.*

> 图像说明：Makes the point that poor alt text starts with “Image of.”

## Context and nearby text

### Context matters

Use adjacent text to establish the context and word choices for alt text. Adjacent text includes all of the text near an image, such as body text, captions, and headlines.

Don’t repeat the caption in alt text. It’s against best practices because the user will hear the same text twice, which is a poor experience.

Be consistent in your word choices. For example, don’t use “antique” in a caption and “vintage” in the alt text.

![Shopping app with image of a chair in a bathroom.](https://lh3.googleusercontent.com/OOSGBWJZrq1MFHqRaeU4XoxFh-JAfOmbWHO2vEL2yMoMt26Mw1uN3dpWvTDc8TII4wSAfQOto71Ylck_G4Il05np07vb-aekUVn0rdGtYJDFYQ=s658)

*Alt text should always relate to the context. Alt text: Brown oak dining chair.*

> 图像说明：Shopping app with image of a chair in a bathroom.

![Home decorating blog post heading and caption and image of a wooden chair in bathroom.](https://lh3.googleusercontent.com/K-m1JhVMJgnehOiZ3yC3vNbOiNs8aRnSkw7QRmGOwdWVyAAWeutnUT2AKZO9p3iakrcFlRX-cJMJjBp4Jv_h_cfua2q38yp3fG0qBdt8iq-_bA=s658)

*Change alt text for an image depending on where it’s used. Alt text: Books on a wooden chair next to a vintage bathtub.*

> 图像说明：Home decorating blog post heading and caption and image of a wooden chair in bathroom.

### Alt text is subjective

Alt text is another layer of creative expression and should support the goals and style of its context.

The same image should have different alt text in different settings. Use the information in the app or article and the caption to decide what to emphasize in the alt text.

![Shows idea of alt text supporting the caption.](https://lh3.googleusercontent.com/-aA0ACgWVTIKG34C6t_O13dlxD5pEr8AxCqGJwywgmqVHT_Xv6PkTf90j1n1HecduVbveUfypGasddyHqtUE6nRjVbv-ZMXhJ1kJq8CajaY=s656)

*Make alt text consistent with the caption. Alt text: A well composed photo of a photographer waiting for the perfect shot of sailboats.*

> 图像说明：Shows idea of alt text supporting the caption.

![Shows idea of alt text missing key information from the image.](https://lh3.googleusercontent.com/jgFDXrm6dWejYS8KQlbWwzpzsHXVyXL0RWqKtrUDepCeuIZVVcy8StWfADdW5tmDdA_wmLYENOK7wHCcNCSse5jDk5i-rJKLtT-6iKs5OQ8=s656)

*Don’t ignore the caption. Information in alt text should correspond to adjacent text. Alt text: A black and white photo of a woman standing on a pier while looking at sailboats.*

> 图像说明：Shows idea of alt text missing key information from the image.

![Shows idea of alt text focussing on the meaning of the image.](https://lh3.googleusercontent.com/UPM5U-ssuRpIdQQoMl2cDVcJhZ2fP3fzTzT5ltxACfxPeM8xaE1de3T9mBUnIS0X8bFVIu7LLdBAs1jag1jP7jfnqUFEKbh2IiLJwx5obLc8Wg=s658)

*Focus on the meaning of the image. Alt text: A black and white photo of woman looking at sailboats from a pier.*

> 图像说明：Shows idea of alt text focussing on the meaning of the image.

![Shows idea of alt text reinforcing the caption theme.](https://lh3.googleusercontent.com/ojLlKnBZhPLRWXiYIQjaFLvnOl9srGBauH9Z5s278vG81rfpUV3r2LeiqoSddag5mzhArX9yNTogjGz28P4KaCQ_KhhAN9j3zHRQts-CDKYi=s656)

*Use alt text to reinforce ideas in the caption. Alt text: A photographer stands on a pier between 2 dock posts looking at sailboats.*

> 图像说明：Shows idea of alt text reinforcing the caption theme.

![Shows idea of overly detailed alt text.](https://lh3.googleusercontent.com/CZGiDqLrBDaOyqUEhecySu6BN2fFNFbZxkbM9iAPHt00HeFRCbfSdsQYITQFviQPSgJKLKx35vHBcGZCMDWpJapd4IGYQZzBNo6iM9el31W5Qg=s658)

*Don’t write alt text with details that aren’t relevant to the context of the image. Alt text: A black and white photo of a female photographer looking at sailboats while standing between 2 dock posts on a Venetian pier.*

> 图像说明：Shows idea of overly detailed alt text.

### Captions should benefit all users

A caption should be useful to someone who can see the image clearly, as well as a screen reader user.

Good captions support the image rather than duplicating its information. A well-written caption makes it easier to write alt text.

![Alt text of “flying pigeons” supports the caption “Pigeons have a distinct silhouette.”](https://lh3.googleusercontent.com/_f4Gy6nearHGI-h1IvZZwyvsHr_S_vPqZMPZCmSHkEFMDKDWCj7vDqPJGN0IzqRVgd7K32OdcLtwdF2ihy3RijlpTBNJ12tz7A6WrTW8pEXiHQ=s658)

*Capture the meaning of the image in a few words. Alt text: Flying pigeons.*

> 图像说明：Alt text of “flying pigeons” supports the caption “Pigeons have a distinct silhouette.”

![The caption and alt text are both “Pigeons have a distinct silhouette.”](https://lh3.googleusercontent.com/cqaWyuRbu7k_acIK2hX0FrkjVBp8s9pkmTfLK3GowFTeWRQyh8UPuWyboF0yTg_SfddMSCXD2WbMgbdiWnGk9mex-P7jhGB2h-JIJ9rafZqV=s658)

*Don’t repeat the caption as the alt text. Alt text: Pigeons have a distinct silhouette.*

> 图像说明：The caption and alt text are both “Pigeons have a distinct silhouette.”

## Types of imagery

### When to describe the type of image

Occasionally it benefits users to name the type of image. This can include:

- Chart
- Infographic
- Map
- Graph
- Screenshot
- Headshot
- Diagram

![Map with alt text that begins with “map of.”](https://lh3.googleusercontent.com/SdNf3dLE_pMoSZxwL82gbU6sXNsLS-sFsPipaUmLbDvH2_4iTOIDRLHAv37mDaXjtaHAm0u4BWWXYRe62LPxuekC-DRhU4m5ZXttx4w-VI0=s1354)

*Be careful when using alt text that describes the type of image. Alt text: Map of Denver Rd. Park and surrounding area.*

> 图像说明：Map with alt text that begins with “map of.”

### Charts and graphs

Alt text is particularly important for visualizations such as charts and graphs. 
Visualizations can either be editorial and meant to support a specific purpose or key takeaway, or more open-ended and used for general data analysis.
Consider the core purpose of the chart or graph, and what information someone would need to use it.
Link to the data that generated the chart or graph, if it’s available.

![Summary of interest in Manchester City, which is almost double that of Liverpool. Manchester interest peaks at 100 at 6pm. Liverpool peaks at 40 at 3am and 12:30pm.](https://lh3.googleusercontent.com/ng6K2e4e1mF_5gA16_S8VkR2LTYtkwVVThJd_q6-dyq1ERqTn75zDnvDIMCi2nm9tXQDfPHhlCbwWqqennsFPsXJIKb_2fHPvhRczEnzZzVWmg=s1352)

*Summarize the main purpose of the data. Here, the chart involves interest in Manchester City and Liverpool.*

> 图像说明：Summary of interest in Manchester City, which is almost double that of Liverpool. Manchester interest peaks at 100 at 6pm. Liverpool peaks at 40 at 3am and 12:30pm.

When possible, explain the key takeaways and meaning in context, rather than detailing every data point.
A general formula for chart alt text would be: “Summary of [data type] + [reason for showing the chart].”

![Alt text that summarizes the meaning of the chart.](https://lh3.googleusercontent.com/8S559TRaxBBJG1dxmJJJUvLCxhN200auxFYp60UefRwByzNse9JLxYUbagBAVXsAFLblaR5Rds4l-MwBuOWnNBYaOBo1g4BiF-rEfoFYmbyiTQ=s657)

*Capture the meaning of the chart, along with key data points Alt text: Summary of interest in Manchester City, which is almost double that of Liverpool. Manchester interest peaks at 100 at 6pm. Liverpool peaks at 40 at 3am and 12:30pm.*

> 图像说明：Alt text that summarizes the meaning of the chart.

![Alt text for a chart that details too many data points.](https://lh3.googleusercontent.com/QbtLYU2q5MsdF3EyvjF8edfI0btzU-XBOXZ6nM_RfGqXbXA6xAlggKUEfpOdg3CTtEKBVzsfC9YSS7CtfobtiH2YwtmAsvT2ritTvS6Sy8u2BA=s657)

*Avoid copying data points Alt text: Interest in Manchester City: 12am=40, 12pm=56, 6pm=100, 9pm=45. Liverpool interest 12am=20, 12:30pm=40, 6pm=30, 9pm=20.*

> 图像说明：Alt text for a chart that details too many data points.

**Charts for editorial use**
Charts with an editorial focus are used to support a key takeaway. This takeaway and the main data points confirming it should be the focus of the alt text. To create the alt text, leverage existing content from the body text, labels, and any text in the graph.
For example, a chart from a weekly digest showing highlights of physical activity may have a written summary of the total change in step count. This can be used in the alt text.

![A fitness digest with a takeaway and metric highlighted in sample alt text.](https://lh3.googleusercontent.com/CC4kwz_5M0YHQVuek5qWAwu8l0xVMYkwAqURJ-Lf78aRn7LjioRLOu7K6PhAYR6UuQuW8_JxSX2NpnApgA7ViM4Ae41mfOhFCARh7KqsEYY=s1352)

*In charts with an editorial focus, highlight the main takeaway and metrics Alt text: Your step count was 55% higher this week vs last week with 4,106 additional steps on average.*

> 图像说明：A fitness digest with a takeaway and metric highlighted in sample alt text.

**Charts for analysis**

Charts for analysis are meant to be reviewed as a whole, and offer pieces of data to be analyzed. They can be dense, appear alongside related charts, and have many takeaways. 
For charts that have one or two key takeaways, include these insights in the alt text. 
To avoid introducing unintentional bias in charts with many possible takeaways, highlight opportunities for exploration, such as a link to the data’s source. Emphasize key data points or mention that there isn’t a single takeaway.

![Chart for analysis with alt text that describes general structure and provides link to data.](https://lh3.googleusercontent.com/gjndFHZVwRy0iP69fsNWwDGJZs56rrB1cX8u7qeldrLHU8GmM3hjs5Z6OYKOZbqyUfu_fITvXHrCwL8N4c9biSzTB6kJea0iN7lUyz5QAFk2=s657)

*In charts used for analysis, mention the general structure, and highlight opportunities for more investigation Alt text: Comparison of annual high, avg, and low temperatures. Visit the link provided to explore the data in detail.*

> 图像说明：Chart for analysis with alt text that describes general structure and provides link to data.

![Chart for analysis with alt text that inaccurately summarizes it.](https://lh3.googleusercontent.com/y9frD2pxvtXLDo-_Xa4szOPAE86O8YYHrYEVoELpOt2FdrxvGvXf6L-j5l1CjsXmQataWeNqU38GskS2Vv9rQQZabfaZti8hyQ6gUpgHJRnnKA=s657)

*Don’t summarize a chart used for analysis Alt text: High, average, and low temperatures varied widely over the course of the year.*

> 图像说明：Chart for analysis with alt text that inaccurately summarizes it.

**Use interactive charts**

To improve the screen reader experience,  consider using interactive charts instead of static images, especially for complex visualizations that are used for analysis. For interactive charts, a tooltip can show additional detail for specific data points.
See [Top Tips for Data Accessibility](https://m3.material.io/blog/data-visualization-accessibility) for more ways to make these visualizations accessible.

![Chart for analysis with alt text that describes general structure and provides link to data.](https://lh3.googleusercontent.com/a56fvmo9FI_dcrUww32YzJbtxXg8mf4oe2I87LeaK6f1v4vcFy9DIJTXVdCpl3VGAaqDuk_JTRLLj1q2rNMkeXpCYy9nX9tLOMo9G7_8TjTF=s1352)

*Use interactive charts for complicated visualizations*

> 图像说明：Chart for analysis with alt text that describes general structure and provides link to data.

### Video and motion alt text

As with still images, if the animated information isn’t elsewhere on the screen, then it is informative and needs alt text.
Long-form video content uses video description to narrate the visual elements of a video, so it doesn’t need alt text.

[▶ 观看视频：Summarize the action in a video or animation](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flwj7ncxm-GM3-Foundations-ContentDesign-AltText-1-v01.mp4?alt=media)

> 图像说明：A tooltip labeled “star” appears when a cursor hovers over a star icon.

Alt text on informative GIFs or motion assets should highlight the important points. Think of a heading or title you might give it, and that’s likely your alt text.

![alt=""](https://lh3.googleusercontent.com/on6Gkmv6l5bkk8mom857U8yMdWvDXHWk9o_MgaJXPTlBg_msf5TW0G29gFByVXyHOaFZBPjswZbCPLuy9Qp_GFxk0qX73FqG_LG7AxPCuLM=s657)

*Write alt text that summarizes the motion asset. Alt text: A tooltip labeled “star” appears when a cursor hovers over a star icon.*

> 图像说明：alt=""

![alt=""](https://lh3.googleusercontent.com/DGBVpMO2xpAOprWNM7zEhPURDTqeyiWBwBnZ-v-CUX6Wk8RuVwI-T9s8agT13vz-OTMwaZhnoWS51TG9J1PhwJ5HkYVbhCKgELHQTmxhYURf=s657)

*Don’t write about every aspect of the motion. Alt text: A hand-shaped cursor lands on a star-shaped icon and then a tooltip labeled “star” appears below the star.*

> 图像说明：alt=""
