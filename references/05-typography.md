# 排版：Type scale、字体角色与强调样式

> 原文入口：[`styles/typography.md`](../raw/official-en/styles/typography.md) ｜ 机器可读：[`data/tokens/typography.json`](../data/tokens/typography.json)｜ CSS 类：`starter/css/tokens.css` 中的 `.md-baseline-*` / `.md-emphasized-*`。

## 1. 总体结构

M3 只有 **一套 type scale**，但包含两套风格：

- **15 个 baseline 样式**：`display / headline / title / body / label` × `large / medium / small`。
- **15 个 emphasized 样式**：同样的 15 个尺寸，但字重更高、少量字距/光学调整；用于选择、动作、标题和其他强调时刻。
- 两套可以混用，不是互相替代；大多数正文/常规界面仍用 baseline，不要整页加粗。
- 每个样式都有复合 token（同时含 font/size/weight/tracking/line-height）和可拆分的单项 token，便于响应式、无障碍缩放或品牌字体替换。
- 文字尺寸单位：Android 用 `sp`，Web 用 `rem`；默认根字号 16px 时 `rem = sp / 16`。字距：`em/rem = tracking(px) / font-size(px)`。

## 2. 15 个样式的用途

| 角色 | 用途 | 注意 |
| --- | --- | --- |
| Display | 最大的展示文字：hero、呼吸/冥想、编辑化大标题、关键数字 | 不用于控件标签、正文或密集信息；长文慎用 |
| Headline | 比 Title 更突出、短小的标题；适合小屏重要段落/区块 | 可搭配表达性/品牌字体，但要调整行高/字距以保读 |
| Title | 中等强调、相对短的标题/导航栏标题/卡片标题/分区标题 | 使用品牌展示字体需谨慎；标题层级不应仅靠字体区分 |
| Body | 较长阅读文本 | 用适合小字号的可读字体，避免展示体/手写体做长正文 |
| Label | 小号、功能性文字：按钮、tab、caption、表单标签 | Button 默认 `label-large`；label 仍应可快速扫读 |

在常见 Web 页面，一个克制组合够用：`headline-large` 页面标题、`title-large` 区块、`body-large` 正文、`label-large` 按钮、`body-small`/`label-medium` 辅助说明。不要为了“用满 15 档”而制造无意义的字号差。

## 3. 三个可执行原则

1. **建立层级但不堆叠**：通过尺寸、字重、颜色/对比、间距和位置共同形成层级；不要所有标题都加粗或都放大。
2. **强调是局部事件**：用 emphasized 强调所选、关键 CTA、关键指标、成功时刻；长正文保持 baseline 的正常字重。
3. **可读性优先**：字号/行高/字距随字体和脚本调整；阅读文字的行宽理想约 40–60 字符；不要用固定高度裁切 200% 文本。

## 4. Baseline token 数值（3P 默认）

尺寸/行高单位为 sp（Web 除以 16 得 rem，见下方转换表）；tracking 为 px（当前 3P 表；`0` 表示表内未给出额外字距）。字体为文档明确的默认 `Roboto`（Web 实现可退化到系统无衬线）。

| 样式 | Size (sp) | Line height (sp) | Tracking (px) | Weight |
| --- | ---: | ---: | ---: | ---: |
| display-large | 57 | 64 | -0.25 | 400 |
| display-medium | 45 | 52 | 0 | 400 |
| display-small | 36 | 44 | 0 | 400 |
| headline-large | 32 | 40 | 0 | 400 |
| headline-medium | 28 | 36 | 0 | 400 |
| headline-small | 24 | 32 | 0 | 400 |
| title-large | 22 | 28 | 0 | 400 |
| title-medium | 16 | 24 | 0.15 | 500 |
| title-small | 14 | 20 | 0.10 | 500 |
| body-large | 16 | 24 | 0.50 | 400 |
| body-medium | 14 | 20 | 0.25 | 400 |
| body-small | 12 | 16 | 0.40 | 400 |
| label-large | 14 | 20 | 0.10 | 500 |
| label-medium | 12 | 16 | 0.50 | 500 |
| label-small | 11 | 16 | 0.50 | 500 |

## 5. Emphasized token 数值（3P 默认）

尺寸/行高/字距与 baseline 对应项相同，主要是字重提升（标题/标签更高）：

