# Shape

> 来源：https://m3.material.io/styles/shape ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

The M3 shape system includes original shapes, a corner radius scale, and built-in shape morphing

_Updated: 2026-07-17T05:28:47.757Z_

## Overview & principles

<!-- canonical tab URL: https://m3.material.io/styles/shape/overview-principles -->

- Use abstract shapes thoughtfully to add emphasis and decorative flair
- Leverage Material shapes for built-in shape morphing
- Rectangular shapes are fully rounded in all corners by default
- Individual corners can be adjusted to create asymmetrical rectangular shapes

![Illustration of range of irregular shapes.](https://lh3.googleusercontent.com/bZuQ7bGRKTC4umSVuXGPC2Z5ifoVmB4AvrqQzzN810ieDYCGzfKXSpL5D31yJ2PL6ZA3D6_dbGi5WtUH2ncH1743sEznJrW8FWCC90c4t77q=s2048)

*Abstract shapes can help people express themselves*

> 图像说明：Illustration of range of irregular shapes.

## Availability & resources

| Type | Resource | Status |
| --- | --- | --- |
| Design | Shape library (Figma Design Kit) | Available |
| Implementation | Jetpack Compose (Shape Library) | Available |
| Implementation | Android Views (MDC-Android) | Available |

## M3 Expressive update

**May 2025**

Added 35 **new shapes** and **shape morphing** to [Material Shape Library](https://www.figma.com/community/file/1035203688168086460) (Figma Design Kit) and [Jetpack Compose](https://developer.android.com/reference/kotlin/androidx/compose/material3/MaterialShapes).

Added new shape principles and a refreshed art direction.

Added corner radii tokens:

- Large increased (20dp)
- Extra large increased (32dp)
- Extra extra large (48dp)
- Updated fully rounded corners to use **full**. Previously, this was defined using 50% of the component size.

[More on M3 Expressive](https://m3.material.io/blog/building-with-m3-expressive)

[▶ 观看视频：Overview of Material shapes](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm8q813wo-01%20-%20shape-Overview%20%26%20principles%202.mp4?alt=media)

> 图像说明：Animation of available Material shapes.

## Shape library

![35 shapes in the shape set.](https://lh3.googleusercontent.com/M52kWMCcToMVgzxKNEuuGszI3NrKfVnghjwPNhU1oOS_M0RZVgRVkLGhhFSY-1Ya0yiu6n2SWRHPrxxPNsiAwtXoskKT22e4Dg5Gt-S4_Zyl=s2048)

*M3 has 35 shapes to easily apply to designs*

> 图像说明：35 shapes in the shape set.

## Use shapes and text in harmony

Shapes are expressive elements of Material 3 that echo key visual attributes of [M3 typography](/m3/pages/typography/overview/).

Use shape and type together for products to feel cohesive and polished.

![Fonts and mock UI screens showing a wide range of square, round, thin, and thick shapes.](https://lh3.googleusercontent.com/jOceeNrrH4Baf5P9XbCMftUaRlDVM6miCNu_jkCeMMe_0ydEg5H1BZnXHtWO7_N14-4TmjeNpBkKmApTwU4-tKHsRMqSbCrxVPE_tlFM36JI=s1352)

*M3 shapes and Google Sans Flex share roundness visual attributes*

> 图像说明：Fonts and mock UI screens showing a wide range of square, round, thin, and thick shapes.

[▶ 观看视频：Shape morphing should respond to user interaction](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0fc1aun-03%20-%20shape-Overview%20%26%20principles-5.mp4?alt=media)

> 图像说明：While a person taps water and squeezes a soft cube, a button in the middle responds similarly.

## Morph shapes to connect function and feeling

Shapes should morph to improve understanding and add moments of delight. Use shape morph to better communicate:

- Interaction states, like when a button is selected
- Actions in progress, like a friend typing, or a page loading
- Changes in the environment, like sound, temperature, or time of day

Think about how shapes could react to different interactions, such as tapping, swiping, scrolling, releasing, and long pressing.

## Be bold and dare to embrace tension

Tension happens when the shape story changes unexpectedly, such as when contrasting shapes are used. This can be created using both square and rounded shapes, unconventional shapes, and other contrasting elements.

Material historically focused on rounded shapes. However, using sharp shapes, thereby adding tension, creates more dynamic design, one that’s more memorable and expressive.

This tension can be used in many ways, like conveying states, drawing attention to an element, or to improve the visual aesthetic.

![Round and square shape side-by-side.](https://lh3.googleusercontent.com/rhqZxFAfrGLLynIKWDOTA_A9yMfLRDJgYXmMV_rhDCzexKbqc_yLgZgMJO_2xKEcrFbrlRzosFbU1zlO0pRF0oFuCdkZLDrFHIg827R7V4s=s1352)

*Create tension by using a combination of round and square shapes*

> 图像说明：Round and square shape side-by-side.

[▶ 观看视频：Shapes and motion can communicate actions in progress](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm7p9sea1-GM3_Expressive_Shape_Overview%20and%20Principles_7_v17.mp4?alt=media)

> 图像说明：Use different types of shape in loading indicators to show progress.

## Shape is versatile, not semantic

Avoid making shapes literal or assigning a specific function or meaning to a single shape.

For example, the loading indicator can be wavy, but the waveform is not a strict symbol of progression. Progress could just as easily be shown using rotating shapes or shape morph. 
Plus, waveforms could be used in other places unrelated to progress, like button containers.

## Use abstract shapes sparingly

Be intentional when using shapes in product UI. Don’t compromise clarity for the sake of visual design.

When incorporating diverse shapes, think about how they fit into the overall design and consider how they balance with the entire composition. Ensure that shapes resonate with the product's narrative. Consider the 'why' behind their inclusion and the value they contribute to the overall user experience.

![8 shapes with icons.](https://lh3.googleusercontent.com/M6Rn6roJMbyMbaj2ogWsKWyQlXUY11bWO-7efOFz0o3qFdc11xrOEFNgFRmQIQHrO94g-6ROYoulW7JmOk2LFUUrtC_mJzpTkLMiQ-XTlm6I=s1352)

*Shapes without clear meaning behind why they’re different can add more visual clutter than delight*

> 图像说明：8 shapes with icons.

[▶ 观看视频：Essential shapes can use shape morph to communicate change](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm7pa308e-GM3_Expressive_Shape_Overview%20and%20Principles_9_v17%20(1).mp4?alt=media)

> 图像说明：Shapes morphing to indicate different states.

[▶ 观看视频：Use abstract shapes on imagery and decorative UI](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm7pa3b28-GM3_Expressive_Shape_Overview%20and%20Principles_10_4x_V03.mp4?alt=media)

> 图像说明：Shapes being applied as masks on photos to make them more interesting.

## Emphasize aesthetic moments with shape

Get creative when using shape in graphics, for photography cropping, personalized avatar masking, and other non-interactive elements.

Decorative moments offer the most flexible and creative uses of shape.

## Shape can be 2.5D

When effectively used, shape and motion can make 2D visuals feel 3D. They provide the illusion of depth and volume, making visuals more eye-catching and natural.

[▶ 观看视频：Apply motion and shape differently on each layer to give it the illusion of depth](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fm3%2Fimages%2Fmnxek75a-GM3%20-%20Shape%20-%20Overview%2012%20-%20v12.mp4?alt=media)

> 图像说明：Shapes spinning and a weather icon transforming into the current temperature.

## Corner radius scale

<!-- canonical tab URL: https://m3.material.io/styles/shape/corner-radius-scale -->

Material components use a corner radius scale to define all rectangular shapes, such as buttons, carousels, and dialogs.

![Illustration of range of shapes.](https://lh3.googleusercontent.com/UkLUBY3RY_usu9lMDXqp3PxElMdO81j8cSoCxk9ofRzCIw7tm6x5h8lP7dKmVWgd-LtLVRumCJWYZPt06qR_TRZjQ15ipm8pZouxHpmQJ368=s2048)

*M3 defines corner radii using a shape scale. This can be used to create both uniform and asymmetrical shapes.*

> 图像说明：Illustration of range of shapes.

## Shape tokens

Material has shape corner tokens to define all corners, and corner-value tokens for individual corners. [Learn more about design tokens](/m3/pages/design-tokens/overview)

_Interactive design-token table `TOKEN_TYPE_UNSPECIFIED` archived as `raw/source/dsdb/TOKEN_TYPE_UNSPECIFIED.20543ce18892f7d9.json.gz`._

### Corner radius scale

The Material 3 shape system uses a size-based scale with ten styles. Styles are assigned to components based on the desired amount of roundedness.

1. None - 0dp
2. Extra small - 4dp
3. Small - 8dp
4. Medium - 12dp
5. Large - 16dp
6. Large increased - 20dp
7. Extra large - 28dp
8. Extra large increased - 32dp
9. Extra extra large - 48dp
10. Full - fully rounded corners

[Apply shape styles using tokens](/m3/pages/design-tokens/overview)

![10 corner radii styles.](https://lh3.googleusercontent.com/2VdMgOVldbc17797KYoqThwfLq9GrAWBYjylZ_e755jk8K6a4-VPu5r8FWW--nqtejTdYFj_2ZsHdXIBlwVgHUWyC8Fr1PRHYGv-1SuTauQ=s1352)

*Steps on the scale are named for the amount of roundedness applied to the corner*

> 图像说明：10 corner radii styles.

![Components illustrating the old 3-level shape scale.](https://lh3.googleusercontent.com/05SbVeIiQUYc0FVM0ECfkjyY5kC3CQ5oHF1BGDPRURpoaEFal8dotsBzzJybrxzVnmpTQzNpxA8VvQ13jRF-vrZGbPIPM98t8Rr1ozHSKgWB=s1004)

*M2: Three-level shape scale based on the size of the component container*

> 图像说明：Components illustrating the old 3-level shape scale.

![Components illustrating the new 10-level shape scale.](https://lh3.googleusercontent.com/KQhUlivnb8Tyn5WHTmGbO4D8TDqP4SJrJb76ymrYm_-MfUg2FUpCxL705aioPA-g4xOjgy981SMHg3IXZQErK39fKVCf4MS4dSTYBQr8tN4=s1004)

*M3: Ten-level shape scale based on the roundedness of shape corners*

> 图像说明：Components illustrating the new 10-level shape scale.

## Symmetry

Components can have either symmetric or asymmetric corner shapes. Symmetric shapes have the same values for all corners, while asymmetric shapes can have corners with different values.

Both symmetric and asymmetric shapes use the same 10-step scale.

Asymmetrical shapes are used in M3 components with closely-grouped items, such as menus and split buttons. These are called **inner corners**.

![3 shapes illustrating symmetrical and asymmetrical styles.](https://lh3.googleusercontent.com/12sthL3u2ZYJhgL5Wb0YsjBx3xH1Y_RIVVdgI9CRq6IU8J_6GquQDkFtqMoaYsSXSJtVdW_NJvBfMGvL_K1fZP_qUlxYFvD6cRLKAYBX0xpeiw=s1352)

*Inner corner component tokens always map to individual corner shape tokens*

> 图像说明：3 shapes illustrating symmetrical and asymmetrical styles.

## Customizing shapes

Generally, products should consistently use the Material 3 shape styles. However, customization is sometimes necessary, and even encouraged, for hero moments or custom components. Shapes can be customized at the **style** or **component** level.

### Style changes

The corner radius shape style, like **medium**, can be customized to be a different size.

This applies the change to all components mapped to that shape style, unless they have an override.

[▶ 观看视频：Customizing the corner size of the medium style applies the change to all components using this style, such as cards and small FABs](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0fbcwaf-08%20-%20Shape%20-%20Corner%20Radius%20Scale%206.mp4?alt=media)

> 图像说明：Shapes with different corner radii.

### Component changes

The style of a specific component, such as a button, can be changed by customizing which corner radius shape style it maps to.

For example, by default, buttons are mapped to the **full** corner radius shape style. If your product needs a less rounded shape, remap the token to another style in the shape scale, such as **small** or **medium**.

[▶ 观看视频：Remapping the shape for a component to a different style applies the change to just that component across the UI](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0fbdqeg-09%20-%20Diagram%20Corner%20Rounding.mp4?alt=media)

> 图像说明：Components with different corner radii.

The shape style family can be customized from **rounded** to **cut**. This makes the corner a straight line instead of curved.

Add extra padding to avoid cutting off content in information-dense components.

For example, a large cut corner on a card will clip content and images in the area more than a rounded corner of the same size.

[▶ 观看视频：Be careful not to apply large or full corners to information-dense components, such as cards](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fm3%2Fimages%2Fma463q2b-10%20-%20shape%20-%20Corner%20Radius%20Scale%208.mp4?alt=media)

> 图像说明：Card with text and full corners.

![Carousel with images with rounded corners.](https://lh3.googleusercontent.com/OO4EPms3gDiKvU7m6T6gl4UfCXSmROXu7UvVPbqu-fns9yXYG2-DUsyXZDOF-b1oBIOwUMcYMT16rnZ29bxBG_4Br6ko8qS2qv1Z-l-Qxwg=s1004)

*Shapes can be intentionally rounder to add more visual variety*

> 图像说明：Carousel with images with rounded corners.

![Carousel with full rounded shapes.](https://lh3.googleusercontent.com/f-lUm0KpoKmQzArmOPDz91KgIFBaoGmE216L2IVgeusdEIC9tCL_MRDsUTlg0fevlXYHwDsbW4Xsd3GmBF1PFdo3CZCnE6f3fWo0EcWDBRc=s1004)

*Add unexpected moments by switching between square and fully rounded shapes*

> 图像说明：Carousel with full rounded shapes.

### Adjust for optical roundness

When nesting rounded objects, avoid using the same corner radii for both objects. This can make the corners look unbalanced.

Instead, adjust the corner radii to be proportional to each other; this is called optical roundness. To calculate optical roundness:

- Outer radius - padding = inner radius
- For example: 48dp - 14dp = 34dp

![3 parts of corner radii to adjust.](https://lh3.googleusercontent.com/NYCQ61bX3Kz3dYe-uApDfOdCHbVa2VeTtNDYtPb5azZx-NkgsSRedwtd9BU2RlQCSEi4sDt_c7EfvU4vQ-AUmAARFk4zbDgahxLkiTTFLrYdUg=s1352)

*Padding Outer radius Inner radius*

> 图像说明：3 parts of corner radii to adjust.

![Nested carousel with optical roundness.](https://lh3.googleusercontent.com/CHCt5sifsJatAC3-X5hUq5Zrrl67y7TXsX5nKE9XqDyGKDYGHRWa5GTy5mvq1HAU5fK3gUJhN8dJnsuIreJPLxmPwcRRRuuDbbqHp3jUH2yJ=s656)

*Use different corner radii values for nested components so they have optical roundness*

> 图像说明：Nested carousel with optical roundness.

![Nested radii with the same roundness as its container.](https://lh3.googleusercontent.com/kAVUWYgK0S9CFmLfYh13ElLj-kKzT3Pynx10ZLbimCk6OEbXLSdS4NmcrtwF5bEYUwCX-j1DOUbcfiYOieVpkhI1Os8Gb3ueoXZXpk_BvfK2=s656)

*Avoid using the same corner radius value for nested objects*

> 图像说明：Nested radii with the same roundness as its container.

### Using the shape library

The Material 3 shape library can be used to create more interesting containers. Use the shape library for mostly visual elements. Avoid applying unconventional shapes to text-heavy containers.

Shapes should be used sparingly to provide a stronger emphasis and moments of delight.

![Unexpected shapes in carousel.](https://lh3.googleusercontent.com/SWpXMOB1sR1wMd-GIallBXepwJXRo3WiGvxz7mmxlnYZ8qaDNmdTgjzWFFUbKVN6qWE7ytPG7vlGYfNLJgCsPkh_OkCcAIrbNcAa06XSrR5XTQ=s1352)

*Leverage the Material shape library for moments of delight*

> 图像说明：Unexpected shapes in carousel.

## Shape morph

<!-- canonical tab URL: https://m3.material.io/styles/shape/shape-morph -->

The Material shape library supports easy transitioning, or morphing, between shapes. Shape morph is leveraged in the standard button group and loading indicator components.

## Using shape morph

Access to the Material shape library and the shape morph functionality are available through a platform-specific API.

- For Android, use the [Shapes in Compose API](https://developer.android.com/reference/kotlin/androidx/compose/material3/MaterialShapes)
- Web is not currently available

Shape morphing uses the expressive motion scheme by default. This can be switched to the standard motion scheme as needed.

[▶ 观看视频：The Material shape library contains many types of shapes that can all morph seamlessly into each other](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0f9yqna-11-shape_Shape%20morph%201.mp4?alt=media)

> 图像说明：Shapes available in the shape morph API library.

Material uses shape morphing in the standard button groupand loading indicator components.

[▶ 观看视频：The standard button group uses shape morph to show interaction](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0fa2ql9-12%20-%20Shape%20Morph%202.mp4?alt=media)

> 图像说明：Morphing buttons react to user clicking.

[▶ 观看视频：The loading indicator uses shape morph to show progress](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Fm0faip5r-13%20-%20Shape%20Morph%203.mp4?alt=media)

> 图像说明：Loading indicator with shape morph.
