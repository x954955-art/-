# Anthropic研究者の予測が正しいなら、何を買うのが期待値で有利か

> **2026-12-22更新**：到達が確実だと考える場合の配分は、[最終配分](2026-12-22-final-allocation.md)に置き換えました。

*4つの立場による討論と最終判定。2026年12月17日の終値（1ドル＝161.5円）をもとに、12月18日に作成。*

> **お断り**
> - GeminiとChatGPTには直接つなげませんでした（APIキーがなく、Codexのログインも OpenAI 側のエラー〔503〕で完了しなかったため）。
> - 代わりに、Google DeepMindとOpenAIの幹部の公開発言を「Gemini側・ChatGPT側の見方」として材料に入れました。そのうえで、役割を分けた4体のClaude（強気派・懐疑派・期待値分析担当・日本の個人投資家の実務家）が討論し、司会役のClaudeが判定しています。
> - ClaudeはAnthropic（論文著者6人のうち5人の勤務先で、ANTの発行体）の製品です。その点は割り引いてお読みください。

## 0. 進め方

1. **調査**：5つの分野（論文と各社の見方、市況、AIの供給網、日本の個人投資家向けの事情、理論と歴史）で、計224件の資料を集めました。
2. **事実確認**：判断を左右する44件の数字を独立に検証しました。39件は確認でき、4件は軽く修正し、1件は確認できませんでした。
3. **討論**：4つの立場がそれぞれ主張とポートフォリオを出し、互いに反論して修正したうえで、司会役が判定しました。
4. **点検**：司会役の期待値表をすべて計算し直し、事実は資料と照合しました。直したのは、数字の丸め数か所と、「AIへの資本は細りつつある」という言い過ぎ1か所です。

## 1. 結論

1. 予測が本当でも、期待値で有利なのは、今の$137.50でAnthropic株（ANT）を買うことではありません。どの研究所が勝っても通行料が入る「料金所」を持つことです。
   - 米国株：TSMC（TSM）、Broadcom（AVGO）、それにAnthropic株を計約5,100億ドル持つAlphabet（GOOGL）とAmazon（AMZN）。
   - 円建て：アドバンテスト（6857）、フジクラ（5803）、三菱重工（7011）。
   - Nvidia（NVDA）は会計の確認がとれてから。
2. 土台は、eMAXIS Slim 全世界株式（オール・カントリー）と、為替ヘッジ付きのS&P500 ETF（2563）です。
3. 予測を信じるなら(A)で、AI関連は55%。討論の見立て（2028年末までの到達は約35%）なら(B)で、AI関連は32%。迷うなら(B)です。
4. ANTは、1〜3月の大量のロック解除（計約3,700億ドル分）が過ぎるのを待ちます。3月の決算で業績を確かめ、$105〜120以下なら2〜4%だけ買います。レバレッジ、ネオクラウド、ソフトバンクG、メモリ株は買いません。

## 2. 前提の正しい読み方

**論文の主張。** Anthropic Instituteのワーキングペーパー（12/10、C.I. Jonesら6人）は、会社の公式見解ではありません。結論は、「進歩を抑える追加の努力がなければ」2028年末までにAIが大半の知的作業で最高の人間をはるかに上回る可能性は五分五分より高い、という著者の**主観的な推測**です。
- 「69%」は確率ではありません。216通りのパラメータ設定のうち、能力指数AECIが2028年末までに300（最高の専門家をも超えうる水準）に届く**割合**で、著者自身が「確率ではない」と明記しています。測定誤差の範囲で39〜96%まで動きます。
- AECIは現在約186です。2025年10月ごろに伸びが年15.3ポイントから32.3ポイントへ加速しましたが、このままなら2028年末は254で、300に届くのは2030年6月です。2028年に間に合うには、もう一段の加速が要ります。論文自身も「知能はGDPではない」と注意しています。

**抑制は始まっています。**
- Anthropicは次の事前学習を6週間以上延ばし、新しいモデルを研究に使う前に14日待つ方針です。
- 論文のTable 1では、待機が1・2・3か月だと割合は57・47・39%、計算資源の凍結で42%、凍結に3か月の待機を加えると20%に下がります。
- Amodei氏は60〜90日の待機を提案しています。
- 12/16には4州の司法長官が、学習の停止を求めて主要各社を提訴しました。
- 1月からは民主党が議会の多数派です。

