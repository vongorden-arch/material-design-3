# 颜色系统：角色、基线与动态取色

> 原文入口：[`styles/color/system.md`](../raw/official-en/styles/color/system.md)、[`roles.md`](../raw/official-en/styles/color/roles.md)、[`choosing-a-scheme.md`](../raw/official-en/styles/color/choosing-a-scheme.md)、[`static.md`](../raw/official-en/styles/color/static.md)、[`dynamic.md`](../raw/official-en/styles/color/dynamic.md)、[`advanced.md`](../raw/official-en/styles/color/advanced.md)。  
> 机器可读基线：[`data/tokens/color-baseline.json`](../data/tokens/color-baseline.json)（官方 DSM 的 **3P 默认 light/dark** 解析，50 个角色含旧别名）。完整上下文表在 `raw/source/dsdb/COLOR.*.json.gz`。

## 1. 颜色角色不是“调色板”

Material 用 **语义角色** 连接 UI 元素与颜色。一个角色代表用途（如 `primary`、`on-primary`、`surface-container`），背后可随 light/dark、对比度、动态取色切换具体值。**只按预期配对和层叠顺序组合角色**，不要随意跨组取色。

### 1.1 角色命名惯例

| 词 | 含义 |
| --- | --- |
| `surface` | 背景与大而低强调的区域 |
| `primary / secondary / tertiary` | 强调色组，按重要性/用途区分 |
| `*-container` | 前景元素（按钮、FAB、输入框等）的填充色；**不应**拿来当普通文字/图标色直接放在上面，除非用配对的 `on-*` |
| `on-*` | 放在对应父色上的文字/图标色；例如 `on-primary` 配 `primary`，`on-surface-variant` 配 `surface` |
| `*-variant` | 较低强调的替代；例：`outline-variant` 比 `outline` 更弱，只作装饰/分隔，且其他元素已提供足够对比时 |

### 1.2 26 个标准角色（6 组）+ 常用附加角色

| 组 | 角色 | 用途 |
| --- | --- | --- |
| Primary | `primary`, `on-primary`, `primary-container`, `on-primary-container` | 最高强调动作与状态：FAB、filled button、高强调图标与文本 |
| Secondary | `secondary`, `on-secondary`, `secondary-container`, `on-secondary-container` | 较低强调的选中态、tonal button、filter chip 等 |
| Tertiary | `tertiary`, `on-tertiary`, `tertiary-container`, `on-tertiary-container` | 与主/次色平衡的对比强调，小面积注意点（badge、输入焦点等）；可较自由发挥 |
| Error | `error`, `on-error`, `error-container`, `on-error-container` | 错误、紧急、破坏性状态；动态方案中默认保持静态色相，但仍适配明暗 |
| Surface | `surface`, `on-surface`, `on-surface-variant`；`surface-container-lowest/low/(default)/high/highest` | 背景与容器；`surface` 主背景，`surface-container` 默认容器（导航区等），`on-surface` 高强调文本，`on-surface-variant` 低强调文本/图标 |
| Outline | `outline`, `outline-variant` | `outline`：重要边界（输入框）；`outline-variant`：装饰分隔线等弱边界 |

**附加角色（按需使用，不确定就不用）**：

- `inverse-surface`, `inverse-on-surface`, `inverse-primary`：反色表面（Snackbar 等）上的文字/动作。
- `scrim`：模态遮罩；官方常用 32% 不透明度。
- `shadow`：阴影基色。
- 固定强调色：`primary-fixed`, `primary-fixed-dim`, `on-primary-fixed`, `on-primary-fixed-variant`（secondary、tertiary 同理）。它们在 light/dark 中保持相同 tone/明暗倾向，适合需要跨主题稳定的品牌强调。
- `surface-dim`（最暗）、`surface-bright`（最亮）：相对亮暗跨主题保持一致，不随主题反转。
- 兼容旧实现可能仍有 `background/on-background`、`surface-variant`、`surface-tint` 等；新组件优先使用上面的 surface/container 角色，不要依赖过时的 surface tint 做法。

## 2. 配对与层叠规则

