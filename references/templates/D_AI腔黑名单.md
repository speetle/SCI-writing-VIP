# D_AI腔黑名单.md（冷启动种子 v2.15.0）

> **这是什么**：从累积库蒸馏出的**可操作种子**——每条只留骨架句、判据、不适用边界与现象诊断，**已剥除原文引句与 PMID**（那部分属训练证据，须由使用者自行累积）。
> **为什么这样发**：让技能**开箱即可润色**，不必先跑几周训练；训练只做增量，编号从本文件末尾继续。原文引句层不随包分发，避免大段逐字复制他人论文。
> **用法**：直接对着条目改稿（`判据`一栏即改稿动作）；训练新条目时补齐「原文引句 + PMID + F/I/H」三层后再追加编号，不得只摘骨架。
> 条目数：**106**。

---

**D-01｜通用开场（Delayed start）**
- 现象：`Cancer immunotherapy has revolutionized the treatment of solid tumors in the past decade.` / `In recent years, X has attracted much attention.`
- 为什么：这句话换成任何癌种、任何年代都成立，等于零信息；且它把读者挡在真正的问题之外。
- 判据：首句若删掉后全文信息量不变 → 删。机检 `anti_ai_check.py` R1。

**D-02｜同义连接词连用**
- 现象：相邻三句用 `Furthermore / Moreover / In addition`。
- 为什么：三者逻辑功能相同，连用说明作者没想清句子之间的关系，只是"再接一句"。
- 判据：连接词密度 > 24/百句即查；相邻同义连接词 ≥2 即改。机检 R3。

**D-03｜hedge 堆叠**
- 现象：`may potentially contribute`、`could possibly be associated with`、`suggest that X might…`。
- 为什么：一个命题只能有一个不确定性标记；两个标记不是"更严谨"，是"没读证据"。
- 判据：机检 R7；人工数：每句 hedge 标记 ≤1。

**D-04｜"不清楚"充当转折**
- 现象：`However, its role in HCC remains unclear.`
- 为什么：`unclear` 是状态描述，不是缺口论证；读者无法判断"为什么必须由你来做"。
- 判据：`However` 后若接 unclear/limited/poorly understood 且无事实句 → 改。

**D-05｜意义拔高词无操作化**
- 现象：`novel`、`ground-breaking`、`remarkable`、`promising` 单独使用而无基准对比。
- 判据：机检 R5；每篇 `novel` ≤1 且须有"首次在 <对象> 中"的具体化。

**D-06｜把结合当机制**
- 现象：`Molecular docking confirmed that <成分> binds <靶点>, indicating that <通路> is regulated.`
- 为什么：对接只证明"几何上能放进去"，不证明结合发生、更不证明功能改变。当日 12 篇中药/植物药文章里多数如此。
- 判据：`confirmed/indicating/demonstrating` 的主语是 docking/MD 时，一律降为 `predicted/suggested`。

**D-07｜空白主张无检索范围**
- 现象：`X has not been well studied` / `no studies have examined Y`。
- 为什么：不可检验；审稿人一句"2023 年有 3 篇"即可推翻。
- 判据：出现 `no studies` / `not been studied` → 改为 whether 句或补检索范围与日期。

**D-08｜连环免责（本日重点）**
- 现象：`…should be interpreted with caution, as they do not constitute clinical evidence and may not be generalizable to other cancer types or patient populations.`
- 为什么：三个否定节点同句，读者只记住"作者自己也不信"；且真正的边界（模型、剂量、样本）一条没写。
- 判据：同句否定节点 ≥2 即删；全文通用免责句 ≤1 且必须带数字或对象。

**D-09｜所有结果等权并列**
- 现象：每条结果都用 `Additionally` / `Moreover` 引出，无承重结果。
- 判据：全文 `Crucially/Most importantly` 出现次数必须 =1。

**D-10｜引言里铺陈结果段才该说的机制细节**
- 现象：引言第二段就开始讲"巨噬细胞吞噬与抗原呈递如何激活 T 细胞"。
- 判据：引言中出现具体细胞行为描述且无引用 → 移至结果段或删。

**D-11｜边界写三遍，数字一个没有**
- 现象：摘要末句写"不构成临床建议"，结论段再写"需进一步研究"，讨论末尾再写"样本量有限"——三处边界，零个数字。
- 判据：全文边界陈述 ≤2 处，且每处至少含 1 个数字或 1 个具名限制（模型/人群/时间窗）。

**D-12｜中文思维直译的"重要性"句**
- 现象：`plays an important role in`、`is of great significance`。
- 为什么：`important role` 是不可测容器词，等于没说参与方式。
- 判据：出现 `important role` → 替换为具体动词（drives / suppresses / tracks with / is required for）。

**D-13｜把"关联"写成"调控/驱动"，且不标 E 级**
- 现象：纯生信/纯观察设计，摘要里写 `X regulates Y` / `X drives tumor progression` / `X promotes metastasis`，而全文没有任何扰动实验或干预数据。
- 判据：凡出现 `regulate / drive / promote / mediate`，须在**同一段落内**能找到对应的扰动、干预或剂量-反应证据；找不到即改为 `was associated with` / `tracked with` / `marked`，或标 `H`（猜测）并给可测出口。

**D-14｜方法章写成工具清单，无"分析路线"总起**
- 现象：Methods 分成 10+ 小节，每节一个算法名（hdWGCNA / pySCENIC / CytoTRACE / Progeny / scmetabolism / CMap…），但开头没有一段说明"这些分析各自服务哪个缺口、哪一步是承重的"。
- 判据：方法小节 >8 个时，首段必须有 3–5 句"分析路线"，明确承重分析与辅助分析；否则视为结构缺陷。

**D-15｜用引用密度冒充证据**
- 现象：一段内 3 个以上引用、0 个本方数据，却写 `is likely mediated by`。
- 判据：凡"机制句"所在段落，本方数据句数须 ≥ 引用句数；否则该句降级为 `we speculate` 或移入"未来方向"。

**D-16｜用通用免责替代具名拒推**
- 现象：`These results should be interpreted with caution, as they may not be generalizable to other populations.`（一句免责覆盖全文所有主张）
- 判据：全文通用免责句 ≤1；凡出现"not generalizable / should be interpreted with caution / needs further validation"，须在同一句或邻句给出**被限缩的那条具体主张**；给不出即删。

