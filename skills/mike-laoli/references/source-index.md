# 麦克老李 YouTube Source Index

Channel found: `麦克老李`

Channel handle: `@mikelaoli-cn`

Channel ID: `UCaA2cfCpytaARHcNcApboSw`

Channel URL: https://www.youtube.com/@mikelaoli-cn

Observed on 2026-05-31: 62 public videos, about 6.58K subscribers in the captured channel metadata.

## Transcript Capture Note

I attempted to retrieve YouTube transcripts/captions on 2026-05-31. The channel video index was retrieved successfully with `yt-dlp`. A lightweight page check found caption tracks on 24 of 62 public videos and no caption tracks on 38 videos. Full transcript text was successfully downloaded for 6 videos before repeated `timedtext` requests began returning HTTP 429.

During skill preparation, a local download + ASR workflow was run with `faster-whisper` small model for content that the preparer had authorization to process. Result:

- 61 of 62 public videos were locally downloaded and ASR-transcribed.
- Raw ASR artifacts were kept as local intermediate files and are not included in this repository.
- The successful raw ASR corpus is about 226,953 characters.
- Video #62, [權威服從實驗｜掌握這些你也可以迅速建立權威！](https://www.youtube.com/watch?v=fXxVQbRFMUA), was not downloaded/transcribed because YouTube returned `Sign in to confirm you’re not a bot`. The remaining path is to rerun with a working user-authorized cookie source or browser session.

Quality caveats:

- ASR is usable for theme extraction, not authoritative quotation.
- Some English or mixed Chinese/English videos are noisy because the bulk run used Chinese language forcing. Rerun those with `--language auto` for higher fidelity if exact wording matters.
- Several short clips have low text length; treat them as topic signals rather than complete notes.
- Do not treat this file as a complete transcript archive.

The skill intentionally stores only distilled methods and source URLs, not full transcripts.

## Video Index