- **只使用设计的配对**：`primary` 上的文本/图标用 `on-primary`；`primary-container` 上只用 `on-primary-container`；`surface`/任意 `surface-container` 上的正文用 `on-surface` 或 `on-surface-variant`。
- `*-container` 是前景元素的填充色（按钮/FAB/输入容器），不要直接当文本色。
- **不要用 primary 文字压在 primary-container 上**，也不要把 `on-primary` 放到 `primary-container`。这样在动态色/对比度切换时会失效。
- 相邻层叠区域必须有可感知的区别：用不同 surface-container roles、阴影或 scrim；不要假定某个角色固定对应某个 elevation。
- 布局区域的颜色映射应在所有断点保持一致：例如 body 永远是 `surface`，导航区域永远是 `surface-container`；不要手机一种映射、桌面另一种。
- 颜色对比：小文本 ≥4.5:1，大文本 ≥3:1，非文本 UI 边界/图标 ≥3:1；`on-*` 配对保证对应关系，任意跨组颜色不保证。

## 3. 默认 Baseline 基线色（3P）

这是官方调色板在第三方（3P）默认上下文下解析出的值；可用于本 Skill 的 starter 和快速原型。不要把 baseline 的 purple 当作唯一品牌方案。

### 3.1 Light（浅色）

| 组 | 值 |
| --- | --- |
| Primary | `primary #6750A4` · `on-primary #FFFFFF` · `primary-container #EADDFF` · `on-primary-container #4F378B` |
| Secondary | `secondary #625B71` · `on-secondary #FFFFFF` · `secondary-container #E8DEF8` · `on-secondary-container #4A4458` |
| Tertiary | `tertiary #7D5260` · `on-tertiary #FFFFFF` · `tertiary-container #FFD8E4` · `on-tertiary-container #633B48` |
| Error | `error #B3261E` · `on-error #FFFFFF` · `error-container #F9DEDC` · `on-error-container #8C1D18` |
| Surface | `surface #FEF7FF` · `on-surface #1D1B20` · `on-surface-variant #49454F` · `surface-variant #E7E0EC` |
| Surface containers | `lowest #FFFFFF` · `low #F7F2FA` · `container #F3EDF7` · `high #ECE6F0` · `highest #E6E0E9`；`dim #DED8E1` · `bright #FEF7FF` |
| Outline | `outline #79747E` · `outline-variant #CAC4D0` |
| Inverse | `inverse-surface #322F35` · `inverse-on-surface #F5EFF7` · `inverse-primary #D0BCFF` |
| Fixed accents（跨明暗固定） | `primary-fixed #EADDFF` · `primary-fixed-dim #D0BCFF` · `on-primary-fixed #21005D` · `on-primary-fixed-variant #4F378B`；secondary 同理可用 `secondary-fixed #E8DEF8` 等 |

### 3.2 Dark（深色）

| 组 | 值 |
| --- | --- |
| Primary | `primary #D0BCFF` · `on-primary #381E72` · `primary-container #4F378B` · `on-primary-container #EADDFF` |
| Secondary | `secondary #CCC2DC` · `on-secondary #332D41` · `secondary-container #4A4458` · `on-secondary-container #E8DEF8` |
| Tertiary | `tertiary #EFB8C8` · `on-tertiary #492532` · `tertiary-container #633B48` · `on-tertiary-container #FFD8E4` |
| Error | `error #F2B8B5` · `on-error #601410` · `error-container #8C1D18` · `on-error-container #F9DEDC` |
| Surface | `surface #141218` · `on-surface #E6E0E9` · `on-surface-variant #CAC4D0` · `surface-variant #49454F` |
| Surface containers | `lowest #0F0D13` · `low #1D1B20` · `container #211F26` · `high #2B2930` · `highest #36343B`；`dim #141218` · `bright #3B383E` |
| Outline | `outline #938F99` · `outline-variant #49454F` |
| Inverse | `inverse-surface #E6E0E9` · `inverse-on-surface #322F35` · `inverse-primary #6750A4` |

> 完整的 50 个已解析角色（含 fixed/secondary/tertiary、旧别名）以 `color-baseline.json` 为准。2026 默认平台/1P 可能使用不同色相（例如蓝色 Google 基线）；这里固定的是文档中第三方（3P）默认 purple baseline。

## 4. 静态 vs 动态取色

