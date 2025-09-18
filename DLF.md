<img src="images_DLF/page_1.png" alt="Slide 1" width="66%">


---

# ３層ニューラルネットワークの実装

- <span style="color:#000000">あああ</span>
  - <span style="color:#000000">信号伝達(入力層→第１層)</span>
  - <span style="color:#000000">次層</span>
  - <span style="color:#000000">前層</span>
  - <span style="color:#000000">層</span>
  - <span style="color:#000000">行列サイズ:</span>
  - <span style="color:#000000">(1 x N) * (N x M) + (1 x M)</span>

<img src="images_DLF/page_2.png" alt="Slide 2" width="66%">


---

# ３層ニューラルネットワaaaークの実装

  - <span style="color:#000000">信号伝達(入力層→第１層)</span>
  - <span style="color:#000000">次層</span>
  - <span style="color:#000000">前層</span>
  - <span style="color:#000000">層</span>
    - <span style="color:#000000">行列サイズ:</span>
    - <span style="color:#000000">(1 x N) * (N x M) + (1 x M)</span>
    - <span style="color:#000000">活性化関数</span>
  - <span style="color:#000000">1. 入力層→第１層</span>
  - <span style="color:#000000">2. 第１層→第2層</span>
  - <span style="color:#000000">3. 第2層→出力層</span>
  - <span style="color:#000000">ソフトマックス関数</span>

<img src="images_DLF/page_3.png" alt="Slide 3" width="66%">


---

# バッチ処理	複数データをまとめて処理する。

  - <span style="color:#000000">1 x 784</span>
  - <span style="color:#000000">784 x 50</span>
  - <span style="color:#000000">50 x 100</span>
  - <span style="color:#000000">100 x 10</span>
  - <span style="color:#000000">10</span>
  - <span style="color:#000000">N x 784</span>
  - <span style="color:#000000">784 x 50</span>
  - <span style="color:#000000">50 x 100</span>
  - <span style="color:#000000">100 x 10</span>
  - <span style="color:#000000">N x 10</span>
  - <span style="color:#000000">処理時間比較</span>

<img src="images_DLF/page_4.png" alt="Slide 4" width="66%">


---

  - <span style="color:#000000">Serial</span>

<img src="images_DLF/page_5.png" alt="Slide 5" width="66%">


---

# 手書き数字認識

- <span style="color:#000000">MNISTデータセット</span>
  - <span style="color:#000000">0」～「9」の手書き数字の画像データセット</span>
  - <span style="color:#000000">6万枚の訓練データ用（画像とラベル）</span>
  - <span style="color:#000000">1万枚のテストデータ用（画像とラベル）</span>
  - <span style="color:#000000">合計7万枚</span>
  - <span style="color:#000000">ファイル構成</span>
  - <span style="color:#000000">・train-images-idx3-ubyte.gz： 訓練データ用の画像（6万枚）</span>
  - <span style="color:#000000">・train-labels-idx1-ubyte.gz： 訓練データ用のラベル（6万枚）</span>
  - <span style="color:#000000">・t10k-images-idx3-ubyte.gz： テスト用の画像（1万枚）</span>
  - <span style="color:#000000">・t10k-labels-idx1-ubyte.gz： テスト用のラベル（1万枚）</span>
  - <span style="color:#000000">注意: .jpgのような一般的な画像ファイルではなく、独自のフォーマットを持つ単一画像データになっている。</span>
  - <span style="color:#000000">load_mnist</span>
    - <span style="color:#000000">ラベル別件数</span>
  - <span style="color:#000000">X_train: 28x28の画像(flattenにより784)が6万枚。</span>

## Table 1