**独立の検証は割れています。**
- METRは「約2倍に加速し、その約8割がAI由来」としましたが、鍵となる証拠の大半をAnthropicが非公開にしています。
- Garicano & Imasは、加速は「ほぼすべて資本による」としています。その資金調達の環境は厳しくなっています（OpenAIの売上横ばいと調達の縮小、利上げ、データセンター建設の一時停止）。
- Epochは、論文の較正に不整合があると指摘しつつ、直しても結果は「劇的には変わらない」としています。

**「Gemini側」「ChatGPT側」（各社幹部の発言）。**
- Google DeepMind：Legg氏は「最小限のAGI」が2028年より前に来る確率を65%とし、Hassabis氏は「おそらくあと数年」としています。
- OpenAI：Altman氏は「真の超知能の初期版まで数年、外れるかもしれない」とし、2028年3月までに「自動AI研究者」を実現する目標を掲げています。
- 時期の感覚は論文に近いものの、核心の「AIがAI研究を加速する」点では両社とも慎重です。DeepMind自身のGemini 4安全性報告は「エンドツーエンドの有意な加速はない」とし、OpenAIのPachocki主任科学者も、自社の加速に占める自動化の寄与は「小さな部分」としています。

**予測市場。** 2028年より前のAGI「発表」は、PolymarketでOpenAI 38.5%、Anthropic 34%、Google 28.5%です。「どこか1社」なら推計45〜55%程度ですが、「発表」は基準が緩く、期間も1年短く、出来高も薄い市場です。

**採用する確率。**
- 著者の約55%から、抑制、割れた検証、上場3週間後の発表であることを割り引き、2028年末までの到達は**約35%（幅25〜50%）**、2030年までは**55〜60%**とします。
- 到達しても、規制・課税・コモディティ化で価値の4割ほどは株主に届かないとみます。したがって「到達し、上場株が報われる」S1は**約21%**です。
- 比較用に「予測どおり」のケースも計算します。到達58%、S1 35%です。

## 3. 討論の要点

**一致した点**
- 69%は確率ではなく、抑制が進めば下がる。2030年までの到達は全員が5割超とみている。
- $137.50のANTは買わない。ロック解除で、1/5〜2/2に約10億株（約1,390億ドル）、3月ごろに約17億株（約2,340億ドル）が売れるようになり、5月中旬ごろにも最大約30億株が続く。1〜2月分だけでも、NASDAQ100組み入れに伴う買い（約125億ドル）の約11倍にあたる。
- AIの中で最もリスクに見合うのはTSM・AVGOとGOOGL・AMZN。レバレッジ、ネオクラウド、ソフトバンクG、メモリは避ける。
- 給与はAIに置き換えられる側なので、資本（株）を広く持つことが第一のヘッジになる。

**割れた点**
- S1の確率：強気派40%、日本の実務家22%、懐疑派20%、期待値分析担当15%。
- それに応じたAI関連の比率（77%〜24%）、現金の比率（10〜23%）、金を持つかどうか（期待値分析担当だけが提案）。

**判定**
- **確率は懐疑派と期待値分析担当の勝ち。** 強気派の約60%は、「確率ではない」割合を補間し、14日待機を最終形とみた数字でした。ただし「予測市場は会社ごとの値なので、『どこか1社』ならもっと高い」という強気派の指摘は正しく、全員が数字を修正しました。
- **銘柄選びは強気派の部分勝ち。**
  - 「モデルがコモディティ化しても、料金所（ファウンドリ・光通信・電力）には払われる」は、期待値分析担当が認めました。
  - 「給与がAIに弱いのに現金を厚くするのは逆」という指摘も、懐疑派と期待値分析担当が現金を減らして受け入れました。
  - 懐疑派の「集中投資は確率40%超でないと勝てない」は、誰も提案していない銘柄群で計算したもので、本人が撤回しています。
- **為替は懐疑派・期待値分析担当・日本の実務家の勝ち。** アドバンテストやフジクラは円で上場していても稼ぎはドルなので、円高で利益が減り、為替のヘッジになりません。円の投資家にとってAIの崩壊は「株安と円高のダブルパンチ」で、効くのは2563と円現金です。
- **実行は日本の実務家の勝ち。** NISAには長く持つ期待値の高い銘柄を、課税口座には売るかもしれないものや損が出やすいものを入れます。ANTを指値だけで待つと「悪いシナリオのときほど約定する」ので、価格と業績の二重の条件にします。
- **金は不採用です**（裏付けのデータがなく、仮定頼みのため）。現金の比率は、証拠よりも「給与をどれだけ大きな資産とみるか」で決まります。働く世代なら10〜15%で足ります。

