# 主题 · 朱砂（zhusha）

朱红打头、暖灰托底，热烈但不俗气。

**适用场景**：活动、观点、节日专题等需要情绪和行动力的题材。

## 设计令牌

| 令牌 | 色值 | 用途 |
| --- | --- | --- |
| 主色 primary | `#B7372A` | 标题、强调、关键装饰 |
| 辅色 aux | `#E08A6D` | 次级装饰、标记、图标 |
| 背景 bg | `#FBF7F2` | 页面/容器背景参考 |
| 正文色 text | `#3A3230` | 正文与主要文字 |
| 弱化色 muted | `#96837C` | 副标题、注释、占位行 |
| 分割线色 line | `#EBDCD2` | 边框与分割线 |
| 浅底 soft | `#F9ECE4` | 卡片、引言块底色 |

## 字体与字号层级

字体栈：`-apple-system, 'PingFang SC', 'Microsoft YaHei', sans-serif`（无衬线（系统字体））。在最外层容器统一设置 `font-family`，子元素继承。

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
<section style="padding:26px 4px 20px 4px;margin:0 0 24px 0;border-bottom:4px solid #B7372A;">
  <p style="margin:0 0 12px 0;"><span style="display:inline-block;background-color:#B7372A;color:#FFFFFF;font-size:12px;font-weight:700;letter-spacing:2px;border-radius:999px;padding:3px 12px;">{{栏目名}}</span></p>
  <p style="margin:0;font-size:26px;line-height:1.4;font-weight:800;color:#3A3230;">{{标题}}</p>
  <p style="margin:12px 0 0 0;font-size:14px;line-height:1.7;color:#96837C;">{{副标题}}</p>
</section>
```

### 二级标题

```html
<section style="margin:32px 0 14px 0;">
  <span style="font-size:20px;font-weight:800;color:#3A3230;">{{二级标题}}</span>
  <span style="display:block;width:44px;height:5px;background-color:#B7372A;border-radius:3px;margin-top:8px;"></span>
</section>
```

### 三级标题

```html
<p style="margin:22px 0 10px 0;font-size:16px;font-weight:700;color:#B7372A;">▍{{三级标题}}</p>
```

### 正文段落

```html
<p style="margin:0 0 14px 0;font-size:16px;line-height:1.85;letter-spacing:0.4px;color:#3A3230;">{{正文}}</p>
```

### 引言块

```html
<section style="background-color:#F9ECE4;border-radius:4px;padding:20px 22px;margin:20px 0;text-align:center;">
  <p style="margin:0;font-size:17px;line-height:1.8;font-weight:700;color:#B7372A;">{{引言}}</p>
  <p style="margin:10px 0 0 0;font-size:13px;color:#96837C;">—— {{出处}}</p>
</section>
```

### 强调标记

```html
<span style="color:#B7372A;font-weight:700;">{{强调文字}}</span>
<span style="border-bottom:2px solid #E08A6D;">{{标记文字}}</span>
```

### 无序列表

```html
<section style="margin:0 0 16px 0;">
  <p style="margin:0 0 10px 0;font-size:16px;line-height:1.8;color:#3A3230;"><span style="display:inline-block;background-color:#F9ECE4;color:#B7372A;font-weight:700;border-radius:999px;padding:0 9px;margin-right:8px;">1</span>{{条目一}}</p>
  <p style="margin:0 0 10px 0;font-size:16px;line-height:1.8;color:#3A3230;"><span style="display:inline-block;background-color:#F9ECE4;color:#B7372A;font-weight:700;border-radius:999px;padding:0 9px;margin-right:8px;">2</span>{{条目二}}</p>
  <p style="margin:0;font-size:16px;line-height:1.8;color:#3A3230;"><span style="display:inline-block;background-color:#F9ECE4;color:#B7372A;font-weight:700;border-radius:999px;padding:0 9px;margin-right:8px;">3</span>{{条目三}}</p>
</section>
```

### 分割线

```html
<p style="margin:26px 0;text-align:center;"><span style="display:inline-block;width:8px;height:8px;background-color:#B7372A;border-radius:50%;"></span></p>
```

### 图片占位行

```html
<p style="margin:18px 0;text-align:center;font-size:13px;color:#96837C;">【图片：{{图片描述}}】</p>
```

### 有序列表

步骤、排名、流程类内容，序号徽章延续主题装饰。

```html
<section style="margin:0 0 16px 0;">
  <p style="margin:0 0 10px 0;font-size:16px;line-height:1.8;color:#3A3230;"><span style="display:inline-block;background-color:#F9ECE4;color:#B7372A;font-weight:700;border-radius:999px;padding:0 9px;margin-right:8px;">1</span>{{步骤一}}</p>
  <p style="margin:0 0 10px 0;font-size:16px;line-height:1.8;color:#3A3230;"><span style="display:inline-block;background-color:#F9ECE4;color:#B7372A;font-weight:700;border-radius:999px;padding:0 9px;margin-right:8px;">2</span>{{步骤二}}</p>
  <p style="margin:0 0 10px 0;font-size:16px;line-height:1.8;color:#3A3230;"><span style="display:inline-block;background-color:#F9ECE4;color:#B7372A;font-weight:700;border-radius:999px;padding:0 9px;margin-right:8px;">3</span>{{步骤三}}</p>