**D-17｜把"分层成功"当成"机制回答"**
- 现象：建了风险模型、分层显著、nomogram 可用，Discussion 却写 `X drives tumor progression and immune evasion`，而全文无任何敲低/回补/干预。
- 判据：Discussion 中每条机制性动词（drives / regulates / orchestrates / promotes）须能指到本文的一张扰动图；指不到则改为 `is associated with` 或 `marks`，并在同段写明该机制属推断。

**D-18｜数值报完立刻接弱化从句（"数值后置弱化"）**
- 现象：`…reached a balanced accuracy of 98.1% … , which may indicate that the gain reflects complementary biological information.`
- 判据（可机检）**：同一句内出现「百分比／倍数／AUC／p 值」且出现 `may / might / could / possibly / potentially` → 判命中。修法二选一：① 断句，推断移入下一句并用 `suggesting / consistent with`；② 若需排除替代解释，改 `…, suggesting X rather than Y`。

**D-19｜用 `we next / we then / we asked` 当段落过渡**
- 现象：`We next compared single-omics and multi-omics models…` / `Because the integrated models carried more features, we asked whether…`
- 判据**：Results 段 `we` 计数须为 **0**（第一人称只允许出现在 Conclusion 与 Discussion 的"本方判断"句）；出现 `we next / we then / we further` 即判命中。修法：改 `To determine whether…` / `Given that…` / 直接以测量对象作主语。
- 不适用：Methods 段（`we performed / we collected` 合法）与 Conclusion 段。

**D-20｜图注承担论证与文献评述（"图注越界"）**
- 现象 2（同篇 Fig. 7 图注末段）："**AI-assisted diagnostic tools have demonstrated** enhanced sensitivity and specificity for ovarian cancer classification using imaging and molecular inputs26. Deep learning approaches … are emerging as powerful tools for predicting patient-specific drug responses27."
- 为什么算 AI 腔：图注的功能是**让图自明**（这是什么、n 是多少、检验是什么、符号什么意思）。`Collectively, the results indicate` 是讨论段的功能，`…have demonstrated …26` 是引言的文献评述功能。把两者塞进图注，等于**在一个位置上做三件事，结果三件都没做实**。
- 判据：图注中出现 ① `Collectively / Taken together / These results indicate / suggesting that`；② 任何 `et al.` 式文献评述或编号引用；③ `may be a therapeutic target` 类展望——任一项即判命中。修法：删；需保留的判断移入 Discussion，需保留的引用移入 Introduction。

**D-21｜在 Discussion 里科普"别人方法的缺点"给自己垫背**
- 为什么算 AI 腔：这是**教科书目录**，不是本文的对照实验。读者已经在讨论段，需要知道"你的结果意味着什么"，而不是"五种算法的通病"。更严重的是：**本文从未与这五种算法做同一划分下的对比**（Table 1 只给自家模型指标），故这段铺垫**没有数据支撑**，属"用别人的缺点替代自己的证据"。
- 判据：Discussion 中出现"某类方法/模型的固有缺点"连续 ≥3 句且**无本文数据对照** → 命中。修法：删至 1 句（最多保留与本文直接相关的那一条），并在同段补一句本文的对照证据。

**D-22｜Introduction 用"逐篇文献＋该篇局限"的清单代替缺口递进**
- 为什么算 AI 腔：**把"文献综述"写成了"文献清点"**。清单的特征是每一条都自足、可任意换序、删掉任一条不影响其余；递进的特征是后一条必须依赖前一条。本篇可将 ¶5–¶9 任意重排而不影响阅读，即证明无递进。
- 判据：① 段落可任意重排而不影响阅读 → 判清单；② 连续 ≥3 句以 `The research/The study/This study + 动词过去式` 开头 → 判命中；③ Introduction 段数 >6 且无一句 `More importantly / Most importantly` 抬级 → 判无主缺口。

**D-23｜"先抬后兜"：同一句里既用 `novel/pivotal` 又用 `may potentially`**
- 判据：同一句内 booster 与 hedge 并存 → 命中；`novel` 每篇 ≤1 次且须有操作化定义（L2）；`pave the way / shed light on / open new avenues` 全文 0 次。

**D-25｜Introduction 单句 `we hypothesize … actively drives` 是"先结论后证据"的 AI 腔**（部位：Introduction 末二段）
- 为什么是 AI 腔：① `hypothesize` 与 `actively drive` 同句——假设的标记词与最强因果动词并存，等于"我猜它一定导致"；② 该段之后才做实验，Intro 已把结论强度用满；③ 段落只有一句，无证据支撑，是"孤句宣言"。
- 依据：MP-EVID-01、MP-EVID-12、MP-MAIN-01。

**D-26｜摘要方法段写成"试剂与仪器清单"（>1/3 且删后无损）**（部位：Abstract Methods）
- 判据：方法句 >1/5 时逐句问"删掉后读者还能否判断设计能回答什么"；不能答即压缩（MP-STYLE-04）。

**D-27｜摘要零数值 + 三个强度词（`high accuracy` / `effectively predicted` / `strong clinical applicability`）**
- 为什么是 AI 腔：三处强度词各自对应一个**已实测但未报**的数字（AUC 0.952／0.972；KM P<0.001／0.005；诊断敏感性/特异性未给）。读者拿到的是"很好"，不是"多好"。
- 判据：摘要中每个 `high / strong / effective / robust / excellent` 后必须有数，或整句删除。机检可用 `claim_audit.py` 的"空泛意义句"候选 + 人工核数值。
- 依据：MP-EVID-09、MP-STYLE-02、C-19。

**D-28｜方法段"逐字改写"式重复（同一句换两个词再写一遍）**
- 判据：把摘要逐句两两比较，若两句的主语、谓语、宾语三元组同构 → 判重复。`claim_audit.py` 抓不到此类，须人工对读。
- 依据：MP-STYLE-04、MP-EVID-15（并列计数须同口径，重复句常伴随口径漂移）。

