# B_逻辑衔接范式.md（冷启动种子 v2.15.0）

> **这是什么**：从累积库蒸馏出的**可操作种子**——每条只留骨架句、判据、不适用边界与现象诊断，**已剥除原文引句与 PMID**（那部分属训练证据，须由使用者自行累积）。
> **为什么这样发**：让技能**开箱即可润色**，不必先跑几周训练；训练只做增量，编号从本文件末尾继续。原文引句层不随包分发，避免大段逐字复制他人论文。
> **用法**：直接对着条目改稿（`判据`一栏即改稿动作）；训练新条目时补齐「原文引句 + PMID + F/I/H」三层后再追加编号，不得只摘骨架。
> 条目数：**36**。

---

**B-01｜"已试过→不够→所以缺什么"的三段过渡**（取代 Furthermore/Moreover 堆叠）
- 衔接手段**：`However` → `Despite…none` → `Therefore`。只有 **3 个连接词跨 4 步**，且每个连接词承担**不同逻辑功能**（转折 / 让步+否定 / 结论）。

**B-02｜让步-反驳结构**（比"however"更精确）
- 为什么强**：`However` 后面跟的不是"但还不够"，而是**一个具体的差异事实**（TIME 组成不同），再接 `Thus` 推出研究必要性。这条链让"为什么必须重做"变成可检验的推理，而非态度。
- AI 常错法**：`However, its role in HCC remains unclear.`——用"不清楚"充当转折，等于没有转折。
- 可迁移规则**：`However` 之后必须是**事实句**（可引用），不是**状态句**（unclear/limited/poorly understood）。

**B-03｜结果段内部：并列 → 拎出 → 抬升**
- 衔接手段**：`Crucially` 一个词完成"从并列到承重"的层级切换。
- AI 常错法**：所有结果用 `Additionally` 平铺，读者无法判断哪个是主结论；或反过来每条都加 `Importantly`，等于没有重点。
- 可迁移规则**：全文只用**一次** `Crucially`/`Most importantly`，且必须给承重结论；其余结果并列时不加连接词。

**B-04｜反面发现用 `Conversely` 单句承担，不与 However 混用**
- 为什么强**：正面机制与反面机制各占一句，中间只用 `Conversely` 一个词切换；不写"On the one hand / On the other hand"，也不在反面句前再加 `However`。
- AI 常错法**：`However, on the other hand, it should also be noted that fibrotic processes may impede…`（三个转折词叠加，句子失去方向）。
- 可迁移规则**：一篇文章只允许出现**一个** `Conversely`，且必须用在"正—反"机制对照处；`However` 留给"让步—反驳"，两者不连用。核查判据：`Conversely` 出现次数 ≤1，且其后一句不含 `However`/`Nevertheless`。

**B-04′｜三层递进反驳：每段只否掉上一层的一个具体能力**
- 为什么强：读者读完三段得到一条清晰的"逐层收窄"路径，gap 不是被宣布的，是被推出来的。
- 可迁移规则**：引言连续反驳 ≥3 段时，转折词须**互不重复**（However / Although / yet / In contrast 择三），且每段末句必须点名"缺的那一层"的具体名称。核查判据：三段转折词去重后 ≥3 种；每段末句含 ≥1 个具名层名（protein / PTM / spatial / metabolite…）。

**B-05｜句内对照用 `whereas`，句间正反切换才用 `Conversely`；两者不混用、不叠加**
- 可迁移规则**：① 两个对象、同一终点、方向相反 → **一句 `whereas` 收掉**；② 前一句已完整否掉某事、下一句要立正面结论 → **句首 `Conversely` 一次**；③ 同一段内 `whereas` 与 `Conversely` 不同时出现；④ `Conversely` 后一句不得再带 `However / Nevertheless`。

**B-06｜Discussion 段间过渡用"话题切换＋重复关键名词"，句首连接词可有可无**
- 为什么强**：Discussion 的段落不是"论点的并列"而是"对象的复现"。连接词只能说明"这里要转折"，名词复现能说明"转的还是这件事"。
- 可迁移规则**：① Discussion 每段首句必须含 ≥1 个前段出现过的**关键名词**（对象名/分子名/队列名）；② 段首转折词全段 ≤2 次，且只在"立场反转"处用（如从本文结果转到他人矛盾结果）；③ 段数 >5 时，第 1 段末句应给出后续段的顺序预告（41457077 ¶1 末即以结果链顺序列出，后文按序展开）。

