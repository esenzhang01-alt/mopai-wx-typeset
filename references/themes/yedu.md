# 主题 · 夜读（yedu）

深色底、柔和浅字、一点暖金，像深夜留的一盏灯。

**适用场景**：故事、夜话、情感长文等适合睡前读的题材。注意：整篇需用深色容器包裹。

## 设计令牌

| 令牌 | 色值 | 用途 |
| --- | --- | --- |
| 主色 primary | `#D9C08A` | 标题、强调、关键装饰 |
| 辅色 aux | `#8FA3BF` | 次级装饰、标记、图标 |
| 背景 bg | `#1E222B` | 页面/容器背景参考 |
| 正文色 text | `#D8DCE4` | 正文与主要文字 |
| 弱化色 muted | `#8B93A3` | 副标题、注释、占位行 |
| 分割线色 line | `#363E4E` | 边框与分割线 |
| 浅底 soft | `#262C38` | 卡片、引言块底色 |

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
<section style="border:1px solid #363E4E;border-radius:14px;padding:30px 22px;margin:0 0 24px 0;text-align:center;background-color:#262C38;">
  <p style="margin:0 0 12px 0;font-size:12px;letter-spacing:5px;color:#D9C08A;">{{栏目名}}</p>
  <p style="margin:0;font-size:24px;line-height:1.55;font-weight:700;color:#F0EDE4;">{{标题}}</p>
  <p style="margin:14px 0 0 0;font-size:14px;line-height:1.8;color:#8B93A3;">{{副标题}}</p>
</section>
```

### 二级标题

```html
<section style="margin:34px 0 16px 0;text-align:center;">
  <p style="margin:0 0 8px 0;font-size:12px;letter-spacing:4px;color:#D9C08A;">{{序号}}</p>
  <p style="margin:0;font-size:19px;font-weight:700;color:#F0EDE4;letter-spacing:2px;">{{二级标题}}</p>
</section>
```

### 三级标题

```html
<p style="margin:24px 0 10px 0;font-size:16px;font-weight:700;color:#D9C08A;letter-spacing:1px;">{{三级标题}}</p>
```

### 正文段落

```html
<p style="margin:0 0 15px 0;font-size:16px;line-height:1.95;letter-spacing:0.5px;color:#D8DCE4;">{{正文}}</p>
```

### 引言块

```html
<section style="background-color:#262C38;border-radius:14px;padding:22px;margin:22px 0;text-align:center;">
  <p style="margin:0;font-size:16px;line-height:1.9;color:#F0EDE4;">{{引言}}</p>
  <p style="margin:12px 0 0 0;font-size:13px;color:#8B93A3;">—— {{出处}}</p>
</section>
```

### 强调标记

```html
<span style="color:#D9C08A;font-weight:700;">{{强调文字}}</span>
<span style="border-bottom:1px solid #8FA3BF;">{{标记文字}}</span>
```

### 无序列表

```html
<section style="margin:0 0 16px 0;">
  <p style="margin:0 0 9px 0;font-size:16px;line-height:1.85;color:#D8DCE4;"><span style="color:#D9C08A;">·</span>&nbsp;&nbsp;{{条目一}}</p>
  <p style="margin:0 0 9px 0;font-size:16px;line-height:1.85;color:#D8DCE4;"><span style="color:#D9C08A;">·</span>&nbsp;&nbsp;{{条目二}}</p>
  <p style="margin:0;font-size:16px;line-height:1.85;color:#D8DCE4;"><span style="color:#D9C08A;">·</span>&nbsp;&nbsp;{{条目三}}</p>
</section>
```

### 分割线

```html
<p style="margin:28px 0;text-align:center;font-size:12px;letter-spacing:8px;color:#8B93A3;">✦ ✦ ✦</p>
```

### 图片占位行

```html
<p style="margin:18px 0;text-align:center;font-size:13px;color:#8B93A3;">【图片：{{图片描述}}】</p>
```

### 有序列表

步骤、排名、流程类内容，序号徽章延续主题装饰。

```html
<section style="margin:0 0 16px 0;">
  <p style="margin:0 0 10px 0;font-size:16px;line-height:1.8;color:#D8DCE4;"><span style="color:#D9C08A;font-weight:700;font-size:15px;margin-right:10px;">1</span>{{步骤一}}</p>
  <p style="margin:0 0 10px 0;font-size:16px;line-height:1.8;color:#D8DCE4;"><span style="color:#D9C08A;font-weight:700;font-size:15px;margin-right:10px;">2</span>{{步骤二}}</p>
  <p style="margin:0 0 10px 0;font-size:16px;line-height:1.8;color:#D8DCE4;"><span style="color:#D9C08A;font-weight:700;font-size:15px;margin-right:10px;">3</span>{{步骤三}}</p>