**D-29｜priority claim `This is the first study to reveal …` 与单细胞系设计并存**
- 为什么是 AI 腔：①`first` 是不可核断言（无法证明无人做过）；②支撑为 1 株细胞系（5637）＋无救援＋无体内，属 E3 下限；③同段随后写"highlights C1QTNF6 as a potential therapeutic target"，把"首个发现互作"直接升级为"治疗靶点"。
- 判据：全文 `first / unprecedented / for the first time` 合计 ≤0 次为最佳；若必须用，须附检索式与检索日（如"PubMed 检索至 2026-11-25，0 命中"）。
- 依据：L2、MP-EVID-01、MP-EVID-12。

**D-30｜图题写成断言，正文却引错图号（断言与坐标脱钩）**
- 为什么是 AI 腔（同类错误 AI 更易犯）：改写段落时图号未同步，读者按图号找不到数据，断言即失效。
- 判据：正文出现的每个 `Fig. N[X]` 必须在图注清单中存在且面板字母连续（A,B,C…无跳号）。`term_consistency.py` 不覆盖此项，须自建清单核。
- 依据：MP-EVID-06、C4 第三步。

**D-31｜用反问句和口语插入当段间过渡**
- 为什么是 AI 腔：这四种都是"用语气代替信息"的过渡——删掉后信息零损失。AI 生成稿最爱用反问与 `That is the starting point for the present study` 收束引言，因为不需要交代真实的逻辑缺口。
- 判据：引言内 `?` 计数须为 0；`though`／`actually`／`sobering`／`That is the starting point` 全文 0 命中。
- 依据：MP-STYLE-02、MP-MAIN-01；本篇为**已发表但仍是反例**的样本（R4：真人越界照实记为反例）。

**D-32｜摘要方法段写成工具名清单**
- 为什么是 AI 腔：AI 把"我用了什么"当成信息量，实际读者要的是"设计能回答什么"。本篇方法句 5/13＝**38.5%**，超 MP-STYLE-04 的 1/3，且含 6 个工具名与 4 个数据集编号。
- 判据：摘要方法句 ≤1/5（结构化摘要放宽至 1/3）；每个工具名问一句"删掉后读者还能否判断设计能回答什么"。

**D-33｜标题用 `drivers`，正文只到 `associated with`**
- 为什么是 AI 腔：`putative` 被当成免责缓冲，但名词化因果（drivers）不受副词修饰限制——读者记住的是 drivers。AI 尤其爱用"putative driver / key regulator / master switch"这类名词化因果。
- 判据：标题动词/名词逐词标 E 级（MP-EVID-12）；出现 `driver/regulator/switch` 时，回查有无扰动实验。

**D-34｜关键词漏掉本文提名的核心分子**
- 为什么算缺陷（不全是 AI 腔，属"形式合规、内容缺项"）：AI 生成关键词时倾向选"领域大词"（spatial organization、precision oncology），恰好漏掉只有本文才有的那个名字；检索命中率因此下降。
- 判据：把关键词逐个问"这篇论文以外的人会不会用这个词检索"；若全部是领域大词，重写。

**D-35｜用 `genetic ablation`／`knockout` 冒充 siRNA 敲低**
- 为什么算 AI 腔：`genetic ablation` 听起来比 `siRNA knockdown` 高级，模型会倾向升级动词层级；后果是把"瞬时转录本降低"读成"基因功能缺失"。
- 判据：出现 `ablation／knockout／deletion／null` 时，回查 Methods 是否有基因组编辑或条件等位基因；只有 siRNA/shRNA 即判越级（同类：D-21 `silencing` 与 `knockdown` 混用）。

**D-36｜把模拟/预测输出写成实测值（带单位、带小数）**
- 为什么算 AI 腔：给模拟值配上 `ng/ml` 与小数位，形式上与实测不可区分；这是"形式可信、来源失真"。
- 判据：任何带物理单位的数值，必须能指到一次测量（仪器/试剂盒/样本）；指不到即标 `model output` 或删。

**D-37｜Introduction 预设答案：先点名候选基因，再"筛选"出它**
- 为什么算 AI 腔（认知层）：模型写引言时会顺手把"结论"当前提，形成**后见之明叙述**；读者读 Results 时失去悬念，也无法判断筛选是否真的独立。
- 判据：Introduction 中出现的每一个候选实体，回查 Results 是否有独立筛选步骤；若有，则引言只能用 "have been implicated in"，不得用评价性定位。

**D-38｜把"预测网络＋富集"写成 `direct molecular explanation`**
- 为什么算 AI 腔：模型倾向在段落末尾给"闭环式收束句"，用 `In essence / Taken together / Collectively` 把弱证据包装成机制结论。
- 判据：出现 `direct／in essence／creates／drives` 时，回查是否有扰动实验或报告基因；只有预测与相关即判越界（MP-FIG-02 的 Discussion 版）。

**D-39｜承重数字内部矛盾（分母与例数对不上）**
- 为什么算 AI 腔：改写他人数据时只搬百分比与例数，不做一次除法；形式完整、算术不成立。
- 判据：凡"百分比＋例数"同句，必须复算 `n×p`；凡"总数＋子集"同句，子集不得大于总数。机检可加：括号内整数 > 同句分母即报警。

**D-40｜公共数据集写成 `prospective cohort`（设计层级升级）**
- 为什么算 AI 腔（认知层）：改写时把"数据来自队列研究"读成"我们做了队列研究"；一个词把 E2 提到 E3/E4。
- 判据：出现 `we enrolled／we recruited／prospective／consecutive` 时，回查 Methods 是否有伦理批号、入组时间、知情同意；三者缺一即判设计升级（MP-EVID-01 的极端形态）。

**D-41｜图注把星号与 p 值方向写反**
- 为什么算 AI 腔：`****` 与 `P > 0.0001` 并存是模板拼接产物；读者据此无法判断显著性方向，属图注自明性失效。
- 判据：图注中星号数与比较符方向必须一致；`****` 配 `>` 一律判错（可机检：`\*{1,4}\s*P\s*>`）。

**D-42｜`confirms` 与 `may` 同句（booster-hedge 互抵）**
- 为什么算 AI 腔（认知层）：`confirms` 已把证据提到"确证"，`may serve` 又退回"可能"；读者无法判断作者到底主张什么。这类句子多由"想显得有力又怕越界"的改写产生。
- 判据：同一句内出现 {confirm/demonstrate/establish/prove} ∩ {may/might/could/possibly} 即判命中（D-23 的强化版，跨分句亦算）。