**B-07｜"仅一项研究"式计数缺口，比"研究较少"更能定位**
- 为什么强：`only one` 是可核事实（数得出来），`few studies` 是不可核判断。且它**自带缺口**：唯一的那个研究用了低分辨率方法，缺口就是"换分辨率"。
- 可迁移规则**：能用"计数"就不用"程度词"；写 `only one / two of the three` 时必须随后给出该研究的**方法与局限**，否则计数无意义。

**B-08｜三段之间的承接不靠连接词，靠"证据层级差"（人源观察 → 跨体系比较 → 细胞定位）**
- 为什么强：`Despite X` 每出现一次，就同时给出"预期"与"实际"两层信息；连接词只给关系，`Despite` 给的是内容。
- 可迁移规则：**当相邻两段的差异来自"证据来源不同"（人/动物/细胞系/公共库）时，段首用 `Despite <前一段的结论>` 或 `Against <前一段的体系>`，不用 `Furthermore`。**

**B-09｜"我的结果 vs 他人结果"用 `consistent with` 后置挂靠，不用 `Furthermore` 另起一句**（部位：Discussion 机制解释段）
- 不适用：他人结果与本文**方向相反**时不能用（改 `in contrast to` 并把差异来源写在同一段）。

**B-10｜"让步＋边界"同句：先承认该证据的贡献，再写它不能替代什么**（部位：Discussion 方法学边界段）
- 为什么强：一句话同时完成"我证到了什么"与"我没证到什么"，且**边界紧贴主张**（MP-EVID-03）。若拆成两句（"我们证实了 STING 的作用。此外，cGAMP 不能完全模拟 TACE。"），第二句会被读成免责；合在一句，读者读到的是**范围**。
- 可迁移规则：凡使用替代模型（细胞系代组织、激动剂代手术、小鼠代患者），边界句与该模型的支持句**必须在同一句或相邻句**，不得挪到段落末尾。
- 判据：Discussion 中每出现一次 `model / substitute / mimic / surrogate`，其后 2 句内必须出现 `does not recapitulate / cannot capture / differs from`。
- 不适用：替代模型本身已被同一批作者用第二种模型交叉验证时，边界可缩短为半句（`as noted above`）。

**B-11｜"为什么难"必须先于"我们怎么做"，且各占一句、中间不插文献堆砌**（部位：Introduction 第 2–3 段接缝）
- 为什么强：两句分工干净——前句把"为什么别人做不出来"说完（两条原因并列，各自可核），后句只做一件事：给入口。若把两句合成一句，读者会把"难"读成借口；若在中间插三篇文献，转折就散了。
- 可迁移规则：凡 Introduction 要用代理/替代模型，**难点句与代理句必须相邻，且各只承担一个功能**（难点＝排除"为何还没人做"；代理＝给出"我们怎么做"）。
- 判据：难点句里必须能数出 ≥2 条并列原因（`because … and because …`），代理句里不得再出现 `however/although` 类转折。
- 不适用：目标层本身可直接测量时（如常规生化指标），写"难点"反而显得绕。

**B-12｜Results 段间承接用"目的从句＋方法"，不用"我们接着问了什么"**（部位：Results 小节之间／段首）
- 为什么强：三句各自把"上一段留下什么、这一段要收窄到什么"写在同一句里，读者不需要自己补动机；同时**避免了 `we next asked` 型过程叙事**（MP-RES-09）。
- 可迁移规则：Results 的段首句承担两个功能——承接上一段的多余维度、声明本段的方法；若某段首句只写方法（`We performed X`），该段就失去在论证链中的位置。
- 判据：段首句是否能回答"为什么现在做这一步"；不能则改写为 `To …, we …`。
- 不适用：单段式 Results（整节只有一段）时，段首句承担全书目标，此时不宜用小目的从句，应写整节目的。

