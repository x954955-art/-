# Vertiv / Eaton / Alphabet / Amazon — ChatGPT対話(2026-11-14)の主張の独立検証

最終版(2026-12-06 作成)。主張の基準日は 2026-11-13、追跡期間は 2026-12-04 終値(12/6 は日曜)まで。

- 株価はすべて「Yahoo Finance chart API (retrieved 2026-12-06), see price_data.md」。
- 出典の記号: 【開】= 当方が本文を開いて確認、【検】= 検索結果の要約・見出しのみ、【別メモ】= 同じフォルダの並行調査メモ(market_timeline.md / anthropic_openai.md / ai_chip_design.md)の記載を引用。
- stockanalysis.com のページは 2026-12-06 に取得(表示は 12/4 終値、統計の更新日 12/5、予想の更新日 12/3〜12/4)。11/13 の倍率は 11/13 終値 ÷ 同サイトの EPS で当方が再計算した。前任者が 11/14 に同サイトで見た値(21.74 / 21.99 / 21.45 / 26.97 倍)と一致する。

## 判定サマリー表

| ID | PDFの主張 | 判定(11/13時点) | 確認できた事実 | その後の変化(〜12/6) | 出典URL | 資料日付 | 一次/二次 |
|---|---|---|---|---|---|---|---|
| V1 | Vertiv 2026年7–9月期: 売上 +61% YoY、オーガニック受注成長 100% 超 | 正確 | Q3 2026 net sales $4,313M(+61%、organic +55%、買収寄与 約 6%)。「more than 100% organic orders growth year over year」。adj. 営業利益 $1,087M(利益率 25.2%)、adj. EPS $2.21(+78%)。通期見通し: 売上 $14,450–14,850M、adj. EPS $7.10–7.20、adj. FCF $2,600–2,800M。受注残・book-to-bill は Q3 では非開示(最後の開示は 2025 年末 $15.0B、Q4 2025 約 2.9x) | 見通しの変更なし。11/13 に年間配当を $0.25→$0.40 に増額。11/23 Baird が Neutral に格下げ(目標 $320→$200)。次の決算は 2027 年 2 月 | https://investors.vertiv.com/news/news-details/2026/Vertiv-Reports-Strong-Third-Quarter-2026-with-Net-Sales-Growth-of-61-Organic-Orders-Growth-over-100-and-Diluted-EPS-Growth-of-91-Adjusted-Diluted-EPS-Growth-of-78-Raises-Full-Year-2026-Guidance-Across-All-Key-Metrics/ | 2026-10-28 | 一次【開】 |
| V2 | VRT 11/13 終値 $202.07、予想 PER 21.7x、実績対予想 PER から EPS 成長 約 +74% | 一部誤り(株価と予想 PER は正確。「+74%」は計算は再現できるが、GAAP 実績 EPS と非 GAAP 予想 EPS の比較で、同じ基準の成長率は +38〜48%) | 11/13: 終値 $202.07、GAAP 実績 EPS $5.35 → 実績 PER 37.8x。予想 PER 21.7x は今後 4 四半期の非 GAAP 予想 EPS 約 $9.29 に対応(当方の逆算)。FY2026 予想 $7.19 → 28.1x、FY2027 予想 $9.91 → 20.4x。調整後の実績 EPS は約 $6.26(当方試算)→ 予想成長 +48%。FY2027/FY2026 は +38% | 12/4: 終値 $191.54(−5.2%)、実績 PER 35.8x、予想 PER 20.6x。予想 EPS はほぼ不変 | https://stockanalysis.com/stocks/vrt/statistics/ | 2026-12-05 更新(12/4 終値) | 二次【開】 |
| E1 | ETN 11/13 終値 $352.97、予想 PER 22.0x、EPS 成長 約 +60% | 一部誤り(株価と予想 PER は正確。「+60%」は GAAP 実績 $10.01 と非 GAAP 予想の比較で、同じ基準の成長率は +20〜24%) | 11/13: 終値 $352.97、GAAP 実績 EPS $10.01 → 35.3x。予想 PER 22.0x は今後 4 四半期の非 GAAP 予想 EPS 約 $16.05 に対応。FY2026 予想 $13.77 → 25.6x、FY2027 予想 $16.49 → 21.4x。Q3 2026: 売上 $8,947M(+28%、organic +19%)、GAAP EPS $2.77、adj. EPS $3.68、通期 adj. EPS $13.70–13.80。データセンター受注(12 か月)+101%、同売上 +65%、Electrical 受注残 $20B 超(+46%) | 12/4: 終値 $342.78(−2.9%)、予想 PER 21.4x。11/3 以降 8-K なし。11/23 Baird が目標 $485→$375。2027 年見通しは 2 月 | https://www.sec.gov/Archives/edgar/data/0001551182/000155118226000037/etn09302026exhibit99.htm | 2026-11-03 | 一次【開】(倍率は stockanalysis、二次) |
| G1 | GOOGL 11/13 終値 $295.77、予想 PER 21.5x | 正確(ただし実績 PER 15.5x は投資評価益で低く見える) | 11/13: 終値 $295.77、予想 PER 21.45x(今後 4 四半期の予想 EPS 約 $13.79)、GAAP 実績 EPS $19.12〜19.15 → 15.4〜15.5x。Q3 2026: 売上 $127.6B(+25%)、Cloud $30.7B(+103%)、Cloud 営業利益率 36.2%、Cloud 受注残 $561B、設備投資 $51.4B、FCF −$9.1B、EPS $2.12(株式評価損で −$0.55) | 12/4: 終値 $285.39(−3.5%)、予想 PER 20.8x。11/19 Anthropic 上場(ANT は 12/4 $126.00)。11/24 に C$6B 社債。11/30 に +7.3% | https://abc.xyz/files/doc_financials/2026/q3/2026q3-alphabet-earnings-release.pdf | 2026-10-28 | 一次【開】(倍率は stockanalysis、二次) |
| Z1 | AMZN 11/13 終値 $266.66、予想 PER 27.0x | 正確(ただし実績 PER 21.6x は Anthropic 評価益で低く見える) | 11/13: 終値 $266.66、予想 PER 26.97x(今後 4 四半期の予想 EPS 約 $9.89)、GAAP 実績 EPS $12.37 → 21.6x。Q3 2026: 売上 $201.9B(+12%)、AWS $46.0B(+39.3%)、AWS 営業利益 $17.8B(38.7%)、AWS 受注残 $578B、TTM FCF −$42.4B、2026 年設備投資 約 $220B | 12/4: 終値 $254.52(−4.6%)、予想 PER 25.7x。12/4 に $13B の転換社債を発行。re:Invent で Trainium3SR 等を発表 | https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/default.aspx | 2026-10-29 | 一次【開】(倍率は stockanalysis、二次) |
| X1 | (分析材料)4 銘柄の時価総額・PER・コンセンサス EPS・株式分割・一時要因 | 分析材料 | 11/13 時価総額: VRT $77.8B、ETN $137.1B、GOOGL $3.64T、AMZN $2.88T。2026 年の株式分割は 4 社ともなし。Alphabet は 2026 年 1–9 月に株式評価益 $127.3B(営業利益 $121.0B を上回る)、Amazon は同期間に Anthropic 評価益 $62.8B + 転換益 $4.5B | 12/4 時価総額: VRT $73.8B、ETN $133.2B、GOOGL $3.51T、AMZN $2.75T | https://stockanalysis.com/stocks/googl/forecast/ ほか | 2026-12-03〜12-05 更新 | 二次【開】+一次【開】 |
| X2 | (分析材料)自社チップのコスト効果と還元、設備投資総額、電力・冷却機器の供給余力 | 分析材料 | AWS: 自社チップ利用の顧客は Q3 だけで $2B 超を節約、旧世代 Trainium は上期より高値で販売、Bedrock の大半は Trainium 上。4 社の 2026 年設備投資は合計 約 $720–740B、2027 年は Alphabet「大幅増」、Amazon「相当増」。Eaton は増産 25 件中 18 件完了、価格転嫁は Q3 にコスト増を上回った | — | https://stockanalysis.com/stocks/amzn/transcripts/720308-q3-2026/ ほか | 2026-10-28〜11-03 | 二次(決算説明会の書き起こし)【開】 |
| X3 | (分析材料)11/14〜12/6 の動きと大幅な株価変動の理由 | 分析材料 | 11/4–5 の急落は中間選挙後のデータセンター規制懸念、11/20 は Nvidia をめぐる報道と AI 株全面安、11/23 は Huang 氏復帰による反発で、4 社固有の悪材料ではない | 上記各行のとおり | https://www.trefis.com/stock/vrt/articles/627712/what-is-behind-the-fall-in-vertiv-stock/2026-11-23 ほか | 2026-11-23 | 二次【開】 |