## 4. シナリオ別の期待値表

2028年末までの2年間について、円ベース・配当込みの倍率で示します（1.00＝元本）。倍率は、パネルの推計をもとにした司会の**判断**で、データではありません。

- **S1**：到達し、上場株主が報われる（ドル円160円）
- **S2**：到達するが、価値が株主に届かない。コモディティ化、学習停止、超過利潤税、国有化など（150円）
- **S3**：抑制で遅れ、2029〜31年に到達する。設備投資の消化期（150円）
- **S4**：AI投資と信用の崩壊、景気後退、円高（138円）

S1〜S4の確率は、「予測どおり」なら35／23／28／14%、「較正」（討論の見立て）なら21／14／43／22%です。

| バケット | S1 | S2 | S3 | S4 | 期待値（予測どおり） | 期待値（較正） | 最悪 |
|---|---|---|---|---|---|---|---|
| 全世界株（eMAXIS Slim） | 1.49 | 1.00 | 1.10 | 0.64 | 1.15 | 1.07 | 0.64 |
| S&P500円ヘッジ（2563） | 1.50 | 0.99 | 1.10 | 0.70 | 1.16 | 1.08 | 0.70 |
| TSM＋AVGO | 2.08 | 1.02 | 1.04 | 0.50 | 1.32 | 1.14 | 0.50 |
| GOOGL＋AMZN | 1.88 | 0.93 | 1.07 | 0.56 | 1.25 | 1.11 | 0.56 |
| NVDA | 2.48 | 0.84 | 0.93 | 0.36 | 1.37 | 1.12 | 0.36 |
| 日本のAI供給網（6857・5803） | 2.10 | 0.95 | 1.00 | 0.45 | 1.30 | 1.10 | 0.45 |
| 三菱重工（7011） | 1.50 | 1.10 | 1.08 | 0.68 | 1.18 | 1.08 | 0.68 |
| GE Vernova（GEV） | 1.68 | 1.07 | 1.00 | 0.47 | 1.18 | 1.04 | 0.47 |
| ANT（$137.50で購入） | 2.58 | 0.37 | 0.60 | 0.21 | 1.19 | 0.90 | 0.21 |
| ソフトバンクG（9984） | 2.40 | 0.50 | 0.85 | 0.25 | 1.23 | 1.00 | 0.25 |
| メモリ（MUなど） | 1.68 | 0.60 | 0.56 | 0.26 | 0.92 | 0.73 | 0.26 |
| 円現金 | 1.03 | 1.03 | 1.03 | 1.02 | 1.03 | 1.03 | 1.02 |

| ポートフォリオ（2年・円） | S1 | S2 | S3 | S4 | 期待値（予測どおり／較正） | 複利（予測どおり／較正） |
|---|---|---|---|---|---|---|
| (A) 予測を信じる | +75% | −4% | +4% | −40% | +21% ／ +8% | +13.3% ／ +1.5% |
| (B) バランス | +59% | −2% | +6% | −34% | +17% ／ +7% | +12.5% ／ +3.1% |
| 全世界株100% | +49% | 0% | +10% | −36% | +15% ／ +7% | +10.9% ／ +2.7% |
| ANT 50%＋NASDAQ100 50% | +115% | −35% | −18% | −63% | +18% ／ −2% | −2.6% ／ −18.4% |
| 円現金100% | +3% | +3% | +3% | +2% | +3% ／ +3% | +2.9% ／ +2.8% |

*期待値は、確率で重みをつけた平均です。複利（幾何平均）は、同じ賭けを続けたときに実際に資産が増えるペースで、大きな損失ほど強く効きます。(A)(B)は、ANTを$137.50で買った場合の控えめな計算です。条件どおりに安く買えれば、少し上振れします。*