**B-13｜Discussion 段间承接用"证据层级差"，不用 `then/next/subsequently`**（部位：Discussion 段间／段首）
- 为什么强：Discussion 的段间推进本质是**证据类型/范围的切换**（本文数据→外部证据→机制→边界），不是操作顺序。用 `then` 会把讨论降级成流程复述（MP-RES-02 的 Discussion 版）。
- 可迁移骨架：`Beyond <本文范围>, <外部证据> supports <同一判断>.`／`At the level of <层面>, …`／`Among <已确立的集合>, <单项> …`。
- 判据：段首句若含 `then/next/subsequently/first we … then we`，或只重复上一段结论而无"范围/层级"变化，判过程叙事残留。
- 不适用：Methods 与 Results 的操作顺序叙述（`then` 在方法链中合法）。

**B-14｜段间用"矛盾"承接：`This apparent … contrasts with …` / `Notably, the observed … contrasts with its reported … roles in …`**（部位：Introduction 段间、Discussion 首段回指）
- 为什么强：这是 Discussion 里**唯一能同时完成"定位本文"与"处理冲突"**的句式；多数 AI 稿写成 `Our findings are consistent with previous studies`，只做一致、不做冲突，读者无法知道本文到底新在哪。
- 可迁移骨架：`The observed <方向> in <本文对象> contrasts with <相反方向> reported in <具名对象>, a discrepancy that may reflect <可测变量>.`
- 判据：Discussion 至少一处出现"与既往相反/不同"的具名句；全文只有 `consistent with` 而无 `contrasts with`，判冲突处理缺失（MP-DISC-02）。
- 不适用：本文结果与既往完全同向且无争议时（此时应写"扩展"：`extends … to <新对象>`），不得为凑句式硬造冲突。

**B-15｜`Despite <已有进展>, <终点> remains <差>, emphasizing the need to <本研究要做的事>`（一句三跳）**（部位：Introduction ¶1 首句）
- 为什么强：AI 稿的常见写法是三句分开——`Great progress has been made. However, the prognosis is still poor. Therefore, new strategies are needed.`——三句都在说同一件事，句间无信息增量。这一句把"进展"压成让步从句，省出的位置给"方向"。
- 可迁移骨架：`Despite <具体进展（点名方法/药类）>, <硬终点> remains <可核状态>, emphasizing the need to <本文方向>。`
- 判据：引言首句若含 `Despite`，则主句必须给**硬终点**（生存率/复发率/响应率），不得给"机制不清"这类软终点（软终点属 C53 的①级缺口，走 `remains poorly defined`）。
- 不适用：本文属机制发现而非临床问题导向时，首句可用"知识缺口"起，不必强行套"进展-仍差"。

**B-新｜跨节承接用 `In addition to <上一节对象>, <本节对象> also <同一失效>`，不用 `The same …`**（部位：Results 节间过渡）
- 判据：两节之间若共享同一"失效/机制/方向"，用 `In addition to`；若只是并列两件事、无共享谓语，用 `Next`／`Separately`，不得硬套。
- 不适用：节间是转折（后节推翻前节）时，`In addition to` 会把矛盾写成累加，须改 `By contrast`／`However`。

**B-16｜"不是重复确认，而是demonstrating"：把增量写成否定—肯定对**（部位：Discussion 第二段定位句）
- 为什么强：多数稿子写 `In this study, we found that …`，读者无法判断哪一句是新增量。此式先用 `does not lie in merely confirming` 把"常识层"排除，再用 `but rather in demonstrating` 落增量，最后用一个 `not A / Instead B` 把增量再具体化一次（从"全局同步"改成"局部过程"）。
- 判据：Discussion 第二段（承接最接近研究之后）若无此句，检查是否变成"文献综述＋我们也一样"；有增量就必须写出被排除的常识层。
- 不适用：本文确实只是重复确认（如多中心验证）时，应写 `confirms and extends to <新人群>`，不得用 `but rather in demonstrating` 抬高。

