<img src="images/page_1.png" alt="Slide 1" width="66%">


---

# ３層ニューラルネットワークの実装

- あああ
  - 信号伝達(入力層→第１層)
  - 次層
  - 前層
  - 層
  - 行列サイズ:
  - (1 x N) * (N x M) + (1 x M)

<img src="images/page_2.png" alt="Slide 2" width="66%">


---

# ３層ニューラルネットワaaaークの実装

  - 信号伝達(入力層→第１層)
  - 次層
  - 前層
  - 層
    - 行列サイズ:
    - (1 x N) * (N x M) + (1 x M)
    - 活性化関数
  - 1. 入力層→第１層
  - 2. 第１層→第2層
  - 3. 第2層→出力層
  - ソフトマックス関数

<img src="images/page_3.png" alt="Slide 3" width="66%">


---

# バッチ処理	複数データをまとめて処理する。

  - 1 x 784
  - 784 x 50
  - 50 x 100
  - 100 x 10
  - 10
  - N x 784
  - 784 x 50
  - 50 x 100
  - 100 x 10
  - N x 10
  - 処理時間比較

<img src="images/page_4.png" alt="Slide 4" width="66%">


---

  - Serial

<img src="images/page_5.png" alt="Slide 5" width="66%">


---

# 手書き数字認識

- MNISTデータセット
  - 0」～「9」の手書き数字の画像データセット
  - 6万枚の訓練データ用（画像とラベル）
  - 1万枚のテストデータ用（画像とラベル）
  - 合計7万枚
  - ファイル構成
  - ・train-images-idx3-ubyte.gz： 訓練データ用の画像（6万枚）
  - ・train-labels-idx1-ubyte.gz： 訓練データ用のラベル（6万枚）
  - ・t10k-images-idx3-ubyte.gz： テスト用の画像（1万枚）
  - ・t10k-labels-idx1-ubyte.gz： テスト用のラベル（1万枚）
  - 注意: .jpgのような一般的な画像ファイルではなく、独自のフォーマットを持つ単一画像データになっている。
  - load_mnist
    - ラベル別件数
  - X_train: 28x28の画像(flattenにより784)が6万枚。

## Table 1

| # | func |  |  | 処理内容 |
| --- | --- | --- | --- | --- |
| 1 | load_mnist |  |  |  |
| 1-1 |  | init_mnist |  |  |
| 1-1-1 |  |  | download_mnist | 対象ファイルをダウンロード |
| 1-1-1 |  |  | _convert_numpy | バイナリ→numpy-arrayに変換 |
| 1-1-1 |  |  | pickle.dump | 生成されたnumpy-arrayをpickleファイル化。 |
| 1-2 |  | normalize |  | 各セルの値を255で割って正規化する |
| 1-3 |  | flatten |  | 1次元に変換する |

<img src="images/page_6.png" alt="Slide 6" width="66%">


---

# 損失関数

- 二乗和誤差
- 交差エントロピー誤差
  - y=0の場合にlog0 → - ∞ により、
  - 値が不正(nan)となる対策として
  - オフセットδ(=1e-7)を追加する。
- ミニバッチ学習
- 訓練データ1件に対する損失関数
- 訓練データn件に対する損失関数の総和/データ点数

<img src="images/page_7.png" alt="Slide 7" width="66%">


---

# 数値微分-勾配

  - に対し、x,y = a, bで勾配を求める場合
  - 解析的
    - 数値微分
    - X: [a,b]として
    - Idx = 0
    - 前方
    - tmp_val = x[0] = a
    - a = a + h
    - fxh1 = f(x) = f(a+h, b)
    - 後方
    - a = tmp_val – h # tmp_valは当初のa
    - fxh2 = f(a-h, b)
    - grad[0] = [f(a+h,b) – f(a-h,b) ]/ 2h
    - a = tmp_val #aを当初の値に戻す
    - Idx = 1
    - 前方
    - tmp_val = x[1] = b
    - b = b + h
    - fxh1 = f(x) = f(a, b + h)
    - 後方
    - b = b – h # tmp_valは当初のb
    - fxh2 = f(a, b-h)
    - grad[1] = [f(a,b+h) – f(a,b-h) ]/ 2h
  - numerical_grad(f, (a,b)):
  - [f(a+h,b) – f(a-h,b) ]/ 2h, [f(a,b+h) – f(a,b-h) ]/ 2h

<img src="images/page_8.png" alt="Slide 8" width="66%">


---

# 勾配法

