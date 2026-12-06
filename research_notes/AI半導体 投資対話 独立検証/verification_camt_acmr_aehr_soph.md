# 独立再検証(第2検証者): Camtek / ACM Research / Aehr Test Systems / SOPHiA GENETICS

- 作成日: 2026-12-06(直近の米国終値は 2026-12-04)。対象: `camt_acmr_aehr_soph.md`(第1次メモ)。
- 方法: 第1次メモの出典を本セッションで開き直し、数字・日付・名称を照合した。株価は `price_data.md` の終値を所与とした。派生数値は Python で再計算した(第3節)。
- 読み取り上の制約: SEC 文書は WebFetch(小型モデルによる要約)経由で読んだ。重要な数字は原文の引用を求め、訂正につながる箇所は質問を絞って2回読んだ。長い文書(Camtek 20-F、ACMR 10-K/10-Q、Aehr 10-K)は一部の範囲しか読めていない(第5節)。
- 結論: 判定表の8行はすべて維持できる(判定の変更なし)。数字の誤りは見つからなかった。訂正は本文の記述5点と定義の明確化で、いずれも最終判定を変えない。

出典の略号:
- [C-6K1104] https://www.sec.gov/Archives/edgar/data/0001109138/000117891326005000/zk2636329.htm (Camtek Form 6-K, 2026-11-04)
- [C-6K1014] https://www.sec.gov/Archives/edgar/data/1109138/000117891326004767/zk2636225.htm (Camtek Form 6-K, 2026-10-14)
- [C-DECK] https://www.sec.gov/Archives/edgar/data/1109138/000117891326004769/zk2636226.htm (Camtek Form 6-K 投資家資料, 2026-10-14)
- [C-13D] https://www.sec.gov/Archives/edgar/data/1109138/000117891326005355/xslSCHEDULE_13D_X02/primary_doc.xml (Schedule 13D/A, 署名 2026-11-25)
- [C-20F] https://www.sec.gov/Archives/edgar/data/1109138/000117891326001561/zk2634678.htm (Camtek Form 20-F FY2025, 2026-03-19)
- [C-CB] https://www.sec.gov/Archives/edgar/data/1109138/000117891325003304/exhibit_99-1.htm (Camtek 転換社債の条件決定リリース, 2025-09-12)
- [C-LIST] https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001109138&type=&dateb=&owner=include&count=40 (EDGAR 一覧, 2026-12-06 閲覧)
- [A-8K1105] https://www.sec.gov/Archives/edgar/data/0001680062/000162828026070600/acmr-q32026xearningsreleas.htm (ACM Research Form 8-K Ex.99.1, 2026-11-05)
- [A-10Q] https://www.sec.gov/Archives/edgar/data/1680062/000162828026071670/acmr-20260930.htm (Form 10-Q, 2026-11-06)
- [A-10K] https://www.sec.gov/Archives/edgar/data/1680062/000162828026013231/acmr-20251231.htm (Form 10-K FY2025, 2026-03-02)
- [A-8K1124] https://www.sec.gov/Archives/edgar/data/1680062/000162828026075712/recordsofinvestorrelatio.htm (Form 8-K Ex.99.1, 2026-11-24)
- [A-8K1103] https://www.sec.gov/Archives/edgar/data/1680062/000114036126041831/ef20084831_8k.htm (Form 8-K, 2026-11-03)
- [A-8K0417] https://www.sec.gov/Archives/edgar/data/1680062/000162828026025599/acmr-20260417.htm (Form 8-K, 2026-04-17)
- [A-LIST] https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001680062&type=&dateb=&owner=exclude&count=40 (EDGAR 一覧, 2026-12-06 閲覧)
- [E-8K1102] https://www.sec.gov/Archives/edgar/data/0001040470/000165495426009385/aehr_ex991.htm (Aehr Form 8-K Ex.99.1, 2026-11-02)
- [E-10Q] https://www.sec.gov/Archives/edgar/data/1040470/000165495426009601/aehr_10q.htm (Form 10-Q, 2026-11-06)
- [E-10K] https://www.sec.gov/Archives/edgar/data/1040470/000165495426006919/aehr_10k.htm (Form 10-K FY2026, 2026-07-27)
- [E-424B5] https://www.sec.gov/Archives/edgar/data/1040470/000165495426003353/aehr_424b5.htm (424B5, 2026-04-08)
- [E-8K1029] https://www.sec.gov/Archives/edgar/data/1040470/000165495426009242/aehr_8k.htm (Form 8-K, 2026-10-29)
- [E-PR1201] https://www.valuethemarkets.com/news/press-releases/aehr-test-systems-receives-first-fox-xp-production-wafer-lev (会社リリースの転載, 2026-12-01)
- [E-CALL] https://www.fool.com/earnings/call-transcripts/2026/11/03/aehr-test-systems-aehr-q1-2027-earnings-call-transcript/ (Motley Fool 逐語録, 2026-11-03 掲載、説明会は 2026-11-02)
- [E-LIST] https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001040470&type=&dateb=&owner=exclude&count=40 (EDGAR 一覧, 2026-12-06 閲覧)
- [S-991] https://www.sec.gov/Archives/edgar/data/1840706/000184070626000350/sophiageneticssaex991q32026.htm (SOPHiA Form 6-K Ex.99.1 中間財務諸表, 2026-11-03)
- [S-992] https://www.sec.gov/Archives/edgar/data/1840706/000184070626000350/sophiageneticssaex992q32026.htm (同 Ex.99.2 MD&A, 2026-11-03)
- [S-993] https://www.sec.gov/Archives/edgar/data/1840706/000184070626000350/sophiageneticssaex993q32026.htm (同 Ex.99.3 プレスリリース, 2026-11-03)
- [S-13D] https://www.sec.gov/Archives/edgar/data/1823758/000117891326005168/xslSCHEDULE_13D_X02/primary_doc.xml (Schedule 13D/A, 署名 2026-11-12)
- [S-LIST] https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001840706&type=&dateb=&owner=exclude&count=40 (EDGAR 一覧, 2026-12-06 閲覧)
- [SA] https://stockanalysis.com/stocks/camt/statistics/ , /forecast/ , /financials/balance-sheet/ と acmr / aehr / soph の同ページ(2026-12-06 取得、二次)
- [GS-1] https://www.tipranks.com/news/the-fly/camtek-downgraded-to-sell-from-neutral-at-goldman-sachs-thefly-news (2026-12-03、二次)
- [GS-2] https://goldesel.de/aktien/news/camtek-aktie-goldman-sachs-stuft-auf-verkaufen-herab-und-senkt-kursziel (2026-12-03、二次)