**B-17｜段间用"分析类型"承接，不用 Furthermore**（部位：Discussion 由基因组转空间/单细胞的过渡）
- 为什么强：上一段是 WES（克隆层），本段换到 ST/snRNA（空间与状态层），用 `Across spatial and single-cell analyses` 一句话交代"换了一层证据"，读者知道这不是重复也不是补充细节。相比 `Furthermore / Moreover`，它承担了**证据层级差**。
- 判据：Discussion 每换一层证据（基因→空间→细胞→功能），段首须出现层级词（`Across … / Beyond … / At the <层> level`）；出现 `Furthermore + 新一层` 即判承接失效。
- 不适用：同一层内的并列结果，不得滥用 `Across`（会造成"换层"假象）。

**B-18｜让步保留旧标准，再给增量（不推翻、只加一层）**（部位：Discussion 临床含义段末）
- 为什么强：诊断类研究最容易被审稿人打"你要取代病理吗"；此式先承认金标准不变，再只说"可能被低估"（`likely under-recognized`），主张范围锁死。
- 判据：凡本文方法触及临床决策，必须有 `While <金标准> remains the standard` 类让步句，且新判断只到"可能漏诊/可能低估"层级。
- 不适用：确有前瞻性结局证据（ sensitivity 提升并改变处置）时，可写 `supports replacing`。

**B-19｜总览段用"与既往做法的差别"承接，不用"本研究很重要"**（部位：Discussion ¶1 第 2–3 句）
- 为什么强：一句话完成"文献定位＋方法差异＋增量"三件事，且把"既往做法"限定为**一种处理方式**（把代谢当均一），不是否定整个领域——审稿人不会觉得被冒犯。
- 判据：Discussion 首段必须有 1 句 `Unlike previous studies that …` 型差别句，且既往做法须带引文；不得写 `To our knowledge, this is the first study …`。
- 不适用：确为领域首篇且检索已证（须给检索式与日期）时，才可用 `first`，并同时给检索范围。

**B-20｜逐层收敛用"同一谓语＋层级状语"承接，不用 Similarly/Furthermore**（部位：Results 层间过渡，多组学/多队列）
- 为什么强：多组学论文的连接词一旦堆起来（Furthermore/Moreover/Additionally）就变成清单；用同一谓语＋层级状语，段落自动形成台阶，且每层都能被单独检索。
- 判据：Results 连续 ≥3 节讲同一对象的逐层分析时，节首必须出现层级状语（`at … resolution／level／layer`），连接词密度应低于同章基线（本篇 8.4/百句，同章中位 8.4）。
- 不适用：节间是并列的不同对象（如两个独立队列各报一次）时，用 `In <cohort>, …` 而非层级状语。

**B-21｜"先给一致、再给增量"的三段式文献对话**（部位：Discussion 与最相关研究对话段）
- 为什么好：把"别人错了"改成"别人只能到那一步"，既避免树敌，又把自己的方法差异变成增量来源；三段各一句，不铺陈。
- 判据：`However` 之后那句的主语必须是**方法或数据层面的限制**，不能是"结论不同"。

**B-22｜用"实验体系差异"承接文献对照，而不是用"我们更好"**（部位：Discussion 与最相关研究对照段）
- 为什么有效：把"差异"落在**体系可及范围**（人源组织 vs 小鼠），不是"谁更准"；审稿人无法反驳"你的样本来源不同"，只能讨论"这层差异值不值"。
- 判据：`While previous studies …` 之后必须出现**体系的具名局限**（物种／取材／时程），且本文侧必须给"因此能看到前人看不到的什么"。缺后者即变成贬低前人。

**B-23｜"两种对立观点→我们的结果支持后者＋两条理由"消解冲突**（部位：Discussion 第 2 段首）
- 为什么有效：冲突不回避、不各打五十大板；用**两条可判别证据**（年龄无关、与严重度相关）站边，读者可自行复核。
- 判据：站边句后必须跟 ≥1 条"能区分 A 与 B"的实测（不能是"我们认为"）；只写"两种观点都存在"＝未消解（MP-DISC-02 反面）。

**B-24｜用"适应证并列"承接第二场景，不用 `In addition` 平推**（部位：Introduction 第 2 段首）
- 为什么有效：前段讲 ICB＋抗血管（系统治疗），本段讲 TACE（局部治疗），`In addition to systemic therapy` **一句把两个治疗层级分开**，读者立刻知道不是并列堆叠而是"层级不同"。同段后文才能自然写"两者联合"。
- 判据：`In addition to X` 的 X 必须是上一段的主题且是**上位/同类概念**；若 X 与后文对象是同层并列，应用 `Similarly`／`By contrast` 而非 `In addition to`。

