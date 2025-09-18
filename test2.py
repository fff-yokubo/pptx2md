from pptx import Presentation
import os
import sys
import logging

# ------------------------
# ログ設定
# ------------------------
from customLogger import customLogger
log = customLogger(__name__)

# 画像表示サイズ（Markdownで表示するパーセント）
IMAGE_SIZE = 66

# フォントサイズ基準と段階（小さいフォントは段落レベルを上げる）
BASE_FONT_PT = 18
STEP_PT = 4

# ========================
# 安全にフォント色取得
# ========================
def get_font_color_hex(run):
    """
    run から RGB フォント色を取得する関数
    - run が None の場合やテーマカラー (_SchemeColor) の場合は黒にフォールバック
    - RGB取得可能な場合は '#RRGGBB' 形式で返す
    """
    if not run:
        return "#000000"
    try:
        if run.font.color and run.font.color.rgb:
            rgb = run.font.color.rgb
            return f"#{rgb[0]:02X}{rgb[1]:02X}{rgb[2]:02X}"
    except AttributeError:
        # _SchemeColorなどRGBが取得できない場合
        pass
    return "#000000"

# ========================
# PPTX → Markdown 変換関数
# ========================
def pptx_to_markdown(pptx_path="DLF.pptx", md_path="slides.md", image_dir="images"):
    """
    PowerPoint(.pptx) を Markdown に変換する関数
    - スライドタイトルはレベル1または2の見出し
    - テキストボックスや表内テキストは段落レベル＋フォントサイズで箇条書きレベルを調整
    - フォント色をMarkdownに反映
    - スライド最後に画像リンクを追加
    """
    log.info(f"Loading presentation: {pptx_path}")
    prs = Presentation(pptx_path)  # PPTX読み込み
    md_lines = []  # Markdown出力用リスト
    prev_title = None  # 前スライドのタイトル保持（重複回避用）

    # ------------------------
    # スライドごとの処理
    # ------------------------
    for slide_idx, slide in enumerate(prs.slides, start=1):
        log.info(f"Processing Slide {slide_idx} ...")

        # ------------------------
        # タイトル処理
        # ------------------------
        current_title = None
        if slide.shapes.title and slide.shapes.title.text.strip():
            current_title = slide.shapes.title.text.strip()

        # 前スライドとタイトルが異なる場合はレベル1見出し、それ以外はレベル2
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
                # テキストフレーム内の段落ごとに処理
                for paragraph in shape.text_frame.paragraphs:
                    text = paragraph.text.strip()
                    if not text:
                        continue

                    # 段落レベル（PowerPointのアウトラインレベル）
                    level = paragraph.level if paragraph.level is not None else 0

                    # フォントサイズ取得（未指定はBASE_FONT_PTに）
                    font_size = None
                    if paragraph.runs and paragraph.runs[0].font.size:
                        font_size = paragraph.runs[0].font.size.pt
                    if font_size is None:
                        font_size = BASE_FONT_PT

                    # フォントサイズが小さい場合は箇条書きレベルを追加
                    extra_level = 0
                    if font_size < BASE_FONT_PT:
                        extra_level = (BASE_FONT_PT - int(font_size)) // STEP_PT
                    total_level = level + extra_level
                    indent = "  " * total_level  # Markdown用インデント

                    # フォント色取得（テーマカラーでも安全に処理）
                    color_hex = get_font_color_hex(paragraph.runs[0]) if paragraph.runs else "#000000"

                    # Markdown形式の箇条書き作成（色付きspanを使用）
                    text_md = f'<span style="color:{color_hex}">{text}</span>'
                    text_lines.append(f"{indent}- {text_md}")

                    log.info(f"[TEXT] level={level}, font={font_size}, total={total_level}, color={color_hex}, text='{text}'")
        if text_lines:
            md_lines.append("\n".join(text_lines) + "\n")
        else:
            log.info("[TEXT] No text boxes found")

        # ------------------------
        # 表処理
        # ------------------------
        table_count = 0
        for shape in slide.shapes:
            if shape.has_table:
                table_count += 1
                table = shape.table
                log.info(f"[TABLE] Found Table {table_count}")

                md_lines.append(f"## Table {table_count}\n")

                # rowsをリスト化して安全にスライス可能に
                rows = list(table.rows)

                # ヘッダー行
                if rows:
                    headers = [cell.text.strip() or "" for cell in rows[0].cells]
                    md_lines.append("| " + " | ".join(headers) + " |")
                    md_lines.append("| " + " | ".join(["---"] * len(headers)) + " |")

                # データ行
                for row_idx, row in enumerate(rows[1:], start=1):
                    row_cells_md = []
                    for cell_idx, cell in enumerate(row.cells, start=1):
                        cell_lines = []
                        if cell.text_frame:
                            for paragraph in cell.text_frame.paragraphs:
                                text = paragraph.text.strip()
                                if not text:
                                    continue

                                level = paragraph.level if paragraph.level is not None else 0
                                font_size = None
                                if paragraph.runs and paragraph.runs[0].font.size:
                                    font_size = paragraph.runs[0].font.size.pt
                                if font_size is None:
                                    font_size = BASE_FONT_PT

                                extra_level = 0
                                if font_size < BASE_FONT_PT:
                                    extra_level = (BASE_FONT_PT - int(font_size)) // STEP_PT
                                total_level = level + extra_level
                                indent = "  " * total_level

                                color_hex = get_font_color_hex(paragraph.runs[0]) if paragraph.runs else "#000000"
                                text_md = f'<span style="color:{color_hex}">{text}</span>'
                                cell_lines.append(f"{indent}- {text_md}")

                                log.info(f"[TABLE TEXT] row={row_idx}, cell={cell_idx}, "
                                         f"level={level}, font={font_size}, total={total_level}, color={color_hex}, text='{text}'")
                        row_cells_md.append("<br>".join(cell_lines) if cell_lines else "")
                    md_lines.append("| " + " | ".join(row_cells_md) + " |")
                md_lines.append("")
        if table_count == 0:
            log.info("[TABLE] No tables found")

        # ------------------------
        # 画像リンク追加
        # ------------------------
        image_path = os.path.join(image_dir, f"page_{slide_idx}.png")
        if os.path.exists(image_path):
            md_lines.append(f'<img src="{image_path}" alt="Slide {slide_idx}" width="{IMAGE_SIZE}%">\n')
            log.info(f"[IMAGE] Linked {image_path} ({IMAGE_SIZE}% width)")
        else:
            log.info(f"[IMAGE] No image found for Slide {slide_idx}")

        # スライド区切り
        md_lines.append("\n---\n")

    # ------------------------
    # Markdown 保存
    # ------------------------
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