## 1. 検証表

| ID | メモの記載 | 出典で確認した内容(短い引用つき) | 判定 | 出典URLと日付 |
|---|---|---|---|---|
| CA1 | Q3 2026 売上 $161.3M(前年比+28%、前期比+21%) | "Revenues for the third quarter of 2026 were $161.3 million ... third quarter 2025 revenues of $126.0 million, a year-over-year growth of 28%"、"a 21% QoQ increase"。表は 161,294 / 125,993 千ドル | 確認 | [C-6K1104] 2026-11-04 |
| CA1 | GAAP営業利益 $39.8M=24.7%、non-GAAP $47.5M=29.5% | "Operating income on a GAAP basis ... $39.8 million (24.7% of revenues)"、"non-GAAP ... $47.5 million (29.5% of revenues)" | 確認 | 同上 |
| CA1 | GAAP純利益 $42.8M($0.84)、non-GAAP $50.3M($0.99)、希薄化後加重平均 51,498千株 | 原文どおり。基本の加重平均は 46,705千株。参考: Q3 2025 は GAAP純損失 (53,181)千ドル・EPS $(1.16)、通期2025 は GAAP純利益 50,722千ドル・EPS $1.04 | 確認 | 同上 |
| CA1 | Q4 ガイダンス 約$180M、通期2026 約$595M、2027年 "exceed $800 million" は会社の初期見通し | "revenues of approximately $180 million"、"full-year 2026 revenue to approximately $595 million"、"As previously announced, management provided initial outlook for 2027 revenue to exceed $800 million ... growth of approximately 35% over 2026" | 確認 | 同上 |
| CA1 | 初出は 2026-10-14 の 6-K("over $800 million"、受注 $800M 超、Q3 $160-161M、Q4 +40%) | "initial revenue outlook for 2027 at over $800 million, representing estimated growth of more than 35% over 2026"、"has received orders of over $800 million"、CEO Rafi Amit、署名 Moshe Eisenberg、"Dated: October 14, 2026" | 確認 | [C-6K1014] 2026-10-14 |
| CA1 | 現金・預金・有価証券 $877.1M、転換社債 $489.2M(2026-09-30) | "were $877.1 million"、貸借対照表 "Convertible notes 489,184"(2025-12-31 は 519,833)。営業CF $71.1M | 確認 | [C-6K1104] |
| CA1 | 発行済 46,725,239株(2026-09-30)、時価総額 $4.75B / $4.64B、$800M 対比 5.94倍 / 5.79倍 | 6-K 本文 "46,725,239 shares outstanding at September 30, 2026 and 45,828,133 at December 31, 2025"。13D/A も同じ株数を分母に使用。再計算は一致(第3節) | 確認 | [C-6K1104]、[C-13D] |
| CA1 | Priortech が 11/18〜11/24 に 165,467株を買付、20.94% | 5取引(10,000 / 39,050 / 37,000 / 39,417 / 40,000株、平均 $99.88 / $99.92 / $91.73 / $97.90 / $95.36)、合計 165,467株、保有 9,783,254株・20.94%。Rafi Amit 個人の実質保有は 9,822,568株・21.02%。イベント日 2026-11-19、署名 2026-11-25 | 確認 | [C-13D] |
| CA1 | 11/18 Northland 格上げ(目標$130)、12/3 Goldman が Sell へ($125→$105) | データサイトの格付け履歴に "Northland Securities / Upgrades / $130 / Nov 18, 2026"、"Goldman Sachs / Sell / Downgrades / Dec 3, 2026"。Goldman の目標 $125→$105 と担当 James Schneider は2本の記事で一致 | 確認(二次のみ) | [SA] camt/forecast、[GS-1]、[GS-2] 2026-12-03 |
| CA1 | 11/04 以降の新規 6-K なし | 2026-10-01 以降の提出は 6-K 2件(10-14)、13G 3件(10-19〜20)、6-K(11-04)、13D/A(11-25)のみ | 確認 | [C-LIST] 2026-12-06 閲覧 |
| CA1 | アナリスト平均: 2026年売上 $596.48M、2027年 $807.44M、EPS $3.61 / $5.13 | "Revenue This Year 596.48M"、"Revenue Next Year 807.44M"、"EPS This Year 3.61"、"EPS Next Year 5.13" | 確認(二次のみ) | [SA] camt/forecast 2026-12-06 |
| CA2 | 地域別売上 2025年: 中国 243,935 / アジア太平洋 168,965 / 韓国 36,888 / 米国 28,836 / 欧州 17,448(千ドル)、中国49%・アジア太平洋 約91% | 表の数字は原文どおり(2024年も一致)。"sales in the Asia Pacific region (mainly China, Taiwan and South Korea) accounted for approximately 91% ... with sales to China being 49%" | 確認 | [C-20F] 2026-03-19 |
| CA2 | 10%超顧客: 2025年1社(11%)、2024年3社(15/10/10%)、2023年1社(15%) | "In 2025, one customer accounted for 11% of total revenues."、"In 2024, three customers accounted for 15%, 10% and 10%"、"In 2023, one customer accounted for 15%" | 確認 | 同上 |
| CA2 | 「売上の約50%がAI向け製品」 | "Approximately 50% of our revenues are generated from products supporting the production of artificial intelligence" | 確認 | 同上 |
| CA2 | 2030年満期 0% 転換社債 $500M(2025-09-11 クローズ、$75M オプション込み)、転換レート 9.1455株、転換価格 約$109.34、30%プレミアム | 20-F: "On September 11, 2025, we closed an offering of $500 million aggregate principal amount of 0.00%..."、$75M オプション全額行使を含む。条件決定リリース(2025-09-12): "$425 million"+"up to an additional $75 million"、"will mature on September 15, 2030"、"9.1455 ordinary shares ... per $1,000"、"approximately $109.34 per share"、"approximately 30.0%"(2025-09-11 終値比)、"expected to close on September 16, 2025"。クロージング日は2つの一次資料で食い違う | 修正が必要(日付の表記のみ。条件は確認) | [C-20F]、[C-CB] 2025-09-12 |
| CA2 | 2026年満期債は約 $167.1M を買い戻し、2026-03-04 時点の残高「$63,000」(単位未確認) | "to repurchase approximately $167.1 million principal amount"、"an aggregate amount of $63,000 of the 2026 Convertible Notes is outstanding as of March 4, 2026"(単位の付記なし=6万3千ドル)。貸借対照表の転換社債が 519,833 → 489,184 千ドルへ約 $30.6M 減少しており、残り約 $32.9M が 2026年初に転換されたことと整合 | 確認(単位の疑問は解消) | [C-20F]、[C-6K1104] |
| CA2 | Priortech 20.66%(9,617,787株)、Chroma 16.79%(2026-03-05) | "as of March 5, 2026, Chroma holds 16.79% ... while Priortech holds 20.66%"、"Priortech holds 9,617,787" | 確認 | [C-20F] |
| CA2 | 投資家資料: 約3年で年商 約$1.2B、粗利率 51–52%、営業利益率 27–28% と 34–36% の2種類、設置 約4,000台、高機能AP 60–70%、OSAT 50%超、Visual Layer 買収、サービス+ソフト 12% | "$1.2 B in annual revenue in ~ 3 years"、"51 - 52 %"、27–28% は "Current"("Based on Q2 2026 results")の列、34–36% は "At $1.2 B operating margin"(2025年の 30.0% を起点にした橋渡し図)。"should not be viewed as a guarantee of future performance or as guidance"。"~ 4,000 Installed Base"、"60 % - 70 % of Camtek Business is in High-End AP"、"> 50 % OSATs"、"grow to 12 % of revenue" | 確認(営業利益率は「現状 27–28%、$1.2B 時 34–36%」と読むのが自然。確度 中) | [C-DECK] 2026-10-14 |
| CA2 | Goldman の格下げ理由は「Onto 対比の割高感」と「中国への大きなエクスポージャー」 | 引用元の記事を開いた結果、理由として書かれているのは中国への "outsized exposure" と、セクター内の他銘柄のほうがリスク・リターンが良いという点(2027年見通しに伴う格付け見直しの一環)。Onto Innovation や割高感への言及は2本の記事のどちらにもない | 修正が必要 | [GS-1]、[GS-2] 2026-12-03 |
| CA2 | 20-F に競合の社名は見当たらない | 読めた範囲(約85,000〜250,000字)では Item 4.B に "Competition" の見出しがなく、KLA・Onto 等の社名は取締役の経歴欄(Applied Materials、Nova)以外に出てこない | 確認(読めた範囲に限る) | [C-20F] |
| AC1 | Q3 2026 売上 $367.7M(+36.6%)、出荷 $343.5M(+30.6%)、GAAP粗利率 41.5%(前年 42.0%)、non-GAAP 41.6% | 表: Revenue 367,687 / 269,160 千ドル、"up 36.6%"、出荷 "$343.5 million (up 30.6%)"、粗利率 GAAP 41.5% / 42.0%、non-GAAP 41.6% / 42.1% | 確認 | [A-8K1105] 2026-11-05 |
| AC1 | GAAP営業利益 $55.5M、non-GAAP $66.2M、ACM帰属純利益 GAAP $1.5M(前年 $35.9M)・non-GAAP $40.5M、EPS $0.02 / $0.55、希薄化後 73,629,630株、未実現損失 $(39.1)M | 55,527 / 66,229 / 1,544(前年 35,889)/ 40,496(前年 28,381)千ドル、$0.02 / $0.55、73,629,630株、"Unrealized (loss) gain on short-term investments (39,133)"。基本の加重平均は 69,713,048株 | 確認 | 同上 |
| AC1 | 通期2026 ガイダンスを $1.125–1.175B → $1.24–1.28B(+38〜42%)。2027年見通しは未提示 | "raising its revenue guidance range for fiscal year 2026 to $1.24 billion to $1.28 billion"、"would represent 38% to 42% growth"。2027年への言及なし | 確認 | 同上 |
| AC1 | 株数 Class A 65,019,350 + Class B 4,991,808 = 70,011,158(2026-11-02)、時価総額 $3.36B / $2.91B、TTM売上 約$1.14B の 2.95倍 / 2.56倍 | 表紙 "65,019,350 shares outstanding as of November 2, 2026"、"4,991,808"。TTM売上は 901,309 − 656,879 + 891,869 = 1,136,299 千ドル(メモの「約$1,138M」と0.15%差)。倍率は 2.95 / 2.56 で一致 | 確認 | [A-10Q] 2026-11-06、[A-8K1105]、[A-10K] |
| AC1 | ACM上海の持分 73.2%(06-30)→ 72.8%(09-30)、2025年末 74.6%、2026-02-06 に約480万株を RMB160.00 で売却 | "decreased from 73.2% as of June 30, 2026 to 72.8% as of September 30, 2026"、"As of December 31, 2025, ACM Research held 74.6%"、"On February 6, 2026, ACM completed the sale of approximately 4.8 million shares of ACM Shanghai at a price of RMB160.00 per share ... approximately $110.2 million in gross proceeds and approximately $86.0 million net of taxes" | 確認 | [A-10Q]、[A-10K] |
| AC1 | 非支配持分 $572.3M(2025年末 $466.1M)、Q3 純利益 $6.3M のうち非支配 $4.8M | 572,257 / 466,146 千ドル、6,323 / 4,779 / 1,544 千ドル | 確認 | [A-10Q] |
| AC1 | "substantially all revenue was derived from customers in mainland China"、正確な比率は未確認 | 10-Q に同文。10-K の MD&A 地域別表: Mainland China 897,978 / Other Regions 3,331 / 合計 901,309(2025年)、775,752 / 6,366 / 782,118(2024年)、540,969 / 16,754 / 557,723(2023年)=中国本土 99.6% / 99.2% / 97.0% | 確認(未確認事項を解消) | [A-10Q]、[A-10K] 2026-03-02 |
| AC1 | Q3 の上位顧客は「2社で 37.3%(前年同期 38.9%)」と読める(合計か個別か要再確認) | "two customers accounted for 37.3% and 38.9% of revenue, respectively"(Q3 2026 / Q3 2025)。9か月は "two customers accounted for 28.0%"(2026年)と "three customers accounted for 46.3%"(2025年)。売掛金は "five customers accounted for 60.8%"(2026-09-30)、"four customers accounted for 62.2%"(2025-12-31)。10-K の "A total of four customers accounted for 52.2%" と同じ書き方で、合計値とみてよい | 確認(合計値。確度 中〜高) | [A-10Q] |
| AC1 | 10-K: 2025年「4社で 52.2%」、2024年「4社で 52.2%」、2023年「3社で 45.5%」 | "A total of four customers accounted for 52.2% of our revenue in 2025"、"four customers accounted for 52.2% of our revenue in 2024"、"three customers accounted for 45.5% of our revenue in 2023"。社名の記載は読めた範囲にない | 確認 | [A-10K] |
| AC1 | Entity List: 2024-12-02 発効、140社に ACM Shanghai と ACM Korea | "Among the 140 companies added to the BIS Entity List were two subsidiaries of ACM Research, ACM Shanghai ..."(ACM Korea は同じ文で ACM上海の子会社として記載)、"prohibit any party worldwide from furnishing hardware, software, or technologies ... to ACM Shanghai or ACM Korea without obtaining authorization"。顧客については四半期業績の変動要因として "including the addition of our customers to the Entity List" とあるが、現在どの顧客が掲載されているかの記載は読めた範囲にない | 確認 | [A-10K] |
| AC1 | 配当・資金移動の制約(10%積立、"significantly restricted") | "require annual appropriations of 10% of net after-tax profits to be set aside"、"we may be significantly restricted in our ability to transfer a portion of ACM Shanghai's net assets" | 確認 | [A-10K] |
| AC1 | ACM上海の 11/16 説明会記録(受注残 RMB 17.073B・+88.20%、新規受注 +147%、2027年見通しは2027年1月、粗利率目標 42–48%、納期 7〜8か月、臨港2棟で 約RMB 20B、シェア目標 60%) | すべて原文どおり。"order backlog totaled RMB 17.073 billion as of September 29, 2026, up 88.20%"、"we plan to voluntarily disclose our 2027 revenue outlook in January 2027"、第2棟は "began in the fourth quarter of 2026" | 確認 | [A-8K1124] 2026-11-24 |
| AC1 | 11/24 の 8-K 以外に新規 8-K なし | 2026-10-01 以降は 8-K 10-28(Item 2.02)、8-K 11-03(Item 5.02)、8-K 11-05、10-Q 11-06、8-K 11-24 の5件。11/14 以降は 11-24 のみ。11-03 の 8-K は COO(Yue Ma、2026-10-01 就任)の報酬開示。10-28 の 8-K は未読 | 確認 | [A-LIST]、[A-8K1103] |
| AC1 | H株上場計画(発行済の最大7%+オーバーアロット) | 8-K 本文で確認できたのは "ACM Shanghai is proposing to issue overseas listed shares and apply for listing on The Stock Exchange of Hong Kong Limited" と公表日(2026-04-17)まで。規模は添付の上海取引所公告にあり未読 | 検証不能(規模の部分) | [A-8K0417] 2026-04-17 |
| AE1 | FY2027 Q1(2026-09-25 終了)売上 $33.0M、前年 $11.0M 比 +200% | "Record revenue was $33.0 million, up 200% from $11.0 million in the first quarter of fiscal 2026 and 75% sequentially."。10-Q の表は 33,007 / 10,969 千ドル(前年同期は 2025-08-29 終了、純損失 (2,084)千ドル・EPS $(0.07)) | 確認 | [E-8K1102] 2026-11-02、[E-10Q] 2026-11-06 |
| AE1 | 受注 $46.7M、受注残 $100.9M、実効受注残 $109.3M(11/1)、GAAP純利益 $7.2M($0.21)、non-GAAP $9.4M($0.28) | "Bookings were $46.7 million ... book-to-bill ratio of approximately 1.4"、"Backlog was $100.9 million as of September 25, 2026"、"$109.3 million as of November 1, 2026"、$7.2M / $0.21、$9.4M / $0.28 | 確認 | [E-8K1102] |
| AE1 | FY2027 ガイダンス $150M(従来 $130–150M)、non-GAAP純利益 20%以上、"fiscal 2027 ending June 25, 2027" | "Revenue of $150 million, compared with its previous guidance range of $130 million to $150 million."、"Non-GAAP net income of at least 20% of revenue."、"fiscal 2027 ending June 25, 2027" | 確認 | 同上 |
| AE1 | 会計年度変更(5月末 → 6月末、FY2027 は 2026-06-27〜2027-06-25、移行期間 2026-05-30〜06-26、売上 $638千・純損失 $(2,743)千、取締役会承認 2026-04-02) | "to the 52- or 53-week period ending on the Friday in June nearest June 30"、"began on June 27, 2026 and will end on June 25, 2027"、"one-month transition period beginning on May 30, 2026, and ending on June 26, 2026"。10-K: "On April 2, 2026, the Company's board of directors approved a change in our fiscal year-end" | 確認 | [E-10Q]、[E-10K] 2026-07-27 |
| AE1 | 発行済 32,794,791株(2026-11-02)、加重平均 基本 32,619千・希薄化後 33,520千、時価総額 $1.87B / $1.69B、$150M 対比 12.46倍 / 11.24倍 | "32,794,791 shares ... outstanding as of November 2, 2026"、32,619 / 33,520。再計算は一致。株主資本等変動計算書の株数は 32,491千(06-26)→ 32,663千(09-25) | 確認 | [E-10Q] |
| AE1 | 顧客集中(Q1): Customer A 47.5%、B 25.1%(売掛金 44.3% / 22.7%)。製品別・地域別 | 原文どおり。システム 17,316 / コンタクタ 13,489 / サービス 2,202、アジア 22,174 / 米国 8,802 / 欧州・中東 2,031(千ドル) | 確認 | [E-10Q] |
| AE1 | 現金等 $105.1M、借入なし | "Cash, cash equivalents and restricted cash totaled $105.1 million as of September 25, 2026"(現金及び現金同等物のみは 104,902千ドル、制限付き現金 約150千ドル)。借入なし、オペレーティングリース負債 9,804千ドル | 確認($105.1M は制限付き現金込み) | [E-8K1102]、[E-10Q] |
| AE1 | FY2026: 売上 $50.0M(FY2025 $59.0M)、純損失 $(7.1)M、受注残 $80.6M(前年 $15.2M)、10%超顧客 26.3 / 14.2 / 10.9%、上位5社 約70%(FY2025 は 38.6 / 15.1%、約77%)、期末株数 29,877千 → 32,480千 | 50,001 / 58,968 千ドル、純損失 (7,126)千ドル(FY2025 は (3,910)千ドル)、"backlog was $80.6 million compared with $15.2 million at May 30, 2025"、Customer A 26.3% / B 14.2% / C 10.9%、FY2025 D 38.6% / C 15.1%、"approximately 70%, 77%, and 93%"、32,480 / 29,877 千株。表紙の株数は 32,620,450(2026-07-20) | 確認 | [E-10K] |
| AE1 | ATM による純収入 $97.4M(1,942千株) | MD&A "net proceeds of $97.4 million from the issuance of common stock under the Company's ATM offering program"。変動計算書は "Issuance of common stock in public offerings, net of issuance costs" 1,942千株・97,099千ドル、CF計算書は 97,395千ドル。FY2025 に公募なし | 確認 | [E-10K] |
| AE1 | 2026-04-08 の 424B5: 最大 $60,000,000、代理人 William Blair・Craig-Hallum、2026-02-27 時点 30,953,752株。消化額・残枠は不明 | "aggregate offering price of up to $60,000,000"、"dated April 8, 2026"、"30,953,752 shares ... as of February 27, 2026"、2026-04-06 終値 $52.16。FY2026 の ATM 純収入 $97.4M は $60M 枠を超えるので、同年度に別の枠も使われたはずだが、枠ごとの内訳と残枠は読めた範囲にない。Q1 FY2027 は ATM の記載なし(株式発行収入は従業員制度の 337千ドルのみ、Item 2 は "None")。S-3ASR は 2026-07-27 提出 | 確認(残枠は不明のまま) | [E-424B5] 2026-04-08、[E-10Q]、[E-LIST] |
| AE1 | 説明会: Sonoma 月12台超、8月に $22M 追加受注、台湾 OSAT 向け FOX-XP、"the only ones doing it"、Q2 粗利率は低下見込み、Cohu・Chroma・AEM・Teradyne | "more than a dozen systems per month"、"In August, we announced a $22 million follow on order"、"Installation is planned for early calendar 2027"、"we are really the only ones doing it right now"、Q1 non-GAAP粗利率 48.5%(前年 37.5%)、"Q2 would probably be lower"、"companies like Cohu, Chroma, AEM, Teradyne"。説明会は 2026-11-02、自動書き起こし | 確認(二次のみ) | [E-CALL] |
| AE1 | 12/1 OpenLight Photonics から FOX-XP 量産セルの初受注(最大9枚、設置 2027年Q2、金額非開示) | 見出し "Aehr Test Systems Receives First FOX-XP Production Wafer-Level Burn-In Order from OpenLight Photonics"、"December 1, 2026"、"up to nine wafers simultaneously"、設置は 2027年暦年第2四半期 | 確認(二次のみ: 会社リリースの転載) | [E-PR1201] 2026-12-01 |
| AE1 | 11/10 以降の SEC 提出は 13G のみ | 最新は SCHEDULE 13G(2026-11-10)。その前は 10-Q・13G/A(11-06)、8-K(11-02)、8-K(10-29、Item 5.02: 元 Meta の Narsing Vijayrao を独立取締役に選任、10-28 付)、8-K(10-20、Item 5.07) | 確認 | [E-LIST]、[E-8K1029] |
| SO1 | Q3 2026 売上 $24.3M(+25%、恒常為替 +26%)、NDR 118%(前年 108%)、純損失 $20.3M(+1%)、調整後EBITDA損失 $6.1M(31%改善) | "up 25% year-over-year on a reported basis"、恒常為替 $24.4M・+26%、"118% in Q3 2026, up from 108% in Q3 2025"、"Net loss was $20.3 million, up 1%"、"$6.1 million, improving 31%"。財務諸表: 売上 24,267 / 19,462、純損失 (20,272) / (20,021) 千ドル | 確認 | [S-993]、[S-991] 2026-11-03 |
| SO1 | 通期売上は $94–96M の上限、調整後EBITDA損失 $29–32M(2025年 $41.5M)、2027年下期に調整後EBITDA黒字化 | "at the upper end of its previously issued guidance range of $94 million to $96 million"、"between $29 million and $32 million, compared to $41.5 million in FY 2025"、"crossing over to positive adjusted EBITDA in the second half of 2027" | 確認 | [S-993] |
| SO1 | 1株損失 Q3 $(0.24)、9か月 $(0.81)、借入金 $48.1M、リース $12.9M、累積損失 $(581.2)M、資本 $68.4M、現金 $93.7M | 原文どおり。加重平均株数は Q3 85,511,332株(前年 67,787,913株)、9か月 76,881,825株(前年 67,318,045株) | 確認 | [S-993]、[S-991] |
| SO1 | 発行済 85,658,321株(2026-09-30)、時価総額 $703M / $553M | 財務諸表: 発行 89,321,220株、流通 85,658,321株、自己株式 3,662,899株(2025-12-31 は流通 68,486,338株、自己株式 20,834,882株)。13D/A も "85,658,321 Ordinary Shares outstanding (excluding treasury shares), as of September 30, 2026" | 確認 | [S-991]、[S-13D] |
| SO1 | 2026年6月公募 12,104,900株 × $4.75(純収入 $53.1M)、ATM 9か月 3,098,200株(純収入 $15.7M)、「1,520万株超を新規発行」 | "public offering of 12,104,900 ordinary shares, at a price of $4.75 per share"(うち 1,578,900株は追加割当)、"$53.1 million"、"sold 3,098,200 ordinary shares for total net proceeds of $15.7 million"(ATM 枠は $50.0M、2025年8月設定)。発行株式総数は 89,321,220株のまま変わらず、自己株式の交付で流通株数が 17,171,983株(+25.1%)増えた | 修正が必要(「新規発行」ではなく自己株式の交付。増加数は 1,717万株) | [S-992]、[S-991] |
| SO1 | Perceptive ローン: 残高 $50.0M、2026-01-23 の改定で枠 $75.0M(未使用 $25M)、Term SOFR(下限4%)+6.25%、満期 2029年5月、最低現金 $3.0M、ワラント 400,000株($4.9992)+75,000株($5.1829) | 原文どおり。追加枠は $12.5M × 2 トランシェ(2本目は直近12か月売上 $85.0M 超が条件で、2026-06-30 時点で達成)。"$25 million available to borrow"。3・4本目の引き出し時に各 100,000株のワラントが追加で行使可能になる | 確認 | [S-992] |
| SO1 | 9か月の営業CF −$32.3M、純損失 $61.95M、株式報酬 $12.4M、Guardant 訴訟は 2026-10-01 に一部取り下げ | "Net cash used in operating activities was $32.3 million"、(61,950)千ドル、12,361千ドル、"on October 1, 2026, Guardant filed a Notice of Discontinuance"(EP 3766986 と GB 2616725 の侵害主張)。英国訴訟は係属中 | 確認 | [S-992]、[S-991] |
| SO1 | aMoon 系が 2026-11-10 に 192,541株を $7.70 で売却、aMoon Growth 5,318,023株(6.2%) | "On November 10, 2026, aMoon Edge sold an aggregate of 192,541 Ordinary Shares in a private block sale"、"$7.70 per share"、5,318,023株・6.2%、署名 2026-11-12 | 確認 | [S-13D] |
| SO1 | 11/12 以降の新規提出なし | 2026-10-01 以降は 6-K(11-03)と 13D/A(11-12)の2件のみ | 確認 | [S-LIST] |
| X1 | 株数・時価総額・EV・倍率の表 | 株数は上記のとおり一次資料で確認。倍率は第3節で再計算し、すべて1%以内で一致。ACMR の純現金 $971M はデータサイトの定義(短期投資込みの現金 $1.32B − リース込みの負債 $350.71M)で、提出書類の「現金+制限付き現金+短期定期預金 $1,276.7M − 借入 $343.1M = $933.6M」とは約4%違う | 確認(ACMR 純現金は定義を明記すること) | [SA]、[A-8K1105] |
| X1 | コンセンサス(ACMR 2026年 EPS $2.17・2027年 $2.94・売上 $1.59B、AEHR FY2027 $150.45M・$1.00、FY2028 $202.5M・$1.68、SOPH 2026年 $95.57M・−$0.88、2027年 $118.78M・−$0.55)、TTM値、空売り比率、ベータ | すべてデータサイトの表示と一致(2026-12-06 取得)。CAMT TTM売上 544.32 / EPS $2.65、ACMR 1.14B / $1.62、AEHR 50.00M(FY2026 のまま)、SOPH 90.97M / −$1.09 | 確認(二次のみ) | [SA] |
| X2 | 各社の強気・弱気の論拠 | 一次資料に基づく項目は上記のとおり確認。修正点: (a) CAMT「粗利率 Q3 51.1%」は non-GAAP(GAAP は 50.0%)、(b) SOPH「北米 +45%」はプレスリリースの数字で、財務諸表の地域別表では NORAM +38.4%(4,448 / 3,213 千ドル)、米国 +41.0%(3,692 / 2,618)、(c) ACMR の株数 +6.5% の主因は 2026-05-15 の約290万株の売出し($52.00、純収入 約$148.4M)で、メモに記載がない、(d) CAMT「TTM FCF $127.5M」は FY2025 通期の値(データサイトの TTM 表示は $127.07M) | 修正が必要 | [C-6K1104]、[S-991]、[S-993]、[A-10Q]、[SA] |
| X3 | 期間中の出来事と株価変動 | 各社の EDGAR 一覧で、11/14 以降の会社提出は ACMR の 8-K(11-24)と CAMT の 13D/A(11-25)だけと確認。騰落率は price_data.md と一致。SOPH の 11/16・11/19 の下落理由は追加の検索2回でも見つからなかった | 確認(SOPH の理由は確認不能のまま) | 各 LIST、price_data.md |

