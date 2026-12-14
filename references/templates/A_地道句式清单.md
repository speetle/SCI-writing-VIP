# A_地道句式清单.md（冷启动种子 v2.15.0）

> **这是什么**：从累积库蒸馏出的**可操作种子**——每条只留骨架句、判据、不适用边界与现象诊断，**已剥除原文引句与 PMID**（那部分属训练证据，须由使用者自行累积）。
> **为什么这样发**：让技能**开箱即可润色**，不必先跑几周训练；训练只做增量，编号从本文件末尾继续。原文引句层不随包分发，避免大段逐字复制他人论文。
> **用法**：直接对着条目改稿（`判据`一栏即改稿动作）；训练新条目时补齐「原文引句 + PMID + F/I/H」三层后再追加编号，不得只摘骨架。
> 条目数：**121**。

---

**A-11｜whether 从句 + 本对象必要性**（部位：Introduction 末段）
- 骨架：`However, <关键条件在 A 与 B 之间不同>. Thus, further research is needed to determine whether <机制 X> operates in <对象 B>, and whether <干预 X> produces …`
- 迁移价值：这是"为什么不能照搬别的病种"的标准写法——**先给差异事实，再给 whether**。AI 常只写"机制尚不清楚"，缺前一条件。
- 不适用：当 A→B 无实质差异、或已有 B 中同类研究时，此句会变成伪缺口。

**A-12｜已试过且不够（三段递进收口）**（部位：Introduction ¶1 末）
- 骨架：`Despite extensive research into <候选 A, B, C>, none has been proven <足够判据> to be <落地动作>.`
- 迁移价值：把"研究现状"变成"研究失败清单"，压力大于"取得进展"。
- 不适用：候选确实有已获批者时不可用。

**A-13｜通路不可成药的困境句**（部位：Introduction ¶2）
- 骨架：`Pharmacologically, <靶点> lacks <必需功能>, which makes it difficult to <干预动作>. Additionally, <现有干预> is associated with <三重限制>.`
- 迁移价值：**用"机制上的不可行"+"现有工具的三种缺陷"共同证明"缺一个新节点"**，比"仍不明确"具体。
- 不适用：靶点已有获批药物时。

**A-14｜已知-未知-本研究三连**（部位：Discussion ¶1 首句）
- 骨架：`Although <已确立的关联> is well-established, the mechanism(s) by which <X 作用于 Y> are not fully understood. In this study, we identified <节点> as <角色>.`
- 迁移价值：讨论首段不重复结果，而是**先重述"已知边界"**，再把自己钉进未知处。
- 不适用：机制已被他人阐明时。

**A-15｜具名局限段（数字 + 三层缺口）**（部位：Discussion 局限段）
- 骨架：`The <指标> (<数值>) remains below <门槛>, compounded by <反例比例>. <机制> requires validation in <更接近人的系统>. <工具> necessitates <三项待测>.`
- 迁移价值：**局限带数字**，且每条局限对应一个具体待测项，可被审稿人验证。
- 不适用：无量化结果时，不得编造数字（R1）。

**A-16｜承重结果用 Crucially 拎出**（部位：Abstract 结果末）
- 骨架：`Crucially, <承重变量> served as an independent <角色> for <终点>.`
- 迁移价值：把承重结果从并列结果里拎出来，读者一眼知道哪个是主结论。
- 不适用：结果之间确实等权时不可强拎。

**A-17｜关联动词 tracked with（不冒充因果）**（部位：Results / Abstract）
- 骨架：`<变量> tracked with <表型> (<统计量>).`
- 迁移价值：比 `was associated with` 更简洁，且不暗示因果；适合 E1–E2 关联。
- 不适用：需要明确"独立相关"时必须用 `was independently associated with`。

**A-18｜一句话内完成"发现+限定"**（部位：Abstract 末句）
- 骨架：`Our data extend our understanding of how <X> <作用> <Y>, and provide preliminary evidence that <干预> is a promising preclinical strategy for <对象>.`
- 迁移价值：**边界用 `preliminary` / `preclinical` 两个词完成**，不写"不构成临床建议/需进一步研究"三段免责。
- 不适用：已有临床数据时不得再用 `preliminary`。

**A-19｜用"事件仍在发生"当缺口，不用"了解不足"**（部位：Introduction ¶2 末）
- 骨架：`Despite these advances, <比例/数量的患者> still <发生不良事件>. We hypothesized that <可测量的属性> may identify <谁受益>.`
- 迁移价值：缺口写成"事件仍在发生"，是可被统计检验的事实；写成 `remains unclear` 只是无知声明。**本句直接满足 ERR-W47-02 的三件套前两件（whether 型假设 + 具名对象）**。
- 不适用：当该不良事件发生率已降至很低（如 <5%）时，此句会显得夸大。

**A-20｜同一句里给关联与机制两种动词（不整句 hedge，也不整句 causal）**（部位：Abstract 结果）
- 骨架：`<表型> is associated with <可测结构>, which is regulated by <通路/因子> in <具名细胞群>.`
- 迁移价值：**分级不是靠加 hedge 词，而是靠选对动词**——外层关联用 `is associated with`，内层机制用 `are regulated by`，读者能看出哪一层是证据、哪一层是解释。
- 不适用：当内层机制也仅有相关性证据时，`are regulated by` 属越界，须改 `track with`。

**A-21｜局限段"数字 + 缓解动作"双件**（部位：Discussion 局限段）
- 骨架：`First, <局限名> remains modest (<具体数字>). To mitigate this, we <已做的补救>.`
- 迁移价值：局限不是道歉，是**交代"我知道这个洞，并且已经拿什么堵了一半"**。审稿人问的正是"你为何还值得信"。
- 不适用：无补救动作时不得虚构，只写数字与残余缺口。

**A-22｜用"唯一存活指标"讲筛选结果**（部位：Discussion 承重段）
- 骨架：`<指标 X> was the only useful <功能> among the <N> <候选类别>. <对象> with higher <X> had worse <终点> across <队列数> cohorts.`
- 迁移价值：把"我筛了 9 个、只留 1 个"写出来，等于**自带阴性结果**，比罗列 9 个 p 值更有力。
- 不适用：候选类别之间本不等价（如不同测量层次）时，此句会误导。

**A-23｜处理"文献互相矛盾"的三步**（部位：Discussion 机制段）
- 骨架：`Previous studies have reported <X> as either <A> or <B> depending on <条件>. … we propose that this apparent contradiction is a phenomenon dependent on …`
- 迁移价值：冲突不回避、不硬压，而是**把冲突本身变成结论**（条件依赖）。这是 P2 型讨论最省力的写法。
- 不适用：当冲突源于方法学错误（抗体不特异、样本混杂）时，不得用"语境依赖"糊过去。

**A-24｜替代/辅助指标的失败直接给数**（部位：Discussion 局限段）
- 骨架：`the <辅助模型> demonstrates modest accuracy (AUC <数值>), and its <用途> should be interpreted with caution.`
- 迁移价值：一个数字 + 一句限定即完成，不用"未来需大样本多中心前瞻研究验证"这类空转。
- 不适用：AUC 接近可用阈值（如 0.85+）时不宜称 modest。

**A-25｜负结果：成立的一半与不成立的一半同句并列**（部位：Abstract 结论 / Results 末句）
- 骨架：`<X> was significantly <升高/改变> in <对象>, while its <同一分子的另一个终点> showed limited association with <终点>.`
- 迁移价值：不写"需进一步研究"，而是**把阳性那半句写足、阴性那半句写明终点**。`while` 承担对照、不承担让步，因此不需要再加 `however`。
- 不适用：两个终点性质不同（如表达 vs 功能）且未分别测量时，不可用此句合并。

**A-26｜缺口写成"前人覆盖了哪几层、缺哪一层"，不写形容词**（部位：Introduction 第三段）
- 骨架：`<前人路线> have begun to bridge this gap by <做到了什么>, yet most focus primarily on <只做的那一层> and rarely integrate additional <类别> such as <A>, <B>, <C>, …`
- 迁移价值：先肯定、再限定，**限定项 4–5 个具名层**，审稿人可逐层核对；全程零 hedge、零 "remain unclear"。
- 不适用：当"缺的那一层"本身尚无成熟测量技术时，列出会显得无知，须改为"该层在本对象中的可行性未验证"。

**A-27｜用"拒绝推断"替代通用免责**（部位：Abstract 末句 / Discussion 末段）
- 骨架：`The findings define a <对象>-centered, hypothesis-generating framework in which <X> is linked to <Y>, while avoiding <哪一类> interpretation of the <哪一类分析>.`
- 迁移价值：一句话同时完成"我做了什么 + 我拒绝对什么下结论"，比"results should be interpreted with caution"信息量大一个量级。
- 不适用：当研究本身是随机对照或干预实验、可以直接支持因果时，用此句等于自我贬低。

