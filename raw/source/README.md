# 原始来源模型

- `routes.json.gz`: Angular 应用的官方路由清单（slug → exportedCarbonFileId）。
- `content/*.json.gz`: 90 个核心页面的 DSM 内容模型，含全部 Tabs 的原始 HTML、图片、视频、资源引用。
- `dsdb/*.json.gz`: 79 个动态表（COLOR/TYPOGRAPHY/MEASUREMENT/ELEVATION/STATE/SHAPE/MOTION、组件 token/status 表）。
- `extra_content/*.json.gz`: 有 DSM 模型的博客/专题文章原文。
- `extra_manifest.json.gz`: 额外页面的 URL、标题、抓取方式与本地归档路径。
- `sitemap.xml.gz`: 抓取时的官方 sitemap（386 条 URL）。
- `get_started.md`: get-started 独家页面的浏览器渲染文本。

这些是官方网页公开提供的数据模型，用于离线可追溯；不包含 Google 的商业机密或后台源码。