## 2. 必要な訂正(根拠つき)

1. **CA2 / X3: Goldman の格下げ理由から「Onto 対比の割高感」を削る(確度 高)**
   - メモ: 「Onto Innovation(Buy)対比の割高感と中国への "outsized exposure" を挙げたと報道」。
   - 出典: メモが引用した TipRanks/The Fly の記事(2026-12-03)を開くと、理由は中国への "outsized exposure" と「他銘柄のほうがリスク・リターンが良い」ことだけで、Onto や割高感への言及はない。ドイツ語の記事(goldesel.de、2026-12-03)も「überdurchschnittliches Engagement in China」のみ。
   - 訂正文: 「Goldman Sachs(James Schneider)は 2026-12-03、2027年見通しに伴う半導体セクターの格付け見直しの中で Camtek を Neutral から Sell に下げ、目標株価を $125 から $105 にした。理由は中国への大きなエクスポージャーで、セクター内に他により良い投資機会があるとした(二次報道)」。
2. **CA2: 2030年債のクロージング日(確度 中、未解決)**
   - メモ: 「2025-09-11 クローズ」。20-F は "On September 11, 2025, we closed" と書くが、条件決定リリース(2025-09-12 付)は 9/11 終値に対する30%プレミアムで条件を決め、"expected to close on September 16, 2025" としている。
   - 訂正文: 「2025年9月発行(条件決定 2025-09-11、リリース上のクロージング予定 2025-09-16。20-F は 2025-09-11 クローズと記載)、満期 2030-09-15」。