**A-28｜方向反转：用"代偿而非驱动"直接把旧结论翻面**（部位：Discussion 结论段）
- 骨架：`These <divergent/conflicting> findings raise the possibility that <X> reflects <机制 A> rather than <机制 B>.`
- 迁移价值：P2 型（推翻旧说）最省力的句式——不否定数据，只否定**方向解读**；`raise the possibility` 恰到好处地标了 I 级。
- 不适用：三源数据方向不一致时不能用（本句前提是方向一致、仅与既有解读冲突）。

**A-29｜`whereas` 一句内并列"成立的一半"与"不成立的一半"，且不解释**（部位：Results 末句）
- 骨架：`<方法> confirmed that <A 与 B> were significantly <变化方向> in <模型>, whereas <C 与 D> showed no significant changes.`
- 迁移价值：**阴性结果不另起段、不解释、不写"可能与样本量有关"**，直接与阳性半句同句并列。读者自己会问"为什么"，作者把解释权留到讨论——这比在结果段塞一句 `possibly due to limited sample size` 干净得多。
- 不适用：当 C、D 是**承重终点**（而非候选清单成员）时，不能这样一句带过，须单列并给统计量。

**A-30｜限定与数值同句：数字 + 原因 + 样本量三件**（部位：Results 验证段）
- 骨架：`The <异常数值> reflects the limited <样本/条件> in that cohort (n = <数>).` ＋ `misclassifications were limited to <x> of <N> <样本>.`
- 迁移价值：这是 ERR-W47-06（限定与主张脱节）的**正解形态**——限定不是写在文末"局限"段，而是**紧贴那个需要被限定的数字**；且限定给的是"原因＋n"，不是"应谨慎解读"。
- 不适用：当异常数值源于**分析错误**而非样本量时，不得用此句掩盖（R1）。

**A-31｜把"设计能排除什么"写在结果段，用 `not attributed to X but rather to Y`**（部位：Results 中段）
- 骨架：`Given that <被控住的混淆因素> was <一致>, we posit that <观察到的差异> is not attributed to <混淆因素> but rather to <目标机制>.`
- 迁移价值：**排除替代解释是结果段的工作，不是讨论段的专利**。此句让审稿人当场看到"这个替代解释已被设计挡住"，比在讨论里补一句"不能排除"强一个量级。
- 不适用：当混淆因素**未被真正控住**（如两组食量未测）时，此句属无据断言（R1）。

**A-32｜主动交代"我的验证不是你以为的那种验证"**（部位：Results 末 / Discussion 局限）
- 骨架：`<验证实验> confirmed <做到了什么>, providing <A 类> support rather than <B 类> validation.`
- 迁移价值：**这是全库最强的一句"自我限缩"**——作者在自己论文里指出"我的实验不支持我标题里的那个限定词"。审稿人最想抓的正是这一处，作者先说了，攻击面即消失。
- 不适用：当验证确实覆盖了标题范围时，写此句等于自我贬低（同 A-27 的反向风险）。

**A-33｜Discussion 开场用"我们试图解决什么"复述全链，不复述数字**（部位：Discussion ¶1）
- 骨架：`In this study, we sought to <解决什么挑战> by <方法组合>, to better delineate <机制层>. The results revealed that <发现 1>; <发现 2>; <发现 3>.`
- 迁移价值：开场段承担"让没读结果的读者知道结论链"的功能，**用动词复述（revealed / confirmed / demonstrated），不用数字复述**；数字留给 Results。七段式讨论的第一段就该这么写。
- 不适用：Results 段本身禁止这样复述（会变成两次报告同一结果，D-19 同类问题）。

**A-34｜"超越式对照"：把自家指标与既有标志的数值并列在一句里**（部位：Discussion 标志对比段）
- 骨架：`Despite <诊断难度>, the <指标> (<值>) achieved by <本文对象> surpasses that of <既有标志> such as <X> (<值>) and <Y> (<值>).`
- 迁移价值：**这是"我的结果重要"的最省字写法**——不写 `demonstrates superior performance`，直接把三个数字摆成一句，读者自己得出结论；且被迫给出对照值，防止只报自家 AUC。
- 不适用：对照值来自**不同队列/不同检测平台**时，必须在同句或邻句写明不可直接比较（否则违反比较锁）。

**A-35｜对象正当性单列一段：先给亚型更重的三条具体差异，再给"故选它"**（部位：Introduction 倒数第二段）
- 骨架：`<亚型 B> exhibit more severe <终点 1>, <终点 2>, and <终点 3> compared to <亚型 A>. <亚型 B> is considered a more severe phenotype, highlighting …`
- 迁移价值：**回答"为什么只做这个亚型"而不必写"由于伦理/样本限制"**——用三条可核的严重度差异把亚型选择变成逻辑必然。对比 41422325：全文未回答"为什么是卵巢癌、为什么是顺铂"，读者只能接受设定。
- 不适用：当亚型差异仅有一条且为单篇小样本时，`more severe phenotype` 属过强（须改 `has been reported to be more severe`）。

**A-36｜后果式缺口：用 `because` 把"临床上的将就做法"与"知识缺口"绑在同一句**（部位：Abstract 第 2 句 / Introduction ¶1 末）
- 骨架：`Despite <已知的更差结局>, <疾病> is managed as <更宽泛的类别> because <具体的知识缺口> is limited.`
- 不适用：当临床实践已按亚型区分治疗时（缺口不存在），此句即失真。

**A-37｜承认核心推断存在"不能排除的替代解释"，并说明它为何仍成立**（部位：Limitations）
- 骨架：`Although our findings strongly support <模型>, we cannot definitively exclude <替代情形>. For example, <替代机制> could, in rare circumstances, mimic <我观察到的模式>, as suggested by <文献>.`
- 迁移价值：**比"样本量小"高一个层级的限缩**——它限的是**推断逻辑**而不是**样本规模**。凡结论依赖"模式匹配"（系统树、聚类、签名），都应加这一句。
- 不适用：当替代解释已被本文实验排除时不能写（会自相矛盾）。

**A-38｜把"反直觉的那一半"用 `Even without` 前置，再用一句给数字**（部位：Abstract Results 中段）
- 骨架：`Even without <最重的表型>, <对象> already <动词> <三个具名程序>.`
- 迁移价值：**这是"低门槛也发生"的最省字写法**。它比 `Our data suggest that even early stages may involve…` 强，因为 `Even without` 本身就是对照结构，读者自动补出"有表型时更重"。前置条件放在句首，后文才敢用短句收数字。
- 不适用：当"无表型组"例数 <3 时不可用（本句 peakBKVir 仅 2 例，原文用 `Even without BKVN` 时把 2 例与 3 例合并叙述，属可接受的合并，但不可再写成 `in the absence of nephropathy, all patients showed…`）。

**A-39｜Results 段首＝"目的从句＋方法"，不写"我们问了一个问题"**（部位：Results 每节首句）
- 骨架：`To <目的：最大化 A 同时最小化 B>, we performed <方法> across <n> independent cohorts (<逐一具名>) using <输入>.`
- 迁移价值：一句同时装**目的、方法、队列数、队列名、输入**。相比 `We next asked whether the LIHV gene set could classify…`，它把"为什么做"放句首，读者不必等第二句才知道动机。**队列名逐一列出**是顶刊习惯（可复现、可核查）。
- 不适用：探索性分析无预设目的时，不可硬造 `To …` 从句（会变成事后合理化）。

**A-40｜证"某方法不稳"要给分布，不给单一最差值**（部位：Results 稳健性段）
- 骨架：`a median of <X>% (range <a>%–<b>%) of <对象> were affected by <偏差类型>, that <后果从句>.`
- 迁移价值：**给 range 就是给"最坏情况"**。只写 27.8% 会被问"是不是极端值拉高"；给 0%–71.1% 立刻说明"有的分型完全稳、有的七成会变"。
- 不适用：n<10 时 range 不稳，应改给逐例。

**A-41｜反直觉结果先承认"意外"，再把它接进已上市药的临床序列**（部位：Discussion 第 2 段）
- 骨架：`While these observations are somewhat unexpected, they are consistent with <同类临床证据>. <试验名> … (ORR: <值>, 95% CI <区间>).`
- 迁移价值：**反直觉结果最怕被读成"污染或假象"**。先自认意外（建立诚实），再给他人临床数据（建立可信），最后才回到自己的机制解释。且**照抄 ORR 与 95%CI**，不写"显著优于"。
- 不适用：当同类临床证据本身是阴性或方向相反时，不能写 `consistent with`（改 `in contrast to` 并说明差异来源）。

