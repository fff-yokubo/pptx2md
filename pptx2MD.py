from pptx import Presentation
import os
import sys
import logging

# ------------------------
# ログ設定
# ------------------------
from customLogger import customLogger
log = customLogger(__name__)

# ------------------------
# 画像サイズ（Markdownでの表示パーセント）
# ------------------------
IMAGE_SIZE = 66

# ------------------------
# フォントサイズ基準と段階
# ------------------------
BASE_FONT_PT = 18  # 基準フォントサイズ（pt）
STEP_PT = 4        # この差で箇条書きレベルを1段階追加

# ========================
# 安全にフォント色取得
# ========================
def get_font_color_hex(run):
    """
    run から RGB フォント色を取得する関数
    - run が None または属性取得不可の場合は黒 (#000000) にフォールバック
    - RGB取得可能な場合は '#RRGGBB' 形式で返す
    """
    if not run:
        return "#000000"
    try:
        if run.font.color and run.font.color.rgb:
            rgb = run.font.color.rgb
            return f"#{rgb[0]:02X}{rgb[1]:02X}{rgb[2]:02X}"
    except AttributeError:
        pass
    return "#000000"

# ========================
# PPTX → Markdown 変換（ノート対応＋非表示スライドスキップ）
# ========================
def pptx_to_markdown(pptx_path="DLF.pptx",
                     md_path="slides.md",
                     image_dir="images",
                     use_font_color=True,
                     use_table_font_level=True,
                     include_notes=True,
                     skip_hidden_slides=True):
    """
    PowerPoint(.pptx) を Markdown に変換する関数
    - use_font_color: Trueでフォント色を反映
    - use_table_font_level: Trueで表内テキストも段落レベル・フォントサイズを考慮
    - include_notes: TrueでスライドのノートもMarkdownに出力
    - skip_hidden_slides: Trueで非表示スライドは処理スキップ
    """
    log.info(f"Loading presentation: {pptx_path}")
    prs = Presentation(pptx_path)
    md_lines = []       # Markdown行を格納するリスト
    prev_title = None   # 前スライドのタイトル（重複判定用）

    # ------------------------
    # スライド単位で処理
    # ------------------------
    for slide_idx, slide in enumerate(prs.slides, start=1):
        # 非表示スライドをスキップする場合
        if skip_hidden_slides and slide.slide_show_transition and slide.slide_show_transition.hidden:
            log.info(f"[SKIP] Slide {slide_idx} is hidden. Skipping.")
            continue

        log.info(f"Processing Slide {slide_idx} ...")

        # ------------------------
        # タイトル処理
        # ------------------------
        current_title = None
        if slide.shapes.title and slide.shapes.title.text.strip():
            current_title = slide.shapes.title.text.strip()

        # タイトルの重複判定
        if current_title and current_title != prev_title:
            md_lines.append(f"# {current_title}\n")  # 新章はレベル1見出し
            log.info(f"[CHAPTER] New chapter: {current_title}")
        elif current_title:
            md_lines.append(f"## {current_title}\n")  # 重複タイトルはレベル2見出し
            log.info(f"[TITLE] Slide title (level 2): {current_title}")
        else:
            log.info("[TITLE] No title found")
        prev_title = current_title

        # ------------------------
        # テキストボックス処理
        # ------------------------
        text_lines = []
        for shape in slide.shapes:
            # タイトル以外のテキストボックスで、表でない場合
            if shape.has_text_frame and shape != slide.shapes.title and not shape.has_table:
                for paragraph in shape.text_frame.paragraphs:
                    text = paragraph.text.strip()
                    if not text:
                        continue  # 空段落はスキップ

                    # 段落レベル（PowerPointのアウトラインレベル）
                    level = paragraph.level if paragraph.level is not None else 0

                    # フォントサイズ取得（未指定の場合はBASE_FONT_PT）
                    font_size = paragraph.runs[0].font.size.pt if paragraph.runs and paragraph.runs[0].font.size else BASE_FONT_PT

                    # 小さいフォントの場合は箇条書きレベルを追加
                    extra_level = 0
                    if font_size < BASE_FONT_PT:
                        extra_level = (BASE_FONT_PT - int(font_size)) // STEP_PT
                    total_level = level + extra_level
                    indent = "  " * total_level  # Markdown用インデント

                    # フォント色取得（オプション）
                    color_hex = get_font_color_hex(paragraph.runs[0]) if paragraph.runs else "#000000"
                    text_md = f'<span style="color:{color_hex}">{text}</span>' if use_font_color else text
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

                # rowsをリスト化して安全にスライス
                rows = list(table.rows)

                # ヘッダー行をMarkdown形式で出力
                if rows:
                    headers = [cell.text.strip() or "" for cell in rows[0].cells]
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

                                # 表内段落もオプションでレベル・フォントサイズ考慮
                                if use_table_font_level:
                                    level = paragraph.level if paragraph.level is not None else 0
                                    font_size = paragraph.runs[0].font.size.pt if paragraph.runs and paragraph.runs[0].font.size else BASE_FONT_PT
                                    extra_level = (BASE_FONT_PT - int(font_size)) // STEP_PT if font_size < BASE_FONT_PT else 0
                                    total_level = level + extra_level
                                    indent = "  " * total_level
                                else:
                                    indent = ""

                                color_hex = get_font_color_hex(paragraph.runs[0]) if paragraph.runs else "#000000"
                                text_md = f'<span style="color:{color_hex}">{text}</span>' if use_font_color else text
                                cell_lines.append(f"{indent}- {text_md}")

                        # 複数段落を改行で結合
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
            md_lines.append(f'{image_path}\n')
            md_lines.append(f'<img src="{image_path}" alt="Slide {slide_idx}" width="{IMAGE_SIZE}%">\n')
            log.info(f"[IMAGE] Linked {image_path} ({IMAGE_SIZE}% width)")
        else:
            log.info(f"[IMAGE] No image found for Slide {slide_idx}")

        # ------------------------
        # ノート抽出（追加機能）
        # ------------------------
        if include_notes and slide.has_notes_slide:
            notes_text = slide.notes_slide.notes_text_frame.text.strip()
            if notes_text:
                md_lines.append("\n**Notes:**\n")
                for line in notes_text.splitlines():
                    line = line.strip()
                    if line:
                        md_lines.append(f"- {line}")
                md_lines.append("")  # 空行で区切る
                log.info(f"[NOTES] Extracted notes for Slide {slide_idx}")

        # ------------------------
        # スライド区切り
        # ------------------------
        md_lines.append("\n---\n")

    # ------------------------
    # Markdown保存
    # ------------------------
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(md_lines))
    log.info(f"Markdown saved to {os.path.abspath(md_path)}")


# ------------------------
# コマンドライン実行対応
# ------------------------
if __name__ == '__main__':
    print("########### pptx2Markdown Converter ###########\n")

    if len(sys.argv) < 2:
        print(f"Usage: $ python {os.path.basename(__file__)} <PPTXファイル名（拡張子なし）>")
        sys.exit(1)
    inputFile = sys.argv[1]

    # オプション例：フォント色反映あり、表内段落レベル考慮あり、ノート出力有効、非表示スライドスキップ有効
    pptx_to_markdown(
        pptx_path=f"{inputFile}.pptx",
        md_path=f"{inputFile}.md",
        image_dir=f"images_{inputFile}",
        use_font_color=False,
        use_table_font_level=False,
        include_notes=True,
        skip_hidden_slides=True
    )
