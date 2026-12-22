# MyCall 台灣市話簿

[下載 Android 版 MyCall 1.1.0](https://github.com/huziiki/MyCall-Database/releases/download/app-v1.1.0/MyCall-1.1.0.apk)

手機會透過 GitHub 下載更新，查詢、來電紀錄和個人標記不會上傳。程式安裝由使用者確認。
每日台灣時間 03:23 排程重建，檢查未通過則保留上一版。最新電話簿請見 [Releases](https://github.com/huziiki/MyCall-Database/releases)。phonebook.gz 解壓後為 SQLite。各版本附原始來源與授權。資料有可能誤植、過期、共用或遭冒用，無法證明來電者身分。僅提供台灣機構與商家登記市話，未包含使用者資料或私人封鎖名單。
MyCall  台灣機構市話簿  20261222

此開放資料依政府資料開放授權條款 (Open Government Data License) 進行公眾釋出，使用者於遵守本條款各項規定之前提下，得利用之。
政府資料開放授權條款第1版 https://data.gov.tw/license

各資料集採下載當日版本，括號內為各來源內去重市話數，跨來源可能重疊。
衛生福利部中央健康保險署　2026-12-22　健保特約醫事機構-醫學中心（25）　https://data.gov.tw/dataset/39280
衛生福利部中央健康保險署　2026-12-22　健保特約醫事機構-區域醫院（84）　https://data.gov.tw/dataset/39281
衛生福利部中央健康保險署　2026-12-22　健保特約醫事機構-地區醫院（331）　https://data.gov.tw/dataset/39282
衛生福利部中央健康保險署　2026-12-22　健保特約醫事機構-診所（21,760）　https://data.gov.tw/dataset/39283
衛生福利部中央健康保險署　2026-12-22　健保特約醫事機構-藥局（7,617）　https://data.gov.tw/dataset/39284
金融監督管理委員會　2026-12-22　金融機構基本資料查詢（4,361）　https://data.gov.tw/dataset/6041
金融監督管理委員會證券期貨局　2026-12-22　上市公司基本資料（964）　https://data.gov.tw/dataset/18419
金融監督管理委員會證券期貨局　2026-12-22　上櫃公司基本資料（840）　https://data.gov.tw/dataset/25036
金融監督管理委員會證券期貨局　2026-12-22　公開發行公司基本資料（244）　https://data.gov.tw/dataset/28567
交通部觀光署　2026-12-22　餐飲 - 觀光資訊資料庫（3,654）　https://data.gov.tw/dataset/7779
交通部觀光署　2026-12-22　旅館民宿 - 觀光資訊資料庫（6,993）　https://data.gov.tw/dataset/7780
經濟部國際貿易署　2026-12-22　出進口廠商登記資料（209,004）　https://data.gov.tw/dataset/79641


## 每週檢查

台灣時間週一 05:47 檢查每日排程狀態、最新發布日期、SHA-256、SQLite 完整性、電話及資料來源筆數，並提交 [檢查結果](audit.json) 至 main，保留每週歷史。每日流程停用或電話簿超過兩天未更新時，週檢會標示失敗。下載或檔案驗證失敗時不覆寫前次紀錄。可從 Actions 手動執行 Weekly phonebook audit。若整個儲存庫停用 Actions，請先在 GitHub 重新啟用。
