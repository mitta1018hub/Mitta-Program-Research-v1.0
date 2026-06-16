#!/usr/bin/env python3
"""Build V1.0-styled Mitta program research workbooks from JSON rows."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter


DARK_BLUE = "1F4E79"
LIGHT_BLUE = "D9EAF7"
PALE_BLUE = "EAF4FB"
PALE_GREEN = "E2F0D9"
WHITE = "FFFFFF"
DARK_TEXT = "1F1F1F"
RED = "C00000"

THIN = Side(style="thin", color="A6A6A6")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)

SCHOOL_HEADERS = [
    "院校信息",
    "专业",
    "难度分析",
    "学校资源判断",
    "专业路径建议",
    "学校环境与生活环境",
    "申请轮次",
    "申请文书要求",
    "备注信息",
]

PROGRAM_HEADERS = [
    "院校信息",
    "专业信息",
    "专业概述",
    "项目课程设置",
    "核心课程",
    "专业资源",
    "相关学术资源",
    "其他学术资源",
]


def is_uncertain(value: Any) -> bool:
    text = "" if value is None else str(value)
    markers = ["待核实", "待核查", "链接待核实", "课程页待核实", "无法核实"]
    return any(marker in text for marker in markers)


def style_cell(cell, *, fill: str | None = None, bold: bool = False, color: str = DARK_TEXT,
               h: str = "left", v: str = "center", size: int = 10):
    cell.font = Font(name="Arial", size=size, bold=bold, color=color)
    cell.alignment = Alignment(horizontal=h, vertical=v, wrap_text=True)
    cell.border = BORDER
    if fill:
        cell.fill = PatternFill("solid", fgColor=fill)


def set_col_widths(ws, widths):
    for idx, width in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(idx)].width = width


def write_school_headers(ws):
    ws.merge_cells("A1:A2")
    ws.merge_cells("B1:B2")
    ws.merge_cells("C1:E1")
    ws.merge_cells("F1:F2")
    ws.merge_cells("G1:H1")
    ws.merge_cells("I1:I2")
    top = {
        "A1": "院校信息",
        "B1": "专业",
        "C1": "专业选择分析",
        "F1": "学校环境与生活环境",
        "G1": "申请要求",
        "I1": "备注信息",
    }
    second = {"C2": "难度分析", "D2": "学校资源判断", "E2": "专业路径建议", "G2": "申请轮次", "H2": "申请文书要求"}
    for coord, value in {**top, **second}.items():
        ws[coord] = value
    for row in ws.iter_rows(min_row=1, max_row=2, min_col=1, max_col=9):
        for cell in row:
            fill = DARK_BLUE if cell.row == 1 else LIGHT_BLUE
            font_color = WHITE if cell.row == 1 else DARK_TEXT
            style_cell(cell, fill=fill, bold=True, color=font_color, h="center", v="center")
    ws.row_dimensions[1].height = 26
    ws.row_dimensions[2].height = 28


def write_program_headers(ws):
    ws.merge_cells("A1:A2")
    ws.merge_cells("B1:B2")
    ws.merge_cells("C1:E1")
    ws.merge_cells("F1:H1")
    top = {"A1": "院校信息", "B1": "专业信息", "C1": "知识库", "F1": "资源库"}
    second = {"C2": "专业概述", "D2": "项目课程设置", "E2": "核心课程", "F2": "专业资源", "G2": "相关学术资源", "H2": "其他学术资源"}
    for coord, value in {**top, **second}.items():
        ws[coord] = value
    for row in ws.iter_rows(min_row=1, max_row=2, min_col=1, max_col=8):
        for cell in row:
            fill = DARK_BLUE if cell.row == 1 else LIGHT_BLUE
            font_color = WHITE if cell.row == 1 else DARK_TEXT
            style_cell(cell, fill=fill, bold=True, color=font_color, h="center", v="center")


def group_ranges(rows):
    groups = []
    start = 0
    current = None
    for idx, row in enumerate(rows):
        key = row.get("_group") or row.get("院校信息") or f"row-{idx}"
        if current is None:
            current = key
            start = idx
        elif key != current:
            groups.append((start, idx - 1))
            current = key
            start = idx
    if rows:
        groups.append((start, len(rows) - 1))
    return groups


def write_rows(ws, rows, headers, start_row, content_height):
    for r_idx, row_data in enumerate(rows, start=start_row):
        fill = PALE_BLUE if (r_idx - start_row) % 2 == 0 else WHITE
        ws.row_dimensions[r_idx].height = content_height
        for c_idx, header in enumerate(headers, start=1):
            cell = ws.cell(r_idx, c_idx, row_data.get(header, ""))
            color = RED if is_uncertain(cell.value) else DARK_TEXT
            h = "center" if header == "院校信息" else "left"
            bold = header == "院校信息"
            size = 11 if header == "院校信息" else 10
            cell_fill = PALE_GREEN if header == "院校信息" else fill
            style_cell(cell, fill=cell_fill, bold=bold, color=color, h=h, v="center", size=size)


def merge_vertical(ws, start_row, groups, columns):
    for group_start, group_end in groups:
        if group_end <= group_start:
            continue
        first = start_row + group_start
        last = start_row + group_end
        for col in columns:
            ws.merge_cells(start_row=first, start_column=col, end_row=last, end_column=col)
            style_cell(ws.cell(first, col), fill=ws.cell(first, col).fill.fgColor.rgb[-6:], bold=ws.cell(first, col).font.bold,
                       color=ws.cell(first, col).font.color.rgb[-6:] if ws.cell(first, col).font.color and ws.cell(first, col).font.color.type == "rgb" else DARK_TEXT,
                       h=ws.cell(first, col).alignment.horizontal or "left",
                       v="center",
                       size=int(ws.cell(first, col).font.sz or 10))


def add_school_sheet(wb, rows):
    ws = wb.active
    ws.title = "学校调研"
    write_school_headers(ws)
    set_col_widths(ws, [27, 50, 58, 58, 58, 52, 46, 54, 42])
    write_rows(ws, rows, SCHOOL_HEADERS, 3, 196)
    merge_vertical(ws, 3, group_ranges(rows), [1, 3, 4, 5, 6, 7, 8])
    ws.freeze_panes = "A3"
    ws.auto_filter.ref = f"A2:I{max(3, len(rows) + 2)}"
    return ws


def add_program_sheet(wb, rows):
    ws = wb.active if wb.active.max_row == 1 and wb.active.max_column == 1 and wb.active["A1"].value is None else wb.create_sheet()
    ws.title = "专业调研"
    write_program_headers(ws)
    set_col_widths(ws, [27, 52, 58, 58, 58, 56, 68, 62])
    write_rows(ws, rows, PROGRAM_HEADERS, 3, 285)
    merge_vertical(ws, 3, group_ranges(rows), [1, 7, 8])
    ws.freeze_panes = "A3"
    ws.auto_filter.ref = f"A2:H{max(3, len(rows) + 2)}"
    return ws


def main():
    if len(sys.argv) < 3:
        raise SystemExit("Usage: build_styled_workbook.py input.json output.xlsx")
    input_path = Path(sys.argv[1])
    output_path = Path(sys.argv[2])
    data = json.loads(input_path.read_text(encoding="utf-8"))
    school_rows = data.get("school_discovery") or data.get("学校调研") or []
    program_rows = data.get("program_deep_dive") or data.get("专业调研") or []

    wb = Workbook()
    if school_rows or not program_rows:
        add_school_sheet(wb, school_rows)
        if program_rows:
            add_program_sheet(wb, program_rows)
    else:
        add_program_sheet(wb, program_rows)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(output_path)


if __name__ == "__main__":
    main()
