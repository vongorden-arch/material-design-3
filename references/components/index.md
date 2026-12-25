# 组件索引（37 个组件 + 总览）

> 每篇为从官方 **Overview / Specs / Guidelines / Accessibility / XR（如有）** 提炼的中文工程参考；官方英文原文与完整切换页在 [`../../raw/official-en/components/`](../../raw/official-en/components/)。  
> 优先记住三条：**Connected button group 替代 Segmented button；Expanded navigation rail 替代 Navigation drawer；官方 Web 库只覆盖基线 M3，Expressive 外观需按 tokens 自建或映射。**

## 动作 / Actions

| 组件 | 一句话定位 | 中文参考 | 原文 |
| --- | --- | --- | --- |
| Button | 离散动作；fills/tonal/outlined/elevated/text + Expressive 5 尺寸、round/square、toggle | [buttons.md](buttons.md) | [原文](../../raw/official-en/components/buttons.md) |
| Button group | standard / connected 成组相关动作；Connected 取代 segmented button；单/多选与形状 morph | [button-groups.md](button-groups.md) | [原文](../../raw/official-en/components/button-groups.md) |
| FAB | 屏幕最常见/最重要单一动作；regular / medium / large，图标必须清楚 | [floating-action-button.md](floating-action-button.md) | [原文](../../raw/official-en/components/floating-action-button.md) |
| Extended FAB | 需要文字标签才能理解动作时使用；small/medium/large | [extended-fab.md](extended-fab.md) | [原文](../../raw/official-en/components/extended-fab.md) |
| FAB menu | 从普通 FAB 展开 2–6 个相关动作；不配 extended FAB | [fab-menu.md](fab-menu.md) | [原文](../../raw/official-en/components/fab-menu.md) |
| Icon button | 紧凑辅助动作；default/toggle，filled/tonal/outlined/standard；需要有 tooltip | [icon-buttons.md](icon-buttons.md) | [原文](../../raw/official-en/components/icon-buttons.md) |
| Segmented button | 2–5 项简单单选/多选；**Expressive 不再推荐，迁移到 connected button group** | [segmented-buttons.md](segmented-buttons.md) | [原文](../../raw/official-en/components/segmented-buttons.md) |
| Split button | 主操作 + 相邻菜单按钮；leading 执行、trailing 展开更多相关动作 | [split-button.md](split-button.md) | [原文](../../raw/official-en/components/split-button.md) |
| Toolbar | 承载一组页面操作；docked/floating，standard/vibrant；不要与 navigation bar 同时出现 | [toolbars.md](toolbars.md) | [原文](../../raw/official-en/components/toolbars.md) |
| All buttons 总览 | 按强调等级选择 10 类按钮；每屏保持单一最突出动作 | [all-buttons 原文](../../raw/official-en/components/all-buttons.md) | — |

## 选择 / 输入 / Input & selection

| 组件 | 一句话定位 | 中文参考 | 原文 |
| --- | --- | --- | --- |
| Checkbox | 多选相关选项；支持父项 indeterminate → 全选；18dp 容器、40dp state layer、48dp target | [checkbox.md](checkbox.md) | [原文](../../raw/official-en/components/checkbox.md) |
| Radio button | 一组互斥选项单选，建议 ≤5 项；方向键组内移动，Tab 只进组一次 | [radio-button.md](radio-button.md) | [原文](../../raw/official-en/components/radio-button.md) |
| Switch | 独立设置立即生效的 on/off；不是表单提交项；轨道 52×32dp | [switch.md](switch.md) | [原文](../../raw/official-en/components/switch.md) |
| Slider | 连续/分档/范围；Expressive 新增大尺寸、垂直、inset icon；值为标准/分档 stops | [sliders.md](sliders.md) | [原文](../../raw/official-en/components/sliders.md) |
| Chips | filter/input（主推）及旧 assist/suggestion；选择/筛选/输入标签，注意 M3 Expressive 尺寸变化 | [chips.md](chips.md) | [原文](../../raw/official-en/components/chips.md) |
| Text fields | filled/outlined；label、helper/error 与输入状态清晰，Expressive 2026 更新圆角与指示器 | [text-fields.md](text-fields.md) | [原文](../../raw/official-en/components/text-fields.md) |
| Scroll fields | Expressive 新组件：滚动或键入数字/时间，小/中/大三档；必须同时提供键盘输入 | [scroll-fields.md](scroll-fields.md) | [原文](../../raw/official-en/components/scroll-fields.md) |
| Search | Search bar/docked/expanded/full-screen + suggestions；expressive 统一 search，contained 推荐 | [search.md](search.md) | [原文](../../raw/official-en/components/search.md) |

## 导航 / 集合 / Navigation & collections

