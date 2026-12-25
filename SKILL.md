---
name: material-design-3
description: "Use when designing, redesigning/resetting, theming, or implementing a Web app with Material Design 3 (M3), Material You, or M3 Expressive; when choosing M3 components, color roles, type scale, shape/motion/elevation/spacing, adaptive layouts, or accessibility rules; and when auditing whether an existing UI actually matches Material 3 rather than generic “Material-like” styling. Includes an offline English source archive, Chinese engineering references, design tokens, and a runnable dependency-free Web starter."
---

# Material Design 3 · 本地化离线知识与 Web 实施指南

> 官方快照 **2026-12-17_12-20-16**（含 M3 Expressive 与 2026 更新）。主源：[m3.material.io](https://m3.material.io/)；私有镜像站无需作为默认来源。所有核心原文、中文参考、令牌与起始模板已在本 Skill 内；GitHub 轻量分发默认不含 2.2 GB 媒体缓存，原始 Markdown 使用官方远程媒体链接，下载脚本可按需恢复完全离线媒体。

## 先做什么

1. **新应用/重构/换皮** → 读 [快速开始](references/00-quickstart.md)，按其中 7 步执行；同时读 [基础与 Token 架构](references/01-foundations.md)。
2. **改具体域** → 颜色 [04](references/04-color.md)｜字体 [05](references/05-typography.md)｜形状/动效 [06](references/06-shape-motion.md)｜布局/断点 [07](references/07-layout-adaptive.md)｜高度/间距/图标 [08](references/08-elevation-spacing-icons.md)｜可访问性/状态/键盘 [02](references/02-accessibility-interaction.md)｜文案 [03](references/03-content-writing.md)。
3. **选/做组件** → 先看 [组件索引](references/components/index.md)，再打开对应 `references/components/<slug>.md`。37 个组件均有中文参考；逐字核对或查手机/桌面/XR 细节时读 `raw/official-en/components/<slug>.md`。
4. **写 Web 代码** → 读 [Web 落地指南](references/09-web-implementation.md)；复制 `starter/index.html`、`starter/css/tokens.css`、`starter/css/app.css`、`starter/js/app.js` 为起点。
5. **桌面/手表/XR** → 读 [设备扩展](references/10-devices-and-beyond.md)。

不要先凭记忆写组件再找依据；先确认当前组件是否是 Expressive 推荐的形态。

## 必须记住的 2026 基线

- **M3 Expressive 不是 M4**，是 M3 的演化；表达性要集中在关键层级/时刻，不能全站堆叠。
- **官方 Material Web / MDC-Android 处于维护模式**，官方 Web 未实现 Expressive；要做 2026 Expressive 外观，使用本 Skill 的 tokens 自建或映射社区库，并验证版本。Android 首选 Jetpack Compose，Flutter 由 Flutter 团队维护。
- **替代关系**：`Connected button group` 替代 `Segmented button`；`Expanded navigation rail` 替代 `Navigation drawer`；`Docked toolbar` 替代 bottom app bar；M3 Expressive 新增/改进了 buttons、FAB menu、split button、toolbars、loading indicator、sliders、scroll fields、search 等。
- **断点**（2026 由 window size class 更名）：Compact `<600`｜Medium `600–839`｜Expanded `840–1199`｜Large `1200–1599`｜Extra-large `≥1600`。推荐 pane 数 `1 / 1–2 / 2 / 2 / 2–3`；Compact 用 bottom navigation bar（3–5 项），Medium+ 用 navigation rail（3–7 项 + 可选 FAB）。不要同时显示 nav bar 与 toolbar。
- **颜色角色**：26 个标准角色分 Primary/Secondary/Tertiary/Error/Surface/Outline；只用配对 `on-*`。`surface-container-{lowest,low,(default),high,highest}` 是背景层次，不绑定 elevation。`primary` baseline 光/暗为 `#6750A4 / #D0BCFF`（3P 默认；完整 50 角色在 `data/tokens/color-baseline.json`）。
- **排版**：15 baseline + 15 emphasized；基础 `Roboto`，品牌/展示可用可变字体（Roboto Flex/Google Sans Flex 等，自行核对许可）。主要角色：`display / headline / title / body / label`。按钮用 `label-large`。Web 用 rem，`rem = sp / 16`。
- **形状**：10 级 `0 / 4 / 8 / 12 / 16 / 20 / 28 / 32 / 48 / full` dp。圆角不是语义符号；需要时按交互/状态 morph。
- **动效**：优先 motion physics（expressive 更弹、standard 更克制；spatial 可过冲，effects 不可）。Web 曲线/时长见 `starter/css/tokens.css`（如 expressive default spatial：`500ms cubic-bezier(0.38,1.21,0.22,1.00)`；expressive fast effects：`150ms cubic-bezier(0.31,0.94,0.34,1.00)`）。旧 easing/duration 仍用于 transitions。
- **高度**：0/1/3/6/8/12dp 对应 level 0–5；通常 resting 0–3，4–5 留给交互。优先 tonal surface，不默认堆阴影；modal scrim 常用 32%。
- **间距**：`space100 = 8dp`；margin Compact 16dp、其他 24dp；pane spacer 24dp。
- **状态层**：hover 8% / focus 10% / pressed 10% / dragged 16% / disabled 38%；focus 还需可见 **3px** ring。触控目标 **≥48×48 CSS px**；可点击目标间建议 ≥8dp。

## 选组件速查

| 需求 | 选 | 不要/注意 |
| --- | --- | --- |
| 主操作 | Filled button；屏幕唯一主角才用 FAB | 一个屏不要多个最强调动作；Elevated 仅在复杂背景需分离时用 |
| 成组相关动作 | Standard / Connected button group 或 Split button | 不用已不推荐的 Segmented button；Split 的菜单不能当主按钮 |
| 二元选择/立即生效设置 | Switch | 表单提交的多选项不要用 switch |
| 多选/单选 | Checkbox / Radio（建议 ≤5 项） | 单选组内用方向键；每个选项都要可见 label |
| 筛选/标签 | Filter / Input chip | Expressive 中 assist/suggestion 迁移为 XS button |
| 内容容器 | Cards / Lists / Sheets | Cards 不承载整页布局；Bottom sheet 只放辅助内容 |
| 非阻断反馈 | Snackbar | 不要抢焦点；关键/不可逆决策用 Dialog |
| 阻断决策 | Basic dialog；Compact 才用 full-screen | 最多两个动作；焦点陷阱与返回必须做对 |
| 页面描述与主操作 | App bar（1–2 个关键动作）+ 需要更多常驻操作时用 toolbar | 不要把 app bar 变按钮仓库，也不要与 bottom nav 同时出现 |

完整变体/规格/Do-Don't/键盘/ARIA 见各组件文档；不要跨文档只读总结就跳过原文 Specs 的 token 表。

## 工程落地约定

- **令牌唯一来源**：业务 CSS 只消费 `var(--md-sys-color-*)`、type/shape/motion 变量；生成/修改 `starter/css/tokens.css` 或在你的框架中映射同一语义，不在组件内写 hex/字号/圆角。
- **主题**：`data-theme="dark"` 或 `prefers-color-scheme` 控制；品牌更替优先通过 MCU/Theme Builder 重新生成整套 scheme，不要只改一两个 primary shade。three contrast levels 要整套生成。
- **HTML 语义优先**：`button/a/input/label/dialog` 等；自定义 menu/tabs/combobox 必须实现完整键盘模型与 ARIA 状态。复杂选择器/组合框优先用可靠 Headless primitive。
- **动效**：优先 `transform/opacity`；可中断手势用 spring；所有装饰循环动画必须在 `prefers-reduced-motion` 下关闭/替换为淡化。
- **验收**：320–1600px 无横向滚动；键盘全流程；对话框/菜单焦点返回；200% 文字；light/dark；错误不只靠颜色；触控 ≥48px；真实长文案与空/加载/错误状态。
- **起始模板定位**：`starter/` 是自建的 M3 Expressive 风格基线，不是 Google 官方 Web 包。它包含可运行的主题切换、导航、菜单、对话框、sheet、搜索、tabs、snackbar、表单控件；扩展时继续按本 Skill 的组件规则，不要仅凭范例认定所有状态都已覆盖。

## 目录

| 路径 | 内容 |
| --- | --- |
| `references/` | 中文系统化工程参考（基础、颜色、字体、形状/动效、布局、可访问性、Web、设备），以及 `components/` 37 组件 |
| `raw/official-en/` | 90 个核心文档模型的完整英文 Markdown（含全部 Tabs、图注、Alt、状态表），以及 `blog/` 中 118 篇额外归档的专题/博客文章；索引见 `raw/official-en/index.md` 与 `extras-index.md` |
| `raw/source/` | 官方 DSM `routes.json`、内容模型、动态 token/status 表（gzip）；可离线复原后重建 |
| `raw/source/dsdb/*.json.gz` | 79 个动态表（含完整上下文 token 值）；大表在原站为交互式，不在 raw Markdown 中全部展开 |
| `data/tokens/` | 解析后的颜色/字体/形状/间距/高度/状态/断点 JSON；`data/tables/`（如生成）为快查表 |
| `assets/` | **GitHub 轻量版默认不提交**；原始 Markdown 引用官方远程媒体。需要完全离线时运行 `python scripts/rehydrate_source.py` → `python scripts/download_media.py --research raw/_work` → `python scripts/build_archive.py --research raw/_work`，生成 `assets/` 与本地链接 |
| `starter/` | 无外部依赖的 Web 起始应用（直接打开 `index.html` 即可；GitHub Actions 可自动部署演示到 Pages） |
| `scripts/` | 刷新/转换/下载/校验脚本：`build_archive.py`、`build_tokens.py`、`build_tables.py`、`download_media.py`、`scrape_web_extras.py`、`pack_sources.py`、`rehydrate_source.py`、`validate_skill.py`、`search.py` |

## 更新/重建

```powershell
# 1) 解包随附的官方模型（若 raw/_work 不存在）
python scripts/rehydrate_source.py
# 2) 可选：重新生成中文可直接使用的 baseline CSS 与 JSON
python scripts/build_tokens.py --research raw/_work
# 3) 从模型重建英文归档（如有新研究目录，覆盖 raw/official-en 核心文件）
python scripts/build_archive.py --research raw/_work
# 4) 重新下载图像/视频并重写本地链接（可选 --proxy）
python scripts/download_media.py --research raw/_work --kinds images,videos
# 5) 自检
python scripts/validate_skill.py
```

如需抓取最新官网版本，见脚本头部说明与环境变量；抓取前确认目标站点可访问并遵守适用条款。本 Skill 的知识快照日期不变时，不应把新抓取内容伪称官方当前版本。

## 边界与证据

- 规范数值以官方快照和 DSDB token 表为准；中文文档里的“Web 实现提示”明确属于工程建议，不是官方 Web API。
- 少数颜色为当前 3P baseline 解析值；1P/Google 内置基线、动态色、三档对比度会不同，应按上下文生成而非照搬。
- 博客/专题是为完整性保存的背景材料，不是规范优先级；冲突时以 `styles/`、`foundations/`、`components/` 的当前页面与 token 表为准。
