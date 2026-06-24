# beautiful-html-slides

活泼风格(Capsule)的单文件 HTML 讲解幻灯片,配套一个为视频录制设计的「录制台」。

## 内容

- **`泛读与中考英语.html`** — 成品 deck:《课本刷题都做了,为什么考试还不行?》,20 页,讲泛读对初中英语的重要性。方向键/空格翻页、触屏滑动、右侧导航圆点;内置提词器与可选的浏览器内录制。
- **`录制台.html`** — 16:9 录制外壳。用 `<iframe>` 把 deck 嵌进一个固定 16:9 画布,右侧放提词器(自动读每页讲稿、跟随翻页高亮、可自动滚)和翻页按钮。用 Camtasia 等录屏工具的「自定义区域」框住画布即可,提词器与按钮不入镜。父↔iframe 用 `postMessage` 通信,双击即用,无需本地服务器。
- **`build_deck.py` / `build_previews.py`** — 由模板拼装 deck / 预览页的脚本。
- **`deck/`、`previews/`** — 其他 deck 与风格预览。

## 录制工作流

1. 双击打开 `录制台.html`。
2. 左侧绿框 = 录制画布(纯幻灯片);右侧 = 提词器 + 翻页。
3. 录屏软件选「自定义区域」框住绿框开录。
4. 用右侧 ◀ ▶ 或键盘 `←/→/空格` 翻页,提词器自动跟随。

> 注:幻灯片模板库 `beautiful-html-templates`(来自 [zarazhangrui/beautiful-html-templates](https://github.com/zarazhangrui/beautiful-html-templates))未包含在本仓库中。
