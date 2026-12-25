# Web 落地指南：架构、CSS、可访问组件与渐进增强

> 官方依据：[`develop/web.md`](../raw/official-en/develop/web.md)、[`develop.md`](../raw/official-en/develop.md)。  
> 重要现状（快照 2026-12）：官方 Material Web Components 处于维护模式，基线 M3 可用，**M3 Expressive 未在官方 Web 库实现**；Android Views（MDC-Android）同样维护模式，Android 推荐 Compose。下文把“官方能力”和“工程建议”分开。

## 1. 三条 Web 路线

| 路线 | 适合 | 代价/控制点 |
| --- | --- | --- |
| 官方 Material Web（`@material/web`） | 接受基线 M3、要成熟 Web Components、React/Vue/原生都能用 | 维护模式；Expressive 样式/新组件要自己扩展或选社区方案；主题通过 CSS custom properties |
| Starter 自建 CSS + 原生 JS（本 Skill） | 需要 2026 Expressive 观感、想快速拥有可运行应用骨架、完全可控 | 你负责组件的完整可访问性/测试；复杂组件优先接 Headless primitive |
| 现有框架 UI 库映射 tokens | 已经重度使用 MUI/Vuetify/Angular Material 等 | 不要假设库默认就是 M3；逐项映射 color/type/shape/state，有的库仍偏 M2 |

### 1.1 官方 Material Web 最小示例

```bash
npm install @material/web
```

```js
import '@material/web/button/filled-button.js';
import '@material/web/icon/icon.js';
```

```html
<link rel="stylesheet" href="./tokens.css" />
<md-filled-button>
  <md-icon slot="icon">add</md-icon>
  新建项目
</md-filled-button>
```

- 在组件外层的主题容器上设置 `--md-sys-color-*`、`--md-sys-typescale-*`、shape 等自定义属性。不同版本支持的 token 名可能略有差异，以包内文档/实际检查为准。
- Material Web 的 `md-*` 组件拥有 Shadow DOM；业务 CSS 不能直接命中内部元素。用公开 custom properties/slots 定制，别靠穿透内部类名的 hack。
- 若采用官方库，先核对 release/维护状态与浏览器支持；本 Skill 不附带 npm 包缓存或保证某版本 API 不变。

## 2. CSS 架构原则

1. **Tokens 是唯一颜色/类型/形状来源**：业务 CSS 不写 `#6750A4`、`14px`、`border-radius: 12px`；至少使用 `var(--md-sys-*)` 或自己包一层语义 alias。
2. **分三层文件**：`tokens.css`（主题）→ `components.css`（组件外观与状态）→ `app.css`（页面布局与业务样式）。
3. **命名按角色/组件**：`.btn-filled` / `.ds-button--filled` 或语义 utility `.md-baseline-headline-large`；不要在业务里写 `.purple-Cta-shadow`。
4. **低特异性**：避免 `!important` 和深嵌套；用 `:where()` 降低基础样式特异性，让主题/状态可覆盖。
5. **状态层用伪元素**：按钮内 `::before` 铺满并设 `background: currentColor; opacity: 0` → hover .08 / active .10 / 键盘 focus .10；这样不改变内容色。
6. **焦点环**：`:focus-visible { outline: 3px solid var(--md-sys-color-primary); outline-offset: 2px; }`，不要 `outline: none` 除非有更显眼的替换。圆角控件用 `outline` 自会跟随 border-radius。
7. **禁用**：使用原生 `disabled` 或 `aria-disabled="true"` + 阻止交互；视觉 `opacity:.38` 只是状态的一部分。`aria-disabled` 元素仍可获得焦点用于发现，若需完全不可聚焦请用原生 disabled 并确保可读性。
8. **兼容性**：`:has()`、container queries、`color-mix()` 是现代浏览器能力；给旧浏览器合理 fallback 或避免核心布局依赖。Starter 保持无构建步骤、可直接本地打开（file://）。

