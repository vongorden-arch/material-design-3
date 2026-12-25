# Easing and duration

> 来源：https://m3.material.io/styles/motion/easing-and-duration ｜ 官方内容快照：`2026-12-17_12-20-16` ｜ 存档：官方英文原文（机器可读结构转 Markdown）

Easing and duration create responsive and expressive motion

_Updated: 2026-12-09T15:45:45.506Z_

## Applying easing & duration

<!-- canonical tab URL: https://m3.material.io/styles/motion/easing-and-duration/applying-easing-duration -->

> Note: star Note: In the expressive update, components and motion now use the motion physics system , which uses springs. Products should migrate to the new system. The easing and duration system is still used for transitions and can be used by teams that haven't yet updated to M3 Expressive, but is no longer maintained.

## Easing & duration system

The easing and duration system uses those two parameters to define how motion moves and feels. **Easing** determines how long it takes for objects to start and stop moving, defined by a curve, and **duration** determines the overall time of the animation.

## Suggested easing & duration pairs

Choosing the right combination of easing and duration can be complicated. As a simple starting point, these are sensible defaults that will work for most transitions.

| Easing | Duration | Transition type |
| --- | --- | --- |
| Emphasized | 500ms | Begin and end on screen |
| Emphasized decelerate | 400ms | Enter the screen |
| Emphasized accelerate | 200ms | Exit the screen |
| Standard | 300ms | Begin and end on screen |
| Standard decelerate | 250ms | Enter the screen |
| Standard accelerate | 200ms | Exit the screen |

## Easing

In the physical world, objects don’t start or stop instantaneously. Instead, they take time to speed up and slow down. Transitions without easing look stiff and mechanical, while a transition with easing appears more natural.

[▶ 观看视频：A transition with easing A transition without easing](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flxo5kg57-GM3-Styles-Motion-EasingAndDuration-1-v01.mp4?alt=media)

> 图像说明：Motion curve with and without easing.

Compared to the utilitarian style of M2, M3 easing is more expressive. Transitions have snappy take offs and very soft landings.

Durations are slightly longer compared to M2. This gives transitions time to come to a gentle rest without feeling abrupt.

[▶ 观看视频：M2 easing and duration M3 easing and duration](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flxo5kzx8-GM3-Styles-Motion-EasingAndDuration-2-v01.mp4?alt=media)

> 图像说明：Comparison of M2 and M3 easing curves.

### Choosing an easing set

