# AI 味负面清单与机检流程

## 一、为什么需要前置负面清单

AI 味不是“用词问题”，而是**信息密度与推理方式的问题**：机器写作倾向于用连接词和形容词替代实际论证。因此治理顺序是：先删空话 → 再补论证 → 最后才考虑换词。

## 二、负面清单（写作时默认禁用）

### 1. 套话开头（Delayed-start）
- ✗ `In recent years, X has attracted increasing attention.`
- ✗ `With the rapid development of ...`
- ✗ `X plays an increasingly important role in ...`
- ✓ 直接从具体事实/数字切入：`Between 2015 and 2024, the number of Y increased from A to B.`

### 2. 空洞强调（Empty emphasis）
`plays a crucial role` / `it is worth noting that` / `delve into` / `pave the way for` / `shed light on` / `holds great promise` / `a growing body of evidence`

### 3. 机械连接（Mechanical connectives）
- 相邻两句连用 moreover / furthermore / additionally
- 段落开头一律用 `Furthermore,`
- ✓ 改用**逻辑承接**：`This increase translated into ...` / `Because X, Y ...` / `Consistent with this, ...`

### 4. 伪并列排比
把非并列内容写成 `First..., Second..., Third...`。若三句之间是递进或从属关系，应当用连接性叙述而非编号。

### 5. 无信息量形容词
`novel`（非首创不用）、`significant`（非统计学意义不用）、`comprehensive`、`robust`（未做稳健性检验不用）、`cutting-edge`、`state-of-the-art`（无基准对比不用）、`dramatic`、`profound`

### 6. 同义反复
把结论换个说法再说一遍：`In summary, our findings suggest that X is associated with Y, indicating that X may be related to Y.`

### 7. 过度 hedge
`may potentially suggest that it could be considered to perhaps ...`

### 8. 结尾升华
`This study provides valuable insights and lays a solid foundation for future research.`
→ ✓ 改为具体、可执行的下一步：`Whether Z holds in A requires a prospective cohort with B.`

### 9. 中译英痕迹
`study on X` / `research about X` / `the reason is because` / `it is well known that` / 滥用被动且无施动者

### 10. 列表化滥用
把本应成段的论证拆成 bullet。论文正文中 bullet 仅用于并列的材料/方法清单。

### 11. 三段式对称段落
每段长度几乎一致、每段结构相同（主题句+三支撑+小结）——真人写作段落长度天然不均。

### 12. 无来源的量化
任何百分比、倍数、样本量必须有 PMID / accession / 统计输出出处。

## 三、机检流程（每稿交付前强制）

```
1. 自查         → 逐条过 §二 的 12 条、§六补充与 §七 C5 审查；命中先核证据与语境，确认问题再改
2. 机器检测     → 加载去 AI 味技能（中文：qu-aiwei-zh；英文：humanizer / libai-skill）；词形结果只作候选
3. 记录         → 检测得分写入本周 EVOLUTION_LEDGER
4. 对照         → 命中项写入 ERROR_DO_NOT_REPEAT，必须给“错误句 → 修正句”
5. 复查         → 下一稿起草前，先读上周 ERROR_DO_NOT_REPEAT 全部条目
```

## 四、英文专用补充检查（Chinese-English 痕迹）

- [ ] 冠词使用：`a/the` 是否符合英语学术惯例（首次提及用 a，特指用 the）
- [ ] 时态一致：方法用过去时、结论用现在时、普遍事实用现在时
- [ ] 单复数：`data are`（学术惯例）vs `data is`
- [ ] 悬垂修饰语：分词短语的主语是否与主句主语一致
- [ ] 平行结构：列表项语法形式是否一致
- [ ] 避免 `etc.` 在正式正文中出现

## 五、正向替代库（Prompt Bank）

| 想表达 | 别写 | 改写成 |
|---|---|---|
| 强调重要性 | plays a crucial role | 给出该变量对结果的**具体效应量** |
| 承认前人工作 | Many studies have shown... | `X was shown to Y in <specific model>; however, Z was not examined.` |
| 提出缺口 | Few studies have... | `Whether <本研究的可检验命题> remains untested.` |
| 说明结果显著 | significantly increased | `increased by 42% (P = 0.003)` |
| 总结意义 | provides new insights | `identifies <具体对象> as a candidate <具体用途>` |
| 表达不确定 | may potentially suggest | `is consistent with` |

---

## 六、三步法（v2.7 起为本清单的上位流程）

本清单管**词与句**；`references/ai-trace-remediation.md` 管**段、术语、事实**三层。执行顺序固定，**先三步、再本清单**：

| 步 | 查什么 | 本清单的角色 |
|---|---|---|
| 第一步 | “太像标准答案”的段落（删除测试：删漂亮话后 ≤2 句有效信息即重写） | §二 的 12 条是删除对象清单 |
| 第二步 | 核心变量/方法/指标的**命名一致性**（同义替换＝研究对象偏移） | 本清单 §二.5“无信息量形容词”只管词，管不了实体漂移 |
| 第三步 | 引用与结论的**真实性**（逐条读原文核支撑） | 本清单管不了，必须走 `ref_verify.py` + 人工判定 |

### 新增三条负面模式（2026-10-18）

