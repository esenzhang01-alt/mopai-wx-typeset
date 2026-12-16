# 主题 · 宣纸（xuanzhi）

暖白纸面、墨黑正文、朱红点缀，像在宣纸上落字。

**适用场景**：读书、历史、文化评论等需要书卷气的题材。

## 设计令牌

| 令牌 | 色值 | 用途 |
| --- | --- | --- |
| 主色 primary | `#2B2B2B` | 标题、强调、关键装饰 |
| 辅色 aux | `#B03A2E` | 次级装饰、标记、图标 |
| 背景 bg | `#FAF6EC` | 页面/容器背景参考 |
| 正文色 text | `#33302A` | 正文与主要文字 |
| 弱化色 muted | `#8A8378` | 副标题、注释、占位行 |
| 分割线色 line | `#E3DCC8` | 边框与分割线 |
| 浅底 soft | `#F1EAD8` | 卡片、引言块底色 |

## 字体与字号层级

字体栈：`'Songti SC', 'STSong', 'SimSun', serif`（衬线（宋体系））。在最外层容器统一设置 `font-family`，子元素继承。

| 层级 | 字号 | 字重 | 行高 |
| --- | --- | --- | --- |
| 大标题 | 23–26px | 700 | 1.4–1.55 |
| 二级标题 | 19px | 700 | 1.5 |
| 三级标题 | 16px | 700 | 1.6 |
| 正文 | 16px | 400 | 1.8–1.95 |
| 辅助文字 | 13–14px | 400 | 1.7 |

## 组件

使用时把 `{{占位符}}` 替换为文章实际内容；每个组件的内联样式须完整保留。

### 头图卡

```html
<section style="border-top:3px double #2B2B2B;border-bottom:1px solid #E3DCC8;padding:26px 6px 22px 6px;margin:0 0 24px 0;text-align:center;">
  <p style="margin:0 0 12px 0;font-size:13px;letter-spacing:6px;color:#B03A2E;">{{栏目名}}</p>
  <p style="margin:0;font-size:25px;line-height:1.5;font-weight:700;color:#2B2B2B;">{{标题}}</p>
  <p style="margin:12px 0 0 0;font-size:14px;line-height:1.8;color:#8A8378;">{{副标题}}</p>
</section>
```

### 二级标题

```html
<section style="margin:32px 0 14px 0;">
  <span style="display:inline-block;background-color:#B03A2E;color:#FFFFFF;font-size:14px;font-weight:700;padding:3px 7px;vertical-align:middle;">{{序号}}</span>
  <span style="font-size:19px;font-weight:700;color:#2B2B2B;vertical-align:middle;margin-left:10px;letter-spacing:1px;">{{二级标题}}</span>
</section>
```

### 三级标题

```html
<p style="margin:22px 0 10px 0;font-size:16px;font-weight:700;color:#2B2B2B;letter-spacing:1px;">【{{三级标题}}】</p>
```

### 正文段落

```html
<p style="margin:0 0 14px 0;font-size:16px;line-height:1.95;letter-spacing:0.5px;color:#33302A;text-indent:2em;">{{正文}}</p>
```

### 引言块

```html
<section style="border-left:3px solid #B03A2E;padding:4px 0 4px 16px;margin:22px 0 22px 6px;">
  <p style="margin:0;font-size:16px;line-height:1.9;color:#2B2B2B;">{{引言}}</p>
  <p style="margin:8px 0 0 0;font-size:13px;color:#8A8378;">—— {{出处}}</p>
</section>
```

### 强调标记

```html
<span style="font-weight:700;color:#2B2B2B;">{{强调文字}}</span>
<span style="color:#B03A2E;font-weight:700;">{{标记文字}}</span>
```

### 无序列表

```html
<section style="margin:0 0 16px 0;padding-left:6px;">
  <p style="margin:0 0 8px 0;font-size:16px;line-height:1.85;color:#33302A;"><span style="color:#B03A2E;">—</span>&nbsp;&nbsp;{{条目一}}</p>
  <p style="margin:0 0 8px 0;font-size:16px;line-height:1.85;color:#33302A;"><span style="color:#B03A2E;">—</span>&nbsp;&nbsp;{{条目二}}</p>
  <p style="margin:0;font-size:16px;line-height:1.85;color:#33302A;"><span style="color:#B03A2E;">—</span>&nbsp;&nbsp;{{条目三}}</p>
</section>
```