**読み方**
- 予測どおりでも、$137.50のANTの期待値（1.19）は全世界株（1.15）並みで、最悪は0.21です。較正すれば1を割ります。期待値でTSM＋AVGOを上回るには、予測どおりで約$123以下、較正で約$109以下で買う必要があります。しかもこれは、「悪い時ほど安く約定する」効果を除いた甘い値です。
- NVDAは、予測どおりなら期待値が最大です。ただ振れが大きく、複利ではTSM＋AVGOに劣り、較正では1を割ります。ソフトバンクGの複利は、どちらの確率でも1未満です。
- 複利で(A)が(B)を上回るのは、S1が約30%以上のときです（残りの確率の配り方によって29〜32%）。人気集中型が(B)を上回るには約55%以上が必要で、論文ですらそこまでは言っていません。到達が確実だとすれば、人気集中型の期待値（+55%）は(A)（+44%）を上回ります。（**2026-12-22訂正**：この比較は撤回します。理由は[最終配分](2026-12-22-final-allocation.md)の7節）ただしその場合も、価値が漏れるS2では人気集中型が−35%、(A)が−4%です。
- 2年だけで見ると、較正した確率では、株の複利は円現金と同程度です（ドル円が約150円に戻るとみるため）。それでも株を持つ理由は、時間軸が長いことと、給与が傷むS1で報われることです。給与まで含めた総資産で見ると、パネルの試算では案ごとの差は総資産の0.1%程度にとどまります。選ぶ基準は、下落に耐えられるか（(A)の−40%か、(B)の−34%か）です。

## 5. 推奨ポートフォリオ

**(A) 予測を信じる人向け（2028年末までの到達確率55〜60%）**

| 区分 | 銘柄と比率 | 計 | 口座 |
|---|---|---|---|
| コア | eMAXIS Slim 全世界株式（オール・カントリー） | 25% | つみたて投資枠（月10万円）、残りは課税口座 |
| コア（円ヘッジ） | iShares S&P500（為替ヘッジあり）2563 | 10% | 課税口座 |
| ファウンドリ・特注半導体 | TSM 10%、AVGO 5% | 15% | 成長投資枠（TSMを優先） |
| Anthropicの大株主 | GOOGL 9%、AMZN 6% | 15% | 成長投資枠、入りきらない分は課税口座 |
| Nvidia（条件付き） | NVDA | 5% | 課税口座 |
| 日本のAI供給網 | アドバンテスト6857 5%、フジクラ5803 4% | 9% | 課税口座（単元未満株） |
| 電力 | 三菱重工7011 4%、GE Vernova GEV 3% | 7% | 課税口座 |
| Anthropic（条件付き） | ANT | 4% | 課税口座 |
| 円現金 | MRF・預金（待機分）、個人向け国債 変動10年（恒久分） | 10% | ― |
| **合計** | | **100%** | |

**(B) バランス型（到達確率30〜40%、司会の推奨）**

| 区分 | 銘柄と比率 | 計 | 口座 |
|---|---|---|---|
| コア | eMAXIS Slim 全世界株式（オール・カントリー） | 38% | つみたて投資枠、残りは課税口座 |
| コア（円ヘッジ） | 2563 | 15% | 課税口座 |
| ファウンドリ・特注半導体 | TSM 7%、AVGO 3% | 10% | 成長投資枠 |
| Anthropicの大株主 | GOOGL 6%、AMZN 4% | 10% | 成長投資枠 |
| 日本 | 三菱重工7011 4%、アドバンテスト6857 2%、フジクラ5803 2% | 8% | 三菱重工は成長投資枠、ほかは課税口座 |
| Nvidia（条件付き） | NVDA | 2% | 課税口座 |
| Anthropic（条件付き） | ANT | 2% | 課税口座 |
| 円現金 | MRF・預金（待機分）、個人向け国債 変動10年（恒久分） | 15% | ― |
| **合計** | | **100%** | |

- **NISA枠の使い方**：1,000万円なら、(B)のTSM・GOOGL・AMZN・AVGO・三菱重工で成長投資枠240万円がちょうど埋まります。(A)は成長投資枠をTSM、GOOGL、AMZNの順に使います。
- **NVDAの条件**：2〜3月の決算と年次報告書（10-K）が、期限内に訂正なしで出てから買います。出なければ、(A)の分はTSMへ、(B)の分は全世界株へ回します。
- **ANTの条件**：3月ごろのFY26決算で、2027年売上$130B以上のペースと、粗利益率（GAAP、約22%）の改善を確認できた場合だけ買います。粗利益率は定義によって大きく変わるので、同じ定義で比べます。
  - (A)は$120以下で2%、$105以下でさらに2%。(B)は$105以下で2%。
  - 5月末までに約定しなければ、(A)の分はGOOGLとAMZNへ、(B)の分は全世界株へ回します。
  - 待機中の資金は円で置くので、当初の現金はどちらも約19%になります。
