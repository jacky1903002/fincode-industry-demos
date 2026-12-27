#!/usr/bin/env python3
import os, json, html
BASE=os.path.dirname(os.path.abspath(__file__))
SITES=[
 dict(slug="manufacturing",icon="🏭",name="智造雲工廠",en="SmartFactory MES",industry="製造業",style="深藍工業風",dark=True,primary="#2563eb",accent="#f59e0b",bg="#0b1220",card="#131e33",text="#e8eefc",muted="#93a4c4",
  hero="產線即時透明，交期不再靠猜",sub="WIP、稼動率、工時與品保一次整合，主管打開手機就知道工廠現在發生什麼事。",
  services=[("MES 生產追蹤","工單、站別、WIP 即時進度與瓶頸警示"),("機台稼動率 OEE","停機原因分類、稼動趨勢與維修提醒"),("品保檢驗系統","自動球標、檢驗紀錄、異常 8D 追蹤"),("工時與排程","少量多樣排程、工時彙總與交期預估")],
  kpis=[("今日產量","12,480","▲ 8.2%"),("機台稼動率","87.4%","▲ 3.1%"),("不良率","0.42%","▼ 0.18%"),("準時交貨率","96.8%","▲ 1.5%")],
  chart_label="本週產量（件）",chart=[8200,9100,8800,10400,11200,9800,12480],chart2_label="稼動率 %",chart2=[78,81,80,84,86,83,87],
  rows=[("WO-2601","CNC 車削","進行中 72%","今日 16:00"),("WO-2602","研磨加工","進行中 45%","明日 10:00"),("WO-2603","品保檢驗","待檢驗","今日 18:00"),("WO-2604","包裝出貨","已完成","已出貨")],
  price=[("快速小工具","NT$5,000 起","單一報表自動化"),("部門系統","NT$30,000 起","產線儀表板+追蹤"),("完整系統","NT$50,000 起","MES 全廠整合")]),
 dict(slug="clinic",icon="🏥",name="安康診所雲",en="MediCare Cloud",industry="醫療診所",style="清新醫療白綠",dark=False,primary="#0d9488",accent="#38bdf8",bg="#f4fbfa",card="#ffffff",text="#12332f",muted="#5b7a76",
  hero="掛號、候診、回診，一支手機搞定",sub="線上預約、叫號進度、回診提醒與衛教推播，讓病人少等、櫃台少忙。",
  services=[("線上掛號預約","分時段預約、額滿候補與取消提醒"),("候診叫號看板","即時叫號、預估等待時間"),("回診與用藥提醒","LINE 自動提醒、慢箋領藥通知"),("病患滿意度分析","問卷彙總、科別績效儀表板")],
  kpis=[("今日掛號","186 人","▲ 12%"),("平均候診","14 分鐘","▼ 6 分鐘"),("爽約率","3.2%","▼ 1.1%"),("滿意度","4.9 / 5","▲ 0.2")],
  chart_label="本週掛號人數",chart=[142,158,171,165,189,204,186],chart2_label="平均候診分鐘",chart2=[22,20,19,18,16,15,14],
  rows=[("A012","內科","候診中","約 8 分鐘"),("A013","家醫科","看診中","—"),("B008","復健科","已報到","約 15 分鐘"),("C021","牙科","預約 15:30","準時")],
  price=[("掛號小工具","NT$5,000 起","線上預約表單"),("診所系統","NT$30,000 起","掛號+叫號+提醒"),("連鎖院所","NT$50,000 起","多院區整合")]),
 dict(slug="restaurant",icon="🍜",name="味來餐飲管家",en="FoodiePOS Cloud",industry="餐飲連鎖",style="暖橙食慾風",dark=False,primary="#ea580c",accent="#facc15",bg="#fff8f1",card="#ffffff",text="#3a2415",muted="#8a6a55",
  hero="哪家店賣最好，老闆一眼看懂",sub="多店營收、熱賣品項、食材庫存與尖峰時段分析，開分店不再憑感覺。",
  services=[("多店營收儀表板","各店日/週/月營收即時比較"),("熱賣品項分析","品項排行、毛利與套餐搭配"),("食材庫存警示","低庫存提醒、叫貨建議量"),("尖峰人力排班","依來客曲線自動建議班表")],
  kpis=[("今日營收","NT$284,600","▲ 9.4%"),("來客數","1,248 人","▲ 6.1%"),("客單價","NT$228","▲ NT$12"),("食材成本率","31.2%","▼ 0.8%")],
  chart_label="本週營收（萬元）",chart=[21,23,22,25,28,34,28],chart2_label="來客數（百人）",chart2=[9,10,9,11,12,15,12],
  rows=[("新竹店","牛肉麵","熱賣第 1","剩 42 份"),("竹北店","滷肉飯套餐","熱賣第 2","剩 68 份"),("台中店","珍珠奶茶","熱賣第 3","剩 120 杯"),("新竹店","小菜拼盤","庫存偏低","建議叫貨")],
  price=[("營收報表","NT$5,000 起","每日自動彙總"),("連鎖儀表板","NT$30,000 起","多店比較分析"),("完整餐飲系統","NT$50,000 起","庫存+排班+會員")]),
 dict(slug="retail",icon="🛒",name="商城智匯",en="RetailHub",industry="零售電商",style="紫色電商潮流風",dark=True,primary="#8b5cf6",accent="#ec4899",bg="#150f24",card="#211735",text="#f1eafd",muted="#b3a6d6",
  hero="訂單、庫存、廣告成效，全在一個畫面",sub="串接賣場訂單與廣告數據，哪個商品賺錢、哪支廣告燒錢，立刻知道。",
  services=[("多通路訂單整合","蝦皮、官網、門市訂單統一管理"),("庫存同步警示","低庫存、滯銷品自動提醒"),("廣告成效分析","ROAS、點擊成本、轉換追蹤"),("會員分級行銷","RFM 分群、回購提醒推播")],
  kpis=[("今日訂單","3,842 筆","▲ 15.6%"),("今日營收","NT$1.28M","▲ 11.2%"),("轉換率","4.86%","▲ 0.4%"),("廣告 ROAS","6.4x","▲ 0.7x")],
  chart_label="本週訂單量",chart=[2400,2650,2510,2980,3310,4020,3842],chart2_label="轉換率 %",chart2=[3.9,4.1,4.0,4.4,4.6,5.1,4.86],
  rows=[("#884120","無線耳機","已出貨","蝦皮"),("#884121","人體工學椅","備貨中","官網"),("#884122","香氛蠟燭","已出貨","門市"),("#884123","瑜珈墊","待付款","蝦皮")],
  price=[("訂單報表","NT$5,000 起","自動彙總寄送"),("電商儀表板","NT$30,000 起","訂單+廣告整合"),("全通路系統","NT$50,000 起","庫存+會員+行銷")]),
 dict(slug="logistics",icon="🚚",name="速達物流雲",en="LogiTrack",industry="物流倉儲",style="鋼鐵灰黃物流風",dark=True,primary="#eab308",accent="#22c55e",bg="#141414",card="#1f1f1f",text="#f5f5f0",muted="#a8a89e",
  hero="每一箱貨在哪裡，不用再打電話問",sub="入庫、揀貨、出貨、配送全程追蹤，倉庫效率與準時率即時看板。",
  services=[("倉儲 WMS 管理","儲位、入庫、揀貨波次管理"),("配送即時追蹤","司機位置、到貨預估、簽收回傳"),("庫存周轉分析","周轉率、呆滯庫存警示"),("運費成本核算","路線成本、異常運費稽核")],
  kpis=[("今日出貨","8,640 箱","▲ 7.3%"),("準時送達率","97.2%","▲ 0.9%"),("揀貨正確率","99.6%","▲ 0.2%"),("平均配送","4.2 小時","▼ 0.5 小時")],
  chart_label="本週出貨量（箱）",chart=[6200,6800,6500,7200,7900,8600,8640],chart2_label="準時率 %",chart2=[94,95,95,96,96,97,97.2],
  rows=[("TPE-8841","新竹 → 台中","配送中","預計 14:30"),("TPE-8842","桃園 → 高雄","已簽收","11:12 完成"),("TPE-8843","新竹 → 台北","揀貨中","今日出貨"),("TPE-8844","台中 → 嘉義","待出貨","明日班次")],
  price=[("追蹤報表","NT$5,000 起","出貨自動彙總"),("倉儲儀表板","NT$30,000 起","WMS+配送看板"),("完整物流系統","NT$50,000 起","全程追蹤整合")]),
 dict(slug="construction",icon="🏗️",name="築夢工程雲",en="BuildPro",industry="建築工程",style="大地色工程風",dark=False,primary="#b45309",accent="#0ea5e9",bg="#faf6ef",card="#ffffff",text="#33261a",muted="#85705c",
  hero="工地進度、成本、安檢，手機全掌握",sub="工程進度照片回報、材料用量、工安巡檢與預算執行率，主任不用天天跑工地。",
  services=[("工程進度追蹤","里程碑、甘特圖、延遲警示"),("工安巡檢系統","巡檢表單、缺失改善追蹤"),("材料與成本控管","用量登記、預算執行率看板"),("施工照片回報","每日照片自動歸檔成冊")],
  kpis=[("整體進度","68.4%","超前 2.1%"),("預算執行率","61.7%","正常範圍"),("工安缺失","3 件待改善","▼ 5 件"),("今日出工人數","142 人","▲ 8 人")],
  chart_label="累計進度 %",chart=[42,47,51,56,60,64,68.4],chart2_label="預算執行 %",chart2=[38,42,46,50,54,58,61.7],
  rows=[("A 棟結構體","12F 樓板灌漿","進行中","本週完成"),("B 棟外牆","鷹架搭設","進行中","下週完成"),("地下室","防水工程","已完成","驗收通過"),("機電工程","管線配置","待進場","3 天後")],
  price=[("進度報表","NT$5,000 起","週報自動產生"),("工地儀表板","NT$30,000 起","進度+工安+成本"),("營造全系統","NT$50,000 起","多工地整合")]),
 dict(slug="education",icon="🎓",name="啟明教育雲",en="EduSpark",industry="教育培訓",style="明亮黃藍校園風",dark=False,primary="#2563eb",accent="#f59e0b",bg="#f5f8ff",card="#ffffff",text="#1e2a4a",muted="#64748f",
  hero="學生學得怎樣，家長老師都看得見",sub="課程進度、測驗成績、出席與學習弱點分析，讓補習班用數據教學生。",
  services=[("學習進度追蹤","章節完成率、弱點單元分析"),("線上測驗系統","自動批改、錯題本、成績趨勢"),("出席與請假管理","點名、請假、家長即時通知"),("招生轉換分析","試聽到報名漏斗、來源成效")],
  kpis=[("在籍學生","1,286 人","▲ 4.8%"),("本週出席率","94.6%","▲ 1.2%"),("測驗平均","82.4 分","▲ 3.6 分"),("試聽轉換率","38.5%","▲ 5.1%")],
  chart_label="本週出席人數",chart=[980,1020,990,1080,1120,1240,1186],chart2_label="測驗平均分",chart2=[76,78,77,80,81,83,82.4],
  rows=[("國三數學 A 班","二次函數","測驗平均 86","出席 96%"),("高一英文 B 班","閱讀測驗","測驗平均 79","出席 92%"),("國二理化 C 班","力與運動","測驗平均 81","出席 95%"),("程式入門班","Python 迴圈","作品完成 88%","出席 98%")],
  price=[("成績報表","NT$5,000 起","自動寄送家長"),("教學儀表板","NT$30,000 起","進度+測驗+出席"),("完整校務系統","NT$50,000 起","招生+教務整合")]),
 dict(slug="fitness",icon="💪",name="力動健身雲",en="FitPulse",industry="健身房",style="黑紅力量風",dark=True,primary="#ef4444",accent="#f97316",bg="#120b0b",card="#1e1414",text="#fdecec",muted="#c4a3a3",
  hero="會員會不會續約，數據先告訴你",sub="入場次數、課程預約、教練績效與流失預警，讓健身房留住每一位會員。",
  services=[("會員入場分析","尖峰時段、到訪頻率、沉睡會員"),("課程預約管理","團課預約、候補、教練排班"),("流失預警系統","低頻會員自動提醒關懷"),("教練績效看板","私教堂數、續約率、滿意度")],
  kpis=[("今日入場","486 人","▲ 10.2%"),("活躍會員","2,340 人","▲ 3.4%"),("課程滿班率","89.5%","▲ 4.1%"),("續約率","72.8%","▲ 2.6%")],
  chart_label="本週入場人數",chart=[380,410,395,440,470,560,486],chart2_label="課程滿班率 %",chart2=[82,84,83,86,88,92,89.5],
  rows=[("18:30","飛輪有氧","已額滿","候補 6 人"),("19:30","瑜珈伸展","剩 3 位","教練 Amy"),("20:30","拳擊有氧","剩 8 位","教練 Ken"),("21:30","核心訓練","剩 12 位","教練 Zoe")],
  price=[("會員報表","NT$5,000 起","到訪自動彙總"),("健身儀表板","NT$30,000 起","預約+流失預警"),("連鎖健身系統","NT$50,000 起","多館整合")]),
 dict(slug="salon",icon="💇",name="綺麗美業雲",en="BeautyBook",industry="美容沙龍",style="玫瑰金優雅風",dark=False,primary="#db2777",accent="#f59e0b",bg="#fff5f8",card="#ffffff",text="#40202e",muted="#96707f",
  hero="預約不撞期，客人回流看得見",sub="設計師排班、線上預約、會員儲值與回流提醒，美業經營優雅又精準。",
  services=[("線上預約排班","設計師時段、服務項目自動排程"),("會員儲值管理","儲值金、點數、生日優惠"),("回流提醒推播","久未回訪自動 LINE 關懷"),("設計師績效分析","業績、指定率、客單價看板")],
  kpis=[("今日預約","64 位","▲ 8.5%"),("平均客單價","NT$1,486","▲ NT$92"),("回流率","68.4%","▲ 3.2%"),("指定率","57.6%","▲ 2.1%")],
  chart_label="本週預約數",chart=[48,52,50,57,61,78,64],chart2_label="客單價（百元）",chart2=[13.2,13.8,13.5,14.1,14.6,15.4,14.86],
  rows=[("10:00","染髮 + 護髮","設計師 Mia","已確認"),("11:30","剪髮造型","設計師 Leo","已確認"),("14:00","燙髮","設計師 Mia","待確認"),("16:00","頭皮護理","設計師 Ana","已確認")],
  price=[("預約小工具","NT$5,000 起","線上預約表單"),("美業儀表板","NT$30,000 起","預約+會員+績效"),("連鎖美業系統","NT$50,000 起","多店整合")]),
 dict(slug="law-firm",icon="⚖️",name="衡平法務雲",en="LexOffice",industry="律師事務所",style="深綠金穩重風",dark=True,primary="#10b981",accent="#d4af37",bg="#0a1512",card="#12211c",text="#e9f5ef",muted="#9db8ab",
  hero="案件期限不再漏，工時計費自動化",sub="案件進度、開庭提醒、文件管理與工時計費，事務所專業形象與效率兼具。",
  services=[("案件管理系統","案件階段、期限警示、承辦分配"),("開庭行事曆","庭期提醒、衝突檢查"),("工時計費自動化","計時、帳單產生、收款追蹤"),("文件知識庫","書狀範本、判決搜尋歸檔")],
  kpis=[("進行中案件","148 件","▲ 6 件"),("本週開庭","12 庭","已提醒"),("計費工時","386 小時","▲ 9.1%"),("收款率","91.4%","▲ 2.3%")],
  chart_label="本週新增案件",chart=[6,8,7,9,11,5,8],chart2_label="計費工時",chart2=[52,58,55,62,68,40,51],
  rows=[("民事 112-0841","損害賠償","準備書狀中","期限 3 天"),("刑事 113-0217","詐欺案件","下週開庭","已提醒"),("家事 113-0093","離婚調解","調解中","待回覆"),("商務顧問","合約審閱","審閱中","今日交付")],
  price=[("期限提醒","NT$5,000 起","自動警示通知"),("事務所儀表板","NT$30,000 起","案件+工時+計費"),("完整法務系統","NT$50,000 起","文件庫整合")]),
]