| 组件 | 一句话定位 | 中文参考 | 原文 |
| --- | --- | --- | --- |
| Lists | 查找并操作列表项；标准/分段视觉；选中指示与可扫读格式 | [lists.md](lists.md) | [原文](../../raw/official-en/components/lists.md) |
| Tabs | 同级内容分类；primary（主目的地）/secondary（二级分类）；方向键移动并激活 | [tabs.md](tabs.md) | [原文](../../raw/official-en/components/tabs.md) |
| Navigation bar | compact/medium 的 3–5 个顶级目的地；Expressive 推荐 flexible，更矮更现代 | [navigation-bar.md](navigation-bar.md) | [原文](../../raw/official-en/components/navigation-bar.md) |
| Navigation rail | medium 及以上，collapsed 3–7 目的地 + FAB；expanded rail 支持 standard/modal，替代 drawer | [navigation-rail.md](navigation-rail.md) | [原文](../../raw/official-en/components/navigation-rail.md) |
| Navigation drawer | **Expressive 不再推荐**，迁移 expanded navigation rail；保留作兼容参考 | [navigation-drawer.md](navigation-drawer.md) | [原文](../../raw/official-en/components/navigation-drawer.md) |
| Menus | 临时动作集合（常显用 toolbar）；默认键盘完整、关闭返回焦点；支持上下文菜单 | [menus.md](menus.md) | [原文](../../raw/official-en/components/menus.md) |
| Date pickers | docked / modal calendar / modal input；适合不确定日期；生日等用 input | [date-pickers.md](date-pickers.md) | [原文](../../raw/official-en/components/date-pickers.md) |
| Time pickers | scroll（内联）/ input（可模态）/ dial（模态）；仅选时/分，支持 12/24 小时与文本输入 | [time-pickers.md](time-pickers.md) | [原文](../../raw/official-en/components/time-pickers.md) |

## 容器 / 弹层 / 反馈 / Containment & feedback

| 组件 | 一句话定位 | 中文参考 | 原文 |
| --- | --- | --- | --- |
| Cards | 承载相关元素；elevated/filled/outlined 三种风格，不是整页布局容器 | [cards.md](cards.md) | [原文](../../raw/official-en/components/cards.md) |
| Carousel | 多项目横向浏览；六布局；full-screen 强制滚动吸附；提供单指针/键盘替代 | [carousel.md](carousel.md) | [原文](../../raw/official-en/components/carousel.md) |
| Dialogs | 阻断并要求用户处理的单一任务；basic/full-screen；最多两个动作、焦点陷阱与返回 | [dialogs.md](dialogs.md) | [原文](../../raw/official-en/components/dialogs.md) |
| Bottom sheets | compact/medium 的次要内容/操作；standard/modal 区别是 scrim；≤640dp 宽、顶部 28dp 圆角 | [bottom-sheets.md](bottom-sheets.md) | [原文](../../raw/official-en/components/bottom-sheets.md) |
| Side sheets | 不打断主内容的辅助内容；standard/modal；大屏可常驻，max 400dp | [side-sheets.md](side-sheets.md) | [原文](../../raw/official-en/components/side-sheets.md) |
| Snackbar | 非阻断的短暂反馈；同时仅一个，通常底部；关键决策改用 dialog | [snackbar.md](snackbar.md) | [原文](../../raw/official-en/components/snackbar.md) |
| Loading indicator | **Expressive 新组件**：替代多数不确定型 circular，通过 morph 动画表达加载；约 200ms–5s | [loading-indicator.md](loading-indicator.md) | [原文](../../raw/official-en/components/loading-indicator.md) |
| Progress indicators | linear/circular，determinate/indeterminate；Expressive 可加 wavy、调整厚度 | [progress-indicators.md](progress-indicators.md) | [原文](../../raw/official-en/components/progress-indicators.md) |
| Tooltips | 为控件补充上下文；plain（图标按钮说明）/ rich（标题、链接、按钮） | [tooltips.md](tooltips.md) | [原文](../../raw/official-en/components/tooltips.md) |
| Badges | 小点/数字标签；锚定图标边界右上，≤4 字符（含 +），默认 error 色 | [badges.md](badges.md) | [原文](../../raw/official-en/components/badges.md) |
| Dividers | 只在无法靠留白分组时使用；1dp outline-variant，full/inset/middle-inset/vertical | [divider.md](divider.md) | [原文](../../raw/official-en/components/divider.md) |

## 栏 / App bars

| 组件 | 一句话定位 | 中文参考 | 原文 |
| --- | --- | --- | --- |
| App bars | 页面顶部描述当前页与 1–2 个关键动作；search/small/medium flexible/large flexible；页面动作多时用 toolbar | [app-bars.md](app-bars.md) | [原文](../../raw/official-en/components/app-bars.md) |

## 读组件文档的方法

1. 先看 **定位与选型**，确认不是“看起来像”就用。
2. 看 **变体与配置**，特别标记 M3 Expressive 的删除/替代项。
3. 需要精确尺寸/颜色 token 时打开对应 `raw/official-en/components/<slug>.md` 的 Specs section 和 token 模块。
4. 实现后在 [09-web-implementation.md](../09-web-implementation.md) 与 [02-accessibility-interaction.md](../02-accessibility-interaction.md) 的检查单中验收。