**D-43｜`for the first time` 与"前人已报道"同篇并存（自夸与前文互斥）**
- 为什么算 AI 腔（结构层）：前段承认"已有人报道预后关联"，后段又宣称"首次鉴定"，两句不能同时为真；`just makes up for` 是口语化自夸，出现在 Discussion 首段会直接暴露写作不成熟。
- 判据：全文出现 `first time/first study` 时，回查是否有一句 `previous studies have shown/reported` 指向同一命题；有则必改其一。

**D-44｜把"完美判别"（AUC=1.000）当卖点**
- 为什么算 AI 腔（认知层）：把"两类样本可被完全分开"读成"诊断能力强"。皮损 vs 正常皮肤的转录组差异极大，任何强分类器都能接近完全分离；AUC=1.000 首先提示**信息泄漏、样本重叠或分组不可分**，不是性能证明。
- 判据：AUC ≥0.99 出现在**病例-对照（非鉴别诊断）**设计中，必须同句或邻句声明"未做疾病对照"，否则判过激（G2 候选）。

**D-45｜训练队列＝验证队列却写 `predict`：把"拟合得好"说成"能预测"**
- 为什么算 AI 腔（证据层）：`predict` 在方法学上要求"对未见样本的误差估计"；同队列内只能证明 `separated`（可分），不能证明"能预测新病人"。这是本周最深的一处越级，比标题动词越级更隐蔽——因为 AUC 数字是真的。
- 判据：出现 `predict/predictive` 时，同段内必须能指到外部验证集或时间切分；只能指到训练集，判过激（G2 候选，框架 N34／MP-CLM-01）。

**D-46｜把"每图一节"当硬规则，导致空节或堆节**
- 为什么算 AI 腔（结构层）：小节的功能是"标记一个论证步"，不是"标记一张图"。按图切节会让读者在 panel 之间反复跳，且每节太短无法完成"提问-回答-划界"三件。
- 判据：每节删掉后论证是否断链；不断链者合并（框架 N36／C55）。

**D-47｜段首 `We next asked …`／`We then tested …`：把"提问动作"当过渡**（部位：Results 段首）
- 为什么算 AI 腔：真人把问题装进目的从句（`To assess how … , we applied …`），一句装完"目的＋方法＋对象＋坐标"；问句起段会让读者读完一句仍不知道做了什么，且连续使用形成"我问我答"的自语节奏。
- 判据：逐段首句扫 `we next／we then／we first／we asked`，命中即改写；改写后该句必须能数出四件。

**D-48｜同一句内 booster 与 hedge 双叠：`may suggest that X plays a crucial role in driving Y`**（部位：Results 推断句、Discussion 机制句）
- 为什么算 AI 腔：这不是"谨慎"，是**强度不明**——读者无法判断作者认为证据到哪一步。真人写法二选一：要么 `implicating the TME as a major contributor`（归因，不加 hedge），要么 `consistent with a microenvironmental origin`（推断，明确标记）。同一句既想强又想免责，是最典型的 AI 折中。
- 判据：一句内同时命中 hedge≥2 与 booster≥1，判死；`it is worth noting that` 一律删。

**D-49｜小标题写节内证据撑不住的断言**（部位：Results 子标题）
- 为什么算 AI 腔：断言式小标题是"最省力的亮点前置"，但节内数据不支持时，读者一进节就发现落差；同篇内一节断言、一节 `may`，说明作者按"想强调谁"而非"证据到哪"选强度。

**D-50｜把"未达显著"写成"无关联"：`but not with copy-number variation (p = 0.156)`**（部位：Results 关联句）
- 为什么算 AI 腔（证据层）：p = 0.156 是"没有证据表明有关联"，不是"证明无关联"；`but not with` 把缺席的证据写成否定的结论，方向错在"把未检出当不存在"。
- 判据：阴性句只允许写 `not significant`／`did not reach significance`；`no association`／`not associated` 需要等效性设计支撑。

**D-51｜摘要把"敲低表型"的方向写反：`Knockdown of SLC25A15 ameliorated the DNA damage phenotype`**（部位：Abstract Results）
- 为什么错：同一篇正文 Results §6 写的是 `the DNA damage of cells increased when SLC25A15 was knocked down`（Fig 6E–H），Fig 6I–J 才是"dGTP 减轻损伤"。摘要把"加重"写成"减轻"，把"救援者"与"被救援者"角色对调。
- 判据：凡摘要出现 `ameliorated / rescued / attenuated / reversed`，必须回正文核谁被谁救；同一句里出现两个"被救对象"即为高危。

**D-52｜Discussion 用教科书清单开场：`Flavonoids have significant multidimensional effects …, such as …`**（部位：Discussion ¶1）
- 为什么算 AI 腔：这是典型的"背景段落按主题词穷举"，删掉后本文论证零损失（五问删除测试：无锚点、无新增信息）。真人也会犯，说明"已发表"不等于"可照抄"。
- 判据：Discussion ¶1 内若出现 ≥3 个并列的"某类物质具有某作用"式短句且无图坐标，整段判死。

**D-53｜单一敲低＋磷酸化读出就写 `confirmed … through the axis`**（部位：Abstract／Results 小结标题）
- 为什么过强：实验只有 siDUSP9＋p-ERK/p-FOXO3 WB＋表型，**无 FOXO3 救援/回补、无 ERK 抑制剂的析因设计**，因此"through the axis"是必要性主张而无必要性实验（MP-EVID-20 同型）。
- 判据：凡 `through X axis / via X` 出现在摘要或小节标题，必须能在 Results 找到"X 的扰动实验"（救援、抑制剂、突变体）之一。

**D-54｜同篇内标题强、结论弱，差两级**（部位：Title vs Conclusions）
- 为什么是缺陷：读者先读标题形成"key regulator"预期，读结论得到"may serve as a potential regulator"，两者相差 `key`→`potential`→`may` 两级；审稿人会据此判"作者自己也不确定"。

**D-55｜`robust` 连用三次而无一个 C-index/HR**（部位：Abstract Results 与 Conclusions）
- 为什么算 AI 腔：`robust` 是可量化的判断（C-index、HR、时间依赖 AUC、校准曲线），三处连用却只有"三个队列"这一间接证据，属强度词替代数字（MP-STYLE-06）。
- 判据：全文 `robust / stable / reliable` 计数 ≤1，且每处同句或邻句有数值。