3. **SO1: 「2026年に 1,520万株超を新規発行」の言い方(確度 高)**
   - 財務諸表では発行株式総数は 89,321,220株のまま。自己株式が 20,834,882株 → 3,662,899株に減り、流通株数が 68,486,338株 → 85,658,321株(+17,171,983株、+25.1%)に増えた。うち公募 12,104,900株と ATM 3,098,200株で 15,203,100株、残り 1,968,883株は株式報酬等とみられる(内訳は未確認)。
   - 訂正文: 「2026年1〜9月に流通株数が約1,717万株(+25.1%)増加(公募 1,210万株、ATM 310万株、ほかは株式報酬等。自己株式からの交付)」。
4. **X2: SOPH「北米売上 +45%」(確度 中、未解決)**
   - プレスリリース(Ex.99.3)は NORAM +45%、APAC +33%、米国 +41% と書く。財務諸表(Ex.99.1、Note 5)の地域別売上では NORAM 4,448 / 3,213 千ドル=+38.4%、APAC 1,769 / 1,367=+29.4%、米国 3,692 / 2,618=+41.0%。米国は一致するが NORAM と APAC は一致しない。差の理由は不明(表は2回読んで同じ数字。合計は 24,267 / 19,462 で一致)。
   - 訂正文: 「米国売上 +41%(プレスリリースと財務諸表で一致)。NORAM 全体はプレスリリースで +45%、財務諸表の地域別表では +38.4%」。