**A-42｜与旧分类逐一套映射，再声明"补充而非替代"**（部位：Discussion 定位段）
- 骨架：`<新亚型1> resembles <旧分类A>; <新亚型2> overlaps with <旧分类B>; <新亚型3> shares features with <旧分类C>. Rather than replacing these established frameworks, our <框架> provides a complementary perspective centered …`
- 迁移价值：**这是"新分型论文"的必写句**。审稿人第一个问题永远是"和我熟悉的 A/B/C 什么关系"。三句式＝逐个对应→声明互补→点出新维度。缺这一段，新分型会被判"重复造轮子"。
- 不适用：旧分类本身有争议或已被推翻时，不可写 `established frameworks`。

**A-43｜把"选择性对照"写进图注末句，让读者只看图就得到结论**（部位：Figure legend）
- 骨架：`Only <阳性亚群>, but not <阴性亚群>, showed <差异> in <量> between <组1> and <组2>.`
- 迁移价值：**图注不写"选择性"，正文的"选择性"就只是作者的说法**。这一句把"其余亚群无差别"钉在图注里，等于给读者一个可自查的阴性对照。
- 不适用：阴性亚群本身 n 过小或未做多重校正时，不能写 `but not`（会变成"未检出＝无差别"的误读）。

**A-44｜归因边界三句式：先认已有支持 → 再列混杂机制 → 最后降级归因**（部位：Discussion 干预段）
- 骨架：`<干预> has been reported to <预期机制>, and we observed <对应表型>. However, <同一干预> has <其他机制>. Therefore, <结局> may reflect <合并解释> rather than <单一机制> alone.`
- 迁移价值：**这是"单臂干预＋多机制药物"唯一诚实的写法**。三段各自的活：第一段给支持（不装看不见），第二段给混杂（不吹），第三段给结论（不塌）。比直接写 `further studies are needed` 强一个量级。
- 不适用：当已有**选择性**抑制剂或剂量-反应证据时，不应再降级；此时降级会变成过弱（MP-EVID-01 双向校准）。

**A-45｜用 `such as … and recently …` 把三项试验串成演进线，不用 Furthermore**（部位：Introduction 第二段）
- 骨架：`This has motivated <方向>, such as <试验A>, and recently, <试验B>, which <设计>, showed <终点改善>.`
- 迁移价值：**一条句子完成"领域已走到哪"**：`such as` 举例、`and recently` 标时间梯度、`which evaluated` 补设计。省掉 2–3 个 `Furthermore/Moreover`，信息密度反而更高。
- 不适用：三项试验结论方向不一致时不能并列在"improvement"之后，须拆句并写冲突。

**A-46｜"可重复"用偏差＋CI 说，不用 high reproducibility 说**（部位：Results 一致性分析节）
- 骨架：`The average difference between <方法A> and <方法B> was <偏差> (95% CI: <下限> to <上限>), confirming <一致性判断>.`
- 迁移价值：**"一致"是可算的**：偏差接近 0 且 CI 不含临床重要阈值，才叫一致。只写 `high reproducibility` 会被要求补 Bland-Altman。
- 不适用：两种方法量纲不同（如分类 vs 连续）时不能用平均偏差，改 ICC 或 κ。

**A-47｜缺口句给"他人已批准产品的具体性能"，再指其结构局限**（部位：Introduction / Discussion 定位段）
- 骨架：`<已批准/已上市工具> has shown <指标值> for <适用人群>. However, these studies <结构局限>, highlighting the need for <本文做的事>.`
- 迁移价值：**这是最不容易被驳回的缺口写法**——先承认他人已经很好（88%/94.4%），再用"证据结构"（单样本、位点少）而不是"性能不够"立缺口。审稿人无法说"你没读文献"。
- 不适用：他人工具的性能本身已覆盖你要做的场景时，缺口不成立，须换维度（成本、周转时间、可及性）。

**A-48｜把"不可测的概念"换成"可测的代理"，并在同句承认代理不完美**（部位：Introduction 末段 / Abstract Background 末句）
- 骨架：`Because <真正想测的层> can <作用> yet is difficult to <测法> in <对象>, we used <可测代理> as a hypothesis-generating entry point to <筛选动作> and evaluate <与目标的关系>.`
- 迁移价值：标题可以保留概念词（cilia-associated），只要引言里先承认代理不完美、并让功能实验承担结论；否则标题属性词会被审稿人当作未验证主张。
- 不适用：代理本身已有金标准可对照（如血清标志物对影像）时，直接写一致性即可，不必用"入口"话术。

**A-49｜方法辩护写成"选择＋理由＋被否方案的后果"三件套**（部位：Discussion 方法段 / Methods 首段）
- 骨架：`We chose <A> over <B> for <任务>. The reason is <一句话机制>: <A 做什么> so <结果为何更干净>. Had we used <B>, we would have <具体后果>, and that …`
- 迁移价值：一句"Had we…"把方法的必要性证明完，比"we used X because it is widely used"多三层信息，也提前挡掉"为何不用常规方法"的审稿意见。
- 不适用：两种方法结果一致时，写"选择＋一致性"即可，不必虚构被否方案的后果。

**A-50｜缺口写成"前人做到哪一步→没做哪一步"并具名**（部位：Discussion 定位段 / Introduction 缺口句）
- 骨架：`Earlier work had hinted at <方向> — <作者A> described <做到>, and <作者B> saw <做到> — but neither study <没做到的那一步>.`
- 迁移价值：把"研究较少"换成"做到 X 但没做 Y"，缺口立刻可检验（Y 就是本文的交付）；且具名作者使审稿人无法说你没读文献。
- 不适用：该方向确实无任何前人工作时，直接写"no study has…"并给检索范围。

**A-51｜排他连接词的合法性：被否定项必须有本文的阴性实测**（部位：Discussion 细胞定位段 / Results 对照句）
- 骨架：`<X> was confined to <细胞A> rather than <细胞B> (<图号，B 为阴性>)`，随后才可写 `Rather than <B 的机制>, <X> was associated with <A 的机制>`。
- 不适用：被否定项未被测量时，只能写"本文未评估 X"，不得写"不是 X"。

**A-52｜Results 小节标题必须"动词带读出"：动词所指的表型，正文要有对应测量**（部位：Results 各小节标题）
- 骨架：`<干预> <动词：inhibits/elevates/reduces> <表型1>, <表型2>, and <表型3> in <模型>`，三个动词各须对应一个具名读出（图号可在正文给，标题不写图号）。
- 不适用：纯描述性队列研究无干预时，不用动词标题，改用"关联＋终点"式（`X is associated with Y`）。

**A-53｜"双算法交集"必须在同一队列内取，且用一句显式否掉跨队列取交集的诱惑**（部位：Results 筛选段）
- 骨架：`The final candidates were defined by intersecting <方法A> and <方法B> within <队列1> and <队列2>, respectively, rather than by intersecting results across the two datasets.`
- 迁移价值：跨队列取交集会把"两个不同对照（病 vs 正常／进展 vs 早期）"混成一个，读者无法判断候选服务哪个终点。**这句否掉的是读者最容易替你做的错误合并**。
- 不适用：两队列是同一终点、同一平台时，跨队列交集才是稳健性证据，此时不得照抄此句。

**A-54｜承认先验工作的定位句：`Building on this precedent` ＋ `extends previous findings by …`**（部位：Introduction 末段）
- 判据：凡使用公开数据集，Introduction 末段必须有"前人在同一数据上做到哪一步"的一句；缺此句即判"增量不明"。
- 不适用：数据集为本研究首次产生（自测序）时，无先验工作可承。

**A-55｜多库汇总的效应量：给区间时要说明是哪一类区间，且逐个值必须落在区间内**（部位：Results 汇总句 / Abstract）
- 判据（可机检＋人工）：区间句出现时，把同句所有点值抄出排序复算；**任一点值落在区间外即判错**，不得以"约""大致"豁免。
- 不适用：只有一个来源时不给区间，直接写点值与 CI。

**A-56｜判断句的正确形态：`X, <证据插入语>, is best characterized as <层级>`**（部位：Discussion 判断句）
- 骨架：`<基因>, whose <校正后结果> and <相关强度>, is best characterized as <降级后的身份>, akin to <已确立的同类标志物>.`
- 为什么强：**降级不删结论**。同段前半已承认"信号不独立"，后半仍给出可用的身份（替代标志物）与临床类比，读者拿到的是"它能做什么"而不是"它不成立"。
- 判据：`best characterized as` 后必须跟一个**可类比的已确立指标**（本篇：粪钙卫蛋白）；无类比锚即降为个人意见。