**D-56｜用文献给未做功能的基因"分配功能"**（部位：Discussion 模型解释段）
- 为什么是缺陷：读者会把这段读成"本文证明这些基因各有功能"，实际只是文献外推；正确做法是把身份写明（`have been reported to`）并交代本文只验证了哪一个。
- 判据：Discussion 中出现 ≥3 个未做实验的基因被赋予"功能动词"（promote/drive/regulate），必须整段改写为 `reported to` ＋ 一句"未验证"。

**D-57｜体积写成面积、单位前后不一致**（部位：Results 在体段 vs Methods）
- 为什么算硬错：体积单位写成面积，且与 Methods 不一致；读者无法判断给药起点。同类还有 `SLC2A15`／`SLC2A5A15` 两处基因名拼写错误、`GETx (genome.gov)` 应为 GTEx。
- 判据：交付前用 `term_consistency.py` ＋ 人工扫三处：单位（mm2/mm3、μg/ml）、基因符号、数据库名；同一实体只允许一种写法。

**D-58｜为可读性补入原文未述的实验细节（`knockout in mice`）**（部位：任何文献转述句）
- 为什么算 AI 腔（证据层）：为了让句子"更像一篇完整的研究"而自动补物种、补终点、补剂量，属 R1 风险；读者回查原文即失分，且这类补全极难自查（读起来毫无破绽）。
- 判据：任何 `in mice / in vivo / xenograft / dose / follow-up` 出现在文献转述句里，必须在原文找到对应词；找不到即删。转述他人研究时，**只允许使用原文出现过的层级词**。

**D-59｜同一篇里标题过强、结论过弱：强度撕裂**（部位：Title vs Abstract Conclusion）
- 为什么算 AI 腔（结构层）：AI 生成标题时倾向"动词要响"，写结论时倾向"免责要足"，两处由不同"心理"驱动，结果自相矛盾；审稿人一眼看出作者对自己证据没有统一判断。
- 判据：把标题动词与结论动词并列写在一行，检查是否同一强度档（强因果／因果／关联／现象）。不同档即改。

**D-60｜用"多组学互相一致"证明"方法可靠"**（部位：Discussion 方法互证段）
- 为什么算 AI 腔（证据层）：两层数据一致只能说明"不矛盾"，不能说明"可靠"（两层可同向偏差）；且 `demonstrated` 把一致性升级为证明。这是 AI 最爱的"闭环感"句式。
- 判据：凡 `consistency / concordance / agreement` 作主语且谓语为 `demonstrated / confirmed / validated / proved`，一律降级为 `is consistent with`，并同句给共同偏倚的可能。
- 不适用：两层来自独立样本且方法正交（如蛋白＋转录、体内＋体外），可写 `provides mutually supportive evidence`。

**D-61｜缺口句里混入"研究数量少"**（部位：Introduction 缺口段）
- 为什么算 AI 腔（论证层）：`studies are scarce` 是"别人做得少"，不构成本文能回答的理由（读者会问：少所以你就能做？）；真正成立的是后半句"表型为主／bulk 分辨率不足"（技术不可行）。AI 惯用"数量少"占位，因为最好写。
- 判据：gap 句中出现 `scarce / few studies / limited studies / understudied` 且后接"所以我们要做"，即命中（MP-GAP-04）。

**D-62｜摘要一句话并列四个发现，信息密度超载**（部位：Abstract Results）
- 为什么算 AI 腔（可读层）：一句四个并列动名词，每个都可独立成句且各有数字（图 1D–G、图 2A、图 3E–F）；读者读完记不住任何一条，编辑也看不出哪条是主发现。
- 判据：摘要任一句并列 ≥3 个发现（动名词或分句），即拆；拆后每句须带 ≥1 个数字或图号。
- 不适用：结论句的"三件套"（方法-结果-意义）允许三项并列，但不得每项都带新数据。

**D-63｜引言前文已把"作用"讲清，末尾仍写"作用 largely unknown"**（部位：Introduction 缺口语）
- 为什么算 AI 腔（逻辑层）：读者刚读完三条机制，被告知"作用未知"，**自相矛盾**；真实缺口应是"泛癌层面是否存在共同的临床关联"，而不是"作用未知"。
- 不适用：前文只给"该分子存在/被克隆"，未给任何功能数据时。

**D-64｜图注只给 mean ± SD 与 *P，不给 n 与检验名**（部位：Figure legends）
- 为什么算 AI 腔（可复核层）：编辑无法判断每个 panel 的样本量，也无法复现检验；跨癌种比较里 n 从 20 到 1000 不等，不给 n 就无法读"显著性"。
- 判据：任一含 P 值的 panel，图注须同时给 n 与检验名；缺失即扣分（不因"原文也这样"而免责）。
- 不适用：纯示意图/流程图 panel。

**D-65｜标题动词比正文结论强一级（同篇内不一致）**（部位：Title）
- 为什么算 AI 腔（强度层）：标题是全文最强断言位；标题越级＝用读者的第一印象去补证据的缺口，是最典型的"以修辞替代证据"。
- 判据：把标题动词与正文结论句并列，**标题强度必须 ≤ 结论句强度**；高一级即命中。
- 不适用：标题为纯描述性名词短语（无动词）时，只看修饰语是否越界（如 `driver` 作名词）。

**D-66｜引言把"结果预告"写两遍**（部位：Introduction 最后两段）
- 为什么算 AI 腔（结构层）：引言的作用是给缺口与落点，不是给结果清单；两段各预告一次，等于把摘要拆成两半塞进引言，读者读正文时失去新鲜度。
- 判据：Introduction 内出现两处以上"结果＋结论"型句子（含 `we showed/found/identified`）即命中。
- 不适用：Letter/Short communication 结构（方法与结果合并）时，预告句可保留 2 处。

**D-67｜"AI-driven/AI-assisted"当装饰词，正文无算法创新**（部位：Title／Abstract／每个小标题）
- 为什么算 AI 腔：把一个通用统计方法（LASSO-Cox、一致性聚类）冠以 AI，等于给方法换名不换内容；更严重的是作者自己承认无算法创新，标题却仍以 AI 为首词——**标题与自陈互斥**。
- 判据：标题含 `AI/driven/assisted/enabled` 时，全文必须存在 ①被命名的算法 ②与 ≥1 个替代算法的量化比较；缺一即命中。
- 不适用：确有新算法（有开源实现与基线对比）时。

