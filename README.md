
# PowerPoint → Markdown 変換スクリプト

### 目的

仕様書の形式をパワポスライド(変更箇所・履歴の追跡が困難)
からmarkdown形式へと変換する。


---

### 前提条件

(事前調査より、)
pytorch・opencvなどの組み合わせで
テキスト本文やオートシェイプなどの抽出も可能だが、
レイアウト自動の崩れが著しく
人が理解できなくなる。


ツールで簡易的な変換をかけた後、
人が内容を見ながら清書する前提で、
たたき台となるMDファイルを生成すること目的とする



各スライドのタイトルだけを抽出

スライド画像を表示するだけのmarkdown


---

## 要件まとめ

### 概要
- PowerPoint（`.pptx`）ファイルを読み込み、Markdown形式に変換する。
- スライドのタイトル、テキスト、表をMarkdownに出力。
- 各スライドの最後に対応する画像ファイルをリンク表示（50%縮小）。

### 入力
- PowerPointファイル（デフォルト: `DLF.pptx`）
- スライド画像ディレクトリ（デフォルト: `images`、例: `1.png`, `2.png`, ...）

### 出力
- Markdownファイル（デフォルト: `slides.md`）
- 内容:
  - タイトル（章・見出し）
  - テキストボックスの箇条書き
  - 表（Markdown形式）
  - 画像リンク（50%縮小）

### 処理ルール

#### 1. タイトル
- 前スライドと異なる場合のみ章として **レベル1見出し (#)** として出力
- 同じタイトルの場合は **レベル2見出し (##)** として出力
- タイトルが存在しない場合はスキップ

#### 2. テキストボックス
- タイトル以外のテキストボックスを抽出
- PowerPointのアウトライン階層 (`paragraph.level`) とフォントサイズに応じてインデント
- Markdownの箇条書き形式 (`-`) で出力

#### 3. 表
- スライド内の表をMarkdown形式に変換
  - 1行目はヘッダー
  - `| --- |` で区切り
- 表のないスライドはスキップ

#### 4. 画像リンク
- 各スライドの最後に画像リンクを配置
- Markdownではなく `<img>` タグで幅50%に縮小表示
  ```html
  <img src="images/1.png" alt="Slide 1" width="50%">


---

### 環境構築


pdf2imageのインストール


pip install pdf2image
apt install poppler-utils

python-pptx

```
# requirements.txt

# PowerPoint操作
python-pptx>=0.6.21

# PDF → 画像変換
pdf2image>=1.16.3

# 画像処理ライブラリ（pdf2image / python-pptx 両方で使用）
Pillow>=10.0.0

# XML解析（python-pptxで必要）
lxml>=4.9.3

# バージョン管理や互換性確認用
packaging>=23.1

# 古いOffice形式(.ppt)対応用
olefile>=0.46