**A-57｜局限三件式：`<未测项>, which may <后果>` ＋ `<下一步>既有数据集无法补的原因`**（部位：Discussion 局限段）
- 为什么强：把"缺什么"升级成"缺了会错在哪"，并预先挡掉审稿人必问的"为什么不补"。
- 判据：局限句里若只有 `limited`／`small sample size` 而无后果动词（`may reduce/overestimate/confound`），判未完成（MP-EVID-04）。

**A-58｜摘要结论自带降级依据：`represent candidate … , although <其中一个的本质局限>`**（部位：Abstract Conclusion）
- 为什么强：三件（候选身份、最强限制、验证要求）压进两句，且**最强限制是针对结论本身的**（不是"样本量小"这种通用免责）。
- 判据：摘要结论里的限制句，若换成任何一篇同领域论文都成立（`larger cohorts are needed`），判通用免责；须至少一处指向本文特有弱点。

**A-59｜用"同一分子的相反结论"开缺口：`This apparent X role contrasts with findings in …, suggesting potential context-dependent functions`**（部位：Introduction 中后段）
- 为什么强：缺口不是"没人研究"，而是"**研究结论互相矛盾**"，因此本研究不是补空白而是**裁决矛盾**；且矛盾自带两个可检验解释（组织特异性、微环境），读者立刻知道该看什么。

**A-60｜中等相关的主动降级：`This likely reflects considerable <具名异质性>, where <A> and <B> are co-regulated by multiple factors beyond <本文分子>`**（部位：Discussion 机制段末）
- 为什么强：多数稿子遇到 r=0.3–0.5 会选择"不报具体 r"或"报 p 不报 r"；真人是**报 r、承认中等、给机制解释**，反而更可信。
- 判据：句中必须出现"强度词（moderate/weak）＋异质性来源＋`beyond X`"三件；只写 `significant correlation` 而不报强度，判过强。

**A-61｜摘要给全判别四件套：`AUC 0.885; cutoff 0.882; sensitivity 0.818, specificity 0.820`**（部位：Abstract Results 末）
- 为什么强：只有 AUC 的摘要在审稿人眼里等于"只报了好消息"；给 cutoff 与 sens/spec 才能判断临床可用性。
- 判据：摘要出现 AUC 时，同句或邻句须有 cutoff 或 sens/spec；缺一即判"报告不完整"。

**A-62｜结论句内分层：`establish` 给已验证的，`suggest` 给外推的（同句完成分级）**（部位：Discussion 末段 / Abstract Conclusions）
- 为什么强：多数稿把两半都写成 `demonstrate`，或反过来通篇 `may` 让已验证部分也变软。这里**前半不加 `may`、后半必加 `may`**，读者一眼能看出边界在哪。
- 可迁移骨架：`These results establish that <已验证的关联/依赖>, and suggest that <未验证的用途> may <动词> <条件>。`
- 判据：Discussion 末段若同时含"发现"与"应用"，须出现**两个不同强度的动词**；全文只用 `demonstrate/show` 或只用 `may/might`，判分级缺失（MP-EVID-12／MP-DISC-06）。
- 不适用：本文只有单一结论层级（如纯方法学论文只报性能）时，不得为凑双层硬造应用句。

**A-63｜选工具/选模型时，先写"它排除了什么混杂"**（部位：Results 首节 / Methods 开头）
- 为什么强：AI 稿写选工具理由时惯用 `PI-3065 is a potent and selective inhibitor of PI3Kδ`（背书式），读者无法判断作者为何不用别的；写"排除了什么"才是**设计理由**。
- 可迁移骨架：`we used <工具/模型>, which <属性> independent of <需排除的混杂>。`
- 判据：Results/Methods 中首次引入关键工具处，能否指到"它排除了哪一条替代解释"；只能指到"它有效/特异"，判理由不足（MP-RES-01／M1）。
- 不适用：工具本身即研究对象（如新药首次报道）时，属性介绍属必需内容，不适用本条。

**A-64｜摘要给"分母＋例数＋比例"三件同现，不给裸百分比**（部位：Abstract Results）
- 判据：摘要每个百分比旁须有分母或例数；两者都给但互相矛盾者判错（不是表述问题，是数据问题）。
- 不适用：百分比本身即分组变量（如按百分位分层）时只给分界值即可。

**A-65｜Results 段落首句＝目的从句＋方法＋队列＋表号，四件一句装完**（部位：Results 每节首句）
- 为什么强：AI 稿常见两段式——`We next asked whether ITH affects classification. To answer this, we applied eight methods …`——第一句只提出问题、不给信息，第二句才补方法。真人把两句压成一句，**省下的一句位置留给结果**。
- 可迁移骨架：`To <determine/assess/test> <可测问题>, we <方法> <对象＋n> (<坐标>)。`
- 判据：段首若出现 `We next asked / We then tested / We first sought`，判过程叙事（MP-RES-09）；一句内必须能数出"目的＋方法＋对象规模＋坐标"四件。
- 不适用：本节以"定义理想对象"起（如 `An ideal gene set for molecular classification should exhibit …`，同篇 §LIHV）——定义式起句合法，但全篇不超过一次。

**A-66｜报"方法/指标不稳"时 median 与 range 同句，且两组对照各自带 range**（部位：Results 稳健性、Abstract）
- 为什么强：27.8% 单独看像"三成受影响"，加上 range 0–71.1% 立刻变成"有的分型完全不受影响、有的七成患者会被判错"——同一数字，读者能自己判断严重性。
- 判据：凡"比例型稳健性结论"，括号内必须有 range；两个组比较时**两组都要给**，只给一组等于隐藏对照组的最坏情况。
- 不适用：n<10 时改给逐例（range 在极小样本下会被单例主导）。

**A-67｜免疫/细胞比较同时给"比较总数"与"显著数"**（部位：Results 免疫浸润、Figure legend）
- 为什么强：只写"中性粒细胞显著富集"读者不知道试了多少次；19/28 让读者看到**三分之一比较不显著**，也看到多重比较的规模。同段再写"淋巴细胞无一致差异"，阴性一侧不藏。
- 可迁移骨架：`<细胞类型> was consistently <高/低> in <亚型>, with <k> of <n> comparisons reaching significance (p < 0.05); no consistent difference was observed for <其他细胞>。`
- 判据：免疫浸润段必须能数出"分子/分母"；只给"显著富集"四字者判过强。
- 不适用：单一预先设定比较（如仅比较两组的一类细胞）时给单次 P 即可，不必造分母。

**A-68｜MR 结论段四步：主效应→三项敏感性各一句→方向检验→准入下一轮**（部位：Results 因果推断节）
- 为什么强：全段没有一个形容词，**每一项敏感性分析只报"是否违例"**，不解释、不引申；末句把"通过检验"翻译成"准入下一轮"，读者知道这 12 个基因为什么还在。
- 判据：MR 段若出现 `robust`／`reliable` 而无三项检验逐项交代，判空泛；缺 Steiger 者不得写"因果方向正确"。
- 不适用：无 MR 的稿；孟德尔随机化只作补充分析（非主证据）时可压成两句，但仍须给 p 与方向检验。

**A-69｜"新旧框架对应"只写到统计相关时的自限写法**（部位：Results 末节、Discussion 定位段）
- 为什么强：新分型与旧分型本就不是一一对应，写 `partially` 既承认对应关系存在，又不承诺可互换；后文讨论再逐条给"哪个像哪个"。
- 判据：Results 里只允许 `partially correlated with`；逐亚型映射（`X resembles A`）留给 Discussion（MP-DISC-04 三句式）。
- 不适用：新分型直接由旧分型拆分而来（有明确层级关系）时，可写 `subdivided`，但仍不得写 `equivalent`。

**A-70｜矛盾消解三因素段：先承认双向证据，再给三条"条件"而不是给结论**（部位：Discussion 矛盾段）
- 为什么强：审稿人最怕"作者假装没有矛盾"；这段把矛盾写在明面上，并用**可观测条件**（微环境、分化度、通路活性）解释，而不是用"可能与其他因素有关"糊过去。
- 判据：矛盾段必须①列全双向证据（含引文号）②给 ≥2 条可观测条件③至少一条能被本文数据直接支持（此篇是空间定位）。
- 不适用：本文没有矛盾证据时禁止硬造；也不得把矛盾消解写成"我们的结论才是对的"。

**A-71｜主动降级 own finding：`remain largely inferential` ＋ 指名验证手段**（部位：Discussion 机制预测段末）
- 为什么强：一句同时给"身份"（inferential）与"出口"（阻断/共培养），不是"需进一步研究"式免责；且把待证主张写到可操作（expansion or maintenance of X⁺ populations）。
- 判据：配受体/共表达/轨迹类推断段，段末必须有此句；`further studies are needed` 一律替换为本句式。
- 不适用：已有阻断/共培养数据时不得再写 inferential（会把实测降级）。