13. **标准答案段**：每段等长、结构对称（主题句＋三支撑＋小结），整段删掉信息量不变。
14. **术语漂移**：为避重复替换关键术语（`overall survival`→`survival outcomes`、`knockdown`→`silencing`、`MRG2`→`MRG-2`），导致对象/干预/终点被悄悄改写。
15. **引用幻觉**：PMID 编造、文献真实但方向不符、结论被放大或过度保守。**未读原文不得引用**（R2）。

## 七、C5 证据校准与主线审查（新增四类，优先于词形处置）

按 `references/evidence-calibration-protocol.md` 与 `references/templates/证据校准与主线审查模板.md` 逐主张、逐段人工审查；`claim_audit.py` 只负责定位候选。

16. **无据断言**：承重结论是否没有 PMID、数据、图表或原句支撑？猜测是否未标身份并给出可测后果或反证条件？无据内容须补证、降级为明确假设或删除，不得靠增减 hedge 伪装成有据。
17. **范围越界**：逐条核对象、比较、终点、时间与条件四把范围锁；关联、预测、必要性、充分性、机制、临床疗效、安全性、趋势与证据空白分别按证据定强度。弱化词不能修复越界。
18. **离题冗余**：每段必须回指 Q/G/A/F/C，并有新增事实、推断或必要边界；“无锚点 + 无新增信息”段删除，重复背景、方法清单与结果复述按功能压缩或移动。
19. **重复免责声明**：相同限缩是否在不同段落或章节无功能重复？通用免责须删除或改成具体缺口；影响主结论的真实边界只在受影响的 claim 处保留必要版本。

**词形命中不等于问题成立。** 机检命中、真人低频或 P2/P4 差异都只是复查线索，必须结合原文、研究设计与语境人工裁决。**阴性结果、反向证据、关键对照、真实边界，以及伦理、知情同意、数据可得性、利益冲突、统计不确定性、安全风险、训练警示和期刊强制合规声明不得误删。**

---

## 八、中文 AI 腔统一词表（v2.12.0 新增，35 条）

**来源**：`降重.xlsx` 20 条 ∪ `黄金摘要.xlsx` 20 条（重叠 5 条）∪ `公卫.xlsx` 9 条 ∪ `高职.xlsx` 14 条，去重后 35 条。与 `rewriting-deweight-protocol.md` §6 共用同一张表。

| # | 套话 | # | 套话 |
|---|---|---|---|
| 1 | 随着社会经济快速发展 | 19 | 具有较高稳定性 |
| 2 | 随着社会不断发展 | 20 | 值得注意的是 |
| 3 | 受到广泛关注 | 21 | 不可忽视的是 |
| 4 | 研究尚不完善 | 22 | 在一定程度上 |
| 5 | 缺乏系统性研究 | 23 | 研究结果与前人一致 |
| 6 | 填补研究空白 | 24 | 进一步证实 |
| 7 | 具有重要意义 | 25 | 揭示了内在机制 |
| 8 | 具有重要理论意义 | 26 | 充分证明 |
| 9 | 具有实践价值 | 27 | 未来有待拓展 |
| 10 | 国内外研究众多 | 28 | 样本存在局限 |
| 11 | 本文采用多种方法 | 29 | 具有广阔前景 |
| 12 | 运用 SPSS 进行分析 | 30 | 为相关研究提供参考 |
| 13 | 构建了创新模型 | 31 | 为后续研究提供参考 |
| 14 | 进行了大量实验 | 32 | 值得广泛推广 |
| 15 | 结果表明效果良好 | 33 | 不存在显著差异效果相同 |
| 16 | 效果良好 | 34 | 研究取得预期成果 |
| 17 | 表现优异 | 35 | 大幅降低成本 |
| 18 | 显著提升／明显改善 | — | — |

### 8.1 换专业测试（本轮最有价值的新判据）

> 把句中的学科名词替换成**任意另一个专业**；若句子仍然成立 → 判为空话，删除或补入具体对象／数值／条件。

来源：`黄金摘要.xlsx`。这是可机检、可复用的空话判定法，优先于任何词频统计。

### 8.2 删除后不留空洞

删套话必须同时补入真实信息（对象、条件、数值、比较基准）。**只删不补＝变短不等于变好。**

---

## 九、统一反空话输出格式（v2.12.0 新增）

三份素材（`黄金摘要.xlsx`｜02、`公卫.xlsx`｜11、`高职.xlsx`｜10）同构采用四栏结构，落地为全库统一输出格式：

| 栏 | 内容 |
|---|---|
| ① 常见原句 | 逐字引用待改句 |
| ② 问题所在 | 属 35 条词表哪一条／换专业测试是否通过／证据强度是否被改变 |
| ③ 修改思路或示例 | 补入什么具体信息 |
| ④ 需要核对 | 回查哪一份原始材料 |

> 任何去 AI 腔动作若只给「改后句」不给「需要核对」栏，视为未完成。

---

## 十、量化表达 12 类易错点（v2.12.0 新增）

来源：`黄金摘要.xlsx`。逐条核：

1. 混淆百分比与百分点
2. 省略比较基准
3. 把 OR 当 RR
4. 病例数当风险
5. 不显著写成等效
6. 单株当独立重复
7. 强行给百分比
8. 只报均值不报分布
9. 只报百分比不报分母
10. 未取整浮点值造成伪精度
11. 小样本比例波动未提示
12. 效应量与置信区间缺失

> 第 3、5 条与 `evidence-calibration-protocol.md` 交叉；第 8–12 条与 C5 范围锁交叉。