| # | func |  |  | 処理内容 |
| --- | --- | --- | --- | --- |
|   - <span style="color:#000000">1</span> |   - <span style="color:#000000">load_mnist</span> |  |  |  |
|   - <span style="color:#000000">1-1</span> |  |   - <span style="color:#000000">init_mnist</span> |  |  |
|   - <span style="color:#000000">1-1-1</span> |  |  |   - <span style="color:#000000">download_mnist</span> |   - <span style="color:#000000">対象ファイルをダウンロード</span> |
|   - <span style="color:#000000">1-1-1</span> |  |  |   - <span style="color:#000000">_convert_numpy</span> |   - <span style="color:#000000">バイナリ→numpy-arrayに変換</span> |
|   - <span style="color:#000000">1-1-1</span> |  |  |   - <span style="color:#000000">pickle.dump</span> |   - <span style="color:#000000">生成されたnumpy-arrayをpickleファイル化。</span> |
|   - <span style="color:#000000">1-2</span> |  |   - <span style="color:#000000">normalize</span> |  |   - <span style="color:#000000">各セルの値を255で割って正規化する</span> |
|   - <span style="color:#000000">1-3</span> |  |   - <span style="color:#000000">flatten</span> |  |   - <span style="color:#000000">1次元に変換する</span> |

<img src="images_DLF/page_6.png" alt="Slide 6" width="66%">


---

# 損失関数

- <span style="color:#000000">二乗和誤差</span>
- <span style="color:#000000">交差エントロピー誤差</span>
  - <span style="color:#000000">y=0の場合にlog0 → - ∞ により、</span>
  - <span style="color:#000000">値が不正(nan)となる対策として</span>
  - <span style="color:#000000">オフセットδ(=1e-7)を追加する。</span>
- <span style="color:#000000">ミニバッチ学習</span>
- <span style="color:#000000">訓練データ1件に対する損失関数</span>
- <span style="color:#000000">訓練データn件に対する損失関数の総和/データ点数</span>

<img src="images_DLF/page_7.png" alt="Slide 7" width="66%">


---

# 数値微分-勾配

  - <span style="color:#000000">に対し、x,y = a, bで勾配を求める場合</span>
  - <span style="color:#000000">解析的</span>
    - <span style="color:#000000">数値微分</span>
    - <span style="color:#000000">X: [a,b]として</span>
    - <span style="color:#000000">Idx = 0</span>
    - <span style="color:#000000">前方</span>
    - <span style="color:#000000">tmp_val = x[0] = a</span>
    - <span style="color:#000000">a = a + h</span>
    - <span style="color:#000000">fxh1 = f(x) = f(a+h, b)</span>
    - <span style="color:#000000">後方</span>
    - <span style="color:#000000">a = tmp_val – h # tmp_valは当初のa</span>
    - <span style="color:#000000">fxh2 = f(a-h, b)</span>
    - <span style="color:#000000">grad[0] = [f(a+h,b) – f(a-h,b) ]/ 2h</span>
    - <span style="color:#000000">a = tmp_val #aを当初の値に戻す</span>
    - <span style="color:#000000">Idx = 1</span>
    - <span style="color:#000000">前方</span>
    - <span style="color:#000000">tmp_val = x[1] = b</span>
    - <span style="color:#000000">b = b + h</span>
    - <span style="color:#000000">fxh1 = f(x) = f(a, b + h)</span>
    - <span style="color:#000000">後方</span>
    - <span style="color:#000000">b = b – h # tmp_valは当初のb</span>
    - <span style="color:#000000">fxh2 = f(a, b-h)</span>
    - <span style="color:#000000">grad[1] = [f(a,b+h) – f(a,b-h) ]/ 2h</span>
  - <span style="color:#000000">numerical_grad(f, (a,b)):</span>
  - <span style="color:#000000">[f(a+h,b) – f(a-h,b) ]/ 2h, [f(a,b+h) – f(a,b-h) ]/ 2h</span>

<img src="images_DLF/page_8.png" alt="Slide 8" width="66%">


---

# 勾配法