**D-68｜自评式贡献句"A contribution of this study is …"**（部位：Abstract 第 2 句／Introduction 末段）
- 为什么算 AI 腔：贡献应由结果承担，不能由作者自己宣布；且此句把"关注某事"当贡献，同时用 `directly impacts` 把关联升为因果。
- 判据：Abstract/Introduction 出现 `A contribution of this study／Our study contributes／This work advances` 型自评句即命中。
- 不适用：无。

**D-69｜摘要方法句只列手段、不给产出与阈值**（部位：Abstract Methods）
- 为什么算 AI 腔：连续 4 句 44% 篇幅在报手段名，读者读完不知道筛出多少基因、模型 AUC 多少；手段罗列是"看起来很全面"的典型填充。
- 判据：摘要方法句占比 >20%，或出现"三连以上手段名词并列且无一个产出数"即命中（MP-STYLE-04）。
- 不适用：方法学论文（方法即结果）时，上限可放宽至 35%。

**D-70｜分子对接"确认"药效预测**（部位：Results 药敏/对接节末句）
- 为什么算 AI 腔：对接只给结合能，不产生药效证据；用 `confirming/validate` 把"能结合"升为"有治疗作用"，是最常见的机制越级。
- 判据：对接/分子动力学结果句出现 `confirm/validate/demonstrate efficacy` 即命中；须给结合能数值，否则连"能结合"都不成立。
- 不适用：有后续细胞活性/动物实验时，对接句可写 `in line with the subsequent IC50`（须给 IC50）。

**D-71｜最高级自我评价（most comprehensive … to date／beyond best practices）**（部位：Abstract 第 2 句／Methods 末句）
- 为什么算 AI 腔：最高级需要**可比集合**（同类研究清单＋各自规模）才成立；本文只给 1030 例一个数，未列任何对照研究。后者更是空转（"超出常规最佳实践"无法被证伪）。
- 判据：出现 `most comprehensive／largest／first／beyond best practices` 时，同段必须有可比集合或检索证据；缺一即命中（MP-PROC-12：该族词机检词表不全，须人工补检）。
- 不适用：确在 Methods 给了检索式、日期与纳入清单时。

**D-76｜用"技术名 + reveals/identifies"做 Results 小节标题，但该节只做了描述性读数**（部位：Results 小节标题）
- 为什么算 AI 腔：`reveals` 把"我们观察到的分布/共定位"升格为"揭示"，而该节给的是突变共享、空间分区、身份连续谱——**没有一步是干预实验**。真人审稿人会直接问"你 reveal 的是相关性还是机制"。
- 判据：小节标题含 `reveals／identifies／demonstrates` 时，回该节找"哪一步是干预或正交验证"；找不到即命中（对应 N27 的"最强动词 vs 最强装置"匹配）。
- 不适用：该节确有扰动实验或独立队列验证时（如 `Gain-of-function screen identifies drivers` 属合格用法）。

**D-72｜同一组数字复制给两个不同暴露**（部位：Results 暴露筛选节）
- 为什么算 AI 腔：两套完全独立的 GWAS 暴露不可能给出**逐位相同的 3,221 与 458**；这是复制粘贴残留（重叠数 79 vs 57 才不同）。审稿人一眼看出，直接质疑全节数据来源。
- 判据：同一 Results 节内两组暴露的基因数／蛋白数**逐位相同**即命中（MP-EVID-15 的极端形态）。

**D-73｜小节标题存在但正文为空（空节）**（部位：Results 任意 H2 小节）
- 为什么算 AI 腔：自动排版／模板残留的典型痕迹；空节会让审稿人怀疑"这一节原本有结果被删了"。
- 判据：`段落数 = 0` 且非 `Results`／`Methods` 总标题即命中（MP-PROC-13 空节检查）。

**D-74｜只给比较词不给数值（`had a larger AUC`）**（部位：Results 模型选择节）
- 为什么算 AI 腔：`larger` 无参照、无数值，读者无法核"大多少"；且与后文数值不在一处，形成"摘要—正文—讨论"三处不一致的高发结构。
- 判据：比较级（larger／higher／better）出现在 Results 且同句无数值即命中（MP-DISC-07 同源）。

**D-75｜摘要与正文同一指标的数值不一致**（部位：Abstract vs Results／Discussion）
- 为什么算 AI 腔：三处由不同轮次写作拼接而成，未做交叉核对；这是"整稿一致性"缺失的标志。
- 判据：`grep` 同一指标在全稿出现次数 ≥2 且数值不同即命中（MP-PROC-13 同值重复的镜像检查）。

**D-77｜Discussion 通篇无一处与其他研究对照（文献对话缺位）**（部位：Discussion 全章）
- 为什么算 AI 腔：Discussion 的一半功能是"把本文结果放进文献地图"；只复述自家结果＋列局限，等于把 Results 换个时态再说一遍。这是 AI 稿最常见的结构性缺口（比任何词汇问题都重）。
- 判据：全章 `grep` 不到任何"他研究"指称（`Previous studies／In contrast／Unlike／consistent with … reported`）即命中。

**D-78｜引文与所在论点不匹配（借邻篇文献撑自家机制）**（部位：Discussion 文献段）
- 为什么算 AI 腔：文献段落由"关键词召回＋拼接"生成时最易出现；真人稿同样会犯（本条为真人反例），故不能因"是真人写的"就默认正确。
- 判据：引文句主语与所在段核心实体不一致，且未写类比标记即命中。

**D-79｜把 siRNA 敲低写成 `knockout experiments`**（部位：Discussion 方法复述段）
- 判据：稿内出现 `knockout` 时回 Methods 找 CRISPR／同源重组／敲除小鼠；三者皆无即命中。

**D-80｜用相关性机制结果"验证"孟德尔随机化结论**（部位：Discussion 机制段末）
- 为什么算 AI 腔：MR 给的是"遗传预测的暴露→结局"，细胞间的负相关既不能证实也不能证伪 MR 估计（不同人群、不同层级的证据）；`direct mechanistic validation` 把两条平行证据写成"验证链"。
- 判据：句中同时出现 MR（或 GWAS）与 `validate／confirm／prove` 即命中（MP-EVID-23 补注）。

