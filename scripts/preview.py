#!/usr/bin/env python3
"""墨排 MoPai 预览页生成器。

把排好的文章 HTML 包进一个带「复制到公众号」按钮的预览页：
在浏览器打开预览页，点按钮，文章以富文本（text/html）格式进入剪贴板，
再到微信公众号编辑器里 Ctrl+V（Mac 为 Cmd+V）粘贴，内联样式不丢失。

用法:
    python3 scripts/preview.py <文章.html> [-o 输出.html]

不指定 -o 时，输出到文章同目录下的 <文章名>.preview.html。
只使用 Python 标准库。预览页本身不进公众号，可以使用 style 标签和 JS。
"""

import argparse
import html
import sys
from pathlib import Path

TEMPLATE = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · 墨排预览</title>
<style>
  body {{ margin: 0; background: #eceae4; font-family: -apple-system, "PingFang SC", "Microsoft YaHei", sans-serif; }}
  .toolbar {{
    position: sticky; top: 0; z-index: 10;
    display: flex; align-items: center; gap: 14px; flex-wrap: wrap;
    padding: 12px 18px; background: #2e3a36; color: #f2f0e8;
    box-shadow: 0 2px 10px rgba(0,0,0,.18);
  }}
  .toolbar .brand {{ font-weight: 700; letter-spacing: 2px; }}
  .toolbar .hint {{ font-size: 13px; color: #c9d4cd; }}
  #copyBtn {{
    border: 0; border-radius: 999px; padding: 9px 22px; cursor: pointer;
    background: #3e7c6b; color: #fff; font-size: 15px; font-weight: 700;
  }}
  #copyBtn:hover {{ background: #356a5b; }}
  #copyBtn.done {{ background: #b7372a; }}
  .phone {{
    max-width: 430px; margin: 22px auto 40px; background: #fff;
    box-shadow: 0 4px 24px rgba(0,0,0,.12); border-radius: 6px; overflow: hidden;
  }}
  @media (max-width: 480px) {{ .phone {{ margin: 0 auto; border-radius: 0; }} }}
</style>
</head>
<body>
<div class="toolbar">
  <span class="brand">墨排 MoPai</span>
  <button id="copyBtn" type="button">复制到公众号</button>
  <span class="hint" id="hint">点按钮复制，再到公众号编辑器正文区粘贴（Ctrl+V / Cmd+V）</span>
</div>
<div class="phone">
<div id="article">
{article}
</div>
</div>
<script>
(function () {{
  var btn = document.getElementById('copyBtn');
  var hint = document.getElementById('hint');
  var article = document.getElementById('article');

  function feedback(ok, msg) {{
    btn.textContent = ok ? '已复制，去粘贴吧' : '复制失败，请手动全选复制';
    btn.classList.toggle('done', ok);
    hint.textContent = msg;
    setTimeout(function () {{
      btn.textContent = '复制到公众号';
      btn.classList.remove('done');
    }}, 3200);
  }}

  function fallbackCopy() {{
    var range = document.createRange();
    range.selectNodeContents(article);
    var sel = window.getSelection();
    sel.removeAllRanges();
    sel.addRange(range);
    var ok = false;
    try {{ ok = document.execCommand('copy'); }} catch (e) {{ ok = false; }}
    sel.removeAllRanges();
    return ok;
  }}

  btn.addEventListener('click', function () {{
    var htmlText = article.innerHTML;
    var plainText = article.innerText;
    if (navigator.clipboard && window.ClipboardItem) {{
      var item = new ClipboardItem({{
        'text/html': new Blob([htmlText], {{ type: 'text/html' }}),
        'text/plain': new Blob([plainText], {{ type: 'text/plain' }})
      }});
      navigator.clipboard.write([item]).then(function () {{
        feedback(true, '复制成功：到公众号编辑器正文区按 Ctrl+V / Cmd+V 粘贴');
      }}, function () {{
        var ok = fallbackCopy();
        feedback(ok, ok ? '复制成功（兼容模式）：到公众号编辑器粘贴即可'
                        : '浏览器拦截了剪贴板，请在下方文章区全选后手动复制');
      }});
    }} else {{
      var ok = fallbackCopy();
      feedback(ok, ok ? '复制成功（兼容模式）：到公众号编辑器粘贴即可'
                      : '浏览器拦截了剪贴板，请在下方文章区全选后手动复制');
    }}
  }});
}})();
</script>
</body>
</html>
"""


def main(argv=None):
    parser = argparse.ArgumentParser(description="生成带一键复制按钮的公众号文章预览页")
    parser.add_argument("article", help="排好的文章 HTML 文件（内联样式片段）")
    parser.add_argument("-o", "--output", help="输出预览页路径，默认 <文章名>.preview.html")
    args = parser.parse_args(argv)

    src = Path(args.article)
    if not src.is_file():
        print(f"错误: 文件不存在: {src}", file=sys.stderr)
        return 2

    # 强制按 UTF-8 读取，避免系统默认编码把中文读成乱码
    article_html = src.read_text(encoding="utf-8").strip()
    if not article_html:
        print(f"错误: 文章文件为空: {src}", file=sys.stderr)
        return 2

    out = Path(args.output) if args.output else src.with_suffix(".preview.html")
    page = TEMPLATE.format(title=html.escape(src.stem), article=article_html)
    # 强制按 UTF-8 写出，与页面内的 charset 声明保持一致
    out.write_text(page, encoding="utf-8")
    print(f"预览页已生成: {out}")
    print("用浏览器打开，点「复制到公众号」，再到公众号编辑器粘贴。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