### 4.1 选型

- **静态 baseline**：还没准备动态色、从 M2 迁移、企业用户、iOS 产品或需要最小维护成本。
- **自定义静态品牌**：品牌一致性优先；用 Material Theme Builder 从品牌 seed 生成完整 scheme，导出 Web/JSON tokens。团队可自定义 primary、secondary、tertiary、neutral、neutral variant 的输入色。
- **动态（用户生成）**：来自 Android 壁纸或用户选择的 seed，适合强调个性化/系统融合的产品；需要平台能力，Web 要自己提供 seed 源或开关。
- **动态（内容生成）**：从专辑封面、海报、文章头图等提取 seed，适合媒体/内容产品。限制在相关封闭区域，且不要让内容色替代语义色。

### 4.2 算法要点（Material Color Utilities）

1. 输入一个 seed 或图像 → 提取/指定 source color。
2. 算法用 **HCT（Hue-Chroma-Tone）** 建立 primary/secondary/tertiary/neutral/neutral-variant/error 的 tonal palettes。Tone 决定感知明度，是保证对比的核心；HSL 的 lightness/saturation 与 HCT 不可互换。
3. 为各 role 选 tone：例如默认 light 的 `primary` 来自 primary40，`on-primary` 来自 primary100；dark 使用更亮/更暗的配对，并随主题反转。
4. 同时生成 light/dark 与 contrast levels：**Standard（默认）** 强调高低对比的层次；**Medium** 与 **High** 提供更强可读性，常达到约 7:1 的文本对比。用 MCU 的 Scheme 类与 contrast level，不要手写“亮一点/暗一点”。
5. Surface 使用中性调色板 tone：light 默认约 tone 98/99，dark 使用较低 tone；五个 surface-container roles 提供更细的层次，不再绑定 elevation。

### 4.3 关键术语

- **Tone**：感知明度（HCT），决定对比。Hue/Chroma 可在不影响 tone 的情况下调整；Chroma 受 hue 与 tone 的可显示范围限制。
- **Tonal palette**：同一色相的 tone 0–100 步进（含 95/98/99），不是所有 hue 都能达到相同最大 chroma。
- **Dynamic color**：同一组语义 role 自动重新生成，UI 自动适配 light/dark/contrast。

## 5. 高级自定义（先问“真的需要吗”）

1. **重新映射组件颜色**：先在现有 roles 内换（例如 card 背景从 `surface` 换到 `surface-container`），并验证所有状态/主题/对比度。
2. **添加静态自定义色**：给 MCU/Theme Builder 一个参考色，生成 main/on-main/container/on-container 四角色（如 success 语义）；在动态方案中可固定不变，必要时用 `blend/harmonize` 微调 hue 靠近主色。但品牌色要求绝对一致时不要 harmonize。
3. **Color fidelity（匹配输入色）**：算法可能为了 contrast 改变 seed 的 tone；启用 fidelity 可让输出更接近输入色，同时保持对比约束。
4. **定义新的动态 role**：必须指定 palette 来源、light/dark 参考 tones、前景背景配对、tone delta 与对比度；用 MCU 生成。
5. **定义自定义动态 scheme**：为 primary/secondary/tertiary/neutral/neutral-variant 指定自有 hue/chroma 算法规则，再调用 MCU。只在默认/已支持的品牌方案不够时做。
6. **同屏 scheme 数量**：最多混合两种来源类型；内容取色放在来源内容边界内，避免全屏随机变色。

## 6. Web 落地清单

- 使用 `--md-sys-color-{role}`；组件不写 hex。starter 的 `:root` / `[data-theme=dark]` / `prefers-color-scheme` 已给出示例。
- 只在 `:root`/theme 层重新定义 role；不要在 `.button:hover` 直接改 `primary` 值，而应叠加 state layer。
- 实现三档对比度时，最稳的是构建期生成三套 tokens 并加 `data-contrast="medium|high"`；不要运行时只调 opacity。
- 深色模式用 `color-scheme: dark` 让原生控件/滚动条匹配；图片/插画/阴影在深色下要单独检查。
- 检查所有 `on-*` 是否真正用在对应父级；把透明度叠加在容器上可能破坏原本的对比度保证。

