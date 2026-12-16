#!/usr/bin/env python3
"""validate.py 的负向/正向测试：坏 HTML 必须被拦下（退出码 1），好 HTML 必须通过（退出码 0）。

运行: python3 tests/test_validate.py
只使用 Python 标准库。
"""

import subprocess
import sys
import tempfile
from pathlib import Path

VALIDATE = Path(__file__).resolve().parent.parent / "scripts" / "validate.py"

BAD_CASES = {
    "style标签": "<style>p{color:red}</style><p>正文</p>",
    "script标签": "<script>alert(1)</script><p>正文</p>",
    "class属性": '<p class="body">正文</p>',
    "id属性": '<p id="x">正文</p>',
    "事件属性": '<p onclick="go()">正文</p>',
    "相对路径图片": '<p><img src="images/a.jpg"></p>',
    "本地路径图片": '<p><img src="file:///tmp/a.jpg"></p>',
    "figure包裹": "<figure><p>图</p></figure>",
    "未替换占位符": "<p>{{标题}}</p>",
    "公众号名未替换": "<p>关注「{{公众号名}}」</p>",
    "position固定定位": '<p style="position:fixed;bottom:0;">正文</p>',
    "CSS变量": '<p style="color:var(--main);">正文</p>',
}

GOOD_CASE = (
    '<section style="font-family:sans-serif;padding:20px 16px;">'
    '<p style="margin:0 0 14px 0;font-size:16px;line-height:1.85;color:#2E3A36;">正文一段。</p>'
    '<p style="margin:18px 0;text-align:center;font-size:13px;color:#7A8A84;">【图片：示例图】</p>'
    "</section>"
)


def run(html_text):
    with tempfile.NamedTemporaryFile(
        "w", suffix=".html", encoding="utf-8", delete=False
    ) as f:
        f.write(html_text)
        path = f.name
    proc = subprocess.run(
        [sys.executable, str(VALIDATE), path], capture_output=True, text=True
    )
    Path(path).unlink(missing_ok=True)
    return proc.returncode, proc.stdout


def main():
    failures = []
    for name, html_text in BAD_CASES.items():
        code, out = run(html_text)
        status = "通过" if code == 1 else "失败"
        print(f"[{status}] 坏样本「{name}」退出码 {code}（期望 1）")
        if code != 1:
            failures.append(name)
    code, out = run(GOOD_CASE)
    status = "通过" if code == 0 else "失败"
    print(f"[{status}] 好样本退出码 {code}（期望 0）")
    if code != 0:
        failures.append("好样本")
        print(out)
    if failures:
        print(f"\n{len(failures)} 个用例失败: {failures}")
        return 1
    print(f"\n全部 {len(BAD_CASES) + 1} 个用例通过。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