**D-81｜booster 开场＋分号后大写标点错**（部位：Introduction 段首／段中）
- 为什么算 AI 腔：`Unquestionably` 是无依据的绝对化 booster（比 `novel` 更隐蔽，机检词表未收，MP-PROC-12）；`; Nevertheless,` 是分号后接大写连词的标点错误，暴露拼接痕迹。
- 判据：`Unquestionably／Undoubtedly／It is undeniable` 出现在段首即命中；`; ` 后接大写连接词即命中。

**D-82｜Introduction 末段整句重复（同一句连写两遍，措辞微变）**（部位：Introduction 第 4 段）
- 为什么算 AI 腔：两句的实词集合几乎相同（仅 `across DR-related…` vs `in PDR pathogenesis` 不同），是修改时未删旧版。真人稿同样出现，说明"IF 11.7 也不保证无残留"。
- 判据：相邻两句的实词 Jaccard ≥0.8 即命中（MP-PROC-13 "同一数值重复"的句式版）。

**D-83｜Introduction 尾段写成第二份摘要（同一管线描述与结果各说两遍）**（部位：Introduction 第 3 段）
- 为什么算 AI 腔：**引言的功能是"为什么做"，不是"做出了什么"**；一旦把结果与方法清单搬进引言，Results 首节就变成重复，读者读到 Fig 1 时已无新信息。该篇 Introduction 21 句／540 词，其中**9 句是重复**（I6/I7 重复 I3/I5，I18–I21 重复 I14–I16）。
- 判据：Introduction 末段出现 ≥2 个具体结果（基因名＋表型方向）即命中；出现"本文框架再次完整描述"即命中。`Jaccard ≥0.6` 的相邻长句一律视为重复。

**D-84｜审稿回复语言泄漏进正文（`as suggested by reviewers`）**（部位：Discussion 机制段）
- 为什么算 AI 腔（更准确说：**流程污染**）：`as suggested by reviewers` 是回应审稿的内部语境，出现在已发表正文中，等于把"这是被要求补的"写进科学论证；读者会立刻怀疑该分析的动机与完整性（为何只补这一条？）。同段还有 `knockdown or overexpression studies were not feasible within the current revision window`（Discussion ¶6）——**revision window** 同属流程语言。
- 判据：正文出现 `reviewer／revision／as requested／within the current revision window／per editorial comment` 任一即命中（机检词表未收，须人工扫，MP-PROC-12 补注）。

**D-85｜基因/变量名串台（同一段内把 A 基因的结论写成 B 基因）**（部位：Results 单基因功能节）
- 为什么算 AI 腔（实质是**术语一致性失效**）：该节研究的是 FAM221A 敲低/过表达，句中却写 `overexpressing IL22RA1`——上一节的基因名被带入本节。已发表文本同样出现，说明同行评议不拦这类错误；读者会误以为这是"跨基因救援实验"。
- 判据：单基因功能节内出现**非本节基因名**且与本节处理对应位置（knockdown/overexpression/ inhibitor）即命中；`term_consistency.py` 只能提示同形词，**基因名串台须人工逐节核**（MP-STYLE 体系第二步）。

**D-83′｜计数词与列举项数不符（six of these targets 只列 5 个）**
- 为什么算 AI 腔（实质是**数字与列举不同源**）：括号里只有 5 个基因，计数词写 6。已发表文本亦犯，说明同行评议不查这类核对；但审稿人一旦发现，全篇数字可信度连带受损。
- 判据：凡出现 `two/three/…/six/nine of` 等计数词，其后括号或列表的项数必须相等；`claim_audit.py` 不查此项，**交付前须人工逐条数括号**（新增机检建议：正则抽 `(\w+) of these` 与随后括号内逗号数比对）。

**D-84′｜同一篇内表号-标题重复（Table 2 与 Table 3 标题完全相同）**
- 为什么算 AI 腔：AI 生成多表时极易复制粘贴表题后忘改；读者无法判断两表差异，等于失去一张表。
- 判据：同一稿内 `**Table n** —` 后的标题字符串两两不得相同；交付前对表号-标题做唯一性扫描。

**D-85′｜同一分子的相反功能（防御 vs 致病）并置而未按时相/剂量调和**
- 为什么算 AI 腔（实质是**承重结论内部方向冲突**）：一处“驱动宿主防御”，一处“驱动免疫病理”，中间没有“何时防御、何时损伤”的分界句。读者无法判断哪一段是主张。
- 判据：同一分子/同一干预在摘要与讨论出现方向相反的动词（drive protection vs drive pathology）而无分界条件句，即命中；`claim_audit.py` 不查跨节方向冲突，**须人工对读摘要与讨论小标题**。

**D-86｜`synergistically` 用于无交互检验的联合组比较**
- 为什么是 AI 腔：`synergy` 在药理学上有明确统计含义（交互项显著／Bliss／Loewe 模型）。原文只报"联合组优于单组"，无交互检验、无剂量矩阵——**这是已发表论文的越界，照抄即继承**。
- 判据：出现 `synerg*` 必须同段有交互检验（P for interaction／Bliss score／金标准模型），否则降为 `greater than either alone`。

**D-87｜`for the first time` 无检索支撑**
- 为什么是 AI 腔：优先权断言属可证伪的强主张，需检索式或"我们未找到"的限定；直接写 `for the first time` 是把作者的时间顺序当成领域事实。
- 判据：`first`／`inaugural`／`first-of-its-kind` 每次出现，须同段有检索依据（MP-EVID-33／MP-PROC-12）。

**D-88｜Results 里的空转判断句 `plays an important role`**
- 为什么是 AI 腔：这是**段末收束位的判断句**，但内容等于前文已给的结果之和，零增量；且 `plays an important role` 无法被证伪（不 important 的证据不存在）。
- 判据：Results 段末出现 `plays a role / is important / is involved in` 一律改三选一（MP-RES 收束句）；**唯一例外**是段末明确转入下一节的问题。