- 最適なパラメタ(損失関数が最小値を取るときのパラメタ)を探す
  - 最小値
    - 考え方
    - 探索地点をx0とするとき、
    - X0における傾き(s = 勾配 ∂x f) を算出。
    - 傾きが負　(<0)
    - 正の方向に進むと、値はもっと小さくできる可能性
    - →次の探索地点は正の方向に進める
    - 傾きが正 (>0)
    - 正の方向に進むと値は増える。
    - 負の方向に戻ると値は小さくできる
    - →　次の探索地点は負の方向に戻る。
  - 学習率
    - 1回の学習でどれだけパラメタを更新すべきか
    - (学習すべきか)を決定する
    - 多すぎても少なすぎてもNG
    - 学習率: 0.1
    - 学習率: 0.01
    - 学習率: 0.9
    - 到達できず
    - F = x^2 + y^2 の最小値検出: 20ステップ
    - 最小値(0,0)に到達
    - オーバーシュートしているが、収束

<img src="images/page_9.png" alt="Slide 9" width="66%">


---

# ニューラルネットワークに対する勾配

- 形状2x3、　重みWのニューラルネットワークにおける
- 損失関数Lの勾配の算出
  - 重みをガウス分布で初期化。
  - z = Wx
  - Y = softmax(z)

<img src="images/page_10.png" alt="Slide 10" width="66%">


---

# ミニバッチ学習

  - 考え方
  - 以降の処理をiters_num(=10,000)回繰り返し
  - 1.		学習/正解データ(train_size=60,000個)からbatch_size(=100)個を取り出し
  - 2.		勾配計算
  - 3.		パラメタ更新
  - 4. 	効果確認
  - →　述べ1,000,000回(iterms_num x batch_size)の処理を繰り返し
  - 学習が進むほど精度が上がっていく
  - 学習データ
  - (60,000個)
  - 正解データ
  - (60,000個)
  - エポック
  - 訓練データをすべて使いきったときの回数
  - 60,000 / 100 = 600回ごとに1エポックになる。

<img src="images/page_11.png" alt="Slide 11" width="66%">


---

# 逆誤差伝搬法: 考え方

  - 計算グラフ
    - 計算過程をグラフ(ノード、エッジ)によって表したもの。
  - 順方向
- 目的
  - 機械学習で用いられる「勾配降下法」で算出する、	勾配の数値計算(微分)の処理速度が遅いため、効率よく解くために導入する。
    - 順方向の考え方
    - 100円のりんごを2個購入する。
    - 消費税10%がかかる場合、合計金額は？
    - 逆方向
    - りんごの値段(x)が値上がりした場合、
    - 最終的な合計金額y=f(x,y)にどのように影響するか？
  - 微分法に於ける連鎖律
  - 複数の関数が合成された合成関数を微分するとき、
  - その導関数がそれぞれの導関数の積で与えられるという関係式のこと。
  - →　各計算(関数)をノードに分解し、それぞれの微分の積を計算するもの

<img src="images/page_12.png" alt="Slide 12" width="66%">


---

# 逆誤差伝搬法: 実装方法

  - 加算レイヤ
- 各ノードを「レイヤー」という概念で実装、それらを連結することで計算グラフを構築
  - 乗算レイヤ
  - シグモイド関数レイヤ
- あああ
- xが∂xだけ変化したときの損失関数Lの誤差　∂L /∂xは、∂L / ∂yを用いて、
- x
- +
- B
- W
- X
- Y
- +
- Z
  - RELU関数

<img src="images/page_13.png" alt="Slide 13" width="66%">


---

## 逆誤差伝搬法: 実装方法

- Affineレイヤ
- 各ノードを「レイヤー」という概念で実装、それらを連結することで計算グラフを構築
- xが∂xだけ変化したときの損失関数Lの誤差　∂L /∂xは、∂L / ∂yを用いて、
- x
- +
- B
- W
- X
- Y
- +
- Z

<img src="images/page_14.png" alt="Slide 14" width="66%">


---

<img src="images/page_15.png" alt="Slide 15" width="66%">


---

# パラメータの更新

- 確率的勾配降下法: SGD(stochastic gradient descent)
- モーメンタム: SGDに移動平均を導入したもの
- 確率的勾配降下法: SGD(stochastic gradient descent)

<img src="images/page_16.png" alt="Slide 16" width="66%">


---

<img src="images/page_17.png" alt="Slide 17" width="66%">


---

<img src="images/page_18.png" alt="Slide 18" width="66%">


---

# 過学習:

- 確率的勾配降下法
- SGD(stochastic gradient descent)
- モーメンタム
- SGDに移動平均を導入したもの
- Weight_decay = 0.1
- Weight_decay = 0
  - 訓練データだけに適用しすぎてしまい、
  - 訓練データに含まれない他のデータにはうまく対応できない状態

<img src="images/page_19.png" alt="Slide 19" width="66%">


---