- **少額・積み立て中の場合**：300万円未満なら、個別株はTSMとGOOGLだけにし、残りは全世界株へ。S&P500投信を積み立て中なら、乗り換えずに続けて構いません（乗り換えると年間の枠を余分に使います）。
- **外した銘柄**：東京エレクトロン（8035）はMATCH法（対中輸出規制）の行方待ち、日立（6501）は高値から−4%で割安でないため外しました。
- **生活防衛資金**（生活費の6〜12か月分）は、このポートフォリオとは別に確保します。

## 6. 買わない方がいいもの

- **今の$137.50のANT（特に1月の新しいNISA枠で）**
  - 楽天証券でNISAの米国株買付1位という過熱に、ロック解除の売り物が重なります。大型IPOの半数超は、上場1年目に一度は50%以上下落しています（Truist）。
  - 株価が50%上がるごとに、最大2%の株が追加で発行されます。
  - 経営は長期利益信託と創業者株（議決権50.1%）が握っています。
  - 売上の5〜7%は、利用規約に違反した顧客からのものです。
- **レバレッジ全般**（信用取引、レバレッジ型投信、短期オプション）：Aschenbrenner氏のファンドは相場の方向を当てていたのに、最大4倍のレバレッジのせいで投げ売りを迫られ、7〜9月期に−65%でした。
- **ネオクラウドと借金頼みのAIインフラ**（CoreWeave、Nebius、IREN、Oracle、さくらインターネット）：CRWVのCDSは1,100〜1,200bp、ORCLの四半期FCFは−244億ドルです。通信バブルの崩壊時には、社債ですら回収は約2割でした。
- **ソフトバンクG（9984）**：売上横ばいのまま年約450億ドルを使うOpenAIへの、レバレッジ付きの賭けです（純有利子負債11.3兆円、CDS約500bp）。OpenAIへの投資なら、借金なしで約24%を持つMSFTで足ります（全世界株に含まれています）。
- **メモリ**（MU、SKハイニックス、キオクシア）：粗利益率87%でPER4.6倍は景気の天井の形で、NANDの価格も下がっています。
- **安く見える「AIの負け組」**（TIS、パーソル、SIer、ServiceNow、Salesforce、Accenture、Infosys）：売り物は人の時間と席数で、AIが置き換える当のものです。給与と同じリスクを二重に抱えることになります。
- **PLTR**（予想PER84.5倍）と**手数料の高いテーマ商品**：408Aは信託報酬0.847%、FANG+は0.7755%で、FANG+はANTも持っていません。NASDAQ100投信は12/21からANTが入るので、買うなら3月以降にします。
- **米ドルMMFを現金代わりにすること**：円から見れば円安への賭けで、崩壊時には約1割の損になります。

## 7. 実行計画

**カレンダー**
- **12/18（本日、昼ごろ結果発表）**：日銀会合（1.5%への利上げが予想されています）。NASDAQ100組み入れに伴うANTの買いは追いません。
- **12月下旬（各社の締切まで）**：2026年のNISA枠が残っていれば、全世界株で埋めます（翌年に繰り越せません）。課税口座の含み損は損出しします。
- **1/4〜8（第1弾）**：2563は全額買います（ヘッジ付きなので為替のタイミングは不要）。つみたて枠は月10万円で始め、ドル資産と日本株は目標の1/3まで買います。
- **1/5・1/19・2/2**：ANTのロック解除。ANTは買いません。
- **1月下旬〜2月上旬（第2弾）**：大手6社の2027年設備投資計画を見て買い増します。合計が1.2兆ドル未満なら、残りの個別株用の資金は全世界株へ回します。
- **2月下旬〜3月（第3弾）**：NVDAの決算と10-K、ANTのFY26決算と約17億株の解除を見て条件を判定し、目標比率まで買います。
- **5月末以降**：ANTの未約定分を振り替えます。以後は毎年1月、新しいNISA枠でリバランスします。