5. **X2: ACMR の株数増加の理由を補う(確度 高)**
   - 10-Q Note 1: "On May 15, 2026, ACM completed the sale of approximately 2.9 million of its shares to certain investors at a price of $52.00 per share, generating approximately $148.4 million of proceeds, net of issuance costs."。株数 65,727,594(2026-02-25)→ 70,011,158(2026-11-02)の +6.5% のうち約290万株がこれにあたる。
6. **X1: ACMR の純現金の定義(確度 高)**
   - データサイトの $971.43M は現金 $1.32B(短期投資を含むとみられる)− 負債 $350.71M。決算リリースの数字では、現金 884,934 + 制限付き現金 21,512 + 短期定期預金 370,296 = 1,276.7M("$1.28 billion")、借入は 130,746 + 64,121 + 148,276 = 343.1M、純現金 $933.6M(短期投資 66,910 を足すと $1,000.5M)。EV は 12/04 で $1.94B(データサイト定義)〜 $1.98B(提出書類の定義)。
7. **X2: 表記の明確化(確度 高)**
   - CAMT の「粗利率 Q3 51.1%」は non-GAAP。GAAP は 50.0%(6-K)。「前年 51.5%」は本検証では未確認。
   - CAMT の「TTM フリーキャッシュフロー $127.5M」はデータサイトの FY2025 通期値(127.48)。同サイトの統計ページの TTM 表示は $127.07M。
   - AEHR の「現金等 $105.1M」は制限付き現金込み。現金及び現金同等物のみは $104.9M。

