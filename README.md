# Material Design 3 · 本地化知识 Skill 与 Web 起始模板

[![Starter demo](https://img.shields.io/badge/demo-GitHub%20Pages-6750A4)](https://vongorden-arch.github.io/material-design-3/)

> **GitHub 轻量分发版（约 11 MB）**：仓库包含完整中文知识库、90 个官方核心模型、118 篇额外文章、7 MB 原始模型、令牌与可运行模板。为避免仓库膨胀，**不提交 2.2 GB 的离线媒体缓存**；原始 Markdown 默认引用官方远程图片/视频。需要完全离线媒体时运行下方「恢复本地媒体」命令即可。

**在线预览**：https://vongorden-arch.github.io/material-design-3/

把 [Material Design 3 官方文档](https://m3.material.io/) 的核心规范、全部组件、样式系统与 2026 年的 **M3 Expressive** 更新做成了可离线查询的中文工程知识库，并附一套可直接运行的 Web 应用起始模板。

> 官方内容快照：`2026-12-17_12-20-16`；视觉与 Token 数据版本：DSM `42.1.24` 系列（详见 `raw/source/` 原始表）。  
> 主站抓取成功，因此没有把 `lht02.github.io/m3-material-zh` 当作主来源；中文参考由本 Skill 依据官方原文重新整理，而不是机翻页面。

![桌面端起始模板预览](starter/preview-desktop.png)

<sub>桌面端预览 · 移动端预览见 [`starter/preview-mobile.png`](starter/preview-mobile.png)</sub>

## 立即预览

直接用 Chrome / Edge 打开 [`starter/index.html`](starter/index.html)（不需要服务器、构建命令或网络）。  
模板提供：

- M3 Expressive 风格的浅色/深色主题、动态圆角与形状、花瓣主视觉；
- 桌面 expanded navigation rail（≥1200）、collapsed rail（840–1199）、移动端底部导航（<840）；
- 可操作按钮层级、toggle 图标按钮、chips、connected button group、switch、checkbox、表单、slider、tabs、menu、dialog、bottom/side sheet、search palette、snackbar、进度条/加载指示器、任务检查单；
- 键盘焦点环、Esc 关闭、菜单/标签页方向键、dialog 焦点行为、`prefers-reduced-motion` 与装饰动效开关；
- 完整的语义 token CSS（50 个已解析的 3P baseline light/dark color roles、15+15 typography、shape/spacing/elevation/state/motion）。

模板是**自建实现**的 M3 Expressive 起点，不是 Google 官方 Web 组件包；官方 Material Web 当前处于维护模式，Expressive 尚未在官方 Web 实现。

## 作为 Skill 使用

本目录已按 Agent Skill 结构提供 `SKILL.md`。在 DSH 中安装/启用方式：

```powershell
# 直接克隆到 DSH 的用户级 skills 目录（目录名应为 material-design-3）
git clone https://github.com/vongorden-arch/material-design-3.git "$env:USERPROFILE\.dsh\skills\material-design-3"
```

其他支持 Agent Skills 的客户端可把仓库克隆/复制到对应的 skills 目录（例如 `~/.agents/skills/material-design-3` 或 `~/.claude/skills/material-design-3`）。之后提出“按 Material 3 重置这个 Web 应用 / 设计 M3 Expressive 界面 / 检查我的组件是否符合 M3”等，Agent 会加载该 Skill。  

## 适合问什么

- “把我现有的 React/Vue/原生应用按 M3 重构，需要先改什么？”
- “M3 Expressive 的按钮有哪几种尺寸/颜色/形状？Connected button group 怎么选？”
- “帮我设计一套 M3 颜色 tokens，支持 light/dark，准备以后接动态色。”
- “这个页面的导航、卡片、对话框是否符合 Material 3？给我逐项修改清单。”
- “用 M3 的 motion physics 做菜单/底部面板动效，给出 Web 曲线和时长。”
- “我的无障碍哪里不合格？键盘、焦点、触控目标和对比度怎么改？”
- “生成一个不依赖外部依赖的 Material 3 Web 起始页/设计系统样例。”

Skill 内的 `references/` 是中文工程化整理；需要追溯原文、某组件的全部历史变体或精确 token 时，查 `raw/official-en/` 与 `raw/source/dsdb`。

## 覆盖内容

| 模块 | 内容 |
| --- | --- |
| 90 个核心文档模型 | 首页、Develop、Foundations、Styles、Components 全部 Tabs；原网站 sitemap 中 261 个核心 URL 落入这些模型的对应 Tab（另有 get-started 浏览器抓取）。 |
| 37 个组件 + All buttons 总览 | 每个组件均含 Overview / Specs / Guidelines / Accessibility（部分含 XR）的原文归档，并有一篇中文工程参考。 |
| 15 个主题中文指南 | 快速开始、基础/tokens、可访问性与交互、内容写作、色彩、字体、形状/动效、布局/自适应、高度/间距/图标、Web 落地、设备扩展。 |
| 79 个动态模块 | 53 个组件 TOKEN_TABLE、37 个组件实现 STATUS_TABLE、全局 COLOR/TYPOGRAPHY/MEASUREMENT/ELEVATION/STATE/SHAPE/MOTION 表；均为官方 DSM JSON 的 gzip 存档。 |
| 专题/博客 | 额外归档 sitemap 中全部 `blog/*` 及独立专题文章（共 118 篇，另含 get-started；标题、正文/DSM 模型、图注/链接；见 [`raw/official-en/extras-index.md`](raw/official-en/extras-index.md)）。这些是背景材料，规范优先级低于核心文档。sitemap 中 7 个不带 `/blog` 的新文章 URL 实际返回 404，已从可用的 `/blog/<slug>` 归档；`/blog/search.html` 是搜索页而非内容。 |
| 媒体 | 完整本地包含 **2,764 张图像 + 574 个视频（约 2.2 GB）**；GitHub 仓库默认不提交这 2.2 GB，原始 Markdown 先使用官方远程 URL。按「恢复本地媒体」可下载并自动切回本地链接；唯一未自动缓存的是 XR 的一段约 45 MB 背景视频，会保留远程 URL。 |
| 原始模型 | 可离线重建的 `routes.json`、内容 JSON、动态表、sitemap 与额外文章模型，压缩在 `raw/source/`。 |

> 说明：“全部内容”按站内规范/组件/样式/基础/开发文档完整归档；外部视频、Google Fonts、Figma 设计套件、GitHub 源库等链接属于外站资源，不会伪装成本地副本。每个交互式 Token 表保留完整原始 JSON，而非在 Markdown 中丢掉平台上下文。个别 Web 博客的嵌入视频/动图仅存链接或静态图，具体以归档和媒体报告为准。

## 目录结构

```text
material-design-3/
├── SKILL.md                  # Agent 入口：触发条件、速查、工程约定
├── README.md                 # 本文件
├── references/               # 中文工程参考（按主题与逐组件）
│   └── components/           # 37 个组件 + index.md
├── raw/
│   ├── official-en/          # 核心英文 Markdown；blog/（额外文章）、extras-index.md
│   ├── source/               # 官方模型与动态表的 gzip 原文
│   └── sitemap-map.md        # 386 个 sitemap URL 的本地落点对账
├── data/
│   ├── tokens/               # color-baseline / typography / shape / spacing / elevation / state / breakpoints
│   └── tables/               # 动态表索引、组件实现状态、token 表索引
├── assets/                   # 默认不存在；运行下载脚本后生成，已列入 .gitignore
├── docs/                     # starter 的静态副本，用于 GitHub Pages 在线预览
├── starter/
│   ├── index.html
│   ├── css/{tokens.css,app.css}
│   └── js/app.js
└── scripts/                  # 刷新、重建、校验、本地化工具
```

## 恢复本地媒体（可选）

```powershell
cd "$env:USERPROFILE\.dsh\skills\material-design-3"
python scripts/rehydrate_source.py
python scripts/download_media.py --research raw/_work --kinds images,videos
python scripts/build_archive.py --research raw/_work
```

下载脚本会从 `raw/source` 中记录的官方 URL 取图/视频；如所在网络需要代理，可追加 `--proxy http://127.0.0.1:7890`，并可用 `--workers-images 16 --workers-videos 8` 调整并发。完成后 `raw/official-en/` 的链接自动切到本地 `assets/`。

## 离线重建 / 更新

```powershell
cd "$env:USERPROFILE\.dsh\skills\material-design-3"
python scripts/rehydrate_source.py                 # raw/source/*.gz → raw/_work
python scripts/build_tokens.py --research raw/_work # 重建 tokens.json 与 starter/css/tokens.css
python scripts/build_tables.py --research raw/_work # 重建 data/tables/*
python scripts/build_archive.py --research raw/_work # 重建核心英文 Markdown 并写入本地图片链接
python scripts/validate_skill.py                    # 链接/结构/JSON/模板自检
```

- 重新抓取媒体：`python scripts/download_media.py --research raw/_work --kinds images,videos --proxy http://127.0.0.1:7890`（无需代理时去掉 `--proxy`；脚本支持断点续跑）。
- 重新抓取博客/专题：`python scripts/scrape_web_extras.py --research raw/_work --out . --workers 5`（需要 Playwright + Chrome）。
- 若要跟踪更新的官网版本，应更新脚本中的 `carbonVersion`/版本号与解析逻辑；不要把旧快照伪装成最新官方版本。

## 设计与实现依据摘要

- 默认色：官方 3P baseline，Light `primary #6750A4 / surface #FEF7FF`，Dark `primary #D0BCFF / surface #141218`。
- 断点：`600 / 840 / 1200 / 1600`；Compact 16dp margin，其余 24dp；pane spacer 24dp。
- 类型：15 baseline + 15 emphasized，Web `rem=sp/16`；主要动作 `label-large`。
- 动作：`--md-sys-color-*` 语义角色；只配对的 `on-*`；focus ring 3px；状态层 8/10/10/16/38%。
- 2026 组件替代：Connected button group 取代 Segmented button；expanded navigation rail 取代 navigation drawer；Docked toolbar 取代 bottom app bar。
- 实测：Chrome 桌面/移动端交互流程通过；axe-core（WCAG 2 A/AA、2.1 AA、2.2 AA、best-practice）在浅色、深色、移动端、打开对话框状态下均为 **0 violations**；200% 根字号下无横向溢出。

## 许可与归属

- 本仓库的原创中文整理、构建脚本与 Web 起始模板采用 **MIT License**（见 [LICENSE](LICENSE)）。
- 官方 Material Design 文档、图像、视频、名称与商标属于 Google 及各原作者；仓库仅作带来源链接的离线学习/工程参考，不代表 Google 官方产品。详见 [NOTICE.md](NOTICE.md)。
- 官方原文链接完整保留在各 Markdown 的“来源”行；`raw/source` 保留原始模型用于可追溯性。

## GitHub 使用提示

- 在线预览由 `docs/` 静态副本提供，GitHub Pages 的发布源设为 `main` 分支的 `/docs`；`starter/` 是唯一需要编辑的源目录，修改后同步复制到 `docs/`。
- 提交前可在本地运行 `python scripts/validate_skill.py`（需 `beautifulsoup4` 与 `markdownify`）。
- 若要提交媒体缓存，请自行承担仓库体积与上游版权条款；默认建议保持轻量，仅保留脚本按需恢复。