</section>
```

### 数据表格

三列数据对照；列数增减时同步增删 th/td，数字列右对齐。

```html
<section style="margin:20px 0;border:1px solid #363E4E;border-radius:14px;overflow:hidden;">
  <table style="width:100%;border-collapse:collapse;font-size:14px;line-height:1.7;color:#D8DCE4;">
    <tr>
      <th style="background-color:#262C38;color:#D9C08A;font-weight:700;text-align:left;padding:10px 12px;white-space:nowrap;">{{表头一}}</th>
      <th style="background-color:#262C38;color:#D9C08A;font-weight:700;text-align:left;padding:10px 12px;">{{表头二}}</th>
      <th style="background-color:#262C38;color:#D9C08A;font-weight:700;text-align:right;padding:10px 12px;">{{表头三}}</th>
    </tr>
    <tr>
      <td style="padding:9px 12px;border-top:1px solid #363E4E;white-space:nowrap;">{{单元格}}</td>
      <td style="padding:9px 12px;border-top:1px solid #363E4E;white-space:nowrap;">{{单元格}}</td>
      <td style="padding:9px 12px;border-top:1px solid #363E4E;text-align:right;">{{单元格}}</td>
    </tr>
    <tr>
      <td style="padding:9px 12px;border-top:1px solid #363E4E;">{{单元格}}</td>
      <td style="padding:9px 12px;border-top:1px solid #363E4E;">{{单元格}}</td>
      <td style="padding:9px 12px;border-top:1px solid #363E4E;text-align:right;">{{单元格}}</td>
    </tr>
  </table>
</section>
```

### 代码块

代码、命令、配置片段；深色底 + 等宽字体，长行自动折行。

```html
<section style="background-color:#14181F;border:1px solid #363E4E;border-radius:14px;padding:16px 18px;margin:20px 0;">
  <p style="margin:0 0 10px 0;font-size:12px;letter-spacing:2px;color:#8FA3BF;">{{语言}}</p>
  <pre style="margin:0;font-family:Menlo, Consolas, 'Courier New', monospace;font-size:13px;line-height:1.75;color:#D8DCE4;white-space:pre-wrap;word-break:break-all;">{{代码}}</pre>
</section>
```

### 图片+图注

已有微信图床链接时使用；没有图床链接改用图片占位行。

```html
<section style="margin:22px 0;text-align:center;">
  <img src="{{图片链接}}" style="max-width:100%;border-radius:14px;display:block;margin:0 auto;">
  <p style="margin:9px 0 0 0;font-size:13px;line-height:1.7;color:#8B93A3;">{{图注}}</p>
</section>
```

### 作者签名卡

文末作者信息，放在文末三连区之前。

```html
<section style="background-color:#262C38;border:1px solid #363E4E;border-radius:14px;padding:18px 20px;margin:30px 0 0 0;">
  <span style="display:inline-block;width:46px;height:46px;line-height:46px;text-align:center;border-radius:50%;background-color:#D9C08A;color:#1E222B;font-size:19px;font-weight:700;vertical-align:middle;">{{作者首字}}</span>
  <span style="display:inline-block;vertical-align:middle;margin-left:13px;">
    <span style="display:block;font-size:15px;font-weight:700;color:#D8DCE4;">{{作者名}}</span>
    <span style="display:block;font-size:13px;line-height:1.7;color:#8B93A3;margin-top:3px;">{{作者简介}}</span>
  </span>
</section>
```

### 文末三连区

固定收尾：引导语 + 点赞/转发/推荐胶囊按钮 + 关注占位。

```html
<section style="border:1px solid #363E4E;border-radius:14px;background-color:#262C38;padding:26px 20px;margin:34px 0 0 0;text-align:center;">
  <p style="margin:0 0 16px 0;font-size:15px;line-height:1.85;color:#D8DCE4;">夜深了。如果这篇陪到了你，欢迎点赞、转发、推荐。</p>
  <p style="margin:0 0 18px 0;">
    <span style="display:inline-block;border:1px solid #D9C08A;color:#D9C08A;background-color:#262C38;font-size:14px;letter-spacing:1px;border-radius:999px;padding:8px 16px;margin:0 4px;">♥ 点赞</span><span style="display:inline-block;border:1px solid #D9C08A;color:#D9C08A;background-color:#262C38;font-size:14px;letter-spacing:1px;border-radius:999px;padding:8px 16px;margin:0 4px;">↗ 转发</span><span style="display:inline-block;border:1px solid #D9C08A;color:#D9C08A;background-color:#262C38;font-size:14px;letter-spacing:1px;border-radius:999px;padding:8px 16px;margin:0 4px;">★ 推荐</span>
  </p>
  <p style="margin:0 0 6px 0;font-size:14px;font-weight:700;color:#D9C08A;">点击下方卡片，关注「{{公众号名}}」</p>
  <p style="margin:0;font-size:13px;color:#8B93A3;">【公众号卡片：{{公众号名}}】</p>
</section>
```

## 适合的文章类型

故事连载、夜话随笔、情感长文、睡前阅读。整篇深色容器包裹，适合沉浸式阅读；数据图表多的文章慎用，深底上表格信息密度受限。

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