### 分割线

```html
<section style="margin:28px 0;text-align:center;">
  <span style="display:inline-block;width:36px;border-top:1px solid #E3DCC8;vertical-align:middle;"></span>
  <span style="display:inline-block;background-color:#B03A2E;color:#FFFFFF;font-size:11px;padding:2px 5px;margin:0 10px;vertical-align:middle;">印</span>
  <span style="display:inline-block;width:36px;border-top:1px solid #E3DCC8;vertical-align:middle;"></span>
</section>
```

### 图片占位行

```html
<p style="margin:18px 0;text-align:center;font-size:13px;color:#8A8378;">【图片：{{图片描述}}】</p>
```

### 有序列表

步骤、排名、流程类内容，序号徽章延续主题装饰。

```html
<section style="margin:0 0 16px 0;">
  <p style="margin:0 0 10px 0;font-size:16px;line-height:1.8;color:#33302A;"><span style="display:inline-block;background-color:#B03A2E;color:#FFFFFF;font-size:13px;font-weight:700;padding:1px 7px;margin-right:10px;vertical-align:middle;">1</span>{{步骤一}}</p>
  <p style="margin:0 0 10px 0;font-size:16px;line-height:1.8;color:#33302A;"><span style="display:inline-block;background-color:#B03A2E;color:#FFFFFF;font-size:13px;font-weight:700;padding:1px 7px;margin-right:10px;vertical-align:middle;">2</span>{{步骤二}}</p>
  <p style="margin:0 0 10px 0;font-size:16px;line-height:1.8;color:#33302A;"><span style="display:inline-block;background-color:#B03A2E;color:#FFFFFF;font-size:13px;font-weight:700;padding:1px 7px;margin-right:10px;vertical-align:middle;">3</span>{{步骤三}}</p>
</section>
```

### 数据表格

三列数据对照；列数增减时同步增删 th/td，数字列右对齐。

```html
<section style="margin:20px 0;border:1px solid #E3DCC8;border-radius:2px;overflow:hidden;">
  <table style="width:100%;border-collapse:collapse;font-size:14px;line-height:1.7;color:#33302A;">
    <tr>
      <th style="background-color:transparent;color:#2B2B2B;font-weight:700;text-align:left;padding:10px 12px;white-space:nowrap;border-bottom:2px solid #2B2B2B;">{{表头一}}</th>
      <th style="background-color:transparent;color:#2B2B2B;font-weight:700;text-align:left;padding:10px 12px;border-bottom:2px solid #2B2B2B;">{{表头二}}</th>
      <th style="background-color:transparent;color:#2B2B2B;font-weight:700;text-align:right;padding:10px 12px;border-bottom:2px solid #2B2B2B;">{{表头三}}</th>
    </tr>
    <tr>
      <td style="padding:9px 12px;border-top:1px solid #E3DCC8;white-space:nowrap;">{{单元格}}</td>
      <td style="padding:9px 12px;border-top:1px solid #E3DCC8;white-space:nowrap;">{{单元格}}</td>
      <td style="padding:9px 12px;border-top:1px solid #E3DCC8;text-align:right;">{{单元格}}</td>
    </tr>
    <tr>
      <td style="padding:9px 12px;border-top:1px solid #E3DCC8;">{{单元格}}</td>
      <td style="padding:9px 12px;border-top:1px solid #E3DCC8;">{{单元格}}</td>
      <td style="padding:9px 12px;border-top:1px solid #E3DCC8;text-align:right;">{{单元格}}</td>
    </tr>
  </table>
</section>
```

### 代码块

代码、命令、配置片段；深色底 + 等宽字体，长行自动折行。

```html
<section style="background-color:#2B2B2B;border-radius:2px;padding:16px 18px;margin:20px 0;">
  <p style="margin:0 0 10px 0;font-size:12px;letter-spacing:2px;color:#B03A2E;">{{语言}}</p>
  <pre style="margin:0;font-family:Menlo, Consolas, 'Courier New', monospace;font-size:13px;line-height:1.75;color:#F1EAD8;white-space:pre-wrap;word-break:break-all;">{{代码}}</pre>
</section>
```