- <span style="color:#000000">最適なパラメタ(損失関数が最小値を取るときのパラメタ)を探す</span>
  - <span style="color:#000000">最小値</span>
    - <span style="color:#000000">考え方</span>
    - <span style="color:#000000">探索地点をx0とするとき、</span>
    - <span style="color:#000000">X0における傾き(s = 勾配 ∂x f) を算出。</span>
    - <span style="color:#000000">傾きが負　(<0)</span>
    - <span style="color:#000000">正の方向に進むと、値はもっと小さくできる可能性</span>
    - <span style="color:#000000">→次の探索地点は正の方向に進める</span>
    - <span style="color:#000000">傾きが正 (>0)</span>
    - <span style="color:#000000">正の方向に進むと値は増える。</span>
    - <span style="color:#000000">負の方向に戻ると値は小さくできる</span>
    - <span style="color:#000000">→　次の探索地点は負の方向に戻る。</span>
  - <span style="color:#000000">学習率</span>
    - <span style="color:#000000">1回の学習でどれだけパラメタを更新すべきか</span>
    - <span style="color:#000000">(学習すべきか)を決定する</span>
    - <span style="color:#000000">多すぎても少なすぎてもNG</span>
    - <span style="color:#000000">学習率: 0.1</span>
    - <span style="color:#000000">学習率: 0.01</span>
    - <span style="color:#000000">学習率: 0.9</span>
    - <span style="color:#000000">到達できず</span>
    - <span style="color:#000000">F = x^2 + y^2 の最小値検出: 20ステップ</span>
    - <span style="color:#000000">最小値(0,0)に到達</span>
    - <span style="color:#000000">オーバーシュートしているが、収束</span>

<img src="images_DLF/page_9.png" alt="Slide 9" width="66%">


---

# ニューラルネットワークに対する勾配

- <span style="color:#000000">形状2x3、　重みWのニューラルネットワークにおける</span>
- <span style="color:#000000">損失関数Lの勾配の算出</span>
  - <span style="color:#000000">重みをガウス分布で初期化。</span>
  - <span style="color:#000000">z = Wx</span>
  - <span style="color:#000000">Y = softmax(z)</span>

<img src="images_DLF/page_10.png" alt="Slide 10" width="66%">


---

# ミニバッチ学習

  - <span style="color:#000000">考え方</span>
  - <span style="color:#000000">以降の処理をiters_num(=10,000)回繰り返し</span>
  - <span style="color:#000000">1.		学習/正解データ(train_size=60,000個)からbatch_size(=100)個を取り出し</span>
  - <span style="color:#000000">2.		勾配計算</span>
  - <span style="color:#000000">3.		パラメタ更新</span>
  - <span style="color:#000000">4. 	効果確認</span>
  - <span style="color:#000000">→　述べ1,000,000回(iterms_num x batch_size)の処理を繰り返し</span>
  - <span style="color:#000000">学習が進むほど精度が上がっていく</span>
  - <span style="color:#000000">学習データ</span>
  - <span style="color:#000000">(60,000個)</span>
  - <span style="color:#000000">正解データ</span>
  - <span style="color:#000000">(60,000個)</span>
  - <span style="color:#000000">エポック</span>
  - <span style="color:#000000">訓練データをすべて使いきったときの回数</span>
  - <span style="color:#000000">60,000 / 100 = 600回ごとに1エポックになる。</span>

<img src="images_DLF/page_11.png" alt="Slide 11" width="66%">


---

# 逆誤差伝搬法: 考え方

  - <span style="color:#000000">計算グラフ</span>
    - <span style="color:#000000">計算過程をグラフ(ノード、エッジ)によって表したもの。</span>
  - <span style="color:#000000">順方向</span>