| # | Video |
|---:|---|
| 1 | [为什么一开会你就"大脑死机"？前亚马逊总监教你一个反直觉的破解法](https://www.youtube.com/watch?v=0WEGa2iaDm8) |
| 2 | [你为什么工作努力升职却没你的份？为什么传统教育观念让我们在海外职场止步不前？前Amazon Director亲授八年四次升职经验](https://www.youtube.com/watch?v=nz78ywbbJ5A) |
| 3 | [(续篇) 怎么在大厂Reorg中保护自己？哪些雷要避开？前Amazon Director免费课教你在Reorg中立不败之地](https://www.youtube.com/watch?v=bctvMmkk6no) |
| 4 | [怎么在大厂Reorg中保护自己？哪些雷要避开？前Amazon Director免费课教你在Reorg中立不败之地](https://www.youtube.com/watch?v=VdDjwuzmlIY) |
| 5 | [前Amazon Director反向教学 - 被抢功之后的怎么拿回自己的Credit｜被同事在会上抢功了怎么办?｜英文职场总是被同事压一头？](https://www.youtube.com/watch?v=ImnYThfY-u8) |
| 6 | [明明关系不错，确总被外国同事背刺?｜为什么我们在外国同事关系上频频踩雷？｜跟跟同事相处的最佳模式是什么？｜前Amazon Director亲授同事关系入门](https://www.youtube.com/watch?v=E-iX3CO86f8) |
| 7 | [谁对你的职业生涯有一票否决权?｜为什么我门在隔级关系上频频踩雷？｜同事总是多管闲事的背后原因是什么？｜前Amazon Director亲授隔级老板向上管理入门](https://www.youtube.com/watch?v=rJkDFsore1I) |
| 8 | [团队culture有毒，怎么向skip level反应才不反噬｜前Amazon Director亲授Office Politics生存技能｜向隔级老板告状，为啥99%都没用？](https://www.youtube.com/watch?v=IKn7tBGcuo0) |
| 9 | [跟C- Level开会语无伦次，逻辑混乱？这几个技巧可以帮助你度过难关](https://www.youtube.com/watch?v=7pCQJxH5e2I) |
| 10 | [原来这些习惯都在传递“随意拿捏我”的信号｜海外职场社交怎么不被当成工具人｜友敌工具三角](https://www.youtube.com/watch?v=v2OWTktPeqc) |
| 11 | [上帝视角：隔级下属为了争宠互踩背刺，我全程看戏](https://www.youtube.com/watch?v=8Sqxclplnws) |
| 12 | [跟外籍同学/同事/客户聊天紧张？｜跟新加坡建国总理学破局心态｜华人高管教你英文沟通](https://www.youtube.com/watch?v=uylTpBLxzPE) |
| 13 | [你还在因为不会Networking而被困在现在的公司受窝囊气吗？｜油管大神Networking Framework解析](https://www.youtube.com/watch?v=bz219aLoUfo) |
| 14 | [北美总监教你开会｜外企开会如何优雅回怼](https://www.youtube.com/watch?v=IJcJILln5mI) |
| 15 | [亚马逊前高管聊升职｜开会控场术](https://www.youtube.com/watch?v=t48jgf9vMOw) |
| 16 | [北美高管聊升职｜功劳在会上被抢？3招教你优雅回怼](https://www.youtube.com/watch?v=jQ_MEWKOM3Q) |
| 17 | [英文职场说不上话没有话语权怎么解｜这招让我在亚马逊升职4次到Director](https://www.youtube.com/watch?v=hTiAxgJKXQE) |
| 18 | [工作上怎么保住自己的功劳｜保Credit指南](https://www.youtube.com/watch?v=9-DkGL7qiuQ) |
| 19 | [明明英语还行，为什么一到Networking就哑巴｜Networking究竟有用吗？｜海外职场求职｜Networking技巧，心态](https://www.youtube.com/watch?v=YYZFLynEtbQ) |
| 20 | [为什么主动要反馈反而害了你？前亚马逊总监教你1:1正确提问法 / 职场英语话术](https://www.youtube.com/watch?v=YR-wbRp8o3Y) |
| 21 | [英文职场开会道歉=你在帮老板写你的“PIP”](https://www.youtube.com/watch?v=AMr0GooNTI0) |
| 22 | [别学Public Speaking了，你真正缺的是这个！](https://www.youtube.com/watch?v=lpRrjMLmZH0) |
| 23 | [这样Networking会反噬你的求职机会｜北美高管教你打破求职networking僵局](https://www.youtube.com/watch?v=mbCqv5YB2LA) |
| 24 | [事事秒回=打杂｜别让“好心”让你变成工具人｜北美高管说点你不爱听的](https://www.youtube.com/watch?v=9xUd6xjN-BQ) |
| 25 | [这种“努力”正在让你边缘化｜停止自嗨式工作｜北美高管教你拿回核心资源](https://www.youtube.com/watch?v=u11pLY-B6wU) |
| 26 | [老板空降之后别踩这个坑｜逆风翻盘已经紧张的老板关系｜高管教你拿回底牌](https://www.youtube.com/watch?v=Ahx9Zzzv0PA) |
| 27 | [这种“好心”在反噬你的职业生涯｜审批过100份升职报告后的职业信息差｜北美总监揭秘](https://www.youtube.com/watch?v=IhcrZQx2quk) |
| 28 | [90%的海外华人踩的坑｜习惯性客气在英文职场被轻视｜北美高管视角](https://www.youtube.com/watch?v=N5ojuJzgMMg) |
| 29 | [这个文化习惯在阻止你的升职｜跨越华人的中式“礼貌陷阱”｜北美高管视角](https://www.youtube.com/watch?v=i1GADTJpGII) |
| 30 | [90%的人都踩坑！北美总监拆解大厂绩效考核](https://www.youtube.com/watch?v=UXyF2oecY4Q) |
| 31 | [亚麻L8：3分钟教你把职场危机变晋升提速器](https://www.youtube.com/watch?v=ql-pZ18CuDE) |
| 32 | [北美大厂高管：为什么我不建议你读完每一本书？](https://www.youtube.com/watch?v=AXZ3B1cN_0U) |
| 33 | [北美总监视角：职场博弈，拼的是谁有“场外指导”](https://www.youtube.com/watch?v=SFUUnbaPM5w) |
| 34 | [这个习惯在阻碍你的升职：总想等老板来教你](https://www.youtube.com/watch?v=ih7f4jn78ZY) |
| 35 | [北美总监采访：从“怕升人”到“晋升机器”转变](https://www.youtube.com/watch?v=DB88_dLyM_o) |
| 36 | [北美总监视角：3分钟教你解决开会焦虑](https://www.youtube.com/watch?v=n5RgmftQyXU) |
| 37 | [亚麻L8：3分钟拿回职场发言权](https://www.youtube.com/watch?v=f9_I22aKsfc) |
| 38 | [北美大厂高管：和C-Level开会的保命指南](https://www.youtube.com/watch?v=6NwpNxgFMTI) |
| 39 | [北美大厂高管：老板见你开心，为何不提拔你？](https://www.youtube.com/watch?v=3i560nDIdZo) |
| 40 | [北美科技高管：你以为在汇报，其实在被边缘化](https://www.youtube.com/watch?v=1gSZXk_txKY) |
| 41 | [我从NG到Director，我只做对了这3件事](https://www.youtube.com/watch?v=4hK33YUSctY) |
| 42 | [北美高管自述海外职场晋升底层逻辑](https://www.youtube.com/watch?v=Z-1GQW7Gkr0) |
| 43 | [海外职场这样开口谈升职，老板没法拒。](https://www.youtube.com/watch?v=SyjqDVjx4Ow) |
| 44 | [前亚麻L8揭秘海外职场升职会讨论什么](https://www.youtube.com/watch?v=3o3pVgouSaY) |
| 45 | [亚马逊L8视角-跨越华人的中式“礼貌陷阱”](https://www.youtube.com/watch?v=MLiIMKDhuyA) |
| 46 | [记住这六个名字，橄榄球小白也能Small Talk](https://www.youtube.com/watch?v=p8A_Em0lsTY) |
| 47 | [怎么应对不尊重你的人](https://www.youtube.com/watch?v=BrlIREdhtY4) |
| 48 | [北美高管对谈原美国下属：老板不信任怎么转变？](https://www.youtube.com/watch?v=Rc_gyBp441Q) |
| 49 | [全英视频：科技大厂总是组织重组？用这个框架从容度过Reorg](https://www.youtube.com/watch?v=PB9QmZYBxfo) |
| 50 | [印度下属怎么向上管理华人老板](https://www.youtube.com/watch?v=GuLb1W_EQdU) |
| 51 | [我的美国下属怎么向上管理我？（附免费课）](https://www.youtube.com/watch?v=6cvMNtyAlNo) |
| 52 | [承诺和一致性](https://www.youtube.com/watch?v=MwZHUhSf13E) |
| 53 | [Reorg中跟新老板建立信任](https://www.youtube.com/watch?v=Lx6K4ZyF6wc) |
| 54 | [如何應對和老闆的意見分歧？功勞被同事搶走怎麼辦？資深管理者分享實用策略｜粉絲問答Q&A（下）｜ft.達姐 & 麥克老李](https://www.youtube.com/watch?v=nNR6_cxVu5Y) |
| 55 | [「職場廢話力」也是一種本事？北美總監親授：在灰色地帶不迷失的生存心法！](https://www.youtube.com/watch?v=ZtkDckbXv9o) |
| 56 | [救命啊！同事的「話術泡沫」又臭又長...偷學北美總監的「終結廢話」絕招！](https://www.youtube.com/watch?v=9I5-oL6ktiw) |
| 57 | [海外留學、工作必看！聽不懂同事的「黑話」怎麼辦？北美高層教你從一臉茫然到完全精通！](https://www.youtube.com/watch?v=MdROA1LV48M) |
| 58 | [海外留學、工作必備！覺得被冒犯又怕是自己想太多？華裔高層教你分辨惡意玩笑！](https://www.youtube.com/watch?v=dPzAyKXD9DA) |
| 59 | [如何優雅應對「小圈圈對話」？這套美國職場生存術超實用！](https://www.youtube.com/watch?v=B52XoeEBcjI) |
| 60 | [中美精英的「破冰」底層邏輯 — 告別職場「尬聊」](https://www.youtube.com/watch?v=ndWifcI1jtc) |
| 61 | [西方職場幽默感是雙刃劍？母語者也有聽不懂的詞？不再尷尬！職場英文溝通術：輕鬆融入同事對話，聽懂內部梗和笑話｜粉絲問答Q&A（上）](https://www.youtube.com/watch?v=LjvhURMNSYg) |
| 62 | [權威服從實驗｜掌握這些你也可以迅速建立權威！](https://www.youtube.com/watch?v=fXxVQbRFMUA) |
