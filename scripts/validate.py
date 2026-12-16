#!/usr/bin/env python3
"""墨排 MoPai 校验脚本。

检查一份准备粘贴进微信公众号编辑器的 HTML 是否违反编辑器约束：
禁用标签/属性、相对路径图片、未替换占位符、过长单行等。

用法:
    python3 scripts/validate.py <html文件>

退出码: 0 = 通过（无错误），1 = 存在错误，2 = 用法错误。
只使用 Python 标准库。
"""

import re
import sys
from pathlib import Path

# (正则, 级别, 说明) —— 级别 error 阻断交付，warning 仅提示
RULES = [
    (r"<\s*style\b", "error", "出现 <style> 标签，公众号编辑器会将其删除，样式将全部失效"),
    (r"<\s*script\b", "error", "出现 <script> 标签，公众号不支持 JavaScript"),
    (r"<\s*link\b[^>]*stylesheet", "error", "出现外部样式表引用，公众号不支持"),
    (r"<\s*iframe\b", "error", "出现 <iframe>，公众号编辑器会将其删除"),
    (r"<\s*figure\b", "error", "出现 <figure> 标签，粘贴后结构会被拆散，请改用占位行或普通段落"),
    (r"\sclass\s*=", "error", "出现 class 属性，编辑器会删除 class，依赖它的样式将失效"),
    (r"\sid\s*=", "error", "出现 id 属性，编辑器会删除 id"),
    (r"\son\w+\s*=", "error", "出现事件属性（onclick 等），公众号不支持 JavaScript"),
    (r"position\s*:\s*fixed", "error", "出现 position:fixed，公众号不支持固定定位"),
    (r"position\s*:\s*absolute", "warning", "出现 position:absolute，粘贴后布局可能错乱，请确认必要性"),
    (r"var\s*\(\s*--", "error", "出现 CSS 变量 var(--...)，公众号不支持"),
    (r"@media\b", "error", "出现 @media 媒体查询，公众号不支持"),
    (r":hover\b", "warning", "出现 :hover 伪类，公众号不支持，该样式不会生效"),
]

IMG_SRC = re.compile(r"<\s*img\b[^>]*\ssrc\s*=\s*\"([^\"]*)\"", re.IGNORECASE)
PLACEHOLDER = re.compile(r"\{\{([^{}]+)\}\}")
MAX_LINE = 2000  # 单行长度上限（字符），过长通常意味着未格式化的粘连代码


def check(text):
    """返回 (errors, warnings)，每项为 (行号, 说明) 列表。"""
    errors, warnings = [], []
    lines = text.splitlines()

    for lineno, line in enumerate(lines, start=1):
        for pattern, level, message in RULES:
            if re.search(pattern, line, re.IGNORECASE):
                (errors if level == "error" else warnings).append((lineno, message))

        for src in IMG_SRC.findall(line):
            if src.startswith(("http://", "https://")):
                if "mmbiz.qpic.cn" not in src and "mmbiz.qlogo.cn" not in src:
                    warnings.append(
                        (lineno, f"图片为外部链接（{src[:60]}…），非微信图床图片粘贴后可能被拦截")
                    )
            elif src.startswith("data:"):
                warnings.append((lineno, "图片为 data: 内嵌数据，体积大且可能被编辑器过滤"))
            else:
                errors.append(
                    (lineno, f"图片为相对/本地路径（{src}），粘贴后必然丢失，请改用占位行或微信图床链接")
                )

        for name in PLACEHOLDER.findall(line):
            if name.strip() == "公众号名":
                errors.append(
                    (lineno, "占位符 {{公众号名}} 未替换，请填入实际公众号名称后再交付")
                )
            else:
                errors.append((lineno, f"占位符 {{{{{name}}}}} 未替换"))

        if len(line) > MAX_LINE:
            warnings.append(
                (lineno, f"单行长度 {len(line)} 字符，超过 {MAX_LINE}，建议拆行便于检查")
            )

    return errors, warnings


def main(argv):
    if len(argv) != 2:
        print("用法: python3 scripts/validate.py <html文件>", file=sys.stderr)
        return 2

    path = Path(argv[1])
    if not path.is_file():
        print(f"错误: 文件不存在: {path}", file=sys.stderr)
        return 2

    text = path.read_text(encoding="utf-8", errors="replace")
    errors, warnings = check(text)

    for lineno, message in errors:
        print(f"  [错误] 第 {lineno} 行: {message}")
    for lineno, message in warnings:
        print(f"  [警告] 第 {lineno} 行: {message}")

    print(f"{path.name}: {len(errors)} 个错误, {len(warnings)} 个警告")
    if errors:
        print("校验未通过，请修正错误后重跑。")
        return 1
    print("校验通过，可以交付。")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