## V1: Vertiv の 2026 年 7–9 月期(売上 +61%、オーガニック受注 +100% 超)

### Takeaway
主張は正確。売上は +61%(オーガニック +55%)、オーガニック受注は前年比 100% 超で、どちらも会社のリリースと決算説明会で確認できた。受注残と book-to-bill は Q3 では開示されていない。

### Cited Findings
- Q3 2026: net sales $4,313M(+61%、うち organic +55%、買収寄与 約 6%)、営業利益 $984M(+90%)、adj. 営業利益 $1,087M(+83%、利益率 25.2%)、希薄化後 EPS $1.95(+91%)、adj. EPS $2.21(+78%)、adj. FCF $652M(+50%)。「Our more than 100% organic orders growth year over year …」 — [Vertiv IR リリース 2026-10-28](https://investors.vertiv.com/news/news-details/2026/Vertiv-Reports-Strong-Third-Quarter-2026-with-Net-Sales-Growth-of-61-Organic-Orders-Growth-over-100-and-Diluted-EPS-Growth-of-91-Adjusted-Diluted-EPS-Growth-of-78-Raises-Full-Year-2026-Guidance-Across-All-Key-Metrics/)【開・一次】
- 通期 2026 見通し(引き上げ): 売上 $14,450–14,850M、organic +37〜39%、adj. 営業利益率 23.5〜24.5%、adj. EPS $7.10–7.20、adj. FCF $2,600–2,800M。Q4 見通し: 売上 $4,313–4,513M、organic +49〜51%、adj. 営業利益率 25.3〜26.3%、adj. EPS $2.22–2.28 — 同上【開・一次】
- 決算説明会(2026-10-28): 「You know we do not disclose orders and we'll continue not to, but it is worth sharing that our Q3 orders were more than 100% up year-on-year organically.」地域別の organic 成長は Americas +66%、APAC +48%、EMEA +19%。EMEA の案件パイプラインは前年比約 2 倍。Q2 から Q3 にずれ込んだ売上は $100–150M。2027 年は「continued significant above-market organic sales growth」、数値見通しは次回決算で提示 — [stockanalysis.com 書き起こし](https://stockanalysis.com/stocks/vrt/transcripts/718594-q3-2026/)【開・二次】
- 受注残の定義と期間: 「We only call backlog what is squarely a purchase order」。受注から納入までは引き続き 12〜18 か月 — 同上【開・二次】
- 最後に開示された受注残: 2025 年末 $15.0B(前年比 +109%)、Q4 2025 の organic 受注 約 +252%、book-to-bill 約 2.9x、Q4 2025 adj. EPS $1.36、通期 2025 adj. EPS $4.20 — [Vertiv 8-K EX-99.1 2026-02-11](https://www.sec.gov/Archives/edgar/data/1674101/000167410126000006/exhibit991vrt02112026.htm)【開・一次】
- UtilityInnovation Group の買収(前払い $1.45B、業績連動で最大 $1.15B 追加)は 10/27 に完了 — [GuruFocus 2026-10-27](https://www.gurufocus.com/news/9144818/vertiv-stocks-gain-38-with-earnout-exposure-behind-its-145-billion-acquisition)【開・二次】、8-K(Item 2.01、10/27 提出)の存在は [SEC EDGAR 一覧](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001674101&type=8-K&dateb=&owner=include&count=10)【開・一次】

### Inferences
- 売上 +61% のうち約 6 ポイントは買収、$100–150M(約 4〜6 ポイント)は Q2 からの期ずれなので、実力ベースの伸びは +50% 前後。Q4 見通しの organic +49〜51% と整合する。
- Q4 売上見通しの中間値 $4,413M は Q3 比でほぼ横ばい。会社は期ずれと保守性で説明している。

### Gaps
- Q3 2026 末の受注残($)と book-to-bill は不明。リリースと説明会に記載がなく、会社は受注額を開示しない方針を明言。10-Q は開いていない。

## V2: VRT の株価 $202.07、予想 PER 21.7x、EPS 成長 +74%

### Takeaway
株価と予想 PER 21.7x は stockanalysis.com の値と一致し正確。「+74%」は実績 PER 37.8x ÷ 予想 PER 21.7x の計算としては再現できるが、分母の実績 EPS が GAAP、予想 EPS が非 GAAP なので、同じ基準で比べた予想成長率は +38〜48% にとどまる。

### Cited Findings
- 12/4 終値 $191.54、PE Ratio 35.81、Forward PE 20.61、EPS(ttm)$5.35、発行済株式 385.06M、時価総額 $73.75B。株式分割の記録なし。データ元は S&P Global Market Intelligence、更新日 2026-12-05 — [stockanalysis.com VRT statistics](https://stockanalysis.com/stocks/vrt/statistics/)【開・二次】
- コンセンサス(アナリスト 31 名、更新日 12/4): FY2026 EPS $7.19(前年 $4.20 から +71.2%)、FY2027 EPS $9.91(+37.8%)、FY2026 売上 $14.72B、FY2027 売上 $19.59B。注記「EPS and Forward PE are based on non-GAAP adjusted numbers」 — [stockanalysis.com VRT forecast](https://stockanalysis.com/stocks/vrt/forecast/)【開・二次】
- 11/13 終値 $202.07、12/4 終値 $191.54 — Yahoo Finance chart API (retrieved 2026-12-06), see price_data.md
- 前任者が 11/14 に同サイトで確認した値: PE 37.78、Forward PE 21.74、EPS(ttm)$5.35、時価総額 $77.81B — 本ファイルの旧版(2026-11-14)
- TIKR(11/23): 2027 年 EPS 予想 $9.91 は 3 か月前の $9.10 から上昇、2028 年は $12.63、株価は予想利益の約 20 倍(5 年平均 27 倍) — [TIKR 2026-11-23](https://www.tikr.com/blog/baird-just-downgraded-vertiv-with-a-200-target-and-its-not-about-earnings)【開・二次】

### Inferences
- 予想 PER の定義(当方の逆算): $191.54 ÷ 20.61 = $9.29、$202.07 ÷ 21.74 = $9.29。FY2026 予想($7.19)でも FY2027 予想($9.91)でもなく、Q4 2026 と 2027 年 1–9 月を合わせた「今後 4 四半期」の非 GAAP 予想 EPS とみられる。サイトの定義ページは見つからなかった(該当 URL は 404)。
- 11/13 時点の倍率(当方計算): GAAP 実績 37.8x、FY2026 予想 28.1x、今後 4 四半期 21.7x、FY2027 予想 20.4x。12/4 は順に 35.8x、26.6x、20.6x、19.3x。
- 調整後の実績 EPS(当方試算): Q4 2025 $1.36 + 2026 年 1–9 月 約 $4.90(通期見通し中間値 $7.15 − Q4 見通し中間値 $2.25)= 約 $6.26。これに対する今後 4 四半期予想 $9.29 は +48%。FY2027/FY2026 は +38%。「+74%」は GAAP 実績 $5.35 を分母にした結果で、約 1.5〜2 倍の過大。
- 11/13 と 12/4 で逆算 EPS が同じ $9.29 なので、この間の予想 PER 低下(21.7x→20.6x)は株価下落だけで説明できる。

### Gaps
- 11/13 時点の FY2026・FY2027 コンセンサスそのもの(12/4 更新値と同一か)は未確認。逆算した今後 4 四半期 EPS が不変なので大きな変化はないとみられる。
- 他のデータ提供元(Nasdaq、Yahoo)の予想 PER との照合はしていない。

## E1: ETN の株価 $352.97、予想 PER 22.0x、EPS 成長 +60%、および Q3 2026 決算

### Takeaway
株価と予想 PER 22.0x は正確。「+60%」は GAAP 実績 EPS $10.01(買収関連費用と無形資産償却で調整後より約 $3 低い)を分母にした数字で、同じ基準の予想成長率は +20〜24%。Q3 決算は売上 +28%、データセンター受注は 12 か月累計で倍増、受注残も過去最高だった。

### Cited Findings
- Q3 2026(2026-11-03 発表): 売上 $8,947M(+28%: organic +19%、買収 +8%、為替 +1%)、セグメント利益率 25.3%(過去最高)、GAAP EPS $2.77(前年 $2.59)、adj. EPS $3.68(前年 $3.07)。差額の内訳は買収・売却関連費用 $0.30、無形資産償却 $0.62、リストラ −$0.01。営業 CF $1.31B、FCF $1.03B — [Eaton 8-K EX-99 2026-11-03](https://www.sec.gov/Archives/edgar/data/0001551182/000155118226000037/etn09302026exhibit99.htm)【開・一次】
- 受注(12 か月移動平均、organic): Electrical Americas +39%、Electrical Global +51%、Aerospace +20%。受注残: Electrical 合計 +46%、Electrical Americas +33%、Electrical Global +121%、Aerospace +33%。12 か月 book-to-bill は Electrical 1.2、Aerospace 1.2 — 同上【開・一次】
- 通期 2026 見通し: organic +13〜15%、セグメント利益率 24.1〜24.5%、GAAP EPS $10.39–10.49、adj. EPS $13.70–13.80。Q4: organic +13〜15%、利益率 25.4〜25.8%、GAAP EPS $3.28–3.38、adj. EPS $4.05–4.15 — 同上【開・一次】
- 買収等: Boyd Thermal(2026-03-12 完了、$9.55B)、Ultra PCS(2026-01-23、$1.53B)、COL Group(2026-09-25 合意、€810M、2027 年 Q1 完了予定)。Mobility 事業は Dana と Reverse Morris Trust で統合、2027 年 1〜4 月に完了予定 — 同上【開・一次】
- 決算説明会: 「data center orders for the 12 months rolling are over 100%, and revenues, up 65%」「Orders were up 101%」。データセンター売上は 9 四半期連続で +35% 超。発表済みデータセンター計画は 366 GW(前回 307 GW、既設 50 GW)。Electrical 受注残は「more than $20 billion, up 46%」。Electrical Americas の book-to-bill 1.3、商談パイプラインは年初来 +55% — [stockanalysis.com 書き起こし 2026-11-03](https://stockanalysis.com/stocks/etn/transcripts/721435-q3-2026/)【開・二次】
- 2027 年: 正式見通しは 2 月。CEO は「think about a growth path which is higher than 11%」、増分利益率は 2026 年の約 23% を上回る見込み、Boyd は 2027 年売上 $2.7B(+50%)、Mobility の寄与は約 $800M のみ — 同上【開・二次】
- 12/4 終値 $342.78、PE Ratio 34.24、Forward PE 21.39、EPS(ttm)$10.01、発行済株式 388.50M、時価総額 $133.17B。最後の株式分割は 2011-03-01(2:1) — [stockanalysis.com ETN statistics](https://stockanalysis.com/stocks/etn/statistics/)【開・二次】
- コンセンサス(29 名、更新日 12/4): FY2026 EPS $13.77(前年 $12.07 から +14.1%)、FY2027 EPS $16.49(+19.8%)、FY2026 売上 $33.64B、FY2027 売上 $37.73B — [stockanalysis.com ETN forecast](https://stockanalysis.com/stocks/etn/forecast/)【開・二次】
- 前任者が 11/14 に確認した値: PE 35.26、Forward PE 21.99、時価総額 $137.13B — 本ファイルの旧版

### Inferences
- 予想 PER の分母(逆算): $352.97 ÷ 21.99 = $16.05、$342.78 ÷ 21.39 = $16.03。今後 4 四半期の非 GAAP 予想 EPS とみられる。
- 11/13 時点の倍率(当方計算): GAAP 実績 35.3x、FY2026 予想 25.6x、今後 4 四半期 22.0x、FY2027 予想 21.4x。12/4 は 34.2x、24.9x、21.4x、20.8x。
- 調整後の実績 EPS は約 $13.0(FY2025 $12.07 と 2026 年見通しからの当方試算。Q4 2025 の四半期値は開封資料で未確認)。今後 4 四半期予想 $16.05 はこれに対し約 +24%、FY2027/FY2026 は +20%。会社自身も 2026 年の adj. EPS 成長を +14% と説明している。「+60%」は 2.5〜3 倍の過大。
- 検索要約にあった「Total backlog +33%」は Electrical Americas の数字で、Electrical 合計は +46%。

### Gaps
- データセンター売上の構成比(約 21% との二次情報あり、[Motley Fool 2026-12-04](https://www.fool.com/investing/2026/12/04/trump-just-threatened-a-tremendous-tax-on-data-centers-built-overseas-2-industrial-stocks-that-win-if-they-all-come-home/)【検】)は一次資料で未確認。
- 全社合計の受注残の金額は開示資料から確認できなかった(Electrical のみ $20B 超)。

## G1: GOOGL の株価 $295.77、予想 PER 21.5x、および Q3 2026 決算・TPU・Anthropic 持分

### Takeaway
株価と予想 PER は正確。ただし実績 PER(15.5x)が予想 PER より低いのは、2026 年 1–9 月に $127.3B の株式評価益(主に SpaceX と非上場株)を計上したためで、本業ベースの実績 PER は 27 倍前後。Cloud は売上 +103%、受注残 $561B と急拡大したが、設備投資で FCF はマイナスに転じた。

### Cited Findings
- Q3 2026(2026-10-28 発表): 売上 $127,577M(+25%)、営業利益 $40,576M(利益率 31.8%)、その他損益 −$8,221M(前年 +$12,759M)、純利益 $26,468M、普通株主帰属 $26,170M、希薄化後 EPS $2.12(前年 $2.87)。株式評価損 $8.7B が EPS を $0.55 押し下げ。1–9 月の EPS は $16.33、その他損益は +$127,478M — [Alphabet Q3 2026 リリース(PDF、q4cdn.com へ転送)](https://abc.xyz/files/doc_financials/2026/q3/2026q3-alphabet-earnings-release.pdf)【開・一次】
- Google Cloud: 売上 $30,709M(前年 $15,157M、+103%)、営業利益 $11,121M(前年 $3,594M)。「TPU systems sales were also a meaningful contributor to revenue growth」 — 同上【開・一次】
- キャッシュフロー: 設備投資 Q3 $51,355M、1–9 月 $131,953M。FCF は Q3 −$9,065M、過去 12 か月 +$19,747M。自社株買いは 2026 年 1–9 月ゼロ(前年同期 $39,810M)。普通株配当 $0.22(12/14 支払、基準日 12/7)。強制転換型優先株(Series A・B)への配当あり — 同上【開・一次】
- 10-Q: 残存履行義務 $567.7B、うち Google Cloud $560.8B。「We expect to recognize just over 55% of the revenue backlog as revenues over the next 24 months」。非上場株(測定代替法)の簿価 $128.2B。上場株には売却制限付きの SpaceX 株 $75.2B を含む。発行済株式(2026-10-21): Class A 5,888M、Class B 827M、Class C 5,579M — [Alphabet 10-Q(2026-09-30 期)](https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000084/goog-20260930.htm)【開・一次、冒頭 10 万字】
- 決算説明会: Cloud 営業利益率 36.2%(前年 23.7%)、受注残 $561B。2026 年設備投資見通し $195–205B は据え置き、「We continue to expect our CapEx to increase significantly in 2027」(詳細は Q4 決算で)。購入契約 $924B、開始前リース等 $152B。現金・有価証券 $265.1B、長期債務 $125.1B。その他損益のマイナスは「primarily … unrealized loss from our investment in SpaceX」 — [stockanalysis.com 書き起こし 2026-10-28](https://stockanalysis.com/stocks/googl/transcripts/712854-q3-2026/)【開・二次】
- TPU の外部供給: 「Nearly 100 customers use TPUs today」。Anthropic(「both directly and via Broadcom」)、Apple、Mirendil、Physical Intelligence、Citadel Securities、Jump Trading、Caltech、Cassava、Cirrascale。Crux AI(Blackstone との合弁)と Oracle 経由の提供を開始。TPU 8t/8i は前世代比で学習性能 最大 2.7 倍、推論の価格性能 80% 改善。Meta とは TorchTPU(PyTorch 対応)で協業。システム販売の売上計上は 2027 年に本格化、供給制約のため Q3 末から外部の計算能力を借りており Q4 は Cloud 利益率に逆風 — 同上【開・二次】
- Meta: 2026 年 2 月に Google Cloud 経由で TPU を借りる複数年・数十億ドル規模の契約と報道(The Information)。12 月初めに Crux AI および Google Cloud と各「数百億ドル」規模の追加契約に近いと Bloomberg が報道、締結は未確認 — [SiliconANGLE 2026-02-26](https://siliconangle.com/2026/02/26/google-meta-reportedly-strike-new-multibillion-dollar-ai-chip-deal/)【検・二次】、[Stocktwits](https://stocktwits.com/news-articles/markets/equity/meta-eyes-massive-google-tpu-capacity-through-crux-ai-and-google-cloud-report/cN5TubMR9qb)【検・二次】
- Anthropic 持分: 上場前 1,654,463,134 株、上場時の同時私募で $10B を公開価格で追加取得、最終目論見書ベースで 13.4%(無議決権の Class N) — anthropic_openai.md【別メモ】(出典は SEC 提出の目論見書)。出資額は 2023 年に転換社債 $2B、2026 年に株式 $10B、追加で最大 $30B の約束(うち $10B が上場時の私募)、保有上限 14.99% — [Motley Fool 2026-11-18](https://www.fool.com/investing/2026/11/18/amazon-and-alphabet-will-own-28-percent-of-anthropic-after-ipo/)【開・二次】
- 四半期別の株式評価損益: Q2 2026 は +$99.0B(EPS +$6.26)、Q3 は −$8.7B(−$0.55) — [24/7 Wall St. 2026-11-30](https://247wallst.com/investing/2026/11/30/anthropics-insider-unlock-puts-amazons-and-alphabets-paper-gains-on-the-line/)【開・二次】。Q1 は +$36.9B(主に非上場株の未実現益) — [Alphabet 10-Q(2026-03-31 期)](https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000048/goog-20260331.htm)【検・一次】
- 上場後の会計処理の見方: 上場前は資金調達など新しい価格が付いたときだけ簿価を改定、上場後は四半期末の株価で評価し損益に計上。公開価格 $83 から 10% の変動で税引前 約 $15B(EPS 約 $0.90)。12/15 に最大約 3.03 億株の内部者保有株が売却可能になる — [TIKR 2026-11-29 更新](https://www.tikr.com/blog/more-than-half-of-alphabets-2026-profit-came-from-markups-anthropics-insider-unlock-is-alphabets-problem)【開・二次】
- 12/4 終値 $285.39、PE Ratio 14.92、Forward PE 20.76、EPS(ttm)$19.12、発行済 12.29B 株、時価総額 $3.51T。最後の分割は 2022-07-18(20:1) — [stockanalysis.com GOOGL statistics](https://stockanalysis.com/stocks/googl/statistics/)【開・二次】
- コンセンサス(50 名、更新日 12/3): FY2026 EPS 平均 $12.87(高値 $19.35、安値 $11.26)、FY2027 EPS $15.41 — [stockanalysis.com GOOGL forecast](https://stockanalysis.com/stocks/googl/forecast/)【開・二次】

### Inferences
- 予想 PER の分母(逆算): $295.77 ÷ 21.45 = $13.79、$285.39 ÷ 20.76 = $13.75。今後 4 四半期の予想 EPS とみられ、評価益を含まない。FY2026 予想 $12.87 → 23.0x、FY2027 予想 $15.41 → 19.2x(11/13)。
- FY2026 コンセンサスは高値 $19.35 と安値 $11.26 の差が大きく、評価益を含む予想と除く予想が混在している可能性が高い。平均 $12.87 は基準が揃っていない。
- 評価益の影響(当方試算): Q2 の「$99.0B で EPS +$6.26」の比率を当てはめると、1–9 月の評価益 $127.3B は EPS 約 $8.0 に相当。1–9 月 EPS $16.33 のうち本業分は約 $8.3、実績 EPS $19.12 の本業分は約 $11 で、11/13 株価では約 27 倍。
- 対話の方法(実績 PER ÷ 予想 PER)を GOOGL に当てはめると 15.44 ÷ 21.45 − 1 = −28% の「減益予想」になる。一時的な評価益がある銘柄ではこの方法は使えない。
- Anthropic 株の含み(当方試算): 約 17.75 億株 × 公開価格 $83 = 約 $147B、12/4 終値 $126.00 なら約 $224B。9/30 の非上場株簿価 $128.2B(全銘柄合計)と比べ、12/31 の ANT 株価が現状水準なら Q4 に数百億ドル規模の評価益が出る計算。逆に $83 を大きく下回れば評価損になる。
- 2026 年設備投資見通しから逆算した Q4 の設備投資は $63–73B。

### Gaps
- Alphabet は Anthropic 持分の簿価を単独で開示していない($128.2B の内訳は不明)。Q4 の評価益の正確な額は算定できない。
- 2027 年設備投資の金額は未公表。「$300B 超」とする記事([aiweekly.co](https://aiweekly.co/alerts/alphabet-posts-1276b-q3-with-google-cloud-up-103-to-307b-as-2027-capex-set-to)【検】)は説明会の発言に裏付けがない。
- Meta との TPU 契約は報道のみで、Alphabet の公式資料では未確認。

## Z1: AMZN の株価 $266.66、予想 PER 27.0x、および Q3 2026 決算・Trainium・Anthropic 持分

### Takeaway
株価と予想 PER は正確。実績 PER(21.6x)が予想 PER より低いのは、2026 年 1–9 月に Anthropic 関連で約 $67B の評価益・転換益を計上したため。AWS は +39.3% と約 5 年ぶりの高成長で受注残は $578B、一方で過去 12 か月の FCF は −$42.4B となった。

### Cited Findings
- Q3 2026(2026-10-29 発表): 売上 $201.9B(+12%)、営業利益 $28.1B(利益率 13.9%、過去最高)、純利益 $20.7B、希薄化後 EPS $1.89(前年 $1.95。前年は Anthropic の税引前評価益 $9.5B を含む)。営業外損益は −$1.2B(前年 +$10.7B) — [Amazon Q3 2026 リリース](https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/default.aspx)【開・一次】
- AWS: 売上 $46.0B(+39%、前年 $33.0B)、営業利益 $17.8B(前年 $11.4B)、利益率 38.7%(前年 34.6%)、年換算売上 $184B — 同上【開・一次】
- キャッシュフロー: 過去 12 か月の営業 CF $168.3B(+29%)、FCF −$42.4B(前年 +$14.8B)。設備取得は Q3 $77.3B(前年 $35.1B)、過去 12 か月 $215.2B。「We continue to expect 2026 cash capital expenditures to be approximately $220 billion」。Q4 見通し: 売上 $240.0–247.0B、営業利益 $28.5–33.5B — 同上【開・一次】
- 10-Q: 1 年超の契約で未認識の約定額は「approximately $578 billion as of September 30, 2026」、加重平均残存期間 6.1 年。発行済株式 10,813,138,306 株(2026-10-21) — [Amazon 10-Q(2026-09-30 期、10/30 提出)](https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm)【開・一次、冒頭 10 万字】
- 10-Q の Anthropic 記載: 2023 年 Q3〜2025 年 Q4 に転換社債 $8.0B(売却可能証券、レベル 3)。2026 年 Q2 に Series G 優先株 $5.0B、融資枠(上限 $20.0B)から Series H 優先株 $5.0B、残り $15.0B。簿価は優先株が 2025 年末 $14.8B → 9/30 $92.5B、転換社債の公正価値が $45.8B → $146.2B(その他包括利益の未実現益 $39.5B → $140.3B)。営業外収益に計上した評価増は 1–9 月で $62.8B、転換に伴う振替益 $4.5B。Q3 単独の評価増は $39M。保有上限 12%(自社判断で放棄可) — 同上【開・一次】
- 10-Q の OpenAI 記載: Series C 優先株に計 $50.0B(Q1 $15.0B、Q2 $13.7B、Q3 $21.3B) — 同上【開・一次】
- 決算説明会: 「Backlog is $578 billion, growing triple digits year-over-year」。現金ベースの設備投資は Q3 $75.9B、2027 年は「expect to spend meaningfully more」。AWS は 2027 年・2028 年とも +40% 超の成長を見込み、2027〜2029 年の大口予約が見えている — [stockanalysis.com 書き起こし 2026-10-29](https://stockanalysis.com/stocks/amzn/transcripts/720308-q3-2026/)【開・二次】
- 自社チップ: チップ事業は前年比 3 桁成長、Graviton と Trainium の売上約定はそれぞれ 20 倍超。Graviton は代替品より価格性能が 30〜40% 高い。「Customers using our custom silicon saved more than $2 billion in Q3 alone」。旧世代 Trainium の短期枠は上期より高値で売れている。Trainium の外販を 2027 年後半に開始。Bedrock の大半は Trainium 上で稼働 — 同上【開・二次】
- Anthropic 持分: Class N 1,920,511,218 株(14.6%)+ 残存転換社債から 1,563,617,444 株。社債を全て転換すると 23.8% — anthropic_openai.md【別メモ】、[Motley Fool 2026-11-18](https://www.fool.com/investing/2026/11/18/amazon-and-alphabet-will-own-28-percent-of-anthropic-after-ipo/)【開・二次】
- 四半期の内訳: Q2 2026 の税引前営業外収益 $53.4B(大半が Anthropic)、GAAP EPS $5.75。Q3 は営業外 −$1.21B、EPS $1.89 — [24/7 Wall St. 2026-11-30](https://247wallst.com/investing/2026/11/30/anthropics-insider-unlock-puts-amazons-and-alphabets-paper-gains-on-the-line/)【開・二次】
- Anthropic 評価関連の税費用 $15.2B(10-Q の記載として紹介)、Anthropic 持分の簿価合計 $238.7B(投資額 $18.0B) — [FourWeekMBA](https://fourweekmba.com/ai-amazon-now-carries-its-18b-anthropic-bet-at-238-7b/)【検・二次】
- 12/4 終値 $254.52、PE Ratio 20.57、Forward PE 25.73、EPS(ttm)$12.37、発行済 10.81B 株、時価総額 $2.75T。最後の分割は 2022-06-06(20:1) — [stockanalysis.com AMZN statistics](https://stockanalysis.com/stocks/amzn/statistics/)【開・二次】
- コンセンサス(57 名、更新日 12/4): FY2026 EPS 平均 $9.60(高値 $14.18、安値 $7.95)、FY2027 EPS $10.93 — [stockanalysis.com AMZN forecast](https://stockanalysis.com/stocks/amzn/forecast/)【開・二次】

### Inferences
- 予想 PER の分母(逆算): $266.66 ÷ 26.97 = $9.89、$254.52 ÷ 25.73 = $9.89。FY2026 予想 $9.60 → 27.8x、FY2027 予想 $10.93 → 24.4x(11/13)。
- 一時要因(当方試算): 1–9 月の Anthropic 関連益 $67.3B から税 $15.2B を引くと約 $52B、1 株あたり約 $4.8。実績 EPS $12.37 の本業分は約 $7.6 で、11/13 株価では約 35 倍。対話の方法を当てはめると 21.55 ÷ 26.97 − 1 = −20% の「減益予想」になる。
- 会計上の違い: 優先株(上場後は Class N 株)の値上がりは損益に、転換社債の値上がりはその他包括利益に入る。したがって上場後の ANT 株価の上昇が純利益に効くのは保有株の分で、社債分は転換するまで純利益に出ない。
- Anthropic の含み(当方試算): 保有株 約 19.2 億株 × $83 = 約 $159B、12/4 終値 $126.00 なら約 $242B。社債の転換分 約 15.6 億株は $83 で約 $130B、$126 で約 $197B。9/30 簿価は優先株 $92.5B、社債 $146.2B。
- 設備取得($77.3B)と説明会の現金設備投資($75.9B)の差は、売却収入やインセンティブの控除によるとみられる。

### Gaps
- 9/30 時点の優先株 1.64 億株と上場後の Class N 約 19.2 億株の関係(株式分割や追加転換の有無)は未確認で、Q4 に計上される評価益の額は算定できない。
- 10-Q の後半(約 4,000 字)は未読。税費用 $15.2B は二次情報。

## X1: 4 銘柄の時価総額・PER・コンセンサス EPS・株式分割・一時要因

### Takeaway
4 銘柄とも対話の株価と予想 PER は stockanalysis.com の「今後 4 四半期・非 GAAP」ベースの値と一致する。2026 年の株式分割はない。実績 EPS は Vertiv・Eaton では GAAP と調整後の差、Alphabet・Amazon では投資評価益で歪んでおり、実績 PER と予想 PER を単純に比べることはできない。

### Cited Findings
| 項目 | VRT | ETN | GOOGL | AMZN |
|---|---|---|---|---|
| 終値 11/13 → 12/4 | $202.07 → $191.54 | $352.97 → $342.78 | $295.77 → $285.39 | $266.66 → $254.52 |
| 発行済株式 | 385.06M | 388.50M | 12,294M(A 5,888M + B 827M + C 5,579M、10/21) | 10,813M(10/21) |
| 時価総額 11/13(当方計算) | $77.8B | $137.1B | 約 $3.64T(全株を GOOGL 株価で換算) | 約 $2.88T |
| 時価総額 12/4 | $73.75B | $133.17B | $3.51T | $2.75T |
| GAAP 実績 EPS(過去 12 か月) | $5.35 | $10.01 | $19.12 | $12.37 |
| 実績 PER 11/13 → 12/4 | 37.8x → 35.8x | 35.3x → 34.2x | 15.5x → 14.9x | 21.6x → 20.6x |
| 予想 PER(今後 4 四半期)11/13 → 12/4 | 21.7x → 20.6x | 22.0x → 21.4x | 21.5x → 20.8x | 27.0x → 25.7x |
| 上記の予想 EPS(逆算) | 約 $9.29 | 約 $16.05 | 約 $13.79 | 約 $9.89 |
| FY2026 予想 EPS / PER(11/13) | $7.19 / 28.1x | $13.77 / 25.6x | $12.87 / 23.0x | $9.60 / 27.8x |
| FY2027 予想 EPS / PER(11/13) | $9.91 / 20.4x | $16.49 / 21.4x | $15.41 / 19.2x | $10.93 / 24.4x |
| 2026 年の株式分割 | なし(分割歴なし) | なし(最後は 2011 年) | なし(最後は 2022 年 7 月) | なし(最後は 2022 年 6 月) |

- 株価 — Yahoo Finance chart API (retrieved 2026-12-06), see price_data.md。分割イベントは同ファイル第 5 節でも記録なし。
- 株式数・実績 EPS・PER・時価総額(12/4)・分割歴 — stockanalysis.com の各 statistics ページ([VRT](https://stockanalysis.com/stocks/vrt/statistics/)、[ETN](https://stockanalysis.com/stocks/etn/statistics/)、[GOOGL](https://stockanalysis.com/stocks/googl/statistics/)、[AMZN](https://stockanalysis.com/stocks/amzn/statistics/))【開・二次】、更新日 2026-12-05
- コンセンサス EPS — 各 forecast ページ([VRT](https://stockanalysis.com/stocks/vrt/forecast/)、[ETN](https://stockanalysis.com/stocks/etn/forecast/)、[GOOGL](https://stockanalysis.com/stocks/googl/forecast/)、[AMZN](https://stockanalysis.com/stocks/amzn/forecast/))【開・二次】、更新日 2026-12-03〜12-04。「EPS and Forward PE are based on non-GAAP adjusted numbers」
- Alphabet・Amazon の株式数 — 各社 10-Q の表紙(V1〜Z1 の節を参照)【開・一次】
- 一時要因: Alphabet の株式評価損益は 2026 年 1–9 月 +$127.3B(Q3 は −$8.7B)、Amazon の Anthropic 関連は 1–9 月に評価増 $62.8B + 振替益 $4.5B — G1・Z1 の節の一次資料
- Eaton の GAAP と調整後の差(Q3 で $0.91/株: 買収関連 $0.30、無形資産償却 $0.62)— E1 の節の一次資料

### Inferences
- 11/13 の予想 PER と時価総額は当方の再計算(11/13 終値 × 12/4 時点の株式数・EPS)。予想 EPS の逆算値は 11/13 と 12/4 でほぼ同じ(VRT $9.29、ETN $16.05→$16.03、GOOGL $13.79→$13.75、AMZN $9.89)で、この間の倍率低下はほぼ株価下落による。
- 本業ベースの実績 PER(当方試算、11/13): VRT 約 32x(調整後 EPS 約 $6.26)、ETN 約 27x(同 約 $13.0)、GOOGL 約 27x(同 約 $11)、AMZN 約 35x(同 約 $7.6)。
- GOOGL と AMZN の FY2026 コンセンサスは高値と安値の幅が極端で(GOOGL $11.26〜$19.35、AMZN $7.95〜$14.18)、評価益の扱いが揃っていないとみられる。

### Gaps
- 「今後 4 四半期」という定義は逆算からの推定で、サイトの定義文は確認できなかった。
- 11/13 時点のコンセンサスの記録は前任者の予想 PER の値のみで、年度別 EPS の当時の値は残っていない。
- GOOGL の時価総額は Class C(GOOG)の株価差を無視した概算。

## X2: 自社チップのコスト効果と還元、設備投資総額、電力・冷却機器の供給余力

### Takeaway
自社チップは「顧客への値下げ」と「クラウド事業者の利益率」の両方に配分されているというのが各社経営陣の説明で、AWS・Google Cloud とも利益率は上昇している。ただし配分比率を示す第三者データは見つからなかった。4 社の 2026 年設備投資は合計約 $720–740B で、2027 年は増額方向。電力・冷却機器は受注残が積み上がり価格転嫁も効いているが、増産設備が 2027〜2029 年に稼働する。

### Cited Findings
自社チップとコスト
- Amazon(CEO、2026-10-29): Bedrock を Trainium 上で動かすのは「it allows us to both keep prices as low as possible for customers, as well as … we like the margins associated with it」。自社チップは「structural cost advantages … helpful to customers as we pass them back to customers and helpful to the overall economics of AWS」。neocloud から借りた設備は長期リースより営業利益率が約 3,500bp 低い — [Amazon Q3 書き起こし](https://stockanalysis.com/stocks/amzn/transcripts/720308-q3-2026/)【開・二次】
- Amazon: 自社チップ利用顧客の節約額は Q3 だけで $2B 超。旧世代 Trainium の短期枠は上期より高値。AWS 営業利益率は 38.7%(前年 34.6%)で、メモリ等の部品高と減価償却増のなかでも AI 事業の利益率は「rapidly improving」。チップを外販するか自社クラウドで使うかは TSMC からの割当の配分問題で、自社利用のほうが 5〜6 年にわたり売上と FCF を生むと説明 — 同上【開・二次】、利益率は [Amazon リリース](https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/default.aspx)【開・一次】
- Google: TPU 8t/8i は前世代比で学習性能 最大 2.7 倍、推論の価格性能 80% 改善。Cloud 営業利益率は 36.2%(前年 23.7%)。CEO は「economies of scale matter」として自社利用と外販の両方で量を増やす方針。供給不足で外部の計算能力を借りるため短期的には利益率に逆風 — [Alphabet Q3 書き起こし](https://stockanalysis.com/stocks/googl/transcripts/712854-q3-2026/)【開・二次】
- 第三者の推計: TPU v6→v7 でトークンあたりコスト約 70% 低下、Trainium は約 30% 低下との分析。別の論考は「チップが安くなっても料金表が自動的に下がるわけではない」と指摘。いずれも推計・論評で、実際の請求額のデータではない — [Yahoo Finance](https://finance.yahoo.com/technology/ai/articles/race-beat-nvidia-does-google-180156590.html)【検・二次】、[tokencost.app](https://tokencost.app/blog/custom-inference-chips-api-prices)【検・二次】
- re:Invent 2026(12/1): Trainium3SR(SRAM チップと組み合わせた推論高速化、限定プレビュー)、Trainium4 は「already exceeding its performance goals ahead of a 2027 launch」、Graviton5 の新インスタンス 6 種。値下げの発表は見当たらない — [About Amazon 2026-12-03 更新](https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates)【開・一次】

設備投資
- 2026 年見通し: Amazon 約 $220B、Alphabet $195–205B、Microsoft 約 $170B(暦年、約 $175B から引き下げ)、Meta $135–145B。合計 約 $720–740B。2027 年の金額見通しは 4 社とも未公表(Alphabet「大幅増」、Amazon「相当増」、Meta「積極投資を継続」) — [datacentres.com](https://www.datacentres.com/news/hyperscaler-capex-guidance-q3-2026-earnings)【検・二次】。Amazon と Alphabet の分は上記の一次資料・書き起こしで確認【開】
- 2027 年の市場予想は 4 社合計 約 $934.5B(2026 年 $732.5B 比 +28%)。Q3 決算前のアナリスト予想 — [yieldtheory.app](https://www.yieldtheory.app/research/hyperscaler-capex-2027-forecast)【検・二次】
- 資金面: Alphabet は Q3 の FCF −$9.1B、2026 年 1–9 月の自社株買いゼロ、購入契約 $924B。Amazon は過去 12 か月の FCF −$42.4B — G1・Z1 の一次資料【開】
- 資金調達: Alphabet は 11/5 に €6B、11/24 に C$6B の社債(2026 年 6 回目、40 年債の利率 6.000%) — [Cleary Gottlieb](https://www.clearygottlieb.com/news-and-insights/news-listing/alphabet-in-c6-billion-cad-denominated-bonds-offering)【検・二次】、8-K(11/5、11/24、Item 8.01)の存在は [SEC EDGAR 一覧](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001652044&type=8-K&dateb=&owner=include&count=10)【開・一次】。Amazon は 12/4 に 0.75% 転換社債(2030 年満期)$13.0B を発行、手取り約 $12.96B — [Amazon 8-K 2026-12-04](https://www.sec.gov/Archives/edgar/data/0001018724/000110465926134848/tm2631152d1_8k.htm)【検・一次】

電力・冷却機器の需給と価格
- Eaton: 増産計画 25 件のうち 18 件が完了、「the steepest part of the ramp behind us」。Electrical Americas の利益率は 29.8%(Q2 比 +230bp)。Q2〜Q3 初めの値上げで Q3 は価格がコスト増を金額で上回った。Fibrebond は既存拠点で能力を倍増し、アーカンソー新工場は 2029 年稼働。需要は「continues to run ahead of what we can convert」 — [Eaton Q3 書き起こし](https://stockanalysis.com/stocks/etn/transcripts/721435-q3-2026/)【開・二次】
- Vertiv: 米州の新拠点、スロバキア拠点の拡張、アイルランドの電源工場拡大、チラー生産能力を年末までに倍増、マレーシア・ジョホール新工場が稼働。増産の立ち上げで下期の米州の増分利益率は上期より低い。増分利益率の目安は 30〜35% — [Vertiv Q3 書き起こし](https://stockanalysis.com/stocks/vrt/transcripts/718594-q3-2026/)【開・二次】
- Vertiv CFO(Baird 会議、中間選挙の約 1 週間後): コスト上昇分は見積もりに織り込んでおり、顧客の「pricing fatigue」による引き合い減は見ていない — [stockanalysis.com 書き起こし](https://stockanalysis.com/stocks/vrt/transcripts/780847-baird-2026-global-industrial-conference/)【開・二次】
- 納期(二次・出所により幅): 中圧スイッチギア 44〜80 週(従来 約 24 週)、大型変圧器 128〜160 週超。変圧器とスイッチギアの生産者物価は前年比 +8.6%、+12.9%(8 月)。新規能力として Hitachi Energy のミシシッピ変圧器工場($528M、2029 年)、Siemens Energy のシャーロット(2027 年初)、Eaton のネブラスカ工場($30M、2027 年) — [Terrapin](https://terrapincg.com/news/switchgear-transformer-generator-lead-times-2026)【検・二次】、[Manufacturing Mag](https://www.manufacturingmag.com/article/eaton-hitachi-switchgear-lead-times-ai-data-center-bottleneck)【検・二次】、[atekdistribution](https://atekdistribution.com/electrical-equipment-prices-lead-times-2026/)【検・二次】

### Inferences
- 自社チップの利益は「全額を利益率に」でも「全額を値下げに」でもなく、分け合われている。AWS は旧世代チップを値上げできるほど需給が逼迫しており、現時点では事業者側の取り分が大きいとみられる。供給が緩めば値下げ側に傾く余地がある。
- Vertiv と Eaton の価格決定力が 2026 年末時点で崩れている証拠は見当たらない(受注残は過去最高、価格転嫁は進行、納期は長いまま)。リスクは (1) 自社と競合の増産設備が 2027〜2029 年に揃うこと、(2) 中間選挙後のデータセンター規制、(3) 顧客である大手クラウドの FCF がマイナスで資金調達に頼り始めたこと。
- Vertiv の受注増(+100% 超)は 4 社合計の設備投資の伸びを上回っており、説明会でもアナリストがシェア拡大と解釈している。

### Gaps
- 自社チップによるコスト低下が顧客価格にどれだけ反映されたかを示す定量データ(料金表の推移、粗利の内訳)は見つからなかった。
- 納期の数字は業界サイトの集計で、出所と時点が揃っていない。メーカー公表値ではない。
- Microsoft と Meta の設備投資見通しは一次資料を開いていない。

## X3: 2026-11-14〜12-06 の動きと大幅な株価変動の理由

### Takeaway
この期間に 4 社が業績見通しを変えた事実はない。Vertiv と Eaton の大きな値動き(11/4–5、11/20、11/23)は、中間選挙後のデータセンター規制懸念と Nvidia をめぐる出来事に連動したもので、会社固有の悪材料ではない。固有の動きは Vertiv の増配と格下げ、Alphabet と Amazon の Anthropic 上場・起債・製品発表だった。

### Cited Findings
株価変動の理由(主張日より前を含む)
- 11/4(VRT −12.9%、ETN −9.9%)、11/5(VRT −14.0%): 11/3 の中間選挙で民主党が上下両院を制し、データセンター建設の規制・一時停止への懸念が広がった。Eaton は前日に好決算で +7.0%。Vertiv は当日の発表・提出書類なし — market_timeline.md【別メモ】(出典は [CNBC 2026-11-05](https://www.cnbc.com/2026/11/04/stock-market-today-live-updates.html)、[TIKR](https://www.tikr.com/blog/eaton-lost-23-in-a-month-rbc-sees-58-upside-from-here))、Vertiv の 11/5 については [TIKR 2026-11-23](https://www.tikr.com/blog/baird-just-downgraded-vertiv-with-a-200-target-and-its-not-about-earnings)【開・二次】でも同じ説明
- 11/20(VRT −10.1%、ETN −5.8%、期間安値 $311.33): Anthropic 上場翌日の AI 関連株の全面安。Vertiv に決算・提出書類なし。同業 17 社すべて下落(中央値 −5.8%、Bloom Energy −15.3%) — [Trefis 2026-11-23](https://www.trefis.com/stock/vrt/articles/627712/what-is-behind-the-fall-in-vertiv-stock/2026-11-23)【開・二次】。市場全体の要因(Nvidia への SEC 調査報道など)は market_timeline.md【別メモ】
- 11/23(VRT +12.1%、ETN +8.0%): Nvidia が Huang 氏の CEO 復帰を発表。同じ日に Baird が Vertiv を格下げしたが株価は上昇 — Trefis 同上【開】、TIKR 同上【開】
- 12/1(VRT +7.9%、ETN +6.3%)と 12/4(VRT −6.8%、ETN −3.7%): 半導体株の反発(SOX +4.71%)と反落(SOX −6.40%、Nvidia の四半期報告書提出遅延、OpenAI の収益目標未達報道、弱い雇用統計) — market_timeline.md【別メモ】

Vertiv
- 11/13: 年間配当を $0.25→$0.40 に 60% 増額。Q4 配当 $0.10、基準日 11/24、支払日 12/17 — [Vertiv 8-K EX-99.1](https://www.sec.gov/Archives/edgar/data/0001674101/000162828026073564/exhibit991vrt-q42026divide.htm)【検・一次】、8-K(11/13、Item 7.01)の存在は [SEC EDGAR 一覧](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001674101&type=8-K&dateb=&owner=include&count=10)【開・一次】。11/13 以降の 8-K はない(12/6 時点)
- 11/19: Solenis と液冷管理で提携 — Trefis 同上【開・二次】
- 11/23: Baird(Luke Junk)が Outperform→Neutral、目標 $320→$200。「wall of worry is too high」、AI データセンターへの見方が改善するまで「buyers' strike」を予想。足元の業績は強いと明記。コンセンサス目標は $333 — [TIKR 2026-11-23](https://www.tikr.com/blog/baird-just-downgraded-vertiv-with-a-200-target-and-its-not-about-earnings)【開・二次】
- 11 月下旬: Evercore ISI が目標 $325→$275(Outperform 維持) — [stockanalysis.com VRT ニュース欄(TheFly)](https://stockanalysis.com/stocks/vrt/)【開・二次】(掲載は「11 日前」表示で、正確な日付は未確認)

Eaton
- 11/3 の決算以降、8-K の提出なし(12/6 時点) — [SEC EDGAR 一覧](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001551182&type=8-K&dateb=&owner=include&count=10)【開・一次】
- アナリスト: JPMorgan が Neutral・目標 $395 でカバレッジ再開、Evercore ISI が目標 $515→$445、Erste が Buy→Hold、Argus は Buy・目標 $528 を維持、Baird が目標 $485→$375(Outperform 維持) — [stockanalysis.com ETN ニュース欄(TheFly)](https://stockanalysis.com/stocks/etn/)【開・二次】(「12〜25 日前」表示。Baird は Vertiv 格下げと同じ 11/23 とみられる)
- 12/4: トランプ大統領が海外建設のデータセンターへの「tremendous tax」に言及したとの記事 — [Motley Fool 2026-12-04](https://www.fool.com/investing/2026/12/04/trump-just-threatened-a-tremendous-tax-on-data-centers-built-overseas-2-industrial-stocks-that-win-if-they-all-come-home/)【検・二次】

Alphabet
- 11/19: Anthropic が Nasdaq 上場(ANT)。公開価格 $83、初日終値 $97.17、11/27 $91.88、12/4 $126.00。Google は同時私募で $10B を追加取得 — anthropic_openai.md【別メモ】、株価は price_data.md
- 11/24: C$6B の社債発行を完了(8-K)。11/5 には €6B — X2 の出典
- 11/30(+7.3%、$295.16): Morgan Stanley が「Fresh Money Buy List」に追加。Musk 氏が「Google が SpaceX から計算能力を追加で借りたがっている」と発言(SpaceX は Google と月 $920M の契約)。Search を「personal knowledge agent」にする計画の報道。ハイテク株全体の反発 — [Yahoo Finance 2026-11-30](https://finance.yahoo.com/technology/article/google-stock-jumps-amid-plan-to-make-search-a-personal-knowledge-agent-171646969.html)【開・二次】
- 12 月第 1 週: Waymo が評価額 約 $140B での株式買付を協議(Bloomberg)、YouTube が広告販売の外部開放を検討(The Information、12/4) — [stockanalysis.com GOOGL ニュース欄](https://stockanalysis.com/stocks/googl/)【開・二次】
- 12/15: Anthropic の内部者保有株の一部が売却可能に — [24/7 Wall St. 2026-11-30](https://247wallst.com/investing/2026/11/30/anthropics-insider-unlock-puts-amazons-and-alphabets-paper-gains-on-the-line/)【開・二次】

Amazon
- 11/19: Anthropic 上場(Amazon は 14.6%)。大株主は最長 1 年のロックアップ — [Motley Fool 2026-11-18](https://www.fool.com/investing/2026/11/18/amazon-and-alphabet-will-own-28-percent-of-anthropic-after-ipo/)【開・二次】
- 11/30〜12/3: AWS re:Invent。Trainium3SR、Graviton5 新インスタンス、オープンウェイトモデル「Ergo」(Bedrock 上で毎秒 400 トークン超、Trainium3 で提供)、OpenAI との提携拡大 — [About Amazon](https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates)【開・一次】
- 12/1 条件決定、12/4 発行完了: 0.75% 転換社債(2030 年満期)$13.0B。キャップドコールの上限価格 $524.96(12/1 の基準株価 $262.48 の 2 倍)、追加 $2.0B の買い増しオプション — [Amazon 8-K 2026-12-04](https://www.sec.gov/Archives/edgar/data/0001018724/000110465926134848/tm2631152d1_8k.htm)【検・一次】、[Amazon プレスリリース](https://press.aboutamazon.com/2026/12/amazon-com-inc-announces-pricing-of-13-billion-0-75-convertible-senior-notes)【検・一次】、8-K の存在は [SEC EDGAR 一覧](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001018724&type=8-K&dateb=&owner=include&count=10)【開・一次】
- 12/1: 書籍・Kindle・Amazon Business などで 1,000 人弱の人員削減(Reuters) — [stockanalysis.com AMZN ニュース欄(PYMNTS)](https://stockanalysis.com/stocks/amzn/)【開・二次】

### Inferences
- 11/13→12/4 の騰落は VRT −5.2%、ETN −2.9%、GOOGL −3.5%、AMZN −4.6% で、S&P500(−3.5%)とほぼ同じか少し弱い程度。対話時点の評価を覆すような業績変化はない。
- Vertiv は値動きが指数の 2〜3 倍で、Baird の格下げも業績ではなく「投資家心理」を理由にしている。同社の株価は当面、AI・データセンター全体の地合いに左右される。
- Amazon が $13B の転換社債を出し、Alphabet が年内に複数回起債して自社株買いを止めていることは、設備投資を営業 CF だけでは賄えなくなっていることを示しており、対話の「大手クラウドの資金力」前提に修正が必要。
- Alphabet と Amazon の Q4 決算(2027 年 1 月末〜2 月初め)は、12/31 の ANT 株価次第で純利益が大きく振れる。

### Gaps
- 11/14 以降の Vertiv・Eaton の公式ニュース一覧は取得できなかった(Vertiv IR のニュースページは読み込み式で本文が取れず)。8-K がないことは確認済み。
- アナリストの目標株価変更の正確な日付は、Baird の Vertiv 格下げ(11/23)以外は未確認。
- Amazon の転換社債と Vertiv の増配は、8-K の存在は確認したが本文は検索要約のみ。