**D-89｜升格词 `central orchestrator / master regulator` 无上位性证据**
- 为什么是 AI 腔：`orchestrator/master/central` 隐含"上位必要性排序"，需 knock-out 上位节点、通路必要性比较或 epistasis 实验；本文只证明"多环节参与"。
- 判据：`master / central / key hub / orchestrat*` 每处须能指向"上位性实验"；否则降为 `links / connects / participates in`。**与已有条目关系**：D-06／MP-STYLE-21 管标题摘要的越界因果词，**D-89 专管"层级升格词"**，两者不互相替代。

**D-90｜`there is no …`／`no comprehensive atlas` 式绝对断言无检索依据（真人越界）**
- 为什么是 AI 腔／风险：`there is no X` 是全称否定，需检索覆盖全部数据库与年份。顶刊也照写，说明**这是领域习惯而非正确写法**；但审稿人一旦要求补检索式，作者无法交付。
- 判据：凡 `no / none / never / there is no` 全称否定，同句或脚注须有检索式或改 `we did not find`（MP-EVID-33）。**本条为真人越界证据，不得作为模仿对象**。

**D-91｜“创新自评段”：`Compared with previous studies, this research has significant innovations`**
- 为什么是 AI 腔：①`significant innovations` 是自我评级，不是证据；②`outperforming traditional models` 未在同一队列复现他人模型（无 ΔAUC 与检验）＝**伪增量**；③三条“First/Second/Third”是清单式，读者无法判断哪条最硬。
- 判据：grep `innovation / outperforming / superior to previous / first to` —— 每处须能指向“同队列比较”或“检索式”；两层都指不到即删。

**D-92｜反卷积零值写成生物学缺失：`M1 macrophages were not detected in any of the analyzed datasets`**
- 为什么错：MuSiC 等反卷积在参考矩阵缺少某细胞签名、或该细胞占比低于算法分辨率时输出 0；**零值 ≠ 组织中没有**。同篇拟时序段又写 `marked decrease in M1 macrophage proportion`，两处自相矛盾（一处“未检出”，一处“下降”）。
- 判据：凡“未检出/未识别/为零”须同句给算法或分辨率原因；与同篇其他段落结论方向相反时，必须显式调和（MP-EVID-27）。

**D-93｜训练集 AUC = 1.000 当优点陈述**
- 为什么是 AI 腔：`perfect` 是褒义形容词；训练集 AUC=1.000 在 113 组合 × 十折 CV 的搜索下**是过拟合信号**，应作为风险陈述。同篇摘要却只写 `preliminary discriminatory performance`——同篇内部强度不一致（MP-EVID-36）。
- 判据：训练集 AUC ≥0.99 时，①禁 `perfect/excellent/robust`；②须给“搜索空间/过拟合”解释；③须并列外部验证值。

**D-94｜`X emerged as the effector route`：定冠词＋单数把候选通路写成唯一通路**
- 为什么错：`the … route` 是排他定指；而同段自带 `restored T-cell proliferation only in part`，已自证非唯一。且 `emerged` 把"我们选择了这条线去追"写成"数据自己浮现"。
- 判据：Discussion/Abstract 中凡 `the <机制> route／the driver／the mediator` 单数定指，回查是否有"完全逆转/完全救援"级证据；无则一律降为 `one of`。

**D-95｜`cannot remove`／`would explain`：把"低表达"写成"必然不被清除"**
- 为什么错：`cannot` 是绝对否定，而证据来自**单一模型、单一抗体、单一剂量**的一次观测；原文自己写 `providing an explanation for the lack of clinical efficacy`（解释性）与 `this could partly explain`（`partly`＋`could`）。
- 判据：`cannot/can not/never/fails to` 出现在 Discussion 时，回查是否有 ≥2 个模型/剂量/物种的重复；无则改 `may/could/largely`。

**D-97｜`unequivocally demonstrate … pivotal upstream regulator`**（绝对副词＋必需性越级）
- 判据：出现 `unequivocally／definitively／conclusively` + 因果名词即拦。

**D-98｜标题用 `drivers` 而无任何扰动实验**
- 判据：`driver／drives／driven` 只允许在有扰动且方向可逆处使用；仅遗传工具变量支持的写 `causal candidate`。

**D-99｜把构念（balance/axis）当测量结果**
- 判据：`balance／axis／rheostat／governed by` 出现即查是否有点估计的交互项。

**D-100｜三篇关键词全部缺本文特有实体**
- 判据：关键词表里若无任一本文特有实体（基因/病种亚型/独特队列名），判失败。

**D-101｜Discussion 单段 1151 词的方法复述**
- 判据：Discussion 出现 `we used／parameters were set／to minimize bias we performed` 类方法叙述即计为越位；单段占比 >50% 直接判结构失败（C-38）。

**D-102｜9 图 0 结论、7 图无 n**
- 判据：图注三查——有 n？有检验？有一句结论？三者缺二即判失败（对照 A-126／A-127）。

**D-103｜无干预却用治疗名词升格**（`therapeutic blueprint`）
- 为什么是 AI 腔：全文无任何药物、无干预、无疗效终点，却用 `blueprint／therapeutic／avoiding off-target toxicity` 三个治疗域词。**升格密度高于证据密度**，是本类稿最常见的越界位置（讨论末段首句）。
- 判据：讨论段每出现一次 `therapy／therapeutic／blueprint／regimen`，同句必须带 `candidate／pending／warrants testing` 之一。

**D-104｜审稿回应残留正文**（修改痕迹外泄）
- 为什么是硬错：读者不需要知道改稿过程；这类元叙述暴露"原稿用词不实"，且占据引言最后一格（本应是目的句）。
- 判据：正文 `grep` `has been revised／we have revised／in response to` → 命中即删。

**D-105｜用分子对接冒充"直接结合"**（`directly bound`）
- 为什么是硬错：摘要自陈方法为"分子对接（molecular docking）＋siRNA/拮抗验证"，没有任何 SPR／CETSA／ITC 之类结合实测；`directly bound` 与 `activated` 并列，把"预测结合"升级为"实测结合＋激活"两件事。
- 判据：出现 `directly bound／binds directly／physical target` 时，方法段必须有 SPR／CETSA／MST／ITC／Co-IP 之一；只有对接即判越级（与 A-131 的"区间 n"同属"把估计写成实测"一族）。