## 3. 组件实现模板

### 3.1 Button（Filled 基础）

```html
<button class="btn btn--filled" type="button">保存更改</button>
```

```css
.btn {
  position: relative;
  display: inline-flex; align-items: center; justify-content: center; gap: 8px;
  min-height: 40px; padding: 0 24px;      /* Small 参考高度 40dp；各尺寸按需使用 token */
  border: 1px solid transparent; border-radius: var(--md-sys-shape-corner-full);
  font: 500 var(--md-sys-typescale-label-large-size)/var(--md-sys-typescale-label-large-line-height) var(--md-ref-typeface-plain);
  letter-spacing: var(--md-sys-typescale-label-large-tracking);
  cursor: pointer; isolation: isolate; overflow: hidden;
  transition: background-color var(--md-sys-motion-expressive-fast-effects),
              box-shadow var(--md-sys-motion-expressive-fast-effects),
              transform var(--md-sys-motion-expressive-fast-effects);
}
.btn::before {
  content: ""; position: absolute; inset: 0; z-index: -1;
  background: currentColor; opacity: 0;
  transition: opacity var(--md-sys-motion-expressive-fast-effects);
}
.btn:hover::before { opacity: .08; }
.btn:active::before { opacity: .10; }
.btn:focus-visible::before { opacity: .10; }
.btn:disabled { opacity: .38; cursor: not-allowed; pointer-events: none; }
.btn:active:not(:disabled) { transform: scale(.96); }
.btn--filled { background: var(--md-sys-color-primary); color: var(--md-sys-color-on-primary); }
.btn--tonal { background: var(--md-sys-color-secondary-container); color: var(--md-sys-color-on-secondary-container); }
.btn--outlined { color: var(--md-sys-color-primary); border-color: var(--md-sys-color-outline); }
.btn--elevated { background: var(--md-sys-color-surface-container-low); color: var(--md-sys-color-primary); }
.btn--text { color: var(--md-sys-color-primary); padding-inline: 12px; }
```

注意：这是 **Web 默认控件尺寸的可行起点**；具体组件的官方尺寸/颜色/状态 token 以 `references/components/buttons.md` 及原文 token 表为准，不要把一个 `.btn` 硬编码成所有尺寸。

### 3.2 Text field：用原生控件 + 可见 label

```html
<div class="field">
  <label for="email">邮箱</label>
  <input id="email" name="email" type="email" autocomplete="email" aria-describedby="email-error" />
  <p id="email-error" class="field-error" hidden>请输入有效邮箱地址</p>
</div>
```

- 输入框外观可用 `border:1px solid var(--md-sys-color-outline)`、`:focus-within` 2px primary、错误用 `aria-invalid="true"` + error 色和图标/文案；不要让 placeholder 代替 label。
- 表单校验时机：不要初始就报错；blur/submit 后显示，用户修改时及时清除或更新。

### 3.3 Dialog：优先原生 `<dialog>`

```html
<dialog id="confirm-delete" aria-labelledby="dlg-title">
  <h2 id="dlg-title">删除此文件？</h2>
  <p>此操作无法撤销。</p>
  <form method="dialog">
    <button value="cancel">取消</button>
    <button value="confirm">删除文件</button>
  </form>
</dialog>
```

- `showModal()` 提供顶层渲染、背景 inert 与焦点管理；仍需设置 `aria-labelledby`、关闭按钮/Esc、样式，并在关闭后把触发元素 focus 回去。原生 dialog 的 Esc 取消事件需监听 `cancel`；不要只隐藏不改焦点。
- 关闭动画不要延迟真正关闭造成可见状态不同步；减少动效时立即关。

### 3.4 Menu / Tabs / Combobox