The [emphasized easing set](/m3/pages/motion-easing-and-duration/tokens-specs#cbea5c6e-7b0d-47a0-98c3-767080a38d95) is recommended for most transitions to capture the style of M3.

The [standard easing set](/m3/pages/motion-easing-and-duration/tokens-specs#601d5552-a6e6-4d74-9886-ff8f24b9ec35) can be used for small utility focused transitions that need to be quick. The standard set is also a fallback for platforms that don't support emphasized easing, like iOS and web.

[▶ 观看视频：Emphasized easing is used for this full screen transition](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flxo5meuq-04%20-%20Emphasized%20easing.mp4?alt=media)

> 图像说明：Expanding card in a note taking app.

[▶ 观看视频：Standard easing is used for this text field transition on web. The simple style fits the utility of this component.](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flxo5ncde-GM3-Styles-Motion-EasingAndDuration-3-2-v01.mp4?alt=media)

> 图像说明：Text field selection in an email app.

### Choosing an easing type

Easing types are chosen based on how a transition moves in relation to the screen.

#### Begin & end on screen

These transitions use **emphasized** easing. It speeds up quickly and then comes to a gentle rest in order to emphasize the end of the transition.

[▶ 观看视频：This transition begins and ends on screen so it uses emphasized easing](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flxo5oi36-01%20-%20Start%20and%20End%20on%20screen_1.mp4?alt=media)

> 图像说明：Card expanding in a podcast app.

#### Enter the screen

These transitions use **emphasized decelerate** easing. It begins at peak velocity then comes to a gentle rest.

#### Exit the screen permanently

These transitions use **emphasized accelerate** easing. It begins at rest and ends at peak velocity. By ending at peak velocity, it gives the impression the exiting component cannot be retrieved.

[▶ 观看视频：This bottom sheet enters with emphasized decelerate and exits permanently with emphasized accelerate](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flxo5p261-02%20-%20Enter%20and%20Exit%20the%20screen.mp4?alt=media)

> 图像说明：Card rising from bottom of screen, then retreating quickly back to bottom of screen after being exited.

#### Exit the screen temporarily

These transitions use **emphasized** easing. By ending at rest just off screen, it gives the impression the exiting component can be retrieved.

[▶ 观看视频：This drawer enters and exits temporarily with emphasized easing](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flxo5po4q-03%20-%20Exit%20Temporarily.mp4?alt=media)

> 图像说明：Calendar menu is temporarily collapsed to the left.

## Duration

Transitions shouldn’t be jarringly fast or so slow that people feel as though they’re waiting. The right combination of duration and easing produces smooth and responsive transitions.

[▶ 观看视频：A transition with a well tuned duration is quick and easy to follow](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flxo5s08u-05%20-%20Duration%20-%20Do%202.mp4?alt=media)

> 图像说明：Clock icon is expanded to smoothly take over the screen.

[▶ 观看视频：Avoid transitions with such a short duration they become jarring](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flxo5r2t6-04%20-%20Duration%20-%20Dont%202.mp4?alt=media)

> 图像说明：Clock icon is expanded rapidly, in abrupt fashion, to take over the screen.

### Choosing a duration

Durations are chosen based on these criteria:

#### Transition size

Transitions that cover small areas of the screen have short durations. Those that traverse large areas have long durations. Scaling duration with the size of a transition area gives a consistent sense of speed.

[▶ 观看视频：This transition covers a small area with a short 200ms duration](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flxo7qkkx-06%20-%20Small%20area%202.mp4?alt=media)

> 图像说明：A series of radio buttons are selected on the Settings screen.

[▶ 观看视频：This transition covers a large area with a long 500ms duration](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flxo7qvzl-08%20-%20Large%20area%202.mp4?alt=media)

> 图像说明：An album is selected that takes over the screen.

#### Enter vs. exit transitions

Transitions that exit, dismiss, or collapse an element use shorter durations. Exit transitions are faster because they require less attention than a person’s next task.

Transitions that enter or remain persistent on the screen use longer durations. This helps people focus attention on what's new on screen.

[▶ 观看视频：An enter transition has a long duration of 500ms An exit transition has a short duration of 200ms](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flxo7rtzk-09%20-%20Enter%20Exit.mp4?alt=media)

> 图像说明：Pop up screen on an email draft has option to delete or cancel.

[▶ 观看视频：An enter transition has a long duration of 500ms An exit transition has a short duration of 200ms](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flxo7sfc7-10%20-%20Enter%20Exit.mp4?alt=media)

> 图像说明：Bottom sheet uses a longer animation duration to enter and a shorter duration to exit the screen.

## Tokens & specs

<!-- canonical tab URL: https://m3.material.io/styles/motion/easing-and-duration/tokens-specs -->

> Note: star Note: In the expressive update, components and motion now use the motion physics system , which uses springs. Products should migrate to the new system. The easing and duration system is still used for transitions and can be used by teams that haven't yet updated to M3 Expressive, but is no longer maintained.

## Tokens

Motion easing and duration can be implemented using easing and duration tokens. [Learn more about design tokens](/m3/pages/design-tokens/overview)

_Interactive design-token table `TOKEN_TYPE_UNSPECIFIED` archived as `raw/source/dsdb/TOKEN_TYPE_UNSPECIFIED.20543ce18892f7d9.json.gz`._

## Easing

### Emphasized easing set

This set is the most common because it captures the expressive style of M3.

[▶ 观看视频：Emphasized](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flxo7ug8i-GM3-Styles-Motion-Easing_Duration-Tokens-1-1-v01.mp4?alt=media)

> 图像说明：A line graph illustrating an emphasized easing pattern.

[▶ 观看视频：Emphasized decelerate](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flxo7uv91-GM3-Styles-Motion-Easing_Duration-Tokens-1-2-v01.mp4?alt=media)

> 图像说明：A line graph illustrating an emphasized decelerate easing pattern.

[▶ 观看视频：Emphasized accelerate](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flxo7v6ah-GM3-Styles-Motion-Easing_Duration-Tokens-1-3-v01.mp4?alt=media)

> 图像说明：A line graph illustrating an emphasized accelerate easing pattern.

| Info/Platform | Emphasized | Emphasized decelerate | Emphasized accelerate |
| --- | --- | --- | --- |
| Token | md.sys.motion.easing.emphasized | md.sys.motion.easing.emphasized.decelerate | md.sys.motion.easing.emphasized.accelerate |
| Android | pathInterpolator(M 0,0 C 0.05, 0, 0.133333, 0.06, 0.166666, 0.4 C 0.208333, 0.82, 0.25, 1, 1, 1) | PathInterpolator(0.05f, 0.7f, 0.1f, 1f) | PathInterpolator(0.3f, 0f, 0.8f, 0.15f) |
| CSS | N/A (Use standard as a fallback) | cubic-bezier(0.05, 0.7, 0.1, 1.0) | cubic-bezier(0.3, 0.0, 0.8, 0.15) |
| Flutter | easeInOutCubicEmphasized | Cubic(0.05, 0.7, 0.1, 1.0); | Cubic(0.3, 0.0, 0.8, 0.15); |
| iOS | N/A (Use standard as a fallback) | ControlPoints:0.05f:0.7f:0.1f:1.0f]; | ControlPoints:0.3f:0.0f:0.8f:0.15f]; |
| After Effects | Use After Effects easing panel (download) | | |