判定表の「判定」は8行とも変更不要。

## 3. 派生数値の再計算(Python、price_data.md の終値を使用)

| 項目 | メモ | 再計算 | 差 |
|---|---|---|---|
| CAMT 時価総額 11/13、12/04 | $4,753M、$4,636M | 46,725,239 × 101.73 = $4,753.4M、× 99.21 = $4,635.6M | 一致 |
| CAMT 主張 $4.6B との差 | 約3% | +3.33% | 一致 |
| CAMT $800M 対比 | 5.94倍、5.79倍 | 5.94、5.79 | 一致 |
| CAMT 希薄化後(51,498千株) | $5,239M、$5,109M | $5,238.9M、$5,109.1M | 一致 |
| CAMT TTM売上 | $544.3M | 496,072 − 367,948 + 416,196 = 544,320 千ドル | 一致 |
| CAMT TTM GAAP 純利益・EPS | $2.65(データサイト) | 純利益 50,722 − 14,825 + 97,785 = 133,682 千ドル、EPS 1.04 − 0.32 + 1.94 = $2.66 | 0.4% |
| CAMT 純現金、EV、EV/TTM売上、EV/$800M | 約$388M、$4,365M → $4,248M、8.0 → 7.8、5.5 → 5.3 | 877.1 − 489.184 = $387.9M、$4,365.4M → $4,247.7M、8.02 → 7.80、5.46 → 5.31 | 一致 |
| CAMT PER(GAAP TTM $2.65、2026年 $3.61、2027年 $5.13) | 38.4 → 37.4、28.2 → 27.5、19.8 → 19.3 | 38.39 → 37.44、28.18 → 27.48、19.83 → 19.34 | 一致 |
| CAMT 転換社債の潜在株 | 約4.57M株、約9.8%、転換価格 約$109.34 | 4,572,750株、9.79%、$109.34 | 一致 |
| CAMT 株数 9か月の伸び、中国比率、アジア太平洋比率 | +2.0%、49%、約91% | +1.96%、49.2%、90.7% | 一致 |
| CAMT 2026年成長率、2027年成長率 | (会社: +35%前後) | 595 / 496.07 = +19.9%、800 / 595 = +34.5% | — |
| ACMR 時価総額 | $3,357M、$2,914M | 70,011,158 × 47.95 = $3,357.0M、× 41.62 = $2,913.9M | 一致 |
| ACMR TTM売上、倍率 | 約$1,138M、2.95倍 → 2.56倍 | 901,309 − 656,879 + 891,869 = 1,136,299 千ドル、2.954 → 2.564 | 0.15% |
| ACMR Q3 成長率、ガイダンスの成長率 | +36.6%、+38〜42% | +36.61%、+37.6%〜+42.0% | 一致 |
| ACMR 中国本土比率 | 「ほぼ100%」 | 2025年 99.63%、2024年 99.19%、2023年 97.00% | 新規 |
| ACMR EV(純現金 $971.43M)、非支配持分込み | $2,386M → $1,942M、$2,958M → $2,515M | $2,385.6M → $1,942.4M、$2,957.9M → $2,514.7M | 一致 |
| ACMR EV(純現金 $933.6M の場合) | — | $2,423.4M → $1,980.3M、EV/TTM売上 2.13 → 1.74 | 定義差 約2% |
| ACMR PER($1.62、$2.17、$2.94) | 29.6 → 25.7、22.1 → 19.2、16.3 → 14.2 | 29.60 → 25.69、22.10 → 19.18、16.31 → 14.16 | 一致 |
| ACMR 株数の伸び(02-25 → 11-02) | +6.5% | 65,727,594 → 70,011,158 = +6.52% | 一致 |
| ACM上海の持分価値との比 | 約$13.6B、約21% | 126.79 × 0.728 = CNY 92.30B、÷ 6.77 = $13.63B、21.4% | 一致(為替と ACM上海の時価総額は本検証で未再確認) |
| AEHR 時価総額、$150M 対比 | $1,869M、$1,687M、12.46 → 11.24 | 32,794,791 × 56.98 = $1,868.6M、× 51.43 = $1,686.6M、12.46 → 11.24 | 一致 |
| AEHR 成長率、上位2社、コンタクタ比率 | +200%、72.6%、41% | 33,007 / 10,969 = +200.9%、72.6%、40.9% | 一致 |
| AEHR 直近の売上 | 約$72.6M(約13か月) | 50,001 − 10,969 + 638 + 33,007 = 72,677 千ドル(13か月)、移行月を除く4四半期は 72,039 千ドル | 0.1% |
| AEHR 直近の GAAP 純損益 | — | 13か月: −7,126 + 2,084 − 2,743 + 7,181 = −604 千ドル、4四半期: +2,139 千ドル | 新規 |
| AEHR EV、EV/売上 | $1,764M → $1,582M、24.3 → 21.8、11.8 → 10.5、8.7 → 7.8 | $1,763.6M → $1,581.6M、24.27 → 21.76、11.76 → 10.54、8.71 → 7.81 | 一致 |
| AEHR 株数の伸び、ATM 平均単価 | +8.7%、+9.8%、約$50 | +8.71%、+9.77%、97,395 / 1,942 = $50.15(純額ベース) | 一致 |
| SOPH 時価総額 | $703M、$553M | 85,658,321 × 8.21 = $703.3M、× 6.45 = $552.5M | 一致 |
| SOPH 成長率(Q3、9か月)、TTM売上 | +25%、$91.0M | 24,267 / 19,462 = +24.7%、+24.7%、77.27 − 55.564 + 69.265 = $90.97M | 一致 |
| SOPH 加重平均株数の伸び | 約+26% | 85,511,332 / 67,787,913 = +26.1% | 一致 |
| SOPH 流通株数の伸び(2025年末 → 2026-09-30) | 「1,520万株超」 | +17,171,983株、+25.07%(公募+ATM は 15,203,100株) | 訂正3 |
| SOPH 純現金、EV、EV/売上 | $671M → $520M、7.4 → 5.7、7.0 → 5.4、5.7 → 4.4 | 93.652 − 48.1 − 12.9 = $32.65M、$670.6M → $519.8M、7.37 → 5.71、6.99 → 5.42、5.65 → 4.38 | 一致 |
| 騰落率(11/13 → 12/04) | −2.5%、−13.2%、−9.7%、−21.4% | −2.48%、−13.20%、−9.74%、−21.44% | 一致 |