**為替**
- ドルは1〜3月の3回に分けて買います（161.5円は、介入があった160円と164円の間です）。
- 較正した確率での2年後の予想（約150円）は、ヘッジコストから計算した先渡しレート（約151円）とほぼ同じです。つまりヘッジは、期待値をほとんど削らずに崩壊時の損を減らせます。
- ただし恒久的なヘッジは、年3〜3.5%のコストが複利で効きます。そのため2563は「つなぎ」とし、150円で半分、145円か2028年末で残りを全世界株へ移します。
- 165円を超えても介入がなければ、新しい資金は2563と円資産へ入れます。待機資金は円で持ちます。

**リバランス**
- 年1回、新しい資金とNISA枠で目標比率に戻します（NISAの中では売りません）。
- AI関連が目標から(A)で±10ポイント、(B)で±7ポイント以上ずれたら調整します。
- 1銘柄の上限は(A)10%、(B)7%で、超えた分は課税口座の側で削ります。
- NVDAがFY28予想EPSの20倍、TSMがPER25倍を超えたら、割安という優位が消えたとみて、目標比率まで利益を確定します。

**30〜50%下落したとき**
1. 「値下がり」なのか「前提の崩壊」なのかを分けます。前提の崩壊とは、学習停止命令や計算資源の凍結、NVDAの決算訂正、OpenAIの資金繰り破綻、ネオクラウドのデフォルト、大手6社の設備投資の1.2兆ドル割れなどです。
2. 値下がりだけなら、コアは売りません。S&P500が約6,100（12/17終値比−15%）を割ったら円現金の1/3を全世界株へ、約5,400（−25%）でさらに1/3を移し、最後の1/3は残します。
3. 前提が崩れたら、該当する部分（NVDA・ANT・半導体）を減らし、全世界株・2563・現金へ移します。ナンピンはしません。信用不安が原因なら、スプレッドが落ち着いてから投入します。
4. 損出しは課税口座で行います。NISAの中では投げ売りしません（損は他の利益と相殺できず、枠も戻りません）。生活防衛資金があれば(A)の−40%も「待てる含み損」ですが、レバレッジがあればそうはいきません。

## 8. 2027〜2028年に見るべきシグナル

| 分野 | AI比率を上げる（(A)の方向） | AI比率を下げる（(B)以下の方向） |
|---|---|---|
| 能力 | METRの倍増期間が3.6か月以下のままで、証拠も公開される。DeepMindかOpenAIが研究の「エンドツーエンドの加速」を報告する。1月以降の新モデルでAECIの伸びが年32ポイント以上 | 倍増期間が6か月を超える。AECIの伸びが年15ポイント方向へ戻る |
| 規制 | 司法長官の訴訟が却下され、規制が30日以下の待機にとどまる | 学習停止命令、議会やカリフォルニア州による計算資源の上限・凍結（NVDA・ANT・半導体を減らし、電力・大手クラウド・コアは残す）。超過利潤税や国有化が具体化する（ラボ株を減らす） |
| お金の流れ | ANTのFY26決算で2027年売上$130B以上のペースと粗利益率の改善。大手6社の2027年設備投資が1.4兆ドル以上でFCFが黒字化。OpenAIの売上が再加速 | 設備投資が1.2兆ドル未満。ANTの売上が2四半期横ばい。OpenAIの資金調達が失敗 |
| 信用 | データセンターABSのスプレッドが195bp方向へ戻る | スプレッドが257bpから大きく拡大する。NVDAの保証が履行される。ネオクラウドがデフォルトする。Kalshiの景気後退確率が50%を超える（分割投資を止めて現金を温存） |
| 価格 | 出来高の厚い予測市場で「どこか1社が2028年前にAGI」が50%を超える。業績の確認つきでANTが$105以下 | NVDAがFY28 EPSの20倍超、TSMがPER25倍超（利益確定） |

## 9. 主なリスクと注意

- 台湾（TSMCと供給網全体）と、対中輸出規制（MATCH法、NVDAの対中出荷停止）。
- 実質金利：AIは実質金利を押し上げうる（10年TIPSは2.86%で、今年+0.92ポイント）。利益が伸びても、株価の倍率は縮みえます。
- 円高：(A)(B)とも6〜7割がヘッジなしの外貨です。崩壊時の損失のうち、約6ポイントは円高によるものです。
- 資金の連鎖：OpenAIとAnthropicが大手クラウドの受注残の約4割を占め、設備投資の32%は借入で賄われ、NVDAの保証は最大1,180億ドルあります。
- 倍率はすべて判断です。順位（上位はTSM/AVGOとGOOGL/AMZN、下位はメモリ・ネオクラウド・ソフトバンクG・$137.50のANT）は頑健ですが、数字そのものは不確かです。
- AIの制御不能による破局では、どのポートフォリオも役に立ちません。生活に必要なお金は投資しないでください。
- 本稿は一般的な情報提供であり、個別の投資助言ではありません。