### Standard easing set

This set is used for simple, small, or utility-focused transitions.

[▶ 观看视频：Standard](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flxo7vu4c-GM3-Styles-Motion-Easing_Duration-Tokens-2-1-v01.mp4?alt=media)

> 图像说明：A line graph illustrating a standard easing pattern.

[▶ 观看视频：Standard decelerate](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flxo7w7mt-GM3-Styles-Motion-Easing_Duration-Tokens-2-2-v01.mp4?alt=media)

> 图像说明：A line graph illustrating a standard decelerate easing pattern.

[▶ 观看视频：Standard accelerate](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flxo7wjde-GM3-Styles-Motion-Easing_Duration-Tokens-2-3-v01.mp4?alt=media)

> 图像说明：A line graph illustrating a standard accelerate easing pattern.

| | Standard | Standard decelerate | Standard accelerate |
| --- | --- | --- | --- |
| Token | md.sys.motion.easing.standard | md.sys.motion.easing.standard.decelerate | md.sys.motion.easing.standard.accelerate |
| Android | PathInterpolator(0.2f, 0f, 0f, 1f) | PathInterpolator(0f, 0f, 0f, 1f) | PathInterpolator(0.3f, 0f, 1f, 1f) |
| CSS | cubic-bezier(0.2, 0.0, 0, 1.0); | cubic-bezier(0, 0, 0, 1); | cubic-bezier(0.3, 0, 1, 1); |
| Flutter | Cubic(0.2, 0.0, 0, 1.0); | Cubic(0, 0, 0, 1); | Cubic(0.3, 0, 1, 1); |
| iOS | ControlPoints:0.2f:0.0f:0.0f:1.0f | ControlPoints:0.0f:0.0f:0.0f:1.0f | ControlPoints:0.3f:0.0f:1.0f:1.0f]; |
| After Effects | Use After Effects easing panel (download) | | |

## Duration

### Short durations

These are used for small utility-focused transitions.

| Token | Value |
| --- | --- |
| md.sys.motion.duration.short1 | 50ms |
| md.sys.motion.duration.short2 | 100ms |
| md.sys.motion.duration.short3 | 150ms |
| md.sys.motion.duration.short4 | 200ms |

[▶ 观看视频：Selection controls have a short duration of 200ms with standard easing](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flxo7xbhz-GM3-Styles-Motion-Easing_Duration-Tokens-3-v01.mp4?alt=media)

> 图像说明：Animation showing a 200ms duration and standard easing curve applied to selection control interactions.

### Medium durations

These are used for transitions that traverse a medium area of the screen.

| Token | Value |
| --- | --- |
| md.sys.motion.duration.medium1 | 250ms |
| md.sys.motion.duration.medium2 | 300ms |
| md.sys.motion.duration.medium3 | 350ms |
| md.sys.motion.duration.medium4 | 400ms |

[▶ 观看视频：A FAB expanding into a sheet uses a 400ms duration with emphasized easing](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flxo7xucu-GM3-Styles-Motion-Easing_Duration-Tokens-4-v01.mp4?alt=media)

> 图像说明：Animation showing a FAB expanding into a sheet with a 400ms duration and Emphasized easing.

### Long durations

These durations are often paired with emphasized easing. They're used for large expressive transitions.

| Token | Value |
| --- | --- |
| md.sys.motion.duration.long1 | 450ms |
| md.sys.motion.duration.long2 | 500ms |
| md.sys.motion.duration.long3 | 550ms |
| md.sys.motion.duration.long4 | 600ms |

[▶ 观看视频：A card expanding to full screen uses a long 500ms duration with emphasized easing](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flxo7ysp0-GM3-Styles-Motion-Easing_Duration-Tokens-5-v01.mp4?alt=media)

> 图像说明：Animation showing a card expanding into a full screen with a 500ms duration and emphasized easing.

### Extra-long durations

Though rare, some transitions use durations above 600ms. These are usually used for ambient transitions that don't involve user input.

| Token | Value |
| --- | --- |
| md.sys.motion.duration.extra-long1 | 700ms |
| md.sys.motion.duration.extra-long2 | 800ms |
| md.sys.motion.duration.extra-long3 | 900ms |
| md.sys.motion.duration.extra-long4 | 1000ms |

[▶ 观看视频：An ambient carousel auto-advance transition uses an extra-long 1000ms duration with emphasized easing](https://firebasestorage.googleapis.com/v0/b/design-spec/o/projects%2Fgoogle-material-3%2Fimages%2Flxo7z9jk-GM3-Styles-Motion-Easing_Duration-Tokens-6-v01.mp4?alt=media)

> 图像说明：Animation showing the transition of an ambient carousel auto-advancing with a 1000ms duration and emphasized easing.