TPL="""<!DOCTYPE html>
<html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{name}｜{industry}系統範例 - FINCODE</title><meta name="description" content="{industry}專用系統：{hero}。多頁式網站+即時儀表板，FINCODE 客製開發，成功案例100+，NT$5,000起免費諮詢。">
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js"></script>
<style>
*{{box-sizing:border-box;margin:0;font-family:"Noto Sans TC","PingFang TC","Microsoft JhengHei",sans-serif}}
body{{background:{bg};color:{text}}}
a{{color:inherit;text-decoration:none}}
header{{position:sticky;top:0;z-index:10;background:{card};border-bottom:3px solid {primary};padding:14px 5%;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px}}
.logo{{font-size:22px;font-weight:900}} .logo span{{color:{primary}}}
nav{{display:flex;flex-wrap:wrap;gap:6px}}nav a{{color:{text};font-size:16px;font-weight:800;padding:9px 16px;border-radius:22px;border:2px solid {primary}}}
nav a.on{{background:{primary};color:#fff}}
main{{max-width:1180px;margin:auto;padding:36px 5% 60px}}
.page{{display:none}} .page.on{{display:block;animation:fade .35s}} @keyframes fade{{from{{opacity:0;transform:translateY(8px)}}}}
.hero{{background:linear-gradient(135deg,{primary},{accent});color:#fff;border-radius:24px;padding:56px 7%;margin-bottom:28px}}
.hero .tag{{background:rgba(255,255,255,.22);display:inline-block;padding:5px 14px;border-radius:20px;font-weight:700;margin-bottom:16px}}
.hero h1{{font-size:clamp(30px,5vw,52px);line-height:1.2;margin-bottom:14px}}
.hero p{{font-size:18px;opacity:.95;max-width:680px;line-height:1.7}}
.btn{{display:inline-block;background:#fff;color:{primary};font-weight:900;padding:13px 28px;border-radius:30px;margin-top:24px;cursor:pointer;border:0;font-size:16px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px}}
.card{{background:{card};border-radius:18px;padding:26px;box-shadow:0 6px 24px rgba(0,0,0,.08)}}
.card h3{{margin-bottom:10px;font-size:19px}} .card p{{color:{muted};line-height:1.7}}
.kpi{{font-size:34px;font-weight:900;color:{primary}}} .up{{color:{accent};font-weight:800}}
h2{{font-size:28px;margin:8px 0 20px}} .sub{{color:{muted};margin-bottom:22px;line-height:1.7}}
table{{width:100%;border-collapse:collapse;background:{card};border-radius:16px;overflow:hidden}}
th,td{{padding:14px 16px;text-align:left;border-bottom:1px solid rgba(128,128,128,.18)}} th{{background:{primary};color:#fff}}
.price{{font-size:28px;font-weight:900;color:{primary};margin:10px 0}}
footer{{text-align:center;padding:30px;color:{muted};border-top:1px solid rgba(128,128,128,.2)}}
footer a{{color:{primary};font-weight:800}}
input,textarea,select{{width:100%;padding:13px;border-radius:12px;border:1px solid rgba(128,128,128,.35);background:{card};color:{text};margin-bottom:14px;font-size:16px}}
.chartbox{{background:{card};border-radius:18px;padding:24px;margin-bottom:20px}}
.mock{{background:rgba(255,255,255,.96);color:#1e293b;border-radius:16px;padding:18px;margin-top:28px;box-shadow:0 18px 40px rgba(0,0,0,.25)}}
.mockbar{{display:flex;gap:6px;align-items:center;margin-bottom:14px}} .mockbar span{{width:11px;height:11px;border-radius:50%;background:#f87171}} .mockbar span:nth-child(2){{background:#facc15}} .mockbar span:nth-child(3){{background:#4ade80}} .mockbar b{{margin-left:8px}}
.mockgrid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));gap:12px;margin-bottom:14px}}
.mockgrid div{{background:#f1f5f9;border-radius:12px;padding:12px}} .mockgrid small{{color:#64748b}} .mockgrid b{{display:block;font-size:20px;color:{primary}}}
.mockbars{{display:flex;align-items:flex-end;gap:8px;height:90px}} .mockbars i{{flex:1;background:linear-gradient(180deg,{accent},{primary});border-radius:6px 6px 0 0;animation:grow 1s}}
@keyframes grow{{from{{height:0}}}}
.trust{{margin-top:20px;font-weight:800;line-height:2}}
.pain{{border-left:6px solid #ef4444}} .solve{{margin-top:18px;border-left:6px solid {primary};background:linear-gradient(90deg,{card},transparent)}}
.stickycta{{position:sticky;bottom:0;background:{primary};color:#fff;padding:14px 5%;display:flex;gap:18px;flex-wrap:wrap;align-items:center;justify-content:center;font-weight:900;z-index:9}}
.stickycta a{{background:#fff;color:{primary};padding:8px 18px;border-radius:24px}}
.layout1 header{{border-bottom:0;box-shadow:0 4px 20px rgba(0,0,0,.08)}} .layout1 .hero{{border-radius:8px;text-align:center}} .layout1 .hero p{{margin:auto}}
.layout2 .card{{border-radius:4px;border-top:5px solid {primary}}} .layout2 .hero{{border-radius:0;border-left:10px solid {accent}}}
.layout0 .card{{border:1px solid rgba(128,128,128,.18)}}
</style></head><body class="layout{layout}"><div data-v2-2026-12-27 style="display:flex;flex-wrap:wrap;gap:8px;justify-content:center;align-items:center;padding:12px 5%;background:#0f2a1d;text-align:center">
<a href="https://line.me/R/oaMessage/%40287fhtuv/?%E6%82%A8%E5%A5%BD%EF%BC%8C%E6%88%91%E6%83%B3%E8%AB%AE%E8%A9%A2%20FINCODE%20%E5%A0%B1%E8%A1%A8%E8%87%AA%E5%8B%95%E5%8C%96%EF%BC%8F%E5%84%80%E8%A1%A8%E6%9D%BF%EF%BC%8C%E7%94%A2%E6%A5%AD%E5%88%A5%EF%BC%9A%EF%BC%BF%EF%BC%BF%EF%BC%8C%E7%9B%AE%E5%89%8D%E7%97%9B%E9%BB%9E%EF%BC%9A%EF%BC%BF%EF%BC%BF" target="_blank" rel="noopener noreferrer" style="background:#06c755;color:#fff;padding:11px 20px;border-radius:999px;text-decoration:none;font-weight:900">💬 LINE 一鍵諮詢（預填開場白）</a>
<button type="button" onclick="navigator.clipboard&&navigator.clipboard.writeText('service@fincodetech.com').then(()=>{{this.textContent='✅ 已複製，貼到您的信箱寄出即可'}})" style="padding:11px 18px;border-radius:999px;font-weight:900;cursor:pointer;border:0">📋 一鍵複製信箱 service@fincodetech.com</button>
<span style="color:#bbf7d0;font-weight:800">工作日 4 小時內回覆</span></div>
<header><div class="logo">{icon} {name} <span>{en}</span></div>
<nav>
<a href="#home" data-p="home" class="on">🏠 首頁</a>
<a href="#services" data-p="services">🧩 功能服務</a>
<a href="#dashboard" data-p="dashboard">📊 儀表板</a>
<a href="#cases" data-p="cases">🏆 成功案例</a>
<a href="#pricing" data-p="pricing">💰 方案價格</a>
<a href="#contact" data-p="contact">💬 聯絡我們</a>
</nav></header>
<main>
<section class="page on" id="home">
<div class="hero"><span class="tag">{industry}專用系統範例</span><h1>{hero}</h1><p>{sub}</p>
<a class="btn" href="#dashboard">📊 看儀表板範例 →</a>
<a class="btn" style="background:transparent;color:#fff;border:2px solid #fff;margin-left:10px" href="#contact">💬 免費諮詢</a>
<div class="mock"><div class="mockbar"><span></span><span></span><span></span><b>{name} 營運總覽</b></div>
<div class="mockgrid">{mock_kpis}</div>
<div class="mockbars">{mock_bars}</div></div>
<div class="trust">✅ 成功合作客戶案例 100+　✅ 30/40/30 分期付款　✅ 7 個工作天驗收　✅ 遠端服務全台　✅ 先看演示再決定</div></div>
<div class="grid">{kpi_cards}</div>
<h2 style="margin-top:36px">{industry}老闆最痛的 3 件事</h2><div class="grid">
<div class="card pain"><h3>😫 資料散落各處</h3><p>Excel、紙本、LINE 群組各一份，月底彙整到半夜，數字還對不起來。</p></div>
<div class="card pain"><h3>😖 問題太晚發現</h3><p>異常、延遲、成本爆掉，等報表出來已經來不及補救。</p></div>
<div class="card pain"><h3>😩 關鍵人員綁死</h3><p>只有某個人會做報表，他請假，全公司就停擺。</p></div></div>
<div class="card solve"><h3>💡 {name} 一次解決</h3><p>資料自動彙整、異常即時警示、權限分級誰都能接手。老闆打開手機，{industry}營運狀況一目了然，把時間拿回來做生意。</p></div>
<h2 style="margin-top:36px">為什麼選擇{name}？</h2>
<p class="sub">由 FINCODE 報表管家科技工作室客製開發，成功合作客戶案例 100+。先看演示、再聊需求，快速小工具 NT$5,000 起，付款 30/40/30、7 個工作天驗收。</p>
<div class="grid">{service_cards}</div>
<h2 style="margin-top:36px">導入流程</h2><div class="grid">
<div class="card"><h3>1️⃣ 免費諮詢</h3><p>聊聊{industry}目前最痛的流程與報表問題</p></div>
<div class="card"><h3>2️⃣ 看演示報價</h3><p>先看範例站與儀表板，確認功能再報價</p></div>
<div class="card"><h3>3️⃣ 客製開發</h3><p>依您的欄位、流程、權限量身打造</p></div>
<div class="card"><h3>4️⃣ 上線陪跑</h3><p>7 個工作天驗收、教學文件、後續維護支援</p></div></div>
<h2 style="margin-top:36px">客戶怎麼說</h2><div class="grid">
<div class="card"><h3>⭐⭐⭐⭐⭐</h3><p>「以前月底彙整要三天，現在打開儀表板就好，省下的人力直接拿去接單。」</p><p class="up">— {industry}業者</p></div>
<div class="card"><h3>⭐⭐⭐⭐⭐</h3><p>「不用換掉原本的 Excel，系統自動串接，員工零學習成本就上手。」</p><p class="up">— 營運主管</p></div>
<div class="card"><h3>⭐⭐⭐⭐⭐</h3><p>「價格透明、進度看得到，從諮詢到上線都很專業。」</p><p class="up">— 公司負責人</p></div></div>
</section>
<section class="page" id="cases"><h2>成功案例</h2><p class="sub">FINCODE 成功合作客戶案例 100+，以下為{industry}導入成效範例。</p><div class="grid">
<div class="card"><div class="kpi">-72%</div><h3>報表彙整時間</h3><p>人工彙整改自動產生，每月省下 40+ 小時</p></div>
<div class="card"><div class="kpi">+18%</div><h3>營運效率</h3><p>瓶頸即時警示，主管當天就能調整</p></div>
<div class="card"><div class="kpi">99.6%</div><h3>資料正確率</h3><p>系統自動檢核，減少人工輸入錯誤</p></div>
<div class="card"><div class="kpi">7 天</div><h3>快速上線</h3><p>小工具一週交付，邊用邊擴充功能</p></div></div>
<h2 style="margin-top:32px">常見問題</h2><div class="grid">
<div class="card"><h3>需要換掉現有系統嗎？</h3><p>不用。可串接 Excel、Google Sheets、既有資料庫或 API，逐步升級。</p></div>
<div class="card"><h3>員工不會用怎麼辦？</h3><p>介面依角色設計，附教學文件與遠端教學，老闆版只看重點數字。</p></div>
<div class="card"><h3>資料安全嗎？</h3><p>權限分級、登入驗證、定期備份，訪客與登入者功能嚴格區分。</p></div>
<div class="card"><h3>可以先做小工具嗎？</h3><p>可以。NT$5,000 起先解決最痛的一張報表，再擴充成完整系統。</p></div></div></section>
<section class="page" id="services"><h2>功能服務</h2><p class="sub">{industry}最需要的功能，一次整合，不用再東拼西湊 Excel。</p><div class="grid">{service_cards}</div></section>
<section class="page" id="dashboard"><h2>📊 營運儀表板</h2><p class="sub">即時數據範例（示範資料），實際系統可串接您的資料庫、Excel 或 API 自動更新。</p>
<div class="grid" style="margin-bottom:20px">{kpi_cards}</div>
<div class="card" style="margin-bottom:20px"><b>期間切換：</b>
<button class="btn" style="background:{primary};color:#fff;margin:6px" onclick="setRange(1,this)">本週</button>
<button class="btn" style="margin:6px" onclick="setRange(1.18,this)">本月</button>
<button class="btn" style="margin:6px" onclick="setRange(0.86,this)">上月</button>
<span class="up" id="rangeNote">目前顯示：本週</span></div>
<div class="chartbox"><canvas id="chart" height="110"></canvas></div>
<div class="grid" style="margin-bottom:20px"><div class="chartbox" style="margin:0"><h3>占比分析</h3><canvas id="chart2" height="180"></canvas></div>
<div class="card"><h3>🔔 即時警示</h3><p>⚠️ 有 2 個項目接近警戒值，建議今日處理</p><p style="margin-top:10px">✅ 本週目標達成率 94%，表現優於上週</p><p style="margin-top:10px">📈 趨勢向上，預估月底可超標 6%</p>
<button class="btn" style="background:{primary};color:#fff" onclick="exportCSV()">⬇️ 匯出明細 CSV</button>
<button class="btn" style="margin-left:8px" onclick="window.print()">🖨️ 列印報表</button></div></div>
<input placeholder="🔍 搜尋下方明細（輸入關鍵字即時篩選）" oninput="filterRows(this.value)">
<table id="detailTable"><tr><th>項目</th><th>內容</th><th>狀態</th><th>備註</th></tr>{rows}</table>
</section>
<section class="page" id="pricing"><h2>方案價格</h2><p class="sub">價格透明，先免費諮詢再報價，不綁約、不灌水。</p><div class="grid">{price_cards}</div></section>
<section class="page" id="contact"><h2>聯絡我們</h2><p class="sub">想做一套屬於您的{industry}系統？填表或加 LINE 免費諮詢。</p>
<div class="card"><input placeholder="您的姓名"><input placeholder="聯絡電話或 Email">
<select><option>想了解：{industry}系統</option><option>快速小工具</option><option>部門系統</option><option>完整系統</option></select>
<textarea rows="4" placeholder="請描述您的需求…"></textarea>
<button class="btn" style="background:{primary};color:#fff" onclick="alert('範例表單：正式版會寄到 FINCODE 信箱並存入後台')">送出諮詢</button>
<p style="margin-top:16px">💬 LINE 官方帳號 @287fhtuv：<a href="https://line.me/R/ti/p/@287fhtuv">https://line.me/R/ti/p/@287fhtuv</a><br>🌐 官網：<a href="https://fincodetech.com">fincodetech.com</a></p></div>
</section>
</main>
<div class="stickycta"><span>想做一套{industry}系統？先免費聊聊 👉</span>
<a href="https://line.me/R/ti/p/@287fhtuv">💬 LINE 免費諮詢</a><a href="https://fincodetech.com">🌐 fincodetech.com</a></div>
<footer>{icon} {name}｜{industry}系統範例，由 <a href="https://fincodetech.com">FINCODE 報表管家科技工作室</a> 設計開發 · <a href="../">← 回十大行業總覽</a></footer>
<script>
function showPage(){{let id=(location.hash||'#home').slice(1);if(!document.getElementById(id))id='home';
document.querySelectorAll('.page').forEach(p=>p.classList.toggle('on',p.id===id));
document.querySelectorAll('nav a').forEach(a=>a.classList.toggle('on',a.dataset.p===id));
window.scrollTo({{top:0}})}}
window.addEventListener('hashchange',showPage);showPage();
window._chart=window.Chart?new Chart(document.getElementById('chart'),{{type:'bar',data:{{labels:['週一','週二','週三','週四','週五','週六','週日'],
datasets:[{{label:'{chart_label}',data:{chart},backgroundColor:'{primary}',borderRadius:8,yAxisID:'y'}},
{{label:'{chart2_label}',data:{chart2},type:'line',borderColor:'{accent}',backgroundColor:'{accent}',tension:.35,yAxisID:'y1'}}]}},
options:{{responsive:true,scales:{{y:{{position:'left'}},y1:{{position:'right',grid:{{drawOnChartArea:false}}}}}}}}}}):null;
if(window.Chart)new Chart(document.getElementById('chart2'),{{type:'doughnut',data:{{labels:['主要業務','成長業務','其他'],datasets:[{{data:[58,27,15],backgroundColor:['{primary}','{accent}','#94a3b8']}}]}},options:{{responsive:true}}}});
function exportCSV(){{let rows=[...document.querySelectorAll('#detailTable tr')].map(r=>[...r.cells].map(c=>c.textContent).join(',')).join('\\n');
let a=document.createElement('a');a.href=URL.createObjectURL(new Blob(['\ufeff'+rows],{{type:'text/csv'}}));a.download='{slug}-report.csv';a.click()}}
const BASE1={chart},BASE2={chart2};
function setRange(m,btn){{_chart.data.datasets[0].data=BASE1.map(v=>Math.round(v*m*100)/100);
_chart.data.datasets[1].data=BASE2.map(v=>Math.round(v*(m===1?1:(m>1?1.04:0.96))*100)/100);_chart.update();
document.getElementById('rangeNote').textContent='目前顯示：'+btn.textContent}}
function filterRows(q){{document.querySelectorAll('#detailTable tr').forEach((r,i)=>{{if(i===0)return;
r.style.display=r.textContent.includes(q)?'':'none'}})}}
</script><div style="max-width:980px;margin:auto;padding:0 5%"><section class="fincode-assurance" data-v2-2026-12-27 aria-label="安心合作承諾" style="background:#131e33;color:#e8eefc;border:1px solid #24365c;border-radius:14px;padding:16px 20px;margin:16px 0;line-height:1.8;text-align:left">
  <h3 style="margin:0 0 8px">安心合作承諾（無痛導入、資料不外洩）</h3>
  <ul style="margin:0;padding-left:20px">
    <li><strong>本機／瀏覽器優先：</strong>多數工具可直接在您的內網或本機執行，原始報表資料無需上傳至外部伺服器。</li>
    <li><strong>驗收與付款透明：</strong>標準 30 / 40 / 30 分期，交付後享 7 個工作天驗收期 與 30 天免費保固。</li>
    <li><strong>資安保障：</strong>開發僅使用脫敏假資料，結案後 7 日內銷毀測試樣本，支援簽署正式 NDA。</li>
  </ul>
  <p style="margin:10px 0 0"><a href="https://fincodetech.com/security/">🔗 查看完整資料安全與保密聲明</a>　｜　<a href="https://fincodetech.com/quote/">下載標準報價與驗收邊界說明</a></p>
</section></div></body></html>"""

