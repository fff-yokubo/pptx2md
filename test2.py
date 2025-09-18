from pptx import Presentation
import os
import sys
import logging

# ------------------------
# logging 設定
# ------------------------
from customLogger import customLogger
log = customLogger(__name__)

# 画像表示サイズ（%）
IMAGE_SIZE = 66

# フォントサイズ基準と段階
BASE_FONT_PT = 18
STEP_PT = 4

# ========================
# PPTX → Markdown 変換関数
# ========================
def pptx_to_markdown(pptx_path="DLF.pptx", md_path="slides.md", image_dir="images"):
    """
    PPTX を Markdown に変換
    - タイトル変更時のみレベル1見出し
    - その他のテキストはレベル2以下
    - 各スライドの最後に対応する画像リンクを作成
    - 表内部のテキストも段落レベル＋フォントサイズで箇条書きレベルを調整
    """
    log.info(f"Loading presentation: {pptx_path}")
    prs = Presentation(pptx_path)
    md_lines = []
    prev_title = None

    for slide_idx, slide in enumerate(prs.slides, start=1):
        log.info(f"Processing Slide {slide_idx} ...")

        # ------------------------
        # タイトル処理
        # ------------------------
        current_title = None
        if slide.shapes.title and slide.shapes.title.text.strip():
            current_title = slide.shapes.title.text.strip()

        if current_title and current_title != prev_title:
            md_lines.append(f"# {current_title}\n")
            log.info(f"[CHAPTER] New chapter: {current_title}")
        elif current_title:
            md_lines.append(f"## {current_title}\n")
            log.info(f"[TITLE] Slide title (level 2): {current_title}")
        else:
            log.info("[TITLE] No title found")

        prev_title = current_title

        # ------------------------
        # テキストボックス処理
        # ------------------------
        text_lines = []
        for shape in slide.shapes:
            if shape.has_text_frame and shape != slide.shapes.title and not shape.has_table:
                for paragraph in shape.text_frame.paragraphs:
                    text = paragraph.text.strip()
                    if not text:
                        continue

                    # 段落レベル
                    level = paragraph.level if paragraph.level is not None else 0

                    # フォントサイズ
                    font_size = None
                    if paragraph.runs and paragraph.runs[0].font.size:
                        font_size = paragraph.runs[0].font.size.pt
                    if font_size is None:
                        font_size = BASE_FONT_PT

                    # 箇条書きレベル計算
                    extra_level = 0
                    if font_size < BASE_FONT_PT:
                        extra_level = (BASE_FONT_PT - int(font_size)) // STEP_PT

                    total_level = level + extra_level
                    indent = "  " * total_level
                    text_lines.append(f"{indent}- {text}")

                    log.info(f"[TEXT] level={level}, font={font_size}, total={total_level}, text='{text}'")

        if text_lines:
            md_lines.append("\n".join(text_lines) + "\n")
        else:
            log.info("[TEXT] No text boxes found")

        # ------------------------
        # 表処理（段落レベル＋フォントサイズ対応）
        # ------------------------
        table_count = 0
        for shape in slide.shapes:
            if shape.has_table:
                table_count += 1
                table = shape.table
                log.info(f"[TABLE] Found Table {table_count}")

                md_lines.append(f"## Table {table_count}\n")

                # rows を list に変換して安全にスライス
                rows = list(table.rows)

                # ヘッダー行作成
                if rows:
                    headers = []
                    for cell in rows[0].cells:
                        headers.append(cell.text.strip() or "")
                    md_lines.append("| " + " | ".join(headers) + " |")
                    md_lines.append("| " + " | ".join(["---"] * len(headers)) + " |")

                # データ行処理
                for row_idx, row in enumerate(rows[1:], start=1):
                    row_cells_md = []
                    for cell_idx, cell in enumerate(row.cells, start=1):
                        cell_lines = []
                        if cell.text_frame:
                            for paragraph in cell.text_frame.paragraphs:
                                text = paragraph.text.strip()
                                if not text:
                                    continue

                                # 段落レベル
                                level = paragraph.level if paragraph.level is not None else 0

                                # フォントサイズ
                                font_size = None
                                if paragraph.runs and paragraph.runs[0].font.size:
                                    font_size = paragraph.runs[0].font.size.pt
                                if font_size is None:
                                    font_size = BASE_FONT_PT

                                # 箇条書きレベル計算
                                extra_level = 0
                                if font_size < BASE_FONT_PT:
                                    extra_level = (BASE_FONT_PT - int(font_size)) // STEP_PT

                                total_level = level + extra_level
                                indent = "  " * total_level

                                cell_lines.append(f"{indent}- {text}")

                                log.info(f"[TABLE TEXT] row={row_idx}, cell={cell_idx}, "
                                         f"level={level}, font={font_size}, total={total_level}, text='{text}'")

                        row_cells_md.append("<br>".join(cell_lines) if cell_lines else "")
                    md_lines.append("| " + " | ".join(row_cells_md) + " |")

                md_lines.append("")  # 空行

        if table_count == 0:
            log.info("[TABLE] No tables found")

        # ------------------------
        # 画像リンクを最後に追加
        # ------------------------
        image_path = os.path.join(image_dir, f"page_{slide_idx}.png")
        if os.path.exists(image_path):
            md_lines.append(f'<img src="{image_path}" alt="Slide {slide_idx}" width="{IMAGE_SIZE}%">\n')
            log.info(f"[IMAGE] Linked {image_path} ({IMAGE_SIZE}% width)")
        else:
            log.info(f"[IMAGE] No image found for Slide {slide_idx}")

        # スライド区切り
        md_lines.append("\n---\n")

    # ========================
    # Markdown 保存
    # ========================
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(md_lines))

    log.info(f"Markdown saved to {os.path.abspath(md_path)}")


# ========================
# コマンドライン実行対応
# ========================
if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python script.py <PPTXファイル名（拡張子なし）>")
        sys.exit(1)

    inputFile = sys.argv[1]

    pptx_to_markdown(
        pptx_path=f"{inputFile}.pptx",
        md_path=f"{inputFile}.md",
        image_dir=f"images_{inputFile}"
    )