1%を超える食い違いはなかった。

## 4. 解消できた未確認事項

1. **ACMR の中国本土比率**: 10-K の地域別表で 2025年 $897,978千 / $901,309千 = 99.6%(2024年 99.2%、2023年 97.0%)。
2. **ACMR の顧客集中の読み方**: Q3 2026 は「2社合計で 37.3%」(前年同期 38.9%)、9か月は2社で 28.0%(前年は3社で 46.3%)、売掛金は5社で 60.8%。通期は 2025年・2024年とも4社で 52.2%、2023年は3社で 45.5%。社名は非開示のまま。
3. **ACMR Class B の議決権**: "Class B common stock has twenty votes per share and Class A common stock has one vote per share"(10-K)。
4. **ACMR の持分と Entity List**: 74.6%(2025-12-31)→ 73.2%(2026-06-30)→ 72.8%(2026-09-30)。ACM Shanghai と ACM Korea の掲載(2024-12-02 発効)を原文で確認。
5. **ACMR の 2026年の資本取引**: 2026-02-06 に ACM上海株 約480万株を RMB160.00 で売却(総額 約$110.2M、税引後 約$86.0M)。2026-05-15 に ACMR 自社株 約290万株を $52.00 で売出し(純収入 約$148.4M)。
6. **Camtek の転換社債の条件**: 元本 $500M($425M+追加 $75M)、利率 0.00%、満期 2030-09-15、転換レート 9.1455株 / $1,000、転換価格 約$109.34、プレミアム 約30.0% を条件決定リリースの原文で確認(第1次メモでは検索スニペットのみ)。2026年債の残高は $63,000(=6万3千ドル)で、ほぼ消滅。
7. **Camtek の 2027年見通しの文言**: 10-14 は "over $800 million ... more than 35%"、11-04 は "to exceed $800 million ... approximately 35%"。
8. **Aehr の会計年度変更**: 10-Q と 10-K の原文で確認(取締役会承認 2026-04-02)。前年同期の純損失 (2,084)千ドルも確認。
9. **SOPH の株数**: 2025年末の流通株数 68,486,338株、2026-09-30 は 85,658,321株、発行株式総数 89,321,220株。加重平均株数も財務諸表で確認。地域別売上の金額も取得(EMEA 16,775、NORAM 4,448、LATAM 1,275、APAC 1,769 千ドル)。
10. **過去の株数推移(二次)**: データサイトの貸借対照表ページから年末株数を取得(ファクトシート第3節)。