EXTRA=[("行動 App / 手機版","主管與員工手機隨時查看、即時通知"),("權限分級管理","老闆、主管、員工看到不同資料"),("Excel / API 串接","舊資料匯入、與既有系統自動同步"),("自動報表寄送","日報、週報、月報定時寄到信箱與 LINE")]
for idx,s in enumerate(SITES):
    s['services']=s['services']+EXTRA
    s['layout']=idx%3
    s['mock_kpis']=''.join(f'<div><small>{k[0]}</small><b>{k[1]}</b></div>' for k in s['kpis'])
    mx=max(s['chart']); s['mock_bars']=''.join(f'<i style="height:{int(v/mx*100)}%"></i>' for v in s['chart'])
    s['kpi_cards']=''.join(f'<div class="card"><p>{k[0]}</p><div class="kpi">{k[1]}</div><div class="up">{k[2]}</div></div>' for k in s['kpis'])
    s['service_cards']=''.join(f'<div class="card"><h3>{x[0]}</h3><p>{x[1]}</p></div>' for x in s['services'])
    s['rows']=''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in s['rows'])
    s['price_cards']=''.join(f'<div class="card"><h3>{p[0]}</h3><div class="price">{p[1]}</div><p>{p[2]}</p><button class="btn" style="background:{s["primary"]};color:#fff" onclick="go(null,\'contact\')">免費諮詢</button></div>' for p in s['price'])
    s['chart']=json.dumps(s['chart']); s['chart2']=json.dumps(s['chart2'])
    d=os.path.join(BASE,s['slug']); os.makedirs(d,exist_ok=True)
    open(os.path.join(d,'index.html'),'w',encoding='utf-8').write(TPL.format(**s))
    print('built',s['slug'])