**A-72｜"一致＋只扩展一步"的定位句：`consistent with … but extend it one step further by …`**（部位：Discussion 首段对最接近研究）
- 为什么强：`one step further` 只承诺一步，不承诺"首次""颠覆"；后面的否定—肯定对（不是平均表达，而是特定细胞区室）把"一步"具体化成可核的空间层级。
- 判据：定位句必须①点名最接近研究（引文号）②写出扩展的**层级**（细胞/空间/时间/人群中的哪一个）③给一处否定—肯定对。
- 不适用：本文与最接近研究结论相反时，改用 `in contrast to` 并给差异变量（剂量/人群/终点），不得写 `extend`。

**A-73｜模型"方向矛盾"的化解句：合成分数不要求单基因同向**（部位：Discussion 模型解释段）
- 为什么强：signature 类稿子最常见的审稿意见就是"你的保护基因在高危组里高表达，怎么解释"；这句一次性把"模型 ≠ 单基因机制"讲清，且用 `rather than requiring` 主动划出不需要满足的条件。
- 判据：任一 signature 稿，只要有一个基因的功能方向与风险方向相反，必须写此句；写不出就说明模型是拼凑的。
- 不适用：模型是单基因 cut-off（如某基因高/低表达分层）时禁用，此时方向矛盾是真矛盾。

**A-74｜证据层级自标：`should therefore be interpreted as <层级> findings`**（部位：Discussion 转化/药敏段末）
- 为什么强：把"算法预测"与"实测药敏"的界线写在自己句子里，比等审稿人指出更划算；`signature-level` 一词同时限定了对象（signature 而非患者）与终点（预测而非疗效）。
- 判据：任何来自 oncoPredict/TIDE/CMap/对接的结果，段落末必须有此句；层级词只能用 signature-level／model-based／in silico。
- 不适用：有配对体外药敏实测时可升级为 `partially validated by <实测>`，但仍不得写 `predicts clinical response`。

**A-75｜非经典结果的自陈：先承认"非经典"，再给文献兜底**（部位：Results 关键方法段末）
- 为什么强：CETSA 通常写"右移稳定"，此篇是左移（去稳定），若不解释会被当成失败实验；作者用一句把"非经典"变成"有先例的另一种结合表现"，并把主张压到 `compound engagement`（不是 `direct binding`）。
- 判据：任何与教科书方向相反的实测（左移、负相关、保护性上调），必须①承认非经典②给 ≥1 篇先例③把主张降到现象层。
- 不适用：无先例时不得引文献兜底，只能写"机制未明"并给验证设计。

**A-76｜技术缺口写成"二选一可检验命题"，让缺口自带判决标准**（部位：Introduction 第三段）
- 为什么强：多数引言写 `the mechanism remains unclear`，读者不知道"清楚"长什么样；此句把缺口变成两个互斥模型，后文 Fig 7G 的密度分布直接回答，缺口与结果一一对应（F9 闭环）。
- 判据：写完 gap 句自问"哪张图能判它真假"；答不出即仍是空缺口。
- 不适用：两个模型无法用同一数据区分时，不得并列（会变成伪二分）。

**A-77｜对象选择理由用"可干预性"反衬：其余因素都动不了，只剩它**（部位：Introduction 第二/三段末）
- 为什么强：这是"为何必须研究它"的最硬理由——不是"它重要"，而是"它是唯一能动的一个"。比 `X plays an important role in Y` 高一个层级，且自带阴性侧（承认 age/immobility 不可干预）。
- 判据：任何"对象选择理由"句，检查是否给出**排他性**（其余候选为何不做）；只写"重要/常见/高发"不算。
- 不适用：研究对象本身不是可干预项（如诊断标志物）时，改用"可获得性/唯一能分辨"的理由。

**A-78｜预测层与实测层的分工句：各自声明能做什么，再写"收敛"不写"证实"**（部位：Discussion 方法互补段）
- 为什么强：多组学稿最常见的病是把"预测"和"实测"写成互相证明。此式先给两种方法各自的**能力上限**（predicting / characterization），再用 `convergence suggests` 承担共同指向，强度不越级。
- 判据：凡出现 `confirmed / validated / demonstrated` 连接预测层与实测层，改判；只允许 `convergence / concordant / mutually supportive`。
- 不适用：预测层已被独立实验直接检验（如对接后做 SPR）时，才可写 `confirmed`。

**A-79｜用外部独立队列的频率对表，把"我们观察到的"变成"可复现的"**（部位：Results 首个结果节）
- 为什么强：一句里完成三件事——外部可复现（两队列）、内部可比（44% vs 3%）、解释（独特性）。三个数字全部同句给出，读者不必翻表。
- 判据：任何"频率/比例"结论，必须有 ≥1 个外部队列或 ≥2 个参照值；只报本文数值即不足以支撑"独特"。
- 不适用：无公开参照的罕见实体，写 `no published frequency is available for comparison`。

**A-80｜引言收口用"最接近证据→对象缺口"两步切，不用"研究很少"**（部位：Introduction 末段前一段末）
- 为什么强：先承认"有人做过、而且做得很好"，再把缺口锁在**对象差异**（足细胞→小管上皮/间质）与**条件差异**（一般糖尿病 vs 糖尿病条件下），读者立刻知道本文不是重复。
- 不适用：确为该领域首篇（无最接近证据）时，改引相邻领域的机制文献作参照并写明差距。

**A-81｜反常系数三件套：机制句＋单/多变量实值对照＋相关性佐证**（部位：Results 风险评分段 / Discussion 对应段）
- 为什么强：审稿人第一反应是"你的评分里有个基因方向反了，算错了"；三件套把"算错"变成"可解释的条件效应"，且给了可复核的实值。
- 判据：凡系数/HR/AUC 与预期方向相反且被保留在模型中，必须三件齐；只写"可能因共线性"而不给实值＝未处理。
- 不适用：反向值已被剔除出模型时，只需在方法或局限写剔除理由。

**A-82｜转化段写"不可行性论证"，不写"需进一步研究"**（部位：Discussion 转化/治疗段）
- 为什么强：把"成药性"从"有抑制剂就好"降为"有毒性约束"，是审稿人最认的成熟度信号；两个具名毒性（骨髓抑制、胃肠黏膜损伤）比"可能有副作用"强一个量级。
- 判据：任何激酶/代谢酶靶点，转化段必须有 ≥1 条基于该靶点正常组织功能的毒性推演，且给 ≥2 个具名毒性。
- 不适用：靶点仅在病理状态表达（如融合基因、病毒抗原）时，可写"正常组织表达缺失"作为反向论证。

**A-83｜把"高 AUC 的乐观性"写成自我降级三件**（部位：Discussion 诊断性能段）
- 为什么强：先自曝、再补证、再留残余风险，三层都不撤结论；比"我们的模型表现优异（AUC=0.99）"可信得多。
- 判据：AUC≥0.95 或诊断类结论，必须有此三件；缺"残余风险"一层即视为过度自信。
- 不适用：有独立前瞻队列验证且报告了校准斜率时，可只写队列特征。

**A-84｜摘要里把"验证层"单列一句，让 E 级一眼可判**（部位：Abstract Methods 末句）
- 为什么强：编辑与审稿人读摘要时需要立刻回答"这篇到 E2 还是 E3"；单列一句比把验证手段塞进方法长句更易判。
- 判据：摘要方法段末必须有 1 句只交代验证层级（细胞/动物/人组织/前瞻队列）；该句不得超过 30 词。
- 不适用：纯公共数据研究无实验验证时，改写 `No experimental validation was performed`（并进入局限）。

**A-85｜筛选漏斗逐层报数，每层跟一个阈值**（部位：Results 第一节）
- 为什么强：审稿人第一反应是"你的 64 个靶点是怎么筛出来的"；四段式让读者能自己复现漏斗，且 FDR/pleiotropy 阈值同句出现，不必回翻 Methods。
- 判据：凡"筛选出 n 个"型结果，必须给 ≥3 层剩余数与各层阈值；只给最终数（`we identified 64 targets`）＝未完成。
- 不适用：预设假设检验（单一 exposure-outcome）无筛选过程时。

**A-86｜亚型分辨率用"两个交集数"一句话讲清**（部位：Results 主筛选节末句）
- 为什么强：不新增分析、不新增图，只用一个对照数对就把"分层有信息"讲完；成本最低的增量证据。
- 判据：凡主结论声称"亚型特异"，必须同句给 ≥2 个亚型的对应数；只写 `subtype-specific` 无数字＝空断言。
- 不适用：亚型间未做独立筛选（共用同一模型打分）时，不得写"亚型特异"。