## 5. なお不明な点

- **SOPH の 11/16(−9.4%)・11/19(−10.6%)の下落理由**: 確認不能。試したこと = 検索2回(日付指定)、EDGAR 一覧(11/12 以降の提出なし)。見つかったのは自動生成の値動き記事だけ。決算当日(11/3)の EPS 未達を伝える二次情報では市場予想が −$0.13、−$0.19、−$0.20 とまちまちで、どれも一次確認できない。
- **Aehr の ATM の枠ごとの消化額と残枠**: 10-K の資本の注記は読めた範囲に入らなかった。分かっているのは FY2026 の純収入 $97.4M・1,942千株と、2026-04-08 の $60M 枠の存在まで。
- **Camtek 20-F の競合記載・従業員総数**: 読めた範囲(約85,000〜250,000字)に "Competition" の見出しと総数の文がない。0〜85,000字と 250,000字以降は目的の質問では未読。第三者による市場シェアも未確認。
- **ACM上海の H株計画の規模**(「最大7%+オーバーアロット」): 8-K 本文には提案の事実しかなく、添付の公告は未読。11月以降の進展も未確認。
- **ACMR の 2026-10-28 付 8-K(Item 2.02)**: 未読(主張の基準日より前)。
- **ACMR 10-Q の後半**(リスク要因、配当の RMB 276.7M ≒ $40.9M の記載): 取得できたテキストが Note 11 で切れており未確認。
- **本検証で開き直していない二次情報**: ACM上海の時価総額(CNY 126.79B)、Substack の分析、Kalkine の記事(ACMR 12/4 の下落理由)、SOPH の MGI Tech 協業(11/30)と法務責任者の売却、Camtek 説明会の要約(ハイブリッドボンディングの寄与時期、Q3 2025 の粗利率 51.5%)、finimize の競合記載、ACMR の 2024年粗利率 50.1%。これらは第1次メモの記載のまま(二次・スニペット扱い)。
- **Northland の格上げ**: 日付と目標株価はデータサイトの格付け履歴でのみ確認(格付け表記は "Buy")。記事本文は未確認。
- **SOPH の NORAM +45%(リリース)と +38.4%(財務諸表)の差**、**Camtek 2030年債のクロージング日(9/11 か 9/16 か)**: 未解決。
- **2026-11-13 時点のコンセンサスそのもの**: 取得不能。12/06 取得値で代用(第1次メモと同じ)。