- <span style="color:#000000">目的</span>
  - <span style="color:#000000">機械学習で用いられる「勾配降下法」で算出する、	勾配の数値計算(微分)の処理速度が遅いため、効率よく解くために導入する。</span>
    - <span style="color:#000000">順方向の考え方</span>
    - <span style="color:#000000">100円のりんごを2個購入する。</span>
    - <span style="color:#000000">消費税10%がかかる場合、合計金額は？</span>
    - <span style="color:#000000">逆方向</span>
    - <span style="color:#000000">りんごの値段(x)が値上がりした場合、</span>
    - <span style="color:#000000">最終的な合計金額y=f(x,y)にどのように影響するか？</span>
  - <span style="color:#000000">微分法に於ける連鎖律</span>
  - <span style="color:#000000">複数の関数が合成された合成関数を微分するとき、</span>
  - <span style="color:#000000">その導関数がそれぞれの導関数の積で与えられるという関係式のこと。</span>
  - <span style="color:#000000">→　各計算(関数)をノードに分解し、それぞれの微分の積を計算するもの</span>

<img src="images_DLF/page_12.png" alt="Slide 12" width="66%">


---

# 逆誤差伝搬法: 実装方法

  - <span style="color:#000000">加算レイヤ</span>
- <span style="color:#000000">各ノードを「レイヤー」という概念で実装、それらを連結することで計算グラフを構築</span>
  - <span style="color:#000000">乗算レイヤ</span>
  - <span style="color:#000000">シグモイド関数レイヤ</span>
- <span style="color:#000000">あああ</span>
- <span style="color:#000000">xが∂xだけ変化したときの損失関数Lの誤差　∂L /∂xは、∂L / ∂yを用いて、</span>
- <span style="color:#000000">x</span>
- <span style="color:#000000">+</span>
- <span style="color:#000000">B</span>
- <span style="color:#000000">W</span>
- <span style="color:#000000">X</span>
- <span style="color:#000000">Y</span>
- <span style="color:#000000">+</span>
- <span style="color:#000000">Z</span>
  - <span style="color:#000000">RELU関数</span>

<img src="images_DLF/page_13.png" alt="Slide 13" width="66%">


---

## 逆誤差伝搬法: 実装方法

- <span style="color:#000000">Affineレイヤ</span>
- <span style="color:#000000">各ノードを「レイヤー」という概念で実装、それらを連結することで計算グラフを構築</span>
- <span style="color:#000000">xが∂xだけ変化したときの損失関数Lの誤差　∂L /∂xは、∂L / ∂yを用いて、</span>
- <span style="color:#000000">x</span>
- <span style="color:#000000">+</span>
- <span style="color:#000000">B</span>
- <span style="color:#000000">W</span>
- <span style="color:#000000">X</span>
- <span style="color:#000000">Y</span>
- <span style="color:#000000">+</span>
- <span style="color:#000000">Z</span>

<img src="images_DLF/page_14.png" alt="Slide 14" width="66%">


---

<img src="images_DLF/page_15.png" alt="Slide 15" width="66%">


---

# パラメータの更新

- <span style="color:#000000">確率的勾配降下法: SGD(stochastic gradient descent)</span>
- <span style="color:#000000">モーメンタム: SGDに移動平均を導入したもの</span>
- <span style="color:#000000">確率的勾配降下法: SGD(stochastic gradient descent)</span>

<img src="images_DLF/page_16.png" alt="Slide 16" width="66%">


---

<img src="images_DLF/page_17.png" alt="Slide 17" width="66%">


---

<img src="images_DLF/page_18.png" alt="Slide 18" width="66%">


---

# 過学習:

- <span style="color:#000000">確率的勾配降下法</span>
- <span style="color:#000000">SGD(stochastic gradient descent)</span>
- <span style="color:#000000">モーメンタム</span>
- <span style="color:#000000">SGDに移動平均を導入したもの</span>
- <span style="color:#000000">Weight_decay = 0.1</span>
- <span style="color:#000000">Weight_decay = 0</span>
  - <span style="color:#000000">訓練データだけに適用しすぎてしまい、</span>
  - <span style="color:#000000">訓練データに含まれない他のデータにはうまく対応できない状態</span>

<img src="images_DLF/page_19.png" alt="Slide 19" width="66%">


---