**B-25｜"反向结果用最短句对偶承接"**（部位：Abstract Results／Results 首段）
- 为什么有效：**正反两半结论用长短差 3.6 倍的句子承接**，读者在视觉上就分出主次；`Conversely` 在此是真转折（同一治疗下的相反空间特征），不是装饰（MP-STYLE-03）。
- 判据：`Conversely` 前后必须是同一变量的相反方向；若前后是不同变量，改 `In contrast` 并补比较对象（MP-RES-03）。

**B-24′｜摘要内的"限定式对比"用 distinct from，不用 additionally（部位：Abstract 结果块末句）**
- 为什么有效：摘要最后一条结果前最容易被写成 `Additionally, we found ...`（累加），而真人用 `distinct from` 把"新增"变成"划界"——同一句话既报结果又防误读（防读者把肿瘤缺氧等同于生理缺氧）。`Notably` 在此是**提示差异的重要性**，不是装饰。
- 判据：摘要末条结果若与既往/生理状态可能混淆，须用 `distinct from／unlike／in contrast to`；用 `Additionally／Furthermore` 承接最后一条结果者，判"只累加不划界"。

**B-26｜用"文献互斥"生成缺口，而不是用"研究少"**
- 为什么比"研究少"强：`few studies have explored X` 只是数量陈述，读者无法判断"补上就够了吗"；互斥证据强制读者承认"现有框架有矛盾"，于是本文的分层/新变量成为**必需**而非**补充**。
- 判据：写互斥型缺口时，**两侧证据必须各 ≥2 条且同层级**；只引 1 条反对文献＝制造假争议（C7 争议七维：证据权重维度不过）。

**B-27｜跨试验结论冲突用“设计差异三因素”消解，而非比证据等级（部位：Discussion 临床试验段）**
- 骨架：`<他人试验，具名> failed to show <结论>. The discrepancy could have resulted from <因素 1>, <因素 2> and/or <因素 3>.`
- 判据：三因素必须**可观测**（能指到入组标准/药物/联合方案）；若只写 `may be due to differences in study design` ＝未消解。

**B-28｜把跨研究冲突转成“可测量的差异”，而不是“谁对谁错”（部位：Discussion 冲突段段首）**
- 骨架：`Where the <两项研究/两套体系> differ is now measurable. <他人读数＋设计限制>. That gradient <方向> our <本队列读数>, although <本读数自身的限制>.`
- 判据：段首若出现 `more reliable／better characterized／our design avoids` 类自评，判失败；`is now measurable` 后必须跟至少一个他方数值。

**B-29｜让步—缺口式：`While <已知> , whether … has not been systematically examined`**
- 判据：`whether` 从句缺判据（只有「是否有关系」一层）＝退化为泛缺口。

**B-30｜闭合条件承接：`Closing this gap requires …`**
- 骨架：`Closing this gap requires <设计类型> with <属性 1>, <属性 2>, and <属性 3>.`
- 判据：引言缺此句而 Methods 又未对应 → 闭环断链（卡 A 即此类：缺口说「需要早期标志物」，设计全是中晚期样本）。

**B-31｜缺口后果承接：`This represents a critical gap given …`**
- 判据：后果句若写成 `is of great significance`／`attracts increasing attention` 属意义评论句（MP-STYLE-07 禁）。

**B-32｜先让一步再切割**（部位：Introduction 既往工作段）
- 骨架：`<同类工作> have been <更强的一项指标>, especially those focused on <其范围>; however, these typically have not examined <本文对象> within <本文范围>.`

**B-33｜`In line with this` 承接后再推一步**（部位：Results 相邻两段、讨论承接段）
- 骨架：`In line with this, our <对象> <共存/呈现> <特征 A> while <保持/不呈现> <特征 B>.`
- 判据：若相邻两段是"前提→推论"却用了纯并列连接词（`Moreover`／`In addition`），判逻辑标签缺失；若是并列关系误用 `In line with this`，判伪因果连接。