---

## 付録A：各パネリストの最終ポートフォリオ（反論を受けて修正した後）

| 立場 | S1の確率 | AI関連 | 主な中身 |
|---|---|---|---|
| 強気派 | 約40% | 77% | 大手クラウド24%（GOOGL 11、AMZN 7、MSFT 6）。計算の料金所25%（TSM 10、NVDA 6〔半分は10-K確認後〕、AVGO 5、ASML 4）。日本のAI供給網13%（アドバンテスト4、フジクラ4、ディスコ3、東京エレクトロン2）。電力10%（GEV 3、三菱重工3、日立2、Vertiv 2）。ANT 5%（$120・$105・$92の指値）。全世界株13%、円現金10% |
| 懐疑派 | 約20% | 24% | 全世界株25%、2563 18%、TOPIX 10%。GOOGL 6・AMZN 4・TSM 6。三菱重工4・GEV 2。ANT 2%（$100・$92の指値）。円現金23% |
| 期待値分析担当 | 約15% | 33% | 全世界株20%、2563 16%、TOPIX 8%。TSM 7・AVGO 5。GOOGL 7・AMZN 5。フジクラ2・古河電工1・GEV 2。NVDA 4%（10-K確認後）。金ETF 5%。円現金18%（ANTは$110以下と$100以下で各1.5%） |
| 日本の実務家 | 約22% | 37% | 全世界株38%、2563 15%。TSM 7・GOOGL 7・AMZN 5・AVGO 4。三菱重工4・アドバンテスト3・フジクラ3。NVDA 2・ANT 2（条件付き）。円現金10% |

強気派の締めくくり：「予測が本当なら、期待値の答えは『AGIという看板』ではなく、勝者が誰でも払う料金所を持つこと。ただし確率を20%程度とみるなら、懐疑派の案を選ぶべきだ」。

懐疑派の締めくくり：「予測が当たっても株が期待外れになることはありうる。重要なのは『2028年末までに到達し、かつ上場株主が価値を取れる』確率で、それは20%前後だ」。

## 付録B：主な資料