### 图片+图注

已有微信图床链接时使用；没有图床链接改用图片占位行。

```html
<section style="margin:22px 0;text-align:center;">
  <img src="{{图片链接}}" style="max-width:100%;border-radius:2px;display:block;margin:0 auto;">
  <p style="margin:9px 0 0 0;font-size:13px;line-height:1.7;color:#8A8378;">{{图注}}</p>
</section>
```

### 作者签名卡

文末作者信息，放在文末三连区之前。

```html
<section style="border-top:1px solid #E3DCC8;border-bottom:1px solid #E3DCC8;padding:16px 6px;margin:30px 0 0 0;">
  <span style="display:inline-block;width:46px;height:46px;line-height:46px;text-align:center;border-radius:50%;background-color:#B03A2E;color:#FFFFFF;font-size:19px;font-weight:700;vertical-align:middle;">{{作者首字}}</span>
  <span style="display:inline-block;vertical-align:middle;margin-left:13px;">
    <span style="display:block;font-size:15px;font-weight:700;color:#33302A;">{{作者名}}</span>
    <span style="display:block;font-size:13px;line-height:1.7;color:#8A8378;margin-top:3px;">{{作者简介}}</span>
  </span>
</section>
```

### 文末三连区

固定收尾：引导语 + 点赞/转发/推荐胶囊按钮 + 关注占位。

```html
<section style="border-top:3px double #2B2B2B;padding:24px 6px 0 6px;margin:34px 0 0 0;text-align:center;">
  <p style="margin:0 0 16px 0;font-size:15px;line-height:1.85;color:#33302A;">读完若有所得，欢迎点赞、转发、推荐。</p>
  <p style="margin:0 0 18px 0;">
    <span style="display:inline-block;border:1px solid #2B2B2B;color:#2B2B2B;font-size:14px;letter-spacing:2px;border-radius:2px;padding:7px 20px;margin:0 5px;">♥ 点赞</span><span style="display:inline-block;background-color:#B03A2E;color:#FFFFFF;font-size:14px;letter-spacing:2px;border-radius:2px;padding:7px 20px;margin:0 5px;">↗ 转发</span><span style="display:inline-block;border:1px solid #2B2B2B;color:#2B2B2B;font-size:14px;letter-spacing:2px;border-radius:2px;padding:7px 20px;margin:0 5px;">★ 推荐</span>
  </p>
  <p style="margin:0 0 6px 0;font-size:14px;font-weight:700;color:#B03A2E;">点击下方卡片，关注「{{公众号名}}」</p>
  <p style="margin:0;font-size:13px;color:#8A8378;">【公众号卡片：{{公众号名}}】</p>
</section>
```

## 适合的文章类型

读书笔记、历史文化、人物传记、书评影评。长文慢读型内容最合适；快讯、促销、强数据类不适合，节奏会被衬线体拖慢。

## 组件速查表

| 组件 | 用途 |
| --- | --- |
| 头图卡 | 栏目名 + 大标题 + 副标题，整篇只用一次 |
| 二级标题 | 章节标题，带序号 |
| 三级标题 | 小节标题 |
| 正文段落 | 正文 |
| 引言块 | 金句、引用 |
| 强调标记 | 段内强调，两种方式选其一 |
| 无序列表 | 并列条目 |
| 分割线 | 章节呼吸间隔 |
| 图片占位行 | 无图床链接时的图片位置标注 |
| 有序列表 | 步骤、排名、流程类内容，序号徽章延续主题装饰 |
| 数据表格 | 三列数据对照；列数增减时同步增删 th/td，数字列右对齐 |
| 代码块 | 代码、命令、配置片段；深色底 + 等宽字体，长行自动折行 |
| 图片+图注 | 已有微信图床链接时使用；没有图床链接改用图片占位行 |
| 作者签名卡 | 文末作者信息，放在文末三连区之前 |
| 文末三连区 | 固定收尾：引导语 + 点赞/转发/推荐胶囊按钮 + 关注占位 |