- **Menu**：用 `role=menu/menuitem` 或 `popover` + 完整键盘模式：打开聚焦首项、上下方向键循环、Home/End、Esc 返回触发者、Enter/Space 选择；若只是普通操作列表，原生 `<details>`/按钮列表也可。不要只做视觉下拉却无键盘。
- **Tabs**：`role=tablist` + 一组 `role=tab`（`aria-selected`, `aria-controls`, `id`）+ `role=tabpanel`（`aria-labelledby`, `tabindex=0`）；方向键切换并采用 roving tabindex；不要把 tab 当普通按钮逐个 Tab。
- **Combobox/Search**：如果实现自动完成，优先用符合 ARIA APG 的成熟 primitive；必须有 `role=combobox`、`aria-expanded`、`aria-controls`、`listbox/option` 高亮同步、Esc/方向键/Enter。仅靠 div + JS 容易不可用。

### 3.5 Snackbar

- 非模态、底部居中，通常 4–10 秒后消失（若有重要 action 可适度延长/策略见组件文档）；`role="status"` 或 `aria-live="polite"`。不要抢焦点；不要在同一时刻堆多个 snackbar。
- 只用于可自动恢复/非关键通知；需要决策时用 dialog，持续状态用 banner/inline message。

## 4. 应用骨架建议（响应式）

```css
.app-shell { display: grid; min-height: 100dvh; grid-template: auto 1fr / auto 1fr; }
.app-bar { grid-column: 1 / -1; }
.nav-rail { grid-column: 1; }
.pane-main { grid-column: 2; min-width: 0; }
@media (max-width: 839px) {
  .app-shell { grid-template: auto 1fr auto / 1fr; }
  .nav-rail { display: none; }
  .pane-main { grid-column: 1; }
  .nav-bar { display: flex; grid-row: 3; }
}
```

- 更复杂时用 `grid-template-columns: 80px minmax(0,1fr)`（collapsed rail）或 `240px minmax(0,1fr)`（expanded rail）；extra-large 可三列。实际宽高按设计 token/响应式设置。
- 移动端使用 `100dvh` 而非 `100vh` 避免地址栏跳动；底部栏加 `padding-bottom: max(8px, env(safe-area-inset-bottom))`。
- 用 `min-width:0` 防止长文本破坏 grid；长单词/URL `overflow-wrap:anywhere`（仅必要时）。

## 5. 主题切换与动态色

```js
const root = document.documentElement;
function setTheme(theme) { // 'light' | 'dark' | 'system'
  if (theme === 'system') root.removeAttribute('data-theme');
  else root.dataset.theme = theme;
  localStorage.setItem('theme', theme);
}
```

- 首次渲染前内联脚本设置 `data-theme`，避免深色模式闪白；同时允许 `prefers-color-scheme` 自动。
- 动态取色：在 Web 可用 `@material/material-color-utilities`（或同名现代包，核对实际 npm 名称/版本）从 seed 生成 `Scheme` 并输出 tokens；必须在客户端首次绘制前/主题层注入，避免颜色闪烁。
- 对比度：用 distinct `data-contrast` 或替换整个 token stylesheet，而不是局部调透明度。
- 不要自动把用户壁纸当来源（Web 无系统 API 权限保证）；提供颜色选择器/预设，并允许恢复 baseline。

## 6. 性能与稳定性

- 动画仅用 `transform`/`opacity` 为主；大型列表 >100 项考虑虚拟化，但保持可访问语义与键盘。
- 图片设置 `width/height` 或 `aspect-ratio` 防布局偏移；非首屏 `loading="lazy"`；重要图片有合适 alt。
- 在 before-paint 设置主题；避免运行中大量重排；使用 CSS containment（`contain: layout paint`）在安全组件上。
- 主题切换时若使用 `transition` 颜色，避免全站 `* { transition: all }`；尊重减少动效。
- 测试真实交互：键盘-only、读屏（NVDA/VoiceOver）、浏览器缩放 200/400%、高对比模式、长中文/英文、深色模式。