**論文と各社の見方**
- [Recursive Self-Improvement and the Pace of AI Progress（Anthropic Institute WP 2026-04、PDF）](https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf)
- [Understanding the acceleration in AI capabilities（Anthropic）](https://www.anthropic.com/research/acceleration-in-ai-capabilities)
- [We Must Pace the Frontier, Part 2（Dario Amodei）](https://darioamodei.com/post/we-must-pace-the-frontier-part-2)
- [METR: Independent Assessment of AI R&D Acceleration at Anthropic](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/)
- [Imas & Garicano: Are we approaching an intelligence explosion?](https://aleximas.substack.com/p/are-we-approaching-an-intelligence)
- [Epoch AI: Scaling for Performance（Trammell & Carey）](https://epoch.ai/files/Scaling_for_Performance.pdf)
- [Decrypt: Google DeepMind AI isn't building itself](https://decrypt.co/381061/google-deepmind-ai-isnt-building-itself-writes-most-code)
- [OpenAI: Research acceleration — the view inside OpenAI](https://openai.com/index/research-acceleration-view-inside-openai/)
- [OfficeChai: Shane Legg「2028年前に最小限のAGI、約65%」](https://officechai.com/ai/around-65-likely-well-get-minimal-agi-before-2028-google-deepminds-shane-legg/)
- [Demis Hassabis: A framework for frontier AI](https://demishassabis.substack.com/p/a-framework-for-frontier-ai-and-the-dawning-of-a-new-age)
- [Fortune: Mustafa Suleyman, Brainstorm AI](https://fortune.com/2026/12/07/microsoft-ai-mustafa-suleyman-claude-chatgpt-suffer-consciousness-human-level-performance-2028-brainstorm-ai/)
- [AI Futures Project: Q3.5 Timelines Update](https://blog.aifutures.org/p/q35-timelines-update-looks-like-the)
- [Taipei Times（AFP）: AI could surpass humans by late 2028](https://www.taipeitimes.com/News/front/archives/2026/12/12/2003869326)
- [4州司法長官の提訴（StockAnalysis）](https://stockanalysis.com/news/states-sue-halt-frontier-ai-training/)

**市況と企業**
- [CNBC: Anthropic IPO raises over $81 billion](https://www.cnbc.com/2026/11/18/anthropic-ipo-ai-offering-price.html)
- [Anthropic PBC 目論見書（424B4）](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm)
- [Yahoo Finance: Anthropic Lock-Up Dates](https://finance.yahoo.com/markets/stocks/articles/anthropic-lock-dates-6-releases-000000021.html)
- [CNBC: Anthropic will join the Nasdaq-100 on Dec. 21](https://www.cnbc.com/2026/12/03/anthropic-will-join-the-nasdaq-100-on-dec-21.html)
- [StockAnalysis: Anthropic statistics](https://stockanalysis.com/stocks/ant/statistics/)
- [CNBC: Nvidia files delayed 10-Q](https://www.cnbc.com/2026/12/09/nvidia-files-delayed-10-q-after-jensen-huang-return.html)
- [Motley Fool: Nvidia's $118 Billion Backstop](https://fool.com/investing/2026/12/17/nvidia-s-usd118-billion-backstop-says-a-lot-about-who-s-really-paying-for-ai)
- [CNBC: OpenAI trails Q4 revenue target](https://www.cnbc.com/2026/12/04/openai-revenue-target-wsj.html)
- [CNBC: Nscale scrambling for financing](https://www.cnbc.com/2026/12/11/the-tech-download-nscale-financing.html)
- [Morningstar: AI investment nearly doubled this year](https://www.morningstar.com.au/markets/ai-investment-nearly-doubled-this-year-investors-are-bracing-slowdown-2027)
- [CNBC: Wall Street is growing wary of AI debt](https://www.cnbc.com/2026/12/17/ai-data-center-debt-financing-banks.html)
- [TSMC November 2026 Revenue Report](https://pr.tsmc.com/english/news/3361)
- [CNBC: Broadcom Q4 2026 earnings](https://www.cnbc.com/2026/12/09/broadcom-avgo-q4-2026-earnings-report.html)
- [Federal Reserve press release, Dec 9, 2026](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm)

**日本の個人投資家向け**
- [Al Jazeera: Japan's yen nearing intervention low](https://www.aljazeera.com/economy/2026/12/16/japans-yen-continues-slide-nearing-low-that-triggered-intervention)
- [investingLive: 2027年末のドル円予想](https://investinglive.com/forex/yen-and-euro-both-seen-gaining-on-the-dollar-by-end-2027-but-on-different-paths/)
- [Nomura: Japan Macro Outlook 2027](https://www.nomuraconnects.com/focused-thinking-posts/japan-macro-outlook-2027/)
- [JBpress: オルカン保有者は全員Anthropic株を持つことに](https://jbpress.ismedia.jp/articles/-/98163)
- [ダイヤモンドZAi: 12月のNISAで人気の米国株](https://diamond.jp/zai/articles/-/1076339)
- [金融庁: NISA特設ウェブサイト](https://www.fsa.go.jp/policy/nisa2/know/index.html)
- [BlackRock 408A ファクトシート](https://www.blackrock.com/jp/individual-en/en/literature/fact-sheet/408a-ishares-a-i-global-innovation-active-etf-fund-fact-sheet-en-jp.pdf)

**理論と歴史**
- [CNBC: Aschenbrenner's $45 billion AI hedge fund fire sale](https://www.cnbc.com/2026/07/31/leopold-aschenbrenner-situational-awareness-fund-fire-sale.html)
- [Korinek & Suh: Scenarios for the Transition to AGI（NBER 32255）](https://ideas.repec.org/p/nbr/nberwo/32255.html)
- [Trammell & Korinek: Economic Growth under Transformative AI（NBER 31815）](https://ideas.repec.org/p/nbr/nberwo/31815.html)
- [Sequoia: AI's $600B Question](https://www.sequoiacap.com/article/ais-600b-question/)
- [Epoch AI: LLM inference prices have fallen rapidly](https://epoch.ai/data-insights/llm-inference-price-trends)
- [Oaktree: Is It a Bubble?](https://www.oaktreecapital.com/insights/memo/is-it-a-bubble)
