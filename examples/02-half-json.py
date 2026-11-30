"""Example: tool-call arguments arrive in five pieces and cannot be parsed until the last one.

Run from the repository root:
    PYTHONPATH=skills/tietou-illustrations/scripts python3 examples/02-half-json.py
"""
from sketch import Sheet

PIECES = ['{"pa', 'th":', '"not', 'es.t', 'xt"}']  # the five toolcall_delta values of `go run ./demo`
LEFT, WIDTH, HEIGHT = 210, 92, 40

sheet = Sheet(1010, 490, title='参数 {"path":"notes.txt"} 被切成五段',
              subtitle="切在哪儿和 JSON 的结构没有关系：键名 path 被切开了，文件名 notes.txt 也被切开了")

sheet.label(42, 121, "完整的参数")
for i, piece in enumerate(PIECES):
    x = LEFT + i * WIDTH
    sheet.label(x + WIDTH / 2, 86, f"第 {i + 1} 段", size=12.5, tone="grey", anchor="middle")
    sheet.box(x, 96, WIDTH, HEIGHT, kind="wash")
    sheet.code(x + WIDTH / 2, 121, piece, anchor="middle")
sheet.line(30, 162, 980, 162, tone="pencil", weight=1.2)

for row in range(len(PIECES)):
    y = 182 + row * 52
    sheet.label(42, y + 26, f"收到第 {row + 1} 段时")
    for i, piece in enumerate(PIECES):
        x = LEFT + i * WIDTH
        if i > row:
            sheet.box(x, y, WIDTH, HEIGHT, kind="todo")
            continue
        arrived_now = i == row
        sheet.box(x, y, WIDTH, HEIGHT, kind="accent" if arrived_now else "wash")
        sheet.code(x + WIDTH / 2, y + 26, piece, anchor="middle", bold=arrived_now, tone="ink" if arrived_now else "grey")
    if row < len(PIECES) - 1:
        sheet.mark(690, y + 21, "cross")
        sheet.label(708, y + 26, "解析：", size=14)
        sheet.code(752, y + 26, "unexpected end of JSON input")
    else:
        sheet.mark(690, y + 15, "check")
        sheet.label(708, y + 20, "解析成功", size=14.5, bold=True)
        sheet.label(708, y + 40, [("但要等 ", "grey", False), ("toolcall_end", "grey", False), (" 才知道没有第 6 段", "grey", False)], size=12.5)

sheet.tietou(880, 62, 92, pose="puzzled")
sheet.label(30, 468, "红色的一格是这次新到的，灰的是之前到的，虚线框是还没到的。", size=13, tone="grey")
sheet.save("examples/02-half-json.svg")