cards=''.join(f'''<a class="card" href="{s['slug']}/"><div class="icon">{s['icon']}</div><h3>{s['name']}</h3><p class="ind">{s['industry']} · {s['style']}</p><p>{s['hero']}</p><span class="go">進入範例站 →</span></a>''' for s in SITES)
hub=f"""<!DOCTYPE html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>十大行業系統範例｜FINCODE 報表管家科技工作室</title><style>
*{{box-sizing:border-box;margin:0;font-family:"Noto Sans TC","PingFang TC","Microsoft JhengHei",sans-serif}}
body{{background:#0b1220;color:#e8eefc}} header{{text-align:center;padding:64px 5% 36px}}
h1{{font-size:clamp(30px,5vw,54px);margin-bottom:14px}} h1 span{{color:#f59e0b}}
header p{{color:#93a4c4;font-size:18px;line-height:1.8;max-width:760px;margin:auto}}
.grid{{max-width:1180px;margin:auto;padding:20px 5% 60px;display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:20px}}
.card{{background:#131e33;border:1px solid #24365c;border-radius:20px;padding:28px;color:#e8eefc;text-decoration:none;transition:.2s}}
.card:hover{{transform:translateY(-5px);border-color:#f59e0b}} .icon{{font-size:44px;margin-bottom:12px}}
.card h3{{font-size:22px;margin-bottom:6px}} .ind{{color:#f59e0b;font-weight:800;margin-bottom:10px}}
.card p{{color:#93a4c4;line-height:1.7}} .go{{display:inline-block;margin-top:16px;color:#60a5fa;font-weight:900}}
footer{{text-align:center;padding:34px;color:#93a4c4}} footer a{{color:#f59e0b;font-weight:800;text-decoration:none}}
</style></head><body><div data-v2-2026-12-27 style="display:flex;flex-wrap:wrap;gap:8px;justify-content:center;align-items:center;padding:12px 5%;background:#0f2a1d;text-align:center"><a href="https://line.me/R/oaMessage/%40287fhtuv/?%E6%82%A8%E5%A5%BD%EF%BC%8C%E6%88%91%E6%83%B3%E8%AB%AE%E8%A9%A2%20FINCODE%20%E5%A0%B1%E8%A1%A8%E8%87%AA%E5%8B%95%E5%8C%96%EF%BC%8F%E5%84%80%E8%A1%A8%E6%9D%BF%EF%BC%8C%E7%94%A2%E6%A5%AD%E5%88%A5%EF%BC%9A%EF%BC%BF%EF%BC%BF%EF%BC%8C%E7%9B%AE%E5%89%8D%E7%97%9B%E9%BB%9E%EF%BC%9A%EF%BC%BF%EF%BC%BF" target="_blank" rel="noopener noreferrer" style="background:#06c755;color:#fff;padding:11px 20px;border-radius:999px;text-decoration:none;font-weight:900">💬 LINE 一鍵諮詢（預填開場白）</a><button type="button" onclick="navigator.clipboard&&navigator.clipboard.writeText('service@fincodetech.com').then(()=>{{this.textContent='✅ 已複製，貼到您的信箱寄出即可'}})" style="padding:11px 18px;border-radius:999px;font-weight:900;cursor:pointer;border:0">📋 一鍵複製信箱 service@fincodetech.com</button><span style="color:#bbf7d0;font-weight:800">工作日 4 小時內回覆</span></div><header><h1>🏆 十大行業系統範例<br><span>FINCODE 報表管家科技工作室</span></h1>
<p>十個行業、十種專業風格，每站都有多頁式網站 + 營運儀表板。成功合作客戶案例 100+，快速小工具 NT$5,000 起，免費諮詢、遠端服務。</p></header>
<div class="grid">{cards}</div>
<footer>🌐 <a href="https://fincodetech.com">fincodetech.com</a> · 💬 LINE 官方帳號 @287fhtuv <a href="https://line.me/R/ti/p/@287fhtuv">加好友免費諮詢</a> · 📘 <a href="https://www.facebook.com/fincodetech.tw">粉絲專頁</a></footer>
<div style="max-width:980px;margin:auto;padding:0 5%"><section class="fincode-assurance" data-v2-2026-12-27 aria-label="安心合作承諾" style="background:#131e33;color:#e8eefc;border:1px solid #24365c;border-radius:14px;padding:16px 20px;margin:16px 0;line-height:1.8;text-align:left">
  <h3 style="margin:0 0 8px">安心合作承諾（無痛導入、資料不外洩）</h3>
  <ul style="margin:0;padding-left:20px">
    <li><strong>本機／瀏覽器優先：</strong>多數工具可直接在您的內網或本機執行，原始報表資料無需上傳至外部伺服器。</li>
    <li><strong>驗收與付款透明：</strong>標準 30 / 40 / 30 分期，交付後享 7 個工作天驗收期 與 30 天免費保固。</li>
    <li><strong>資安保障：</strong>開發僅使用脫敏假資料，結案後 7 日內銷毀測試樣本，支援簽署正式 NDA。</li>
  </ul>
  <p style="margin:10px 0 0"><a href="https://fincodetech.com/security/">🔗 查看完整資料安全與保密聲明</a>　｜　<a href="https://fincodetech.com/quote/">下載標準報價與驗收邊界說明</a></p>
</section></div></body></html>"""
open(os.path.join(BASE,'index.html'),'w',encoding='utf-8').write(hub)
readme="# FINCODE 十大行業系統範例\n\n十個行業、十種專業風格，每站多頁式（首頁/功能/儀表板/價格/聯絡）+ Chart.js 儀表板。\n\n"+'\n'.join(f"- {s['icon']} {s['name']}（{s['industry']}）：`{s['slug']}/`" for s in SITES)+"\n\n由 FINCODE 報表管家科技工作室設計：https://fincodetech.com ｜ LINE @287fhtuv\n"
open(os.path.join(BASE,'README.md'),'w',encoding='utf-8').write(readme)
print('hub done')