| 样式 | Baseline 字重 → Emphasized 字重 | 说明 |
| --- | --- | --- |
| display-large / medium / small | 400 → **500** | 展示标题更有力量，仍保持同一尺寸/行高 |
| headline-large / medium / small | 400 → **500** | 强标题 |
| title-large | 400 → **500** | 区块标题 |
| title-medium / small | 500 → **700** | 小标题强调明显，别整页使用 |
| body-large / medium / small | 400 → **500** | 用于选中的文本、强调短段，非普通长文默认 |
| label-large / medium / small | 500 → **700** | 高强调按钮/标签，适合 hero CTA，非所有控件默认 |

> 需要逐项核对 token 名称与上下文：`md.sys.typescale.<style>.*` 与 `md.sys.typescale.emphasized.<style>.*`；完整表见 `raw/source/dsdb/TYPOGRAPHY.*.json.gz`。

## 6. 常用换算

| Android sp | Web rem |
| ---: | ---: |
| 10 | 0.625 |
| 11 | 0.6875 |
| 12 | 0.75 |
| 14 | 0.875 |
| 16 | 1 |
| 22 | 1.375 |
| 24 | 1.5 |
| 36 | 2.25 |
| 45 | 2.8125 |
| 57 | 3.5625 |
| 60 | 3.75 |

字距例：`0.5px / 16px = 0.03125em`；`0.25px / 14px ≈ 0.0179em`。Starter 已将跟踪值换算为 rem，因此在根字号变化时仍按比例缩放。

## 7. 字体体系

- **Brand typeface**：用于较大的样式（Display、Headline、可选 Title），表达品牌个性。
- **Plain typeface**：用于较小样式（Body、Label），优先可读性。
- 默认/3P token 表解析为 `Roboto`；官方仍鼓励用适合品牌的字体替换。Web starter 的字体栈以 `Roboto / Roboto Flex / Noto Sans SC` 来回退，不强制联网下载字体。
- 快照中文档还强调了 **Roboto Flex、Roboto Serif、Roboto Mono**（可变轴：weight/width/slant/optical size 等）与 **Google Sans Flex**（2026 页面重点报道的开源可变字体）；它们是增强选项，不是许可证自动授予——使用前自行确认字体许可与项目分发方式。
- 中文/日文/韩文等 CJK 字体必须保证相应字重/字形完整；不要把拉丁展示字体直接套在中文上造成缺字。实际项目中通常 `font-family` 将拉丁品牌字体放在前面、CJK 字体放 fallback（须检查混排基线）。
- 可变字体让 same family 在不同光学尺寸/字重/字宽调节；编辑化处理（大号、斜体、压缩/扩展）只用在高强调标题/hero，不牺牲可读性。

## 8. 文本缩放、截断与换行

- 支持系统/浏览器缩放与用户字号设置；文字放大到 200% 时不应被容器裁切。避免只用固定 `px` 字号；用 `rem`、`line-height` 比例、`min-height` 而非死高度。
- 不要用 `overflow:hidden` 一刀切文字；优先允许换行。必须截断时（如单行列表标题）提供完整内容访问方式，并避免截断关键区分信息。
- 一行长度：正文建议 40–60 字符；宽屏通过 `max-width: 65ch` 等限制。行高：M3 token 已指定；中文页面可根据字体实际墨迹微调但不要压缩到 <1.4 倍正文。
- 避免 CSS `text-transform: uppercase` 用于长标签/导航（破坏 sentence case 并降低可读性/本地化），小 eyebrow 也尽量不用全大写。

## 9. Web 实现

```css
.page-title {
  font: 400 var(--md-sys-typescale-headline-large-size)/var(--md-sys-typescale-headline-large-line-height)
        var(--md-ref-typeface-brand);
  letter-spacing: var(--md-sys-typescale-headline-large-tracking);
}
.page-title--emphasized {
  font-weight: var(--md-sys-typescale-emphasized-headline-large-weight);
}
```

- Starter 直接提供 `.md-baseline-headline-large`、`.md-emphasized-headline-large` 等类；业务类可组合这些 tokens。
- `font` 简写不支持 letter-spacing，务必单独写；或是直接使用类。
- 用 `font-display: swap`/系统字体回退避免阻塞；自托管可变字体时按实际用到的字形/轴做子集化，注意 OFL/许可。
- 中文项目不要照抄英文 letter-spacing；负 tracking 对 CJK 尤其可能伤可读性，应在实际字体下测试。

