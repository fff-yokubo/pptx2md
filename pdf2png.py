from pdf2image import convert_from_path
import os

import sys


inputFile = sys.argv[1]

# 入力PDFファイル
pdf_path = f"{inputFile}.pdf"
# 出力先フォルダ
output_dir = f"images_{inputFile}"

# 出力先フォルダを作成（存在しなければ）
os.makedirs(output_dir, exist_ok=True)

# PDFをページごとに画像へ変換
pages = convert_from_path(pdf_path, dpi=200)

# 各ページを保存
for i, page in enumerate(pages, start=1):
    output_file = os.path.join(output_dir, f"page_{i}.png")
    page.save(output_file, "PNG")
    print(f"Saved {output_file}")