**A-87｜多基因签名把系数写全，读者可复算**（部位：Results 建模节）
- 为什么强：签名类论文最常见的审稿意见是"无法复算"；把式子落到正文（而非补充表），等于把可复现性写进主文。
- 判据：凡交付风险评分/评分卡，必须给 ≥1 个完整算式（含符号）；只给"构建了 n 基因签名"＝不可复算。
- 不适用：系数受专利/商业限制时，须写明"系数未公开及原因"。

**A-88｜多基因逐个定位时按"已报道／未表征"分组，一句给证据梯度**（部位：Discussion 靶点段）
- 为什么强：一句话同时完成"证据分级＋本文增量定位"；把"未表征"主动说出，比逐个吹功能可信。
- 判据：凡一次列 ≥5 个分子，必须显式分出"已报道"与"未表征/未验证"两组，未表征组不得赋功能（MP-EVID-23）。
- 不适用：全部基因均有同癌种直接证据时，按证据类型分组即可。

**A-89｜阳性与阴性两侧同段并列，各绑自己的终点**（部位：Results 免疫/差异节）
- 为什么强：只报病例组升高会让人怀疑"是否只是整体免疫格局偏移"；两侧并列把"方向选择性"写清，且 `while` 一句完成对照（MP-RES-03）。
- 判据：凡组间免疫/表达比较，必须同段给出 ≥1 个反向变化的细胞或基因；单侧报告＝选择性报告。
- 不适用：设计只测单向指标（如单一细胞因子上调）时。

**A-90｜把缺口写成"二选一可检验命题"，缺口自带判决读数**（部位：Introduction 缺口段，接前一句已述限制）
- 为什么好：它没有停在"分辨率不足"，而是把"分辨率不足会导致哪两种可能无法区分"写出来；读者立刻知道后文该看什么读数（单峰 vs 双峰分布），作者也确实用身份分数分布图回答了它。

**A-91｜用"假设句"替代"目的句"开末段，紧接"To test this"**（部位：Introduction 第 4 段首）
- 为什么好：目的句（`we aimed to explore…`）只承诺动作；假设句**先给可被推翻的命题**（保护性＋被谁抑制），下一句 `To test this` 自动把方法与假设对齐，审稿人能一句话判"设计是否够验这个假设"。
- 判据：假设句须含①方向（protective／detrimental）②对象（哪种细胞）③上游（被谁抑制）；三者缺一即退化为目的句。

**A-92｜主动承认自家模型的靶点上调不足，并给出替代解释**（部位：Discussion 药物段末）
- 为什么好：多数稿子只写"我们的模型支持我们的靶点"；此句反过来指出**模型本身对靶点的支持很弱**，再用 `plausible … may` 给出脱靶可能——一句同时完成"诚实"与"防审稿人反打"。
- 判据：句中出现 `relatively low / modest upregulation` 时必须紧跟 `it is plausible that … independent of …`，否则只是自曝其短。
- 不适用：靶点在模型中上调充分（如 >3 倍且 p 显著）时，写此句反而制造不存在的弱点。

**A-93｜"不是单一直接机制"与"proof-of-concept 而非更优"两句自降**（部位：Discussion 机制段／药物段）
- 为什么好：两句都**先给本文能站住的那一层，再明确撤掉站不住的那一层**；`Rather than indicating`／`rather than definitive` 把"降级"写成结构而非免责。
- 判据：降级句必须同时给"我主张什么"与"我不主张什么"；只写 `further studies are needed` 即失效（MP-EVID-04）。

**A-94｜把"五层证据一致"写成一句层级自标**（部位：Discussion 综合段）
- 判据：并列层数 ≥3，且每层在 Results 有独立小节；缺一层即降为"两条证据"。

**A-95｜先声明离线阈值，再用阈值判自家结果**（部位：Results 首节／Table 1 说明）
- 为什么好：审稿人最常见的质疑是"你的 0.684 算不算共定位"；先把阈值写死，后面 `0.684／0.744` 自动落进"moderate"，作者不必再解释。
- 判据：任何分级（tier／strong-moderate-weak／high-low）必须在**首次使用该分级之前**给出数值边界；边界须来自文献或预设，不得事后按自家数据反推。

**A-96｜假设型缺口：用 `We hypothesized that … may identify …` 代替 `remains unclear`**（部位：Introduction 缺口段末）
- 为什么好：**先用一句实测事实（`many patients still progress`）把缺口的"事实基础"钉住，再用假设句把缺口变成可检验命题**；`may identify` 的 hedge 只加在"预测能力"上，不加在"有人不缓解"这一事实上。Cell Rep Med 全文无一处 `remains poorly understood`。
- 不适用：已有直接前驱研究给出候选变量时，改假设句会显得无视前人——此时用 MP-GAP-05 的矛盾式。

**A-97｜一段内的三试验具名对照：先例→扩展→边界**（部位：Introduction 第 2 段）
- 为什么好：**Introduction 里就完成"与既往研究的具名对话"，且三种关系各就各位**——TACTICS＝先例（证明联合可行）、EMERALD-1＝扩展（把 ICB 加入三联并给出 PFS）、`Despite these advances`＝边界（不否定前人，只指出残余空间）。不必等 Discussion 才对照。
- 判据：≥2 个具名试验／研究＋各带一条"它证明了什么"＋风险句不得写成"前人做得不好"。
- 不适用：领域内确无同类试验时（此时写具名对照＝伪造文献，R2）。

**A-98｜用适应证边界当人群定义，理由句紧接"判据含义"**（部位：Introduction 末段首句）
- 为什么好：人群不是"方便样本"，而是**治疗适应证本身**（TACE 只在 A 超米兰／B 期是标准治疗），因此"在这一人群回答"不是选择而是必然；紧跟一句 `before and after therapy` 交代配对设计——**对象选择与设计一句半写完**（MP-STYLE-14）。
- 判据：人群句必须能回答"为什么不能换人群"；换人群会改变适应证时才算通过。

**A-99｜四条限制＋各自缓解动作的编号式局限段**（部位：Discussion 末段／Limitations 小节）
- 为什么好：**每条限制都带"具体数字＋缓解动作"**（`n = 61 / 38 对`＋`validated in independent cohorts`；面板缺项＋`future panels incorporating …`），且缓解动作是可执行的设计，不是 `further studies are needed`（MP-EVID-31）。
- 判据：限制条数 ≥3 时，每条须有缓解或"扩展条件"；只有承认无出口者计缺陷（MP-STYLE-17）。

**A-100｜Discussion 首段"一句一结果、五句收全篇"**（部位：Discussion ¶1）
- 为什么好：五句＝**正向机制／自我限缩一句／反向机制／干预推论＋验证状态／工具交付**；每句一个 Figure 群，且`a hypothesis confirmed in our mouse model` 把"验证到哪一层"写在句内，读者不必回查。
- 判据：Discussion ¶1 句数 ≤6，且每句能指向 ≥1 个 Figure；出现"复述方法"即超限。

**A-101｜把"模型锁"写进标题括号（部位：Title）**
- 为什么好：`in a Murine Malaria Model` 六个词把最硬的边界（物种）前置到标题，读者在摘要之前就知道结论不能外推到人；其后 `: A Multi-Omics Validation for ...` 用副题给方法与定位。**主标题给"分子-表型"，副题给"方法-用途"**，一句标题承担两种读者（机制读者＋转化读者）。
- 判据：凡结论只成立于动物/类器官/单一队列者，标题须含模型或人群限定；凡标题首词为 `X-Mediated` 而正文无基因层面干预者，判标题过强（本文即属此类，见 D-85 同篇反例）。

**A-102｜缺口句由"技术难点"推出，并给三重时间轴（部位：Abstract 第 2 句／Introduction 末段）**
- 为什么好：缺口不是"研究较少"这种空话，而是**因为**（`Due to their scantiness and particular location`）**所以**未知——把"为什么至今没人做"写成了可检验的技术理由；`temporally and spatially restricted` 与 `development, health and perturbation` 两个并列直接把研究设计（时间轴×空间轴×状态轴）预告出来。

**A-103｜摘要结果句"一句一量"＋一句显式对比（部位：Abstract 结果块）**
- 为什么好：第 4 句给"n=15＋嵌合率按腔室不同"，第 5 句给"分区分布＋驱动因素（hypoxia）"，第 6 句只做一件事——**把病理缺氧与生理缺氧区分开**。三句各承担一个可核查量，句间不靠 `Moreover/Furthermore` 衔接，靠**证据层级递进**（有无→何因→与谁不同）。
- 判据：摘要结果块每句只允许一个主结论；出现"两个以上并列发现塞进一句"即判超载；对比句用 `was distinct from`／`unlike` 而非 `additionally`。

