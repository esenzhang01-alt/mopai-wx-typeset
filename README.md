# 墨排 MoPai

把 Markdown 文章排成可以直接粘贴进微信公众号编辑器的 HTML —— 样式全部内联，粘贴不掉格式。

墨排是一个给 AI Agent（Claude Code / Codex / Cursor 等）用的技能（Skill）：你把写好的 Markdown 交给 Agent，它按选定的主题逐段套用组件，生成一份内联样式的 HTML；你复制、粘贴到公众号编辑器，填标题、传封面、预览，就可以发布。

![六套主题预览](docs/images/themes-overview.png)

## 为什么需要它

公众号编辑器会过滤掉大部分「网页写法」：`<style>` 标签、class、id、JavaScript、外部样式表统统留不住。能活下来的只有写在每个标签 `style` 属性里的内联样式。手动给每一段写内联样式既慢又容易写错；墨排把这件事变成一套可复用的主题组件 + 一份约束清单 + 一个校验脚本，让 Agent 每次都排得稳、排得一致。

## 特性

- **6 套原创主题 × 15 个组件**：青瓷、宣纸、黛蓝、朱砂、松绿、夜读，覆盖清雅、人文、专业、热烈、自然、深色阅读等常见气质；每套含头图卡、标题、正文、引言、强调、无序/有序列表、数据表格、代码块、分割线、图片占位、图片+图注、作者签名卡、文末三连区，结构同构、视觉各异。
- **一键复制到公众号**：`scripts/preview.py` 生成带复制按钮的预览页，点击即以富文本格式写入剪贴板，到公众号编辑器直接粘贴，不掉格式、不乱码。
- **文末三连区**：点赞 / 转发 / 推荐胶囊按钮 + 关注引导 + 公众号卡片占位，六套主题各按自身配色设计，文章结尾一键套用。
- **图片占位约定**：正文图片用居中灰色占位行标注，作者在公众号素材库手动上传替换，避免相对路径图片粘贴后丢失。
- **自带校验脚本**：纯 Python 标准库，检查禁用标签、未替换占位符、相对路径图片等问题，交付前跑一遍。
- **零依赖**：主题是 Markdown 文件，脚本只用标准库，克隆下来就能用。

## 快速开始

### 1. 安装技能

把本仓库克隆到你的 Agent 技能目录（具体路径以你使用的 Agent 为准），或直接把仓库放在项目里让 Agent 读取 `SKILL.md`：

```bash
git clone https://github.com/esenzhang01-alt/mopai-wx-typeset.git
```

### 2. 使用

对 Agent 说一句类似的话即可：

> 用墨排把这篇 Markdown 排成公众号文章，主题用青瓷。

Agent 会按 `SKILL.md` 的工作流执行：读取文章 → 选择主题 → 按主题组件生成内联样式 HTML → 图片位置留占位行 → 运行校验脚本 → 生成一键复制预览页 → 交付。

### 3. 发布

1. 在浏览器打开预览页（`<文章名>.preview.html`），点「复制到公众号」按钮；
2. 公众号后台 → 新的创作 → 文章，在正文区粘贴（Ctrl+V / Cmd+V）；
3. 把灰色占位行逐个替换成素材库里的图片，公众号卡片占位行替换成名片；
4. 填标题、摘要、封面，手机预览确认后发布。

也可以手动生成预览页：

```bash
python3 scripts/preview.py <文章.html>            # 输出 <文章名>.preview.html
python3 scripts/preview.py <文章.html> -o 预览.html
```

## 主题一览

| 主题 | 文件 | 气质 | 适合题材 |
| --- | --- | --- | --- |
| 青瓷 qingci | `references/themes/qingci.md` | 青绿釉色 + 米白，清雅 | 生活方式、健康、随笔 |
| 宣纸 xuanzhi | `references/themes/xuanzhi.md` | 暖白纸面 + 墨黑 + 朱红，人文 | 读书、历史、文化评论 |
| 黛蓝 dailan | `references/themes/dailan.md` | 深蓝灰 + 雾蓝，克制专业 | 科技、财经、职场方法论 |
| 朱砂 zhusha | `references/themes/zhusha.md` | 朱红 + 暖灰，热烈 | 活动、观点、节日专题 |
| 松绿 songlv | `references/themes/songlv.md` | 深松绿 + 浅米，自然 | 户外、旅行、自然观察 |
| 夜读 yedu | `references/themes/yedu.md` | 深色背景 + 柔和浅字 | 故事、夜话、情感长文 |

## 主题画廊

同一篇示例文章《晨跑这件事，难的不是跑，是起床》在六套主题下的实排效果（390px 宽度截图）：

| 青瓷 qingci | 宣纸 xuanzhi | 黛蓝 dailan |
| --- | --- | --- |
| ![青瓷主题](docs/images/theme-qingci.png) | ![宣纸主题](docs/images/theme-xuanzhi.png) | ![黛蓝主题](docs/images/theme-dailan.png) |
| **朱砂 zhusha** | **松绿 songlv** | **夜读 yedu** |
| ![朱砂主题](docs/images/theme-zhusha.png) | ![松绿主题](docs/images/theme-songlv.png) | ![夜读主题](docs/images/theme-yedu.png) |

## 校验脚本

```bash
python3 scripts/validate.py <html文件>
```

检查项包括：`<style>` / `<script>` 标签、class / id 属性、`position:fixed`、相对路径图片、`<figure>` 标签、未替换的 `{{占位符}}`、过长单行等。输出错误与警告计数；退出码为 0 表示通过（无错误），1 表示存在错误。

校验器自带负向测试（12 个坏样本 + 1 个好样本），改规则后跑一遍确认没漏检：

```bash
python3 tests/test_validate.py
```

## 示例

`examples/` 目录里有两篇示例文章和它们的排版成品：

- `examples/sample-article.md` —— 随笔类原稿，六套主题各排了一份：`sample-qingci.html` / `sample-xuanzhi.html` / `sample-dailan.html` / `sample-zhusha.html` / `sample-songlv.html` / `sample-yedu.html`
- `examples/sample-data.md` —— 数据/清单类原稿（含表格、有序列表、代码块），黛蓝主题成品为 `sample-data-dailan.html`

任选一份成品，用 `python3 scripts/preview.py examples/sample-qingci.html` 生成预览页，即可一键复制到公众号编辑器试效果。

## 目录结构

```
mopai-wx-typeset/
├── SKILL.md                  # 技能主文件（Agent 入口）
├── README.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
├── references/
│   └── themes/               # 6 套主题 × 15 个组件
│       ├── qingci.md
│       ├── xuanzhi.md
│       ├── dailan.md
│       ├── zhusha.md
│       ├── songlv.md
│       └── yedu.md
├── scripts/
│   ├── validate.py           # 校验脚本（标准库）
│   └── preview.py            # 一键复制预览页生成器（标准库）
├── tests/
│   └── test_validate.py      # 校验器负向测试
├── docs/
│   └── images/               # 主题画廊截图
└── examples/
    ├── sample-article.md     # 随笔类示例原稿
    ├── sample-<主题>.html    # 六套主题成品
    ├── sample-data.md        # 数据/清单类示例原稿
    └── sample-data-dailan.html
```

## 贡献

欢迎提交新主题或改进现有组件。新增主题的完整要求（必备 15 个组件、自测渲染与校验、画廊图）见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 协议

[MIT](LICENSE)
