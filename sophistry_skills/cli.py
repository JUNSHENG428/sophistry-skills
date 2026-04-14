"""Command line interface for the sophistry detector."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from .detector import SophistryDetector


def build_parser() -> argparse.ArgumentParser:
    """Create the CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog="sophistry-detector",
        description="识别中文表达中的常见诡辩模式，并给出拆招建议。",
    )
    parser.add_argument(
        "text",
        nargs="*",
        help="直接传入一段要分析的文本。未提供时可配合 --file 或标准输入使用。",
    )
    parser.add_argument(
        "-t",
        "--text",
        dest="inline_text",
        help="用显式参数传入要分析的文本。",
    )
    parser.add_argument(
        "-f",
        "--file",
        type=Path,
        help="从文件中读取多条文本，每行一条，空行与 # 注释行会被忽略。",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="以 JSON 格式输出结果，适合与脚本或其他工具集成。",
    )
    parser.add_argument(
        "--pretty",
        action="store_true",
        help="配合 --json 使用，输出格式化 JSON。",
    )
    parser.add_argument(
        "--list-types",
        action="store_true",
        help="列出内置支持的诡辩类型后退出。",
    )
    return parser


def load_inputs(args: argparse.Namespace, parser: argparse.ArgumentParser) -> list[str]:
    """Resolve inputs from flags, positional arguments, file, or stdin."""
    if args.inline_text and args.text:
        parser.error("请在位置参数和 --text 之间二选一。")

    if args.file:
        if not args.file.exists():
            parser.error(f"输入文件不存在: {args.file}")
        lines = args.file.read_text(encoding="utf-8").splitlines()
        return [line.strip() for line in lines if line.strip() and not line.strip().startswith("#")]

    if args.inline_text:
        return [args.inline_text.strip()]

    if args.text:
        joined = " ".join(args.text).strip()
        return [joined] if joined else []

    if not sys.stdin.isatty():
        text = sys.stdin.read().strip()
        return [text] if text else []

    return []


def render_type_catalog(detector: SophistryDetector) -> str:
    """Render all available sophistry types."""
    lines = ["支持的诡辩类型:", ""]
    for category, sophistry_types in detector.list_types().items():
        lines.append(f"[{category}]")
        for sophistry_type in sophistry_types:
            lines.append(f"- {sophistry_type}")
        lines.append("")
    return "\n".join(lines).rstrip()


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint."""
    parser = build_parser()
    args = parser.parse_args(argv)
    detector = SophistryDetector()

    if args.list_types:
        print(render_type_catalog(detector))
        return 0

    inputs = load_inputs(args, parser)
    if not inputs:
        parser.print_help(sys.stderr)
        return 1

    reports = [detector.analyze(text) for text in inputs]

    if args.json:
        payload: object
        if len(reports) == 1:
            payload = reports[0].to_dict()
        else:
            payload = [report.to_dict() for report in reports]
        indent = 2 if args.pretty else None
        print(json.dumps(payload, ensure_ascii=False, indent=indent))
        return 0

    if len(reports) == 1:
        print(reports[0].to_text())
        return 0

    rendered_reports: list[str] = []
    for index, report in enumerate(reports, start=1):
        header = f"==================== [{index}] ===================="
        rendered_reports.append(f"{header}\n{report.to_text()}")
    print("\n\n".join(rendered_reports))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