</section>
```

### 数据表格

三列数据对照；列数增减时同步增删 th/td，数字列右对齐。

```html
<section style="margin:20px 0;border:1px solid #EBDCD2;border-radius:12px;overflow:hidden;">
  <table style="width:100%;border-collapse:collapse;font-size:14px;line-height:1.7;color:#3A3230;">
    <tr>
      <th style="background-color:#F9ECE4;color:#B7372A;font-weight:700;text-align:left;padding:10px 12px;white-space:nowrap;">{{表头一}}</th>
      <th style="background-color:#F9ECE4;color:#B7372A;font-weight:700;text-align:left;padding:10px 12px;">{{表头二}}</th>
      <th style="background-color:#F9ECE4;color:#B7372A;font-weight:700;text-align:right;padding:10px 12px;">{{表头三}}</th>
    </tr>
    <tr>
      <td style="padding:9px 12px;border-top:1px solid #EBDCD2;white-space:nowrap;">{{单元格}}</td>
      <td style="padding:9px 12px;border-top:1px solid #EBDCD2;white-space:nowrap;">{{单元格}}</td>
      <td style="padding:9px 12px;border-top:1px solid #EBDCD2;text-align:right;">{{单元格}}</td>
    </tr>
    <tr>
      <td style="padding:9px 12px;border-top:1px solid #EBDCD2;">{{单元格}}</td>
      <td style="padding:9px 12px;border-top:1px solid #EBDCD2;">{{单元格}}</td>
      <td style="padding:9px 12px;border-top:1px solid #EBDCD2;text-align:right;">{{单元格}}</td>
    </tr>
  </table>
</section>
```

### 代码块

代码、命令、配置片段；深色底 + 等宽字体，长行自动折行。

```html
<section style="background-color:#3A3230;border-radius:12px;padding:16px 18px;margin:20px 0;">
  <p style="margin:0 0 10px 0;font-size:12px;letter-spacing:2px;color:#E08A6D;">{{语言}}</p>
  <pre style="margin:0;font-family:Menlo, Consolas, 'Courier New', monospace;font-size:13px;line-height:1.75;color:#F6E9E2;white-space:pre-wrap;word-break:break-all;">{{代码}}</pre>
</section>
```

### 图片+图注

已有微信图床链接时使用；没有图床链接改用图片占位行。

```html
<section style="margin:22px 0;text-align:center;">
  <img src="{{图片链接}}" style="max-width:100%;border-radius:12px;display:block;margin:0 auto;">
  <p style="margin:9px 0 0 0;font-size:13px;line-height:1.7;color:#96837C;">{{图注}}</p>
</section>
```

### 作者签名卡

文末作者信息，放在文末三连区之前。

```html
<section style="background-color:#F9ECE4;border-radius:12px;padding:18px 20px;margin:30px 0 0 0;">
  <span style="display:inline-block;width:46px;height:46px;line-height:46px;text-align:center;border-radius:50%;background-color:#B7372A;color:#FFFFFF;font-size:19px;font-weight:700;vertical-align:middle;">{{作者首字}}</span>
  <span style="display:inline-block;vertical-align:middle;margin-left:13px;">
    <span style="display:block;font-size:15px;font-weight:700;color:#3A3230;">{{作者名}}</span>
    <span style="display:block;font-size:13px;line-height:1.7;color:#96837C;margin-top:3px;">{{作者简介}}</span>
  </span>
</section>
```

### 文末三连区

固定收尾：引导语 + 点赞/转发/推荐胶囊按钮 + 关注占位。

```html
<section style="background-color:#B7372A;border-radius:12px;padding:26px 20px;margin:34px 0 0 0;text-align:center;">
  <p style="margin:0 0 16px 0;font-size:15px;line-height:1.85;color:#FFFFFF;">看完别走，点赞、转发、推荐走一波。</p>
  <p style="margin:0 0 18px 0;">
    <span style="display:inline-block;background-color:#FFFFFF;color:#B7372A;font-size:14px;font-weight:700;border-radius:999px;padding:8px 20px;margin:0 5px;">♥ 点赞</span><span style="display:inline-block;background-color:#FFFFFF;color:#B7372A;font-size:14px;font-weight:700;border-radius:999px;padding:8px 20px;margin:0 5px;">↗ 转发</span><span style="display:inline-block;background-color:#FFFFFF;color:#B7372A;font-size:14px;font-weight:700;border-radius:999px;padding:8px 20px;margin:0 5px;">★ 推荐</span>
  </p>
  <p style="margin:0 0 6px 0;font-size:14px;font-weight:700;color:#FFFFFF;">点击下方卡片，关注「{{公众号名}}」</p>
  <p style="margin:0;font-size:13px;color:#F3D9CF;">【公众号卡片：{{公众号名}}】</p>
</section>
```

## 适合的文章类型

观点评论、活动专题、节日策划、热点解读、行动号召类。需要情绪和推动力的题材最合适；学术、讣闻等庄重题材禁用。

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