**A-104｜双层缺口：生物学缺口＋方法学缺口（部位：Introduction 末两段）**
- 为什么好：第一层说"这个分子在该病里没被系统研究"（生物学缺口）；第二层说"既往研究的方法组合不够"（方法学缺口）。第二层**直接把本文的五法整合变成对缺口的回答**，读者不会再问"为什么要做这么多方法"。
- 判据：引言缺口段须能回答"为什么必须是这套设计"；若缺口只有生物学层、方法只作罗列，判"设计无对应缺口"（F9 断链①型）。

**A-105｜用 with and without 把人群切分写进标题（部位：Title）**
- 为什么好：`with and without thyroiditis` 用两个介词短语替代"亚型 A/B"，读者无需背景知识即知比较结构；比 `subtype-specific` 一类抽象词信息量高。
- 判据：凡研究核心是"两组人群对比"者，标题应出现该分组变量本身的名词，不得只用 `subtypes`；同时注意本文反例——`unravel mechanisms` 高于其关联设计（见 MP-EVID-01）。

**A-106｜图注主动具名技术瑕疵并指向可核查材料（部位：Figure legend）**
- 为什么好：把"两张胶不是同一张"这个必然会被审稿人问到的点，用一句主动说清，并给出两条可核查路径（matched GAPDH、uncropped scans）。代价两行字，收益是不再被追问。
- 骨架：`<膜 A> and <膜 B> are from parallel-processed separate gels (<物理原因>); each includes matched <内参>. Samples are from the same experiment. Uncropped scans in source …`
- 判据：凡图面存在可被指出的技术妥协（不同胶/不同批/不同抗体批次/不同扫描参数），图注必须具名；**若该妥协影响承重结论，说明不算补救，必须补做**。

**A-107｜双亚型平行模型：阴性组与阳性组并置报告（部位：Results 首节＋Fig. 1c/d）**
- 为什么好：**阴性组不是附录，而是并列主图**。没有 P＝0.77，P＝0.013 只能证明"某模型有效"；有了它才成立"亚型特异"。`whereas` 一句把两组并置，读者无法只读好消息。
- 骨架：`<终点> in <亚型 A> (P = X) and <亚型 B> (P = Y) … whereas <效应> was not significant in <亚型 B>.`
- 判据：凡主张"某效应具有亚型/人群特异性"，同一图内必须有该阴性组的对应终点，且 P 值同屏。

**A-108｜诊断性能的自我降级句（部位：Results）**
- 为什么好：给了 AUC 与 CI 后**主动写 `limited`**，并限定 `standalone`（留了"联合其他标志物"的口）与 `in our cohorts`（留了人群锁）。AI 常在此处写 `showed promising diagnostic value`。
- 骨架：`Taken together, these metrics suggest <limited/insufficient> <standalone> <性能类型> for <指标> in <本队列>.`
- 判据：CI 下界 ≤0.50 或 AUC <0.70 时，不得写 `promising/discriminative`；必须出现 `standalone` 或 `in our cohorts` 之一。

**A-109｜方向相反的两组结果用 state-dependent 一句承担（部位：Abstract Results＋Discussion）**
- 为什么好：**没有把矛盾结果藏起来，也没有硬统一**。先用复合定语 `context- and transformation state-dependent` 命名矛盾本身，再把两侧结果各给一组对象，读者自己判断适用范围。比 `dual role` 更精确（dual 只说两面，state-dependent 说了切换变量）。
- 骨架：`<分子> exerts <context/state>-dependent effects: <方向 A> in <对象 A>, while <方向 B> in <对象 B>.`
- 判据：出现反向结果时，标题/摘要层面允许 `dual role`，但正文必须给出**切换变量**（细胞状态、分化程度、模型来源）；只写 `dual role` 不给变量＝未解释。

**A-110｜引言中段前置假设与本研究发现，机制背景后置（部位：Introduction ¶2 末＋¶3）**
- 为什么好：教科书漏斗把机制背景放缺口之前；本篇反过来——**先让读者知道"要解释什么（亚型差异）"，再给"用什么解释（菌群-m6A）"**。机制段因此变成"解释工具的介绍"，而不是"背景铺陈"，读者不会在中途失去主线。
- 骨架：`<反向证据>. Therefore, we hypothesized that <效应> varies across <分层变量>. Here, we found <分层结果>. Thus, this study investigates <机制层>. <机制背景段>.`
- 不适用：机制背景本身是读者的常识缺口时（如冷门通路首次进入该领域），仍需前置，否则读者读不懂后文。
- 判据：机制背景后置的前提是——缺口段已能让读者独立判断"为什么必须做分层"；否则判"主线断裂"。

**A-111｜自建证据分级表，并把“最高档 0 命中”公开（部位：Results 开篇＋Discussion ¶2）**
- 为什么好：把“证据只到中等”从一句免责变成**可复算的刻度**（Tier 1 需三条件齐：主队列＋验证队列；SMR 一致且 HEIDI 不显著；PP.H4 ≥ 0.5）。读者能自己数出 9 个核心基因全落 Tier 2/3，无需相信作者的自我评价。
- 骨架：`To <目的>, we established <分级名> based on <维度 1–3>. The specific rules are as follows: <逐条>. <结果>；<主动报最高档命中数，含 0>`。
- 判据：分级必须**在结果出现之前**给出规则（本篇合规）；事后补规则＝按结果编标准。
- 不适用：单一终点的简单研究（分级无维度可分）。

**A-112｜用本文结果解释他人临床失败，而不是否定他人（部位：Discussion ¶1）**
- 为什么好：CSF1R 抗体临床失败是已发表事实，作者既不说“他们做错了”，也不说“我们的模型更好”，而是给出一个**分子层解释**（靶细胞低表达受体）。一句话同时完成：本文结果定位、他人失败的归因、自身模型的必要性。
- 骨架：`<本文发现的分子特征>, providing an explanation for the <他人/既往> lack of efficacy in <干预>.`
- 判据：`explanation` 的主语必须是本文实测的分子特征，且被解释的失败须有具名试验（本篇 refs 19,20）。
- 不适用：他人失败原因是设计/剂量问题时（此时写 design 层解释，不写分子解释）。

**A-113｜结果不复现时的四步写法：承认→归因→上限→解除（部位：Discussion 定位段）**
- 为什么好：四步齐——①承认（含 n=5）②列可能原因 ③**给主归因**（组织特异性，`More critically` 标记）④把上限写成“该 AUC 只在该组织语境成立”，并给解除条件（跨标本类型＋更大独立队列）。比“样本量小需更多研究”多两层。
- 骨架：`Although <指标> showed <公共数据结论>, this was not replicated in <自有队列，给 n>. This inconsistency may arise from <因素 1–4>. More critically, we attribute <差异> primarily to …`
- 判据：四步缺任一即半成品；缺③时读者不知道到底该信哪一个；缺④时上限无处落地。

**A-114｜标志物降级为“替代指标”并给可比锚（部位：Discussion 校正段）**
- 为什么好：三件齐——**是什么**（sensitive surrogate marker of inflammatory activity）／**不是什么**（not a standalone diagnostic test）／**可比锚**（fecal calprotectin）。并给出使用框架（multi-marker）而非单用。校正前后 p 值同句给出，读者可判降级幅度。
- 骨架：`<指标>, whose expression <校正后结果 p=…> and <相关对象>, is best characterized as <更低层级身份>, akin to <已确立指标>. Its value should be evaluated within <组合框架> rather than as …`
- 判据：`akin to` 后必须是**临床已确立**的指标；`is best characterized as` 前必须有校正/分层证据。

**A-115｜把自身机制不全转成领域下一步（部位：Discussion 机制段中段）**
- 为什么好：救援不完全本是弱点，作者把它变成**下一个问题的入口**（`implies that there are more mechanisms`），并立即给一个候选（IL-1R）与一条证据（Ext Data 7d–g）。既不自责也不掩盖。
- 骨架：`However, the observation that <未完全逆转> implies that <还有别的机制/层级>. Further analyses indicated that <候选> could have a role (<坐标>).`
- 判据：`implies` 后必须跟一个**可查的候选**（本篇 IL-1R＋坐标）；只写 `more mechanisms remain to be studied` ＝空转。

**A-116｜用该试验自身的生物标志物读数消解跨试验冲突（部位：Discussion 临床试验段）**
- 为什么好：把"另一项试验失败了"改写成"同一方向上的量差"。冲突不再是结论对撞，而是**同一标志物在两个队列里的梯度**（5.8 vs 4.2 个月），读者可自行判断一致程度。
- 判据：所引试验必须给出**自身读数**（中位数/率/梯度）；只写 `also failed to show benefit` 属方向引用，不足以构成"一致/扩展/矛盾"三分法中的任一类。

**A-117｜药物同时作用于载体与通路时，写成 contributory 并给出分离实验（部位：Discussion 机制段）**
- 为什么可用：同篇报告 A2AR 阻断**同时降低 SPP1hi-TAM 丰度**，因此"腺苷→T 细胞"与"腺苷→TAM 存活"两条路径无法分离。真人写法承认这一点后仍给方向（联合而非单药）。
- 骨架：`Adenosine is therefore likely to be one route rather than the route, and the same drug lowered <载体> abundance, so its effect on <终点> cannot …`
- 判据：凡药理阻断剂对**上游细胞数量**也有效应时，禁写 `X-dependent`／`X-mediated` 的排他形式；须同段给分离实验。

**A-118｜充分性实验要报“获益是否消失”，不只报组间差（部位：Results 或 Discussion 的转移/敲除段）**
- 为什么好：三个 P 值分工明确——①ICI 本身有效（0.002）②转移削弱/抹平该效应（0.02）③转移后与 isotype 无差异（**0.59**）。第③个才是"获益被抹平"的直接证据。
- 骨架：`Transfer abolished the growth inhibition otherwise obtained (P = <组间> versus <干预组> alone; P = <无差异> versus <阴性对照>; n = <实验次数>).`

**A-119｜领域迁移式缺口：三领域具名＋引用，再落本文领域未表征**（部位：Introduction 缺口段）
- 骨架：`In <领域 A>, it has identified <具体产出> (<引>). Its utility has been confirmed in <领域 B>, where it has <具体产出> (<引>). Furthermore, this approach is …`
- 判据：迁移例 **≥2 且每个具名**；只写 `widely used in many fields` 即不可核（D 类）。

**A-120｜把治疗停滞归因到一个概念缺陷**（部位：Introduction 第 1 段末两句）
- 为什么好：先说「下游机制已经研究透了」再指出「治疗仍停滞」→ 停滞必须有原因；原因被写成**一个可操作的概念缺陷**（因果 vs 相关不分），而不是「机制不清」。概念缺陷可用方法学解决（MR/SMR），于是缺口与方法一一对应。
- 骨架：`Despite decades of research elucidating <下游事件列表>, therapeutic progress has been limited. This stagnation stems from a fundamental knowledge gap: a failure to distinguish <A> from …`
- 判据：`remains unclear` 型的泛缺口不可替代本式；必须是「两类东西没被分开」这种可操作表述。

**A-121｜先承认疗法有效，再把「效应有限」转成机制空位**（部位：Introduction 假说段末句）
- 为什么好：用 `Although <疗法名> have shown modest benefit` 先给疗法记功（避免贬低他人），再用 `limited effect sizes and restricted eligibility criteria` 两个**具体属性**推出「需要别的机制」。两步之间没有跳跃。
- 骨架：`Although recent <类药物> such as <具名> have shown modest benefit (<引>), their limited <属性 1> and <属性 2> underscore the need to explore <替代方向>.`
- 判据：`modest` 后必须跟至少两个具体限制属性；只写 `not effective enough` 属情绪化评价。

**A-122｜缺口句内嵌判据＋闭合条件句**（部位：Introduction 缺口段末两句）
- 为什么好：`whether …` 从句里塞了**三个并列判据**（CSF 标志、认知下降、细胞组成）＋**一个范围锁**（in the same individuals）；后一句把「需要什么设计」写成队列属性（concurrent gene expression, biomarker, cognitive data）。缺口与设计由此锁死，读者无法问「你怎么算回答了」。
- 骨架：`While <已知> (<引>), whether <判据 1>, <判据 2>, or <判据 3> in <限定范围> has not been systematically examined. Closing this gap requires <设计属性 1>, <属性 …`

**A-123｜漏斗每层报数并把筛选证据外置到表**（部位：Results 漏斗段）
- 为什么好：1,078→17→4 每层给数字，**降级理由外置到 Table 2 与 Methods 的阈值句**，正文只报「过了几层、剩几个、F 统计范围」。这样读者能算，作者不必解释统计。
- 骨架：`Of the <N> tested, <n1> remained significant after <阈值> (<表/图号>). After <第二层过滤>, <n2> passed validation (<表号>); instruments gave <强度指标范围>.`
- 判据：只写「最终得到 4 个」而无中间层数字＝漏斗断；中间层无表号＝不可核。

**A-124｜矛盾专段以「需要审视」开头，不用转折词掩盖**（部位：Discussion 反向结果段首）
- 为什么好：**指名道姓**把反向结果写成段首句，用 `appear to contradict` 而不是 `however, this may be explained by`；把「矛盾」当作待解释对象抬到段级，而不是一句带过。
- 骨架：`The <基因/指标> results require particular scrutiny, as they appear to contradict <预测来源> and <验证来源>.`
- 判据：反向结果若被塞进「一致」段落中间、或用 `despite` 一句带过，判失败（MP-EVID §反向结果强制精读）。

**A-125｜差异型定位：不一致但同样有信息**（部位：Discussion 逐基因段首）
- 为什么好：避开 `also consistent`（假一致）与 `in contrast`（对立）两个坑，用 `different but equally informative` 给不一致结果一个**正当位置**；随后立刻给不一致的具体层面（bulk mRNA 无差异）。
- 骨架：`<基因> presented a different but equally informative <验证类型> pattern. <具体不一致层面>.`
- 判据：两套 readout 结果不同时写 `same`／`reproduced`／`identical` 即违反 MP-EVID-16；写 `in contrast` 则过度对立。

**A-126｜复杂图图注：标题即结论＋逐环解释视觉编码**（部位：Figure legend）
- 为什么好：标题句直接给结论（`identifies 17 …`）；正文段**逐环说明编码**（`The rings, from inside to outside, represent…`），读者不必回正文猜颜色深浅含义。
- 骨架：`<方法> identifies <n> <对象> <结论性定语>. (<panel>) A <图型> summarizing <内容>. The <视觉元素>, from <方位 A> to <方位 B>, represent (1) <变量 1> … (2) <变量 …`
- 判据：环图/热图/火山图等**多变量编码图**若图注不解释编码，判失败（今日三篇仅此图做到）。

**A-127｜图注自带 n 与统计量**（部位：Figure legend，临床/分组图）
- 为什么好：每组 n、连线含义、统计量与趋势系数**全在图注**；读者单看图即可判断效应是否存在。
- 骨架：`(<panel>) <图型> of <指标> across <组 1> (n = <n1>), <组 2> (n = <n2>) and <组 3> (n = <n3>). <辅助线> connect <含义>. <检验名> …`
- 判据：三组以上比较图**不给各组 n** 即违反 MP-EVID-13 的图注对应要求。

**A-128｜跨 panel 统一标注视觉约定**（部位：Figure legend 末句）
- 为什么好：一张图 6 个 panel 用了同一套配色，若不声明，读者会把红色当「显著」；一句 `In all panels, <颜色> represents <含义>` 解决。
- 骨架：`In all panels, <视觉元素> represent <含义>.`
- 判据：同一图内复用颜色/形状而不声明含义，判失败；注意本句同时用了 `potentially`——声明含义时保留不确定性是对的。

**A-129｜规模阶梯三连**（部位：Introduction 第二段末）
- 为什么好：三个分句＝两个"既往最大"＋一个"尚不存在"。**用可核数字给自己的规模定位**，读者可逐条去查；比 `larger than previous studies` 强一个量级。
- 骨架：`To our knowledge, the largest <对象 A> to date integrates <n1> samples across <m1> types; the largest <对象 B> includes <n2> samples across <m2> types; …`
- 判据：凡写"本研究规模更大"，必须有对照方的 n 与范围；只给自身 n 不算阶梯。

**A-130｜双向 marker 校验句**（部位：Results 每个细胞亚群段首）
- 为什么好：一句话给出**阳性身份＋阴性排除**两侧证据。单细胞注释类结论若只给阳性 marker，读完无法排除"混入别的细胞"。
- 骨架：`All expressed canonical markers (<基因 1–3>) and lacked non-<谱系> signatures (<图/表>).`
- 判据：缺"阴性侧"即判注释证据不完整（对应 MP-RES-15 的证据类型门槛）。

**A-131｜跨组比较给 n 区间而非单一 n**（部位：Results 森林图／组间比较段）
- 为什么好：每个谱系的可用样本不同，写**区间**等于同时交代"某些谱系证据薄"；写单一 n 会让读者以为每组都有同样支撑。
- 骨架：`n = <下限>–<上限> samples per <分层单位> (a), <…> (b) and <…> (c).`
- 判据：跨组比较若只给总 n 或只给一个中位 n，判"样本支撑不可核"（对应 MP-EVID-19 的算术闭合要求）。
