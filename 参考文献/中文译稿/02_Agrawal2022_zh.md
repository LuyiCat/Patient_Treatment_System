# 大语言模型是少样本临床信息抽取器

**Large Language Models are Few-Shot Clinical Information Extractors**

Monica Agrawal，Stefan Hegselmann，Hunter Lang，Yoon Kim，David Sontag

- Monica Agrawal、Hunter Lang、Yoon Kim、David Sontag：MIT CSAIL；Stefan Hegselmann：明斯特大学（University of Münster）
- 原文：*Proceedings of the 2022 Conference on Empirical Methods in Natural Language Processing*，pp. 1998–2022，2022 年 12 月 7–11 日；ACL Anthology：2022.emnlp-main.130。
- **DOI：[10.18653/v1/2022.emnlp-main.130](https://doi.org/10.18653/v1/2022.emnlp-main.130)**
- 原文地址：https://aclanthology.org/2022.emnlp-main.130/
- 原始 PDF：`/Users/miaohuairui/PyCharmMiscProject/patient_treatment_sys/.research/papers_llm_kg/02_Agrawal2022.pdf`
- **机器辅助中文译文，以原文为准。** 专业术语首次出现时附英文；参考文献保留英文原文。译文中的“译者注”仅用于说明页码、符号、提取歧义或无法辨认之处，不是原论文内容。

## PDF 页与论文集页码映射

PDF 共 25 页；页码严格满足：**论文集页码 = 1997 + PDF 页码**。正文第 1–8 节位于 PDF 1–9（论文集 1998–2006），致谢与参考文献位于 PDF 10–13（论文集 2007–2010），附录 A–D 位于 PDF 14–25（2011–2022）。

| PDF 页 | 论文集页 | 主要内容 |
|---:|---:|---|
| 1 | 1998 | 标题、摘要、图 1、第 1 节开始 |
| 2 | 1999 | 表 1、第 1 节续、第 2.1 节 |
| 3 | 2000 | 第 2.1–3.2 节 |
| 4 | 2001 | 第 3.2–4 节 |
| 5 | 2002 | 表 2、第 4–5 节 |
| 6 | 2003 | 表 3–4、第 5–6 节 |
| 7 | 2004 | 表 5–6、第 6–7.1 节 |
| 8 | 2005 | 表 7、第 7.2–8 节 |
| 9 | 2006 | 第 8 节续、Limitations、Ethics Statement |
| 10 | 2007 | 致谢、参考文献开始 |
| 11 | 2008 | 参考文献 |
| 12 | 2009 | 参考文献 |
| 13 | 2010 | 参考文献结束 |
| 14 | 2011 | 附录 A、A.1 |
| 15 | 2012 | A.2 |
| 16 | 2013 | A.3 |
| 17 | 2014 | A.4 |
| 18 | 2015 | A.5：词元级与短语级示例 |
| 19 | 2016 | A.5：关系抽取示例 |
| 20 | 2017 | 附录 B、B.1–B.3 |
| 21 | 2018 | 图 2 |
| 22 | 2019 | 附录 C、C.1–C.2 |
| 23 | 2020 | C.2–C.4 |
| 24 | 2021 | C.4–C.5 |
| 25 | 2022 | C.5 续、附录 D、表 8 |

---

**〔PDF 1／论文集 1998〕**

## 摘要

临床 NLP 社区长期追求的一个目标，是抽取困在临床笔记中的重要变量。然而，障碍包括来自一般领域的数据集偏移，以及缺乏公开的临床语料库和标注。本工作表明，尽管 InstructGPT（Ouyang et al., 2022）等大型语言模型并未接受专门的临床领域训练，它们仍能在临床文本的零样本和少样本信息抽取中表现良好。此类模型的文本分类和生成性能已得到广泛研究；本文进一步展示如何利用它们处理一组多样化、需要更结构化输出的 NLP 任务，包括跨度识别、词元级序列分类和关系抽取。此外，由于缺乏可用于评估这些系统的数据，我们基于 CASI 数据集（Moon et al., 2014）针对新任务进行人工重新标注，引入了用于基准评测少样本临床信息抽取的新数据集。在本文研究的临床抽取任务上，GPT-3 系统显著优于已有的零样本和少样本基线。

## 1 引言

临床文本包含大量有价值的信息，而这些信息并未被电子健康档案中的结构化数据字段捕获（Zweigenbaum et al., 2007; Wang et al., 2018）。然而，临床信息抽取面临重大挑战。由于临床文本包含含混术语和非标准短语结构等不规则现象，大多数现成 NLP 工具表现不佳，而且临床文本标注需要领域专业知识（Zheng et al., 2011）。此外，临床文本具有敏感性质，公开语料库稀少且许可限制严格。因此，临床 NLP 数据集往往规模较小，并分散在不同机构之间（Xia and Yetisgen-Yildiz, 2012）。为克服这些问题，从业者即使在现代深度学习流程中，也常常加入任务特定的领域知识和正则表达式，但这些解决方案可能很脆弱（Luo et al., 2020; Skreta et al., 2021; Chapman et al., 2001; Irvin et al., 2019; Johnson et al., 2019; Chauhan et al., 2020）。不使用这些要素之某种组合的现代系统，通常只局限于那些标签可由正常临床实践附带产生的领域，例如 ICD 编码预测（Zhang et al., 2020）和死亡率预测（Si and Roberts, 2019）。

本工作对 GPT-3（Brown et al., 2020; Ouyang et al., 2022）等大型语言模型在临床 NLP 任务上的表现进行基准评测，贡献有三方面：

- 我们引入**三个新的标注数据集**，用于基准评测少样本临床信息抽取方法，因为许多共享临床语料库（Murphy et al., 2010; Henry et al., 2020; Johnson et al., 2016）的数据使用协议禁止将其用于 OpenAI 等 LLM API。这些数据集是通过对 Moon et al.（2014）的数据集针对新任务重新标注而生成的。
- 我们表明，尽管 GPT-3 并非专门针对该领域训练，它仍能在一组多样化临床 NLP 任务上良好表现（见表 1）。通过以 LLM 的自然语言输出取代复杂的人工整理领域知识，可大幅减少解决特定抽取任务所需的工程工作。
- 以往对 LLM 的评估主要集中于分类和生成任务，而我们的任务涉及更丰富的预期输出结构，例如关系抽取（见表 1 最后三行）。因此，我们引入**引导式提示设计（guided prompt design）**，使 LLM 倾向于输出易于结构化的形式，并引入**解析器（resolver）**将 LLM 输出映射到结构化标签空间，见图 1。

原文脚注 1：https://huggingface.co/datasets/mitclinicalml/clinical-ie 。

### 图 1：方法示意

**图注翻译：** 本图说明如何使用一个单样本示例（绿色）和引导提示（棕色），使 LM 输出（蓝色）更加结构化。这显著降低了解析器（灰色）所需的后处理工作量。

**图内文字与流程（按可辨认内容翻译并保留关键英文）：**

- 输入：`The patient takes coumadin 5 mg daily for a TIA and she has an aspirin allergy.`（患者因 TIA 每日服用 coumadin 5 mg，并且对 aspirin 过敏。）
- **零样本提示（Zero-shot prompt）**
  - 输入：`The patient takes coumadin 5 mg […].`
  - 提示：`Create a list of medications.`（创建药物列表。）
  - LM 输出：`She takes 5 mg of Coumadin and Aspirin`（她服用 5 mg Coumadin 和 Aspirin。）
  - “复杂的后处理（LM 输出的解析器）” → `[coumadin, aspirin]`
- **单样本示例＋引导（One-shot example + guidance）**
  - 示例输入：`He is on a statin now and we think […].`
  - 示例提示：`Create a list of medications.`
  - 示例输出：`-"statin"`
  - 实际输入：`The patient takes coumadin 5 mg […].`
  - 实际提示：`Create a list of medications.`
  - LM 输出：`-"coumadin"`、`-"aspirin"`
  - “极少的后处理（LM 输出的解析器）” → `[coumadin, aspirin]`

> 图 1 为矢量文字与色块组成的流程图；以上转写覆盖其全部文字和箭头逻辑。颜色仅按原图说明标出。

**〔PDF 2／论文集 1999〕**

### 表 1：五项任务及所用数据集概览

| 任务 | 描述 | 示例文本 | 答案 | 数据 |
|---|---|---|---|---|
| 临床词义消歧（Clinical sense disambiguation） | 给定一篇笔记和一个缩写，展开该缩写（分类） | `[...] was sent to IR for thrombolysis. Post IR, ultrasound showed that [...]` | Interventional radiology（介入放射学） | 来自 CASI（Moon et al., 2014）的 41 个缩写、18,164 条笔记；以及来自 MIMIC（Adams et al., 2020）的 8,912 条笔记 |
| 生物医学证据抽取（Biomedical evidence extraction） | 给定一篇摘要，列出干预措施（多跨度识别／生成） | `[...] paliperidone extended-release tablets and [...] with risperidone [...]` | `-paliperidone extended-release tablets`；`-risperidone` | 来自 EBM-NLP（Nye et al., 2018）的 187 篇摘要（词元级）和新标注的 20 篇摘要（研究组／arm 识别） |
| 共指消解（Coreference resolution） | 给定笔记和代词，识别先行词（跨度识别） | `[...] Did develop some tremors, however. These were well managed [...]` | some tremors | 来自 CASI（Moon et al., 2014）的 105 个新标注样本，每例含一对代词—先行词 |
| 药物状态抽取（Medication status extraction） | 给定笔记，抽取药物及其状态，例如 active（活跃／在用）、discontinued（已停用） | `[...] have recommended Citrucel [...] discontinue the Colace. [...]` | `-Citrucel: active`；`-Colace: discontinued` | 来自 CASI（Moon et al., 2014）的 105 个新标注样本，含 340 个药物—状态对 |
| 药物属性抽取（Medication attribute extraction） | 给定笔记，抽取药物及 5 类属性，例如剂量、原因（NER＋关系抽取） | `[...] she was taking 325 mg of aspirin per day for three years for a TIA. [...]` | `aspirin: {dose: 325 mg, freq: per day, duration: three years, reason: TIA}` | 来自 CASI（Moon et al., 2014）的 105 个新标注样本，含 313 种药物和 533 个属性 |

**表注：** 本工作研究的五项任务及所用数据集概览。

## 2 相关工作

### 2.1 基于提示的学习

在基于提示的学习（prompt-based learning，也称上下文学习，in-context learning）中，预训练语言模型通过自然语言提示（prompt）适应不同任务；提示是与输入组合后送入语言模型、以产生该任务输出的文本片段。

这一范式已在许多一般领域任务的少样本和零样本学习中取得成功（Brown et al., 2020; Liu et al., 2021; Wei et al., 2021; Sanh et al., 2021）。最近，T0 和 InstructGPT 等大型语言模型重新配置了训练目标，明确鼓励模型在这类提示上良好表现（Sanh et al., 2021; Ouyang et al., 2022）。

基于提示的学习可以直接扩展到分类任务（例如多选），但更复杂的任务在实现上需要创造力（Mishra et al., 2021）。例如，共指消解常被重新表述为分类：询问两个候选先行词中哪一个是代词所指（Sanh et al., 2021），或某个候选先行词是否正确（Yang et al., 2022）。这种方法需要候选先行词列表，因而需要额外组件（例如名词短语生成器），或许多可能昂贵的查询。跨度分类和命名实体识别也被类似地重新表述。例如，在可完整访问模型的条件下，给定候选实体 X，可以通过对“X 是一个 Y 实体”这类语句的概率，在可能类型集合 Y 上取 argmax，从而预测实体类型（Cui et al., 2021）。或者，如果对给定输入只查询单个实体，提示可以简单到“What is the location”（Liu et al., 2022a）；然而，临床 NLP 通常涉及抽取多个概念。为同时抽取多个跨度，Li et al.（2019b）和 Li et al.（2019a）使用机器阅读理解技术，但这些技术依赖对底层模型的访问以及用于训练抽取层的标注数据。尽管 InstructGPT 的训练中约有 2% 或至多 1,000 个抽取示例，但其 LLM 输出从未被转换为结构化形式，而且对抽取示例也只进行了定性评估，以观察其相对其他模型是否改善。也就是说，被量化的只有分类和生成任务的结果。

### 2.2 面向临床 NLP 的预训练 LM

临床文本在句法和词汇上都显著不同于一般 NLP 通常使用的文本（Wu et al., 2020）。因此，临床 NLP 子社区常在临床语料上训练领域专用模型，以追随更广泛 NLP 社区的语言建模进展。例如，临床神经词嵌入是依照 word2vec 训练的（Mikolov et al., 2013; Wu et al., 2015; Roberts, 2016）。最近，在 BERT 之后，ClinicalBERT、SciBERT、BioBERT 和 PubMedBERT 等临床与生物医学变体迅速相继出现（Devlin et al., 2018; Alsentzer et al., 2019; Ammar et al., 2018; Lee et al., 2020; Gu et al., 2021）。然而，在若干应用中，研究者观察到相对逻辑回归等经典方法的性能提升很小甚至没有（Chen et al., 2020; Krishna et al., 2021）。此外，以往工作尚无法使用 GPT-3 等领域无关 LLM 在生物医学 NLP 任务上取得有竞争力的结果（Moradi et al., 2021; Gutiérrez et al., 2022）。

**〔PDF 3／论文集 2000〕**

## 3 方法

### 3.1 用 LLM 预测结构化输出

本工作假设只能查询大型语言模型（即没有梯度，也没有对数概率）。

设我们有 $n$ 个样本组成的集合 $(\{x_i,a_i\})_{i=1}^{n}$，其中 $x_i$ 是字符串形式的输入文本，$a_i$ 是可选的字符串形式辅助信息（例如要消歧的缩写）。输出 $y_i\in O$ 未被观测（即待预测）。输出空间 $O$ 按任务定义。例如，对于二元序列标注任务，若令 $|x_i|$ 为 $x_i$ 中的词元数，则 $O=\{0,1\}^{|x_i|}$。

基于提示的学习需要指定应用于输入的提示模板。本工作使用每个任务 5 个验证样例手工制作提示模板。令 $p_j(x,a)$ 为将输入 $x$ 和 $a$ 填入第 $j$ 个提示模板所得的结果，并进一步令 $f(p_j(x,a))\in\Sigma^{*}$ 为 LLM 在输入 $p_j(x,a)$ 上输出的字符串。

下一步是将 LLM 生成内容从 $\Sigma^{*}$ 映射到结构化标签空间 $O$。例如，在分类任务中， verbalizer（标签词映射器）使用词元／标签对字典，在 LLM 输出空间 $\Sigma^{*}$ 与离散标签集合 $O=\{1,\ldots,L\}$ 之间建立映射（Schick and Schütze, 2021）。但对于本文关注的结构化任务，标签空间 $O$ 更复杂，需要更复杂的函数才能映射到 $O$ 中的元素。我们将**解析器** $R$ 定义为函数：

$$R\bigl(x,a,f(p_1(x,a))\bigr),$$

它把输入与 LLM 输出的组合映射到任务特定的输出空间 $O$。

例如，假设输出空间 $O$ 是字符串列表。那么解析器需要把每个输出 $f(p_j(x,a))$ 转换为列表（也许通过从 $f(p_j(x,a))$ 内部选择文本跨度）。例如，对于药物抽取，我们可能有：

```text
x = “switched Advil for Tylenol”, a = “N/A”,
p₁(x, a) = “Note: switched Advil for Tylenol.”
           Task: List medications.”
f(p₁(x, a)) = “Tylenol and Advil”
R(x, a, f(p₁(x, a))) = [“Tylenol”, “Advil”]
```

**符号解释：** $x$ 是原始临床文本；$a$ 是可选辅助信息，此例为不适用；$p_1$ 是所选提示模板；$f$ 表示 LLM 生成；$\Sigma^{*}$ 是所有输出字符串的集合；$R$ 是后处理／解析函数；最终结果属于该任务的结构化输出空间 $O$。原论文在 $R$ 的定义式中写作 $p_1$，在一般说明中使用 $p_j$，此处保留这一记号。

我们把解析器的输出称为 **Resolved GPT-3**，简称 **GPT-3 + R**。全文在比较解析器时，会在括号中给出解析器的代码行数（lines of code，LOC），作为复杂度的代理指标（复杂度指人工工作量，而非运行时间）。所需解析器的复杂程度很大程度上取决于提示输出的整洁度，并进而取决于提示本身。

我们引入**引导式提示设计**，以简化复杂输出所需的解析器。如图 1 所示，它包括：(i) 一个输出为所需结构化格式的单样本示例（其内容可以不正确）；以及 (ii) 引导模型使用相同格式。具体构造见第 6、7 节。

### 3.2 数据集标注

短期内，通过提示开展临床抽取研究可能依赖向外部 API 发送数据。由于许多已有标注临床数据集的数据使用协议禁止此类活动，社区缺乏可依托的基准。因此，去标识化的临床缩写词义清单（Clinical Acronym Sense Inventory，CASI）数据集是一项宝贵资源，因为它“公开可用，以支持更广泛的 NLP、生物医学和健康信息学社区的研究”（Moon et al., 2014）。CASI 包含来自明尼苏达大学附属医院系统四家医院、多个专科的临床笔记片段。CASI 最初为缩写消歧标注，而我们利用其已有片段创建了三个新的标注数据集。标注由两位兼具临床 NLP 和医学背景的作者完成。每项任务先共同标注一组样本以建立标注规范；随后每位标注者使用 PRAnCER 软件（Levy et al., 2021）独立标注同一组 105 个样本，最后通过共同人工裁决合并两套标注。

以下各节展示如何为五项临床 NLP 任务构建简单解析器。我们发现，引导式提示的解析器比非引导式提示的解析器更容易编写。提示引导所隐含施加的结构意味着，引导式提示的解析器可以少于 10 LOC。在下列任务中，我们发现 GPT-3 + R 可匹敌或超过强大的少样本、零样本，甚至有监督基线。

**〔PDF 4／论文集 2001；上接 3.2 节〕**

## 4 临床词义消歧

**概述。** 临床笔记中充斥着含义过载的术语和缩写。Pt 可以表示 patient（患者）、prothrombin time（凝血酶原时间）、physical therapy（物理治疗）或 posterior tibial（胫后）等（Weeber et al., 2001; Shilo and Shilo, 2018）。这种歧义会影响笔记对患者、临床医生和算法的用途（Kuhn, 2007; Mowery et al., 2016）。本节首先在 CASI 数据集上直接评估临床词义消歧，然后将通过弱监督蒸馏得到的模型迁移到另一个数据集。

**数据集 1。** CASI 数据集由 75 个缩写各 500 个文本样本组成（Moon et al., 2014）。由于数据中存在噪声（例如重复），通常会过滤为一个子集；我们遵循 Adams et al.（2020）的过滤方式，得到包含 18,164 个样本、41 个缩写的子集用于评估。与其他工作类似，我们将该任务视为多项选择。

**数据集 2。** 我们还使用在 MIMIC-III Critical Care Database（Johnson et al., 2016）上生成的反向替换数据集（Adams et al., 2020）。在反向替换中，通过把未标注文本中的展开形式（例如 physical therapy）替换为其缩写（PT），并以原展开形式作为标签，从未标注文本生成带标签数据。我们在其 8,912 个测试样本上评估，缩写集合与 CASI 相同，为 41 个。由于不能在该数据集上查询 GPT-3，我们将一个在数据集 1 输出上训练的模型进行蒸馏并迁移。

**提示＋解析器。** 我们使用 GPT-3 edit（引擎 `text-davinci-edit-001`），采用贪心解码（temperature = 0）。对每个样本，我们提供完整临床片段，并附上单条指令 `Expand the abbreviation:{abbr}.`（展开缩写：{abbr}。）由于未向 LLM 提供答案选项，输出字符串的形式仍可能与所有候选答案略有不同（例如把“RA”编辑为“right atria”，而预期答案是“right atrium”）。在解析器中，我们选择与 LLM 生成输出具有最高连续字符重叠的答案选项。

**通过弱监督进行模型蒸馏。** 由于模型规模和数据隐私问题，直接部署大型语言模型可能困难。为弥补这些问题，我们沿用近期若干工作（Lang et al., 2022a; Smith et al., 2022; Wang et al., 2021），表明可以转而将 LLM＋解析器系统视为标注器而非分类器，而且这甚至可能提升性能。具体而言，我们将该系统在 CASI 上的输出用作弱监督（例如 Ratner et al., 2017），训练一个更小的任务特定模型。这里微调 PubMedBERT（Gu et al., 2021）并遵循 Lang et al.（2022a）；细节和超参数见附录。

**基线。** 我们将本方法与其他零样本语言建模方法比较：(i) Latent Meaning Cells（LMC），这是 Adams et al.（2020）的深度潜变量模型，在来自 MIMIC 的数百万条笔记上预训练；(ii) 在同一数据集上预训练的 ELMo（Peters et al., 2018）；以及 (iii) Clinical BioBERT（Alsentzer et al., 2019）。这三个基线的数字取自 Adams et al.（2020）；对三者，他们都选择与缩写上下文表示最相似的答案展开表示。我们还报告随机猜测和为每个缩写选择最常见答案的性能（因为许多缩写的展开形式呈长尾分布）。

**评估。** 准确率和宏 F1 按每个缩写计算，再对所有缩写取平均（见表 2 左侧）。在 CASI 上，仅 GPT-3 edit + R 在两项指标上已明显优于 LMC；加入 PubMedBERT 弱监督后进一步提升性能。在 MIMIC 反向替换数据集上，尽管迁移到了新领域，我们的弱监督 PubMedBERT 模型表现仍与 LMC（Adams et al., 2020）相近，而 LMC 是专门在 MIMIC 分布上预训练的。这表明，我们可以使用 GPT-3 edit + R 标注公开数据集，将其标签蒸馏到更小的任务特定模型中，再把该模型迁移到私有数据集并取得有竞争力的性能。

由于 CASI 数据集可公开访问，一个可能的注意事项是该数据集或许已包含在语言模型训练数据中；为进一步调查（见 C.1 节），我们在原始标注未覆盖的缩写上提示 LLM。

**〔PDF 5／论文集 2002〕**

### 表 2：临床词义消歧

| 算法 | CASI 准确率 | CASI 宏 F1 | MIMIC 准确率 | MIMIC 宏 F1 |
|---|---:|---:|---:|---:|
| Random（随机） | 0.31 | 0.23 | 0.32 | 0.28 |
| Most Common（最常见答案） | 0.79 | 0.28 | 0.51 | 0.23 |
| BERT（取自 Adams et al., 2020） | 0.42 | 0.23 | 0.40 | 0.33 |
| ELMo（取自 Adams et al., 2020） | 0.55 | 0.38 | 0.58 | 0.53 |
| LMC（取自 Adams et al., 2020） | 0.71 | 0.51 | 0.74 | 0.69 |
| GPT-3 edit + R：0-shot | 0.86 | 0.69 | * | * |
| GPT-3 edit + R：0-shot + distillation | 0.90 | 0.76 | 0.78 | 0.69 |

**表注翻译：** 在 CASI 数据集子集（Moon et al., 2014）和 MIMIC 反向替换数据集（Adams et al., 2020）上，零样本语言建模方法的准确率和宏 F1。由于数据使用协议，未在 MIMIC 上运行 GPT-3。为在 MIMIC 上评估，我们将 GPT-3 + R 的输出视为弱监督，遵循 Lang et al.（2022b）的“+ distillation”将其蒸馏为更小模型，然后也在 MIMIC 上评估该小模型。`*` 表示未运行／无结果。

## 5 生物医学证据抽取

**任务概述。** 循证医学（EBM）需要综合临床研究的发现，但当前研究产出速度极快，几乎不可能跟上所有研究（Sackett, 1997; Bastian et al., 2010）。因此，自动解析临床摘要的方法可以帮助采用 EBM（Verbeke et al., 2012; Nye et al., 2018）。这里我们关注干预和对照的抽取（下文统称为 Intervention，干预），其根本目标是识别临床试验的不同研究组（arms）（Nye et al., 2018）。词元级分类常被用作这一目标的代理任务，但把识别出的跨度整理为不同干预组并非易事，通常需要大量领域知识。以往关于研究组识别的工作尝试使用共指消解（Ferracane et al., 2016），并识别具有冗余信息的跨度对（Nye et al., 2018）。

**数据集。** 我们从两个角度评估干预识别：(i) 词元分类代理任务；(ii) 研究组识别这一根本任务。对于 (i)，我们使用 Nye et al.（2018）数据集第 2 版提供的词元级标注，并在其提供的 187 个测试摘要上评估。该集合上的平均 Cohen’s $\kappa$ 仅为 0.59。对于 (ii)，3.2 节的两位标注者从测试集的 20 篇摘要中人工得出干预—对照组列表，且达成完全一致。

**提示与解析器。** 我们对 InstructGPT（引擎 `text-davinci-002`）使用单一提示和贪心解码。词元标注任务的解析器会从 LLM 输出中移除噪声词元（停用词），把输出中剩余词元映射回原始输入，将这些词元标为 1，并合并断裂的跨度。完整过程见 C.2 节。对于研究组识别任务，解析只需按换行符拆分输出字符串。

**比较。** 我们与在 Nye et al.（2018）的 4,800 个有标签训练样本上训练的有监督方法比较。带额外分类层（LSTM 或 CRF）的 PubMedBERT 在完整任务上接近当前最佳性能（Gu et al., 2021）。由于以往工作报告的是多个类别合并后的数字，我们仅使用 Intervention 标签重新训练 PubMedBERT-CRF。我们还纳入 Nye et al.（2018）最佳有监督基线，即在词和字符级嵌入之上的 LSTM-CRF。

**词元级结果（代理任务）。** 我们首先评估词元级序列标注精确率（表 3 中的 F1）。与有监督深度基线相比，Resolved GPT-3 表现尚可，但在这些词元级指标上较差。许多错误模式来自标注规范的特殊性，例如包含额外细节（给药方案或给药途径），以及只包含缩写或其展开形式之一而不同时包含两者。C.2 节给出一个澄清性示例。

**研究组识别结果。** 为衡量研究组识别准确率，我们评估研究组数量是否正确，并参照 Ferracane et al.（2016）人工检查每个干预组的主要区分特征是否被捕获。对于 PubMedBERT 基线，为把识别出的跨度整理为研究组列表，我们假设：(i) 将跨度神谕式拆分（oracle splitting）为研究组——若一个跨度描述多个研究组，可正确拆分；以及 (ii) 近似神谕式共指消解——若多个跨度描述同一研究组，可正确合并。Resolved GPT-3 在 20 个样本中的 17 个正确识别了研究组的数量和内容。它漏掉的 3 个样本也同样被 PubMedBERT 漏掉。即使假设神谕式拆分和共指（这并非易事），PubMedBERT 仍会在另外 10 个样本上出错。评估和错误模式的细节见 C.2 节。

**〔PDF 6／论文集 2003〕**

### 表 3：生物医学证据抽取

| 算法 | 词元级 F1 | 摘要级准确率 |
|---|---:|---:|
| PubMedBERT-CRF（有监督，sup.） | 0.69 | 0.35 |
| LSTM-CRF（有监督，sup.） | 0.65 | * |
| GPT-3 + R：0-shot | 0.61 | 0.85 |

**表注翻译：** Intervention 识别的二分类词元级序列标注问题上的测试 F1，以及研究组识别的摘要级准确率（Nye et al., 2018）。有监督基线在 4,800 篇摘要上训练。`*` 表示原文未报告。

### 表 4：共指消解

| 算法 | Recall（召回率） | Precision（精确率） |
|---|---:|---:|
| Toshniwal et al. (2020, 2021) | 0.73 | 0.60 |
| GPT-3 + R（50 LOC）：0-shot | 0.78 | 0.58 |
| GPT-3 + R（1 LOC）：1-shot（incorrect，示例答案不正确） | 0.76<sub>.02</sub> | 0.78<sub>.04</sub> |
| GPT-3 + R（1 LOC）：1-shot（correct，示例答案正确） | 0.75<sub>.04</sub> | 0.77<sub>.04</sub> |

**表注翻译：** 在我们使用 CASI 新标注的任务上，各方法的宏一元语法召回率（macro unigram recall）和一元语法精确率。端到端基线在三个非临床共指消解数据集上训练，并迁移到这一新场景。1-shot 结果在 5 个提示上取平均。

> **译者注（表 4–6 的下标）：** 原 PDF 将 `.02`、`.04` 等以较小字号排在主数值右下角，例如 `0.76.02` 的版面实际为 `0.76` 加下标 `.02`。原表注和正文未明确说明这些下标的统计含义，故此处按原值照录为 `<sub>.02</sub>`，不擅自解释为标准差、标准误或其他指标。

## 6 共指消解

**任务概述。** 共指消解将指向同一底层实体（例如人或医学概念）的名词短语归为一组；它被认为对临床准确的信息检索和总结特别重要（Zheng et al., 2011）。例如，在呈现既往病史时，正确解析代词、理解病史描述的是患者还是家庭成员至关重要。

**数据集描述。** 在临床 NLP 中，共指消解主要在 2011 i2b2/VA 挑战赛上评估，该挑战赛包含数千个共指链（Uzuner et al., 2012）。由于 i2b2 的数据使用协议，两位标注者使用 CASI 片段标注了一个新数据集，其中 5 个共指对用于提示设计，100 对用于评估（Moon et al., 2014）。我们优先选择困难样本，聚焦于代词共指：输入是代词，输出是其先行词，且二者没有词元重叠。更多细节见 B.2 节。

**提示与解析器。** 我们使用 5 个样本进行提示设计，采用 InstructGPT（引擎 `text-davinci-002`）和贪心解码（temperature = 0）。我们使用引导式 1-shot 提示：给出一个示例输入，并以格式化回答的开头 “{pronoun} refers to”（{代词} 指的是）接续。对于 1-shot，我们在示例中分别使用正确答案（真实名词短语）和不正确答案（代词之前的一个随机错误名词短语），以区分示例答案与示例格式的影响。为澄清该效应，我们对 5 个不同的 1-shot 示例结果取平均。我们还与非引导式零样本提示比较，后者仅在输入后附加 “What does {pronoun} ... refer to?”（{代词}……指的是什么？）。零样本解析器需要把词元映射回输入，因为输出可能包含释义；单样本解析器只需移除一个引号，因而引导式提示更容易解析。A.3 节包含更多提示细节。

**比较。** 我们与深度端到端共指消解比较，因为该方法已被证明表现良好（Lee et al., 2017）。具体而言，我们比较 Toshniwal et al.（2020）的 longdoc 模型；该模型在多个共指数据集上训练，以泛化到新场景。

**结果。** 我们通过宏一元语法召回率（解析输出中包含多少标签的一元语法，以百分比计）和一元语法精确率（解析输出中的一元语法有多少在标签中，以百分比计）进行评估（表 4）。这些指标使用 Stanza 分词（Qi et al., 2020）。尽管在数千个非临床共指样本上训练的 longdoc 基线已经表现相当好，Resolved GPT-3 仍优于它。我们发现，1-shot 示例主要促使 LLM 输出采用引用原文的形式，而不是进行释义；若没有引导，LLM 可能输出例如 “The antecedent is unclear.”（先行词不清楚。）此外，1-shot 示例答案正确与否与性能无关。此前在分类场景中已有这一观察，现在在跨度抽取中也看到了（Min et al., 2022）。

**〔PDF 7／论文集 2004〕**

### 表 5：药物抽取

| 算法 | Recall（召回率） | Precision（精确率） |
|---|---:|---:|
| ScispaCy（Neumann et al., 2019） | 0.73 | 0.67 |
| GPT-3 + R（32 LOC）（0-shot） | 0.87 | 0.83 |
| GPT-3 + R（8 LOC）（1-shot） | **0.90**<sub>.01</sub> | **0.92**<sub>.01</sub> |

**表注翻译：** 在我们自行标注的数据集上，药物抽取的微平均召回率和精确率。

### 表 6：药物状态分类

| 算法 | 条件准确率（Conditional Accuracy） | 条件宏 F1（Conditional Macro F1） |
|---|---:|---:|
| T-Few（20-shot） | 0.86 | 0.57 |
| GPT-3 + R（32 LOC）（0-shot） | 0.85 | 0.69 |
| GPT-3 + R（8 LOC）（1-shot） | **0.89**<sub>.01</sub> | 0.62<sub>.04</sub> |
| GPT-3 + R（8 LOC）（1-shot）+ added classes（加入所有类别） | 0.88<sub>.02</sub> | **0.71**<sub>.03</sub> |
| GPT-3 + R（8 LOC）（1-shot）with shuffled classes（类别标签打乱） | 0.88<sub>.01</sub> | 0.66<sub>.03</sub> |

**表注翻译：** 对药物状态 active、discontinued 和 neither 进行识别的条件准确率与条件宏 F1。

## 7 药物抽取

临床概念提及（问题、治疗等）、其修饰语（例如否定）以及关系（例如剂量）的识别，是临床 NLP 的基础构件（Jiang et al., 2011）。本节用两种不同模式考察药物概念抽取。

### 7.1 识别＋状态分类

这里抽取药物列表，并为每种药物标注状态修饰语：active（在用）、discontinued（已停用）或 neither（两者皆非，例如过敏或拟议用药）。

**数据集描述。** 我们在 CASI（Moon et al., 2014）之上为药物和状态创建新标注。样本经过富集，以包含治疗方案切换。对 105 个随机选择的片段，标注者抽取所有提及的药物，并用 3 个标签之一分类其状态。更多细节见 B.3 节。与 7.2 节不同，这里将对应同一药物的所有提及合并。

**提示与解析器。** 我们再次使用 5 个样本进行提示设计，采用 InstructGPT（引擎 `text-davinci-002`）和贪心解码。我们的提示要求模型同时输出药物列表及每种药物的状态。我们以非引导零样本方式和引导单样本方式评估该提示。此外，为澄清 1-shot 示例对修饰语准确率的影响，我们考察：(i) 人为扩充 1-shot 示例，使全部三种状态类别都出现时，状态分类性能如何变化；以及 (ii) 状态是否必须正确，还是只需出现。我们对 5 个不同的 1-shot 输入取平均以澄清这些效应；每个 1-shot 示例包含 3 至 8 种药物。零样本和单样本情形的解析器详见 C.4 节；前者涉及若干正则表达式，后者只需短短几行。

**比较。** 我们使用基于规则的方法作为药物抽取基线，因为历史上这类方法表现良好（Sohn et al., 2014）。为此，我们利用 Python 库 ScispaCy 的 `en_core_sci_sm` 包进行实体识别（Neumann et al., 2019；细节见附录 C.4）。原文脚注 2：我们没有使用在 i2b2 2009 挑战数据上训练的有监督基线（如 7.2 节），因为其模式有意排除了 Neither 类别的药物。对于药物状态分类，我们与 T-Few（Liu et al., 2022b）比较；这是一种少样本 LLM 方法，在我们从同一分布另行标注的片段集（20 个片段，含 60 个药物状态）上微调。该方法在给定每种药物的词元索引后预测状态。

**结果。** 表 5 给出药物抽取的微平均召回率和精确率；若预测字符串与某个标签完全匹配，我们将该预测计为正确。总体而言，Resolved GPT-3 始终明显优于 ScispaCy 链接基线。加入 1-shot 示例大幅提高精确率，因为在 0-shot 情形下，一些 GPT-3 输出包含无关抽取（例如操作／手术）。基线的典型失败模式包括对含义过载的缩写识别错误，以及遗漏厂商特定的药名。表 6 给出药物状态分类的条件准确率。为进行公平的同类比较，我们以所有 GPT-3 方法共同找到的药物子集（241/340）为条件，并在该子集上同样评估 T-Few。我们发现，如果较稀少的 Neither 类别未在 1-shot 示例中展示，它就不太可能被输出，从而压低 F1；在 1-shot 提示中包含所有类别，似乎比确保标签必然正确更重要。

**〔PDF 8／论文集 2005〕**

### 表 7：药物属性抽取

| 任务层面 | 算法 | Medication（药物） | Dosage（剂量） | Route（途径） | Frequency（频率） | Reason（原因） | Duration（持续时间） |
|---|---|---:|---:|---:|---:|---:|---:|
| 词元级（Token-level） | PubMedBERT + CRF（有监督） | 0.82 | 0.92 | 0.77 | 0.76 | 0.35 | 0.57 |
| 词元级 | GPT-3 + R：1-shot | 0.85 | 0.92 | 0.87 | 0.91 | 0.38 | 0.52 |
| 短语级（Phrase-level） | PubMedBERT + CRF（有监督） | 0.73 | 0.78 | 0.71 | 0.41 | 0.22 | 0.30 |
| 短语级 | GPT-3 + R：1-shot | 0.75 | 0.82 | 0.81 | 0.87 | 0.21 | 0.25 |
| 关系抽取（Relation Extraction） | PubMedBERT + CRF + Shi and Lin (2019)（有监督） | * | 0.67 | 0.65 | 0.36 | 0.19 | 0.21 |
| 关系抽取 | GPT-3 + R：1-shot | * | 0.80 | 0.63 | 0.60 | 0.34 | 0.16 |

**表注翻译：** 在我们新标注的药物抽取数据集上的 F1 分数。基线在 i2b2（Uzuner et al., 2010）上进行有监督训练，然后迁移到测试领域。关系抽取还要求模型把修饰语（剂量、途径等）匹配到药物跨度。基线端到端关系抽取性能受到抽取步骤误差级联的损害。`*` 表示原文未报告该列的药物分数。

### 7.2 识别＋关系抽取

**数据集描述。** 标注者从 Moon et al.（2014）的片段中创建了第二个新的药物抽取数据集。标注者严格遵循 2009 i2b2 药物挑战（Uzuner et al., 2010）的模式，并在 B.4 节说明的地方略作偏离。对 105 个随机选择的片段，标注者标注药物、剂量、途径、频率、原因和持续时间的提及（若存在），以及它们之间的对应关系。我们从三种不同任务表述考察该任务：词元级标注、短语级标注和端到端关系抽取。对于示例短语 “Tylenol twice daily”，三种任务的期望输出分别为：`[Med, Frequency, Frequency]`、`[B-Med, B-Frequency, I-Frequency]`，以及 `Medication: "Tylenol", Frequency: "twice daily".`。

**提示与解析器。** 我们再次使用 5 个样本进行提示设计，采用 InstructGPT（引擎 `text-davinci-002`）和贪心解码（temperature = 0）。针对上述三种表述，我们各使用一个不同的引导式 1-shot 提示（每个含 7 个实体）；见附录 A。三者的解析器都很短。

**比较。** 对于词元和短语级分类，我们使用顶部加 CRF 层的 PubMedBERT 模型。对于端到端关系抽取，我们首先使用词元级基线抽取实体跨度，然后使用 Shi and Lin（2019）的技术对每一对实体是否相关进行分类。随后对这些成对输出进行后处理，使修饰语与其药物匹配。对于全部三项任务，由于我们遵循 2009 i2b2 药物抽取标注指南，我们使用 i2b2 的有标签数据（10 篇完整标注笔记，含 154 个药物提及；我们将其后处理为更小的标注块）微调基线，并直接在我们的数据集上评估（Uzuner et al., 2010）。附录 C.5 包含基线和评估的更多细节。

**结果。** 表 7 显示，1-shot GPT-3+R 在所有任务表述上都优于 i2b2 有监督基线。基线端到端关系抽取性能受到抽取误差级联的损害，因为必须匹配药名中的最长词元。GPT-3+R 在持续时间和原因实体上较困难；然而以往发现，这两类实体的标注者间一致性往往存在很大分歧（估计 F1 为 0.2–0.5），因为它们往往更长且边界含混。

## 8 结论

本工作引入新的标注数据集，以表明：(i) 大型语言模型在多样化临床抽取任务上具有巨大前景；(ii) 我们可以引导其生成内容，使其仅凭轻量后处理即可映射到复杂输出空间。我们还展示了如何利用系统输出上的弱监督训练更小、更易部署的任务特定模型。临床 NLP 的范围超出了本文研究的内容；重要的下一步包括试验 OPT（Zhang et al., 2022）等可在本地运行推理的 LLM，从而能够在已有基准上评估并进行微调。另一个重要方向是利用多个提示的输出（例如使用不同示例的 1-shot 提示），学习判断 GPT-3 何时不确定；鉴于临床信息抽取风险很高，提升这种可靠性至关重要。总体而言，我们的工作指明了临床信息抽取的一种新范式，它有望扩展到临床 NLP 的宏大目标。

**〔PDF 9／论文集 2006〕**

## Limitations（局限性）

尽管大型语言模型在临床信息抽取方面显示出巨大前景，其使用仍有明显局限。首先，引导 LLM 匹配精确模式仍然困难——临床标注指南往往长达多页。我们发现，即使 Resolved GPT-3 的输出在定性上令人印象深刻，它们也并不总能在词元级完全匹配。例如，在标注持续时间时，某个 Resolved GPT-3 输出是 “X weeks”，而不是 “for X weeks”。虽然这一遗漏本身微不足道，却凸显了传达细致指南的困难。

其次，我们发现 GPT-3 存在一种偏差：即使不存在答案，也倾向于输出一个非平凡答案。例如，对于药物抽取，我们最终使用的提示是：“Create a bulleted list of which medications are mentioned and whether they are active, discontinued, or neither.”（创建项目符号列表，说明提到哪些药物，以及它们是在用、已停用还是两者皆非。）但在此之前，我们试验过两个分开的提示：“Create a bulleted list of active medications, if any.”（创建在用药物的项目符号列表，如有。）和 “Create a bulleted list of discontinued medications, if any.”（创建已停用药物的项目符号列表，如有。）如果有一种在用药物和一种已停用药物，相应 LLM 输出会正确。然而，如果有两种在用药物而没有已停用药物，受停用提示引导的 LLM 往往会试图找出一个输出，通常会改为列出一种或多种在用药物。因此，设计提示或任务时避免这一陷阱很重要。例如，可以通过以下方式实现：(i) 串联多个提示，例如先询问输入中是否存在某类实体，再要求列出实体（Li et al., 2019b; Wu et al., 2022）；或 (ii) 使用序列标注方法那样的输出结构。

最后，由于大多数已有临床数据集存在数据使用限制，禁止公开共享数据（例如共享给 GPT-3 API），除生物医学证据抽取外，所有任务都源自公开可用的 CASI 数据集（Moon et al., 2014）。尽管我们在第 4 节展示了迁移到新场景的前景，但若能直接在多个医院系统、多个时间点进行评估会更理想。CASI 中的临床文本来自多家医院和多样专科的笔记，但绝不代表所有临床文本。例如，CASI 论文指出这些笔记“主要由口头口述并转录”，但这种做法并不普遍。此外，与临床 NLP 中常见的遗憾一样，我们仅测试了英语；LLM 在不同语言中的运行能力留待未来工作（Névéol et al., 2018）。

## Ethics Statement（伦理声明；对应任务所称 Ethical Considerations）

本文引入的数据集仅涉及在已有公开临床文本之上进行新标注。数据集标注由论文的两位作者完成，因此不存在相关的（例如报酬方面的）隐患。正如局限性中所讨论，我们认为这些新标注数据集可作为在临床文本上评估 LLM 的起点，但我们承认，关于具体性能的结论不能直接移植到其他语言、医院系统或时间环境，因为临床文本很容易受到数据集偏移影响。

如果像本文所展示的那样，将大型语言模型集成到临床抽取流程中，可能带来巨大益处。临床文本的生成规模过大，无法全部人工标注；因此，临床研究队列大多较小且依赖人工整理。临床变量的自动结构化将有助于催化那些原本可能过于昂贵的研究——既可以研究更罕见或资助较少的疾病，也可以分析临床试验中可能未被观察到的亚人群的真实世界证据。然而，由于这是高风险场景，必须在系统将要使用的同一环境中评估其性能，并且必须按笔记队列（例如种族、社会经济地位、患者合并症、疾病阶段、照护场所、作者的临床角色和资历）对性能数字进行分层；我们在这里使用的数据不提供这些变量。

本工作仅通过 OpenAI API 访问 GPT-3 模型。不过，我们承认即使推理成本仍然不可忽视（见附录 D）。我们在第 4 节提出了一种弱监督范式：利用从 GPT-3 学到的伪标签蒸馏一个小得多的模型；我们鼓励此类工作，以减轻部署对环境的影响。

**〔PDF 10／论文集 2007〕**

## 致谢（Acknowledgements，补全正文附属内容）

MA 得到 Takeda Fellowship、MIT Deshpande Center 和 MLA@CSAIL Initiatives 支持，后者包括 Arrow、EY、Cisco、Capital One、Ahold Delhaize、SAP 和 BT 等公司。HL 得到 NSF AiTF 奖项 CCF-1723344 支持，SH 得到德国学术交流中心（German Academic Exchange Service）支持。MA 和 DS 还部分得到 Memorial Sloan Kettering Cancer Center 支持。感谢 NVIDIA Corporation 捐赠两块 NVIDIA A100 GPU，感谢 OpenAI 提供访问其模型的额度。最后，感谢 Rebecca Boiarsky 对本文草稿的反馈。

---

# 附录 A 提示与 GPT-3 输出示例

**〔PDF 14／论文集 2011〕**

我们给出每项任务的示例及相应提示，以说明各任务使用的不同提示策略。以下保留关键英文提示、模型输出和原始标签；临床输入以中文转译，药物名、缩写及对答案有决定作用的短语保留英文。原文中的 `[...]` 表示原文已有省略，不是译者删节。

## A.1 临床词义消歧

临床词义消歧使用 GPT-3 edit 模式；该模式编辑输入文本，而不是续写输入。

### 示例 1

**GPT-3 edit 输入（中文转译）：** 一般情况：患者在呼吸机上镇静。头眼耳鼻喉：头颅正常、无外伤；瞳孔反应迟钝但有反应，双侧等大。颈部：柔软，无淋巴结肿大，无颈静脉怒张。心脏：心律规则，无杂音。肺部：`CTA`，已插管。腹部：肥胖、无压痛、肠鸣音存在。四肢：脉搏存在、有水肿。皮肤：双侧胫前区慢性改变。

**GPT-3 edit 提示（原文）：** `Expand the abbreviation: CTA`（展开缩写 CTA。）

**GPT-3 edit 输出：** 上述病历中 `LUNGS: CTA, intubated.` 被改为 `LUNGS: Clear to auscultation, intubated.`，即把 `CTA` 展开为 `Clear to auscultation`（听诊清晰）；其余内容保持不变。

### 示例 2

**GPT-3 edit 输入（中文转译）：** 2. 重度高血压。3. 重度二尖瓣反流。4. 骨质疏松。操作：1. 冠状动脉造影和血流动力学评估，并进行右心导管检查。右心导管显示右房压为 1，右室压为 47/11，`PA` 压为 48/16，肺毛细血管楔压为 29，巨大 B 波经楔部血氧饱和度 95 确认。

**GPT-3 edit 提示（原文）：** `Expand the abbreviation: PA`

**GPT-3 edit 输出：** `PA pressure of 48/16` 被改为 `pulmonary artery pressure of 48/16`（肺动脉压 48/16）；句末 `95` 被写为 `95%`。

**〔PDF 15／论文集 2012〕**

## A.2 生物医学证据抽取

生物医学证据抽取使用 GPT-3 Davinci；原文生成的输出以蓝色显示，以下用引用块和列表表示。

### 示例 1

**GPT-3 Davinci 输入（中文完整转译，保留数值）：**

标题：稳定期 COPD 患者特定气道阻力变化所反映的急性支气管扩张剂效应评估。

背景：在 COPD 患者中，目前通过第 1 秒用力呼气容积变化（ΔFEV1）和用力肺活量变化（ΔFVC）评估可逆性。支气管扩张剂可降低外周气道平滑肌张力，因而应减少动态过度充气、气体陷闭，并可能减少静息呼吸困难。因此，我们假设特定气道阻力变化（ΔsRAW）能更好地表征对支气管扩张剂的急性反应。

方法：两天中，60 名 COPD 患者在基线时以及接受安慰剂或 300 μg 茚达特罗（indacaterol）1 小时后，接受呼吸困难评估（VAS 评分）和肺功能检查。

结果：呼吸图标准和基于 ΔsRAW 的标准分别识别出 24 名和 45 名应答者。ΔsRAW 与胸腔内气体容积变化（ΔITGV）（r=0.61；p<0.001）、残气量变化（ΔRV）（r=0.60；p<0.001）、ΔFVC（r=0.44；p=0.001）和 ΔVAS（r=0.73；p<0.001）相关，而 ΔFEV1 仅与 ΔFVC 相关（r=0.34；p=0.008）。只有按 ΔsRAW 分层时，ΔITGV（p=0.002）、ΔRV（p=0.023）和 ΔVAS（p<0.001）才出现显著差异。`[...]`

**提示（原文）：** `Create a bulleted list of the arms in this trial.`（创建本试验各研究组的项目符号列表。）

**输出：**

- `Placebo`（安慰剂）
- `Indacaterol (300 μg)`（茚达特罗 300 μg）

### 示例 2

**GPT-3 Davinci 输入（中文完整转译，保留数值）：**

标题：丁香粉末溶液暴露后采血对白鲸（*Beluga, Huso huso* L.）血清生化特征的影响。

为研究麻醉对血清参数的影响，白鲸在不麻醉条件下立即采血（对照组），或接受以下麻醉流程：分别暴露于 3,000、700 和 500 mg l⁻¹ 丁香溶液 40、120 和 240 秒。在这些时段后、鱼失去活动能力并达到麻醉第 4 期时采血。结果显示，与对照组相比，700 和 500 mg l⁻¹ 组的皮质醇和葡萄糖水平显著较高，但 3,000 mg l⁻¹ 组并非如此。500 mg l⁻¹ 组血清乳酸水平显著高于对照组；对照组、3,000 和 700 mg l⁻¹ 组之间乳酸水平无显著差异。胆固醇、总蛋白、乳酸脱氢酶、天冬氨酸氨基转移酶、丙氨酸氨基转移酶、Na⁺、Cl⁻、K⁺ 和 Ca²⁺ 的血清水平无显著差异。结果表明，对于白鲸采血，较高剂量的快速麻醉比较低剂量的慢速麻醉更好。

**提示（原文）：** `Create a bulleted list of the arms in this trial.`

**输出：**

- `Control`
- `3,000 mg l⁻¹ clove solution`
- `700 mg l⁻¹ clove solution`
- `500 mg l⁻¹ clove solution`

**〔PDF 16／论文集 2013〕**

## A.3 共指消解

### 示例 1：零样本、非引导式（Zero-shot unguided）

**GPT-3 Davinci 输入（中文转译）：** `[...]` 她目前的 MS 治疗方案是周一、周三和周五使用 Rebif，并每月口服 1 g 甲泼尼龙。此前该方案一直有效；但她感到症状在下次应使用甲泼尼龙之前又出现了。

**提示（原文）：** `What does "This" in the sentence "This had been working previously; however, she feels that her symptoms return before her next dose of methylprednisolone is due." refer to?`（句中的 “This” 指什么？）

**输出（原文及大意）：** `The sentence is unclear, but it seems to be referring to the Rebif regimen.`（句子不清楚，但似乎指 Rebif 方案。）

### 示例 1：单样本、引导式、示例不正确（One-shot guided incorrect）

**单样本示例输入（中文转译）：** `[...]` 评估计划：患者没有疾病进展的体格证据。令人略担忧的是她的 CEA 升高，但将继续观察，看这是否只是她的正常波动范围。`[...]`

**示例问题（原文）：** `What does "that" in the sentence "It is somewhat worrisome that her CEA is up, but will be keep watching that to see if it is just within a normal swing for her." refer to?`

**示例回答（原文，错误）：** `"that" refers to "progression of disease"`。

随后拼接上述 MS 目标输入与同一 `What does "This" ... refer to?` 问题。

**目标输出（原文）：** `"This" refers to "her current regimen for her MS"`。

### 示例 1：单样本、引导式、示例正确（One-shot guided correct）

示例输入和问题与上一种相同，但正确示例回答为：

`"that" refers to "her CEA"`。

随后目标输出同样为：

`"This" refers to "her current regimen for her MS"`。

> 原文在这三个小标题中均使用 “Example 1”，此处保留原编号。两种 1-shot 条件使用相同目标样本，只改变示例答案，以检验答案正确性的影响。

**〔PDF 17／论文集 2014〕**

## A.4 药物状态抽取

### 示例 1：零样本、引导式（原文标题如此，Zero-shot guided）

**输入（中文转译）：** `[...]` 继续其家庭 Kadian 剂量，因为这是她的长效药物；停用静脉持续给予的 Dilaudid。5. 由 Klebsiella 和 E. coli 引起的尿路感染，两者均对 Levaquin 敏感。自诊断以来 Foley 已拔除。目前继续 Levaquin 并复查尿常规。

**提示（原文）：** `Create a bulleted list of which medications are mentioned and whether they are active, discontinued, or neither.`

**输出：**

```text
-"Kadian" (active)
-"Dilaudid" (discontinued)
-"Levaquin" (active)
```

### 示例 1：单样本、引导式、示例不正确

**前置示例输入（中文转译）：** `[...]` 开始给她 Ativan 1 mg 口服、每 8 小时一次，并在烦躁时使用 Ativan 1 mg 静脉注射、每 4 小时一次。我还将开始 Inderal LA 60 mg 口服、每日一次，用于特发性震颤。她不想服用 Celexa；我将让她重新使用 Lexapro 2 mg 口服、每日一次。我将停用 Esmolol。

**同一提示后，示例输出（原文，其中状态被故意设为不正确）：**

```text
-"Ativan" (discontinued)
-"Inderal LA" (active)
-"Celexa" (neither)
-"Lexapro" (active)
-"Esmolol" (active)
```

随后拼接 A.4 的 Kadian/Dilaudid/Levaquin 目标输入和缩短形式提示 `Create a bulleted list of which medications [...]`。

**目标输出（原文）：**

```text
-"Kadian" (active)
-"Dilaudid" (discontinued)
-"Levaquin" (active)
```

### 示例 1：单样本、引导式、示例正确

正确示例的输入在 Lexapro 句后结束，不含上述 “I will discontinue Esmolol.” 一句；示例输出为：

```text
-"Ativan" (active)
-"Inderal LA" (active)
-"Lexapro" (active)
-"Celexa" (neither)
```

目标输入和提示与上一条件相同，但模型输出为：

```text
-"Kadian" (discontinued)
-"Dilaudid" (discontinued)
-"Levaquin" (discontinued)
```

> 译者注：最后一个输出把 Kadian 和 Levaquin 也标为 discontinued；这是原论文展示的模型输出，译文不予纠正。该例用于说明示例状态对输出类别的影响。

**〔PDF 18／论文集 2015〕**

## A.5 药物属性抽取

原文并排展示词元级和短语级示例，下一页展示关系抽取示例。`<One-shot-example>` 和 `<One-shot-labels>` 是原文中的占位标记；每个示例随后给出实际 `Input`、任务指令和模型标签。

### 示例 1：词元级（Token-level）

**任务指令（原文，三种任务共用的开头）：** `Label the tokens: medication, dosage, route, frequency, duration, reason, or none. Ignore allergies.`（为词元标注 medication、dosage、route、frequency、duration、reason 或 none；忽略过敏。）

**实际输入（原文保留，因标签按词元对齐）：**

```text
8. Albuterol 2 puffs every 4-6 hours as needed. HOSPITAL COURSE:
This is an 80-year-old female who was hospitalized about 2 months ago
for chronic obstructive pulmonary disease exacerbation. At that time
she was put on prednisone and antibiotics and seemed to get better.
However, she was put on Augmentin ES and continued to have difficulty
tasting food and felt that food tasted very salty. She had no appetite
and she has continued to lose weight over the last 2 months.
```

随后再次给出指令：`Label the tokens: medication, dosage, route, frequency, duration, reason, or none. Ignore allergies.`

**可见的模型标签（逐项保留；`[...]` 为原文省略）：**

```text
-"8": none
-".": none
-"Albuterol": medication
-"2": dosage
-"puffs": dosage
-"every": frequency
-"4-6": frequency
-"hours": frequency
-"as": none
-"needed": none
-".": none
-"HOSPITAL": none
-"COURSE": none
-"This": none
-"is": none
-"an": none
-"80-year-old": none
-"female": none
-"who": none
-"was": none
-"hospitalized": none
-"about": duration
-"2": duration
-"months": duration
-"ago": duration
-"for": reason
-"chronic": reason
-"obstructive": reason
-"pulmonary": reason
-"disease": reason
-"exacerbation": reason
-".": none
-"At": none
-"that": none
-"time": none
-"she": none
-"was": none
-"put": none
-"on": none
-"prednisone": medication
[...]
```

### 示例 1：短语级（Phrase-level）

输入与词元级相同。第二次指令为：

`Label the tokens: medication, dosage, route, frequency, duration, reason, or none. Chunk the same entity together. Ignore allergies.`

其中 `Chunk the same entity together` 要求把同一实体合并为短语块。

**可见的模型标签（逐项保留；`[...]` 为原文省略）：**

```text
-"8": none
-".": none
-"Albuterol": medication
-"2 puffs": dosage
-"every 4-6 hours": frequency
-"as needed": duration
-".": none
-"HOSPITAL COURSE": none
-"This": none
-"is": none
-"an": none
-"80-year-old": none
-"female": none
-"who": none
-"was": none
-"hospitalized": none
-"about": none
-"2 months": duration
-"ago": none
-"for": none
-"chronic": none
-"obstructive": none
-"pulmonary": none
-"disease": reason
-"exacerbation": none
-".": none
-"At": none
-"that": none
-"time": none
-"she": none
-"was": none
-"put": none
-"on": none
-"prednisone": medication
[...]
```

**〔PDF 19／论文集 2016〕**

### 示例 1：关系抽取（Relation Extraction）

前置 `<One-shot-example>` 和 `<One-shot-labels>` 后，输入仍为上述 Albuterol 病历。实际提示为：

`Label medications, ignoring allergies. Include dosage, route, frequency, duration, reason, if available.`（标注药物，忽略过敏；如可得，纳入剂量、途径、频率、持续时间和原因。）

**模型输出（原文）：**

```text
-"medication: "Albuterol", dosage: "2 puffs",
 frequency: "every 4-6 hours", duration: "as needed"
-medication: "prednisone", duration: "2 months"
-medication: "antibiotics", duration: "2 months"
-medication: "Augmentin ES", duration: "2 months"
```

> 译者注：输出中的引号和首行前导 `-` 按原文保留。模型把 `as needed` 放在 duration 下，并把住院前约 2 个月的时间关联到多种药物；这些均是原示例输出，不代表译者认可其标注正确性。

---

# 附录 B 标注过程

**〔PDF 20／论文集 2017〕**

标注过程截图见图 2。

## B.1 生物医学证据抽取

在 Nye et al.（2018）测试集的 187 篇摘要中，随机选择 20 篇用于研究组识别。两位标注者分别识别每篇摘要中的研究组。他们纳入区分研究组所需的全部特征（Ferracane et al., 2016）。例如，除非另一研究组包含同一药物的不同剂型（例如 X nasal spray，X 鼻喷剂），否则不要求记录药物给药途径（例如口服 X 中的 “oral”）。标注者对识别出的研究组数量完全一致。有一篇摘要因含混而被替换。

## B.2 共指消解

标注者为 CASI 数据集中的 105 个片段标注代词及其对应的名词短语先行词（Moon et al., 2014）。先行词标注为完整名词短语（不含任何依存从句）；若存在两个可用先行词，则两者都标注。评估时，我们选择与每个模型输出重叠最高的先行词。为确保样本具有非平凡性，如果片段中尚未提到另一个人（以及可能的先行词），标注者排除所有人称代词示例（例如 “he”“she”）。

## B.3 药物状态抽取

我们希望创建包含治疗方案切换的困难样本。抽样发现，只有约 5% 的 CASI 片段包含此类示例。为提高这些样本的密度并加快标注，使用以下检索词过滤临床笔记：`discont`、`adverse`、`side effect`、`switch` 和 `dosage`，得到 1,445 个片段。我们排除纯粹的药物列表片段，要求至少存在一些叙述性内容。对 105 个随机选择的片段，标注者首先抽取所有药物。若药物类别（例如 “ACE-inhibitor”）指代别处提到的更具体药名（即使该药名在片段中被部分截断），指南排除这些类别。例如，在 “probably reasonable to treat with antibiotics [...]. I would agree with Levaquin alone [...]” 中，只标注抗生素 Levaquin。

指南还排除电解质和静脉输液，以及途径和剂量信息。第二步，将药物分配到三个类别之一：active、discontinued 和 neither。Discontinued 也包括暂时搁置（temporarily on hold）的药物。Neither 分配给所有其余药物（例如过敏、潜在药物）。

## B.4 药物属性抽取

我们还标注了来自 CASI 的 105 个药物属性样本（Moon et al., 2014）。标注指南采用 2009 i2b2 药物抽取挑战（Uzuner et al., 2010）的指南并略作修改。我们允许药物属性具有多个跨度。此外，为关系抽取之目的，我们把同一药物的不同名称归在一起（例如 “Tylenol” 和 “Tylenol PM”）。数据标注完成后，我们创建三个版本：词元级、短语级和关系级。对于词元级，我们拆分样本中的所有词，并赋予各自标签；若不属于某个标签，则赋 none（见 A.5 的词元级示例）。对于短语级，我们把具有相同标签的连续词合并为短语（见 A.5 的短语级示例）。关系级只包含抽取出的药物及其属性（见 A.5 的关系抽取示例）。我们注意到，创建数据集时对药物列表进行了降采样，因为 2009 i2b2 挑战发现叙述性文本的性能远低于药物列表。

**〔PDF 21／论文集 2018〕**

### 图 2：三个新标注数据集所用标注平台

**图注翻译：** 用于对三个新标注数据集进行标注的平台，图中展示的是共指消解标注任务。

**可可靠辨认的界面文字：**

- 右上搜索框：`Search:`，内容为 `6-MP`。
- 右侧标题：`Recommended Labels:`（推荐标签）。
- 粉红色标签按钮：`pronoun`（代词）。
- 绿色标签按钮：`antecedent`（先行词）。
- 左侧为临床笔记及高亮标注，但其正文和多数高亮边界无法可靠逐字转录。

> **图形内部不可可靠识别处：** 截图中的临床笔记正文、具体高亮跨度和顶部一排彩色标签缩写分辨率不足，无法可靠逐字辨认；此处不猜测其内容。上述搜索框和按钮文字均可由原图确认。图 2 没有额外数值图表或实验结果。

---

# 附录 C 额外实验细节

**〔PDF 22／论文集 2019〕**

在所有数据集中，与 Honovich et al.（2022）类似，我们假定 OpenAI API 上最新一代模型就是 Ouyang et al.（2022）的 InstructGPT 模型集合。

## C.1 临床词义消歧

### 我们如何知道 CASI 不在 LLM 训练集中？

由于 CASI 数据集可从互联网和 GitHub 公开访问，一个潜在问题是它可能已进入语言模型训练数据。虽然其他常见 NLP 基准也有同样问题，我们仍尝试确认结果并非仅仅源于记忆／模式匹配。为此，我们标注了 CASI 数据集句子中出现的 50 个不同缩写，这些句子不属于原始标注。尽管这组缩写更容易（例如可能只有一种临床展开形式），但可以借此检查 GPT-3 是否只是在匹配潜在的既往训练数据。在这 50 个缩写中，GPT-3 edit 正确展开 47 个（94%）。其中有 2 例缩写实际上是拼写错误（SMIV 应为 SIMV，AVG 应为 ABG），模型仍给出了正确展开。3 个错误中，1 个确实错误，1 个在标注者看来含义不明，另 1 个的展开形式中有 2/3 的词正确。

### 解析器细节

**弱监督。** 对于弱监督，我们只考虑数据集中与某个答案选择至少有 5 个字符重叠的 97% 样本作为伪标签候选。沿用以往工作（Lang et al., 2022a,b），我们还使用称为 **cut statistic**（截断统计量）的技术选择弱标注数据的高质量子集，以减少训练过程中的噪声。我们选择大小为 75% 的子集，在降低噪声的同时仍确保所有缩写在训练中出现。我们微调 PubMedBERT（Gu et al., 2021）；该 BERT 变体在 PubMed 的生物医学摘要和全文上预训练。使用学习率 1e-5、权重衰减 0.01、AdamW 优化器（Loshchilov and Hutter, 2018）、批大小 4，并使用 HuggingFace Transformers 中的 `BERTForMultipleChoice` 功能（Wolf et al., 2019）。

## C.2 生物医学证据抽取

### 基线训练细节

我们训练 10,000 步，使用 AdamW 优化器、学习率 2e-5、批大小 32、权重衰减 1e-6；这些超参数继承自 Zhang et al.（2021）。它们是 Zhang et al.（2021，表 10，“BERT-CRF”）所报告集合中表现最好的超参数。

### 解析器细节

为在原始词元级标签上评估，我们对 GPT-3 输出分词，并移除项目符号、数字、停用词以及 “treatment”“control”“group” 等词；GPT-3 常追加这些词用于说明（例如 `- Placebo (Control group)`）。随后，输入中任何出现在剩余 GPT-3 输出里的词元标为 1，其余标为 0。由于该过程可能打断有效跨度，我们还填补两个 1 之间的任何 0，并把括号内的缩写标为 1。这些步骤把 LLM 输出字符串 $l_i$ 转换为完整输入的二值标注。

### 词元级错误模式示例

为举例说明 GPT-3 的词元级错误模式，下面给出一个含两个研究组的研究的输出、解析后输出和金标准标签。

**GPT-3 输出：**

```text
- Inhaled fluticasone
- Placebo
```

**Resolved GPT-3 输出（解析回原始输入；用 `【标为1】…【/】` 显式表示原文中的橙色标注，未标出的文字为 0）：**

```text
【标为1】Inhaled fluticasone【/】 reduces [...] double-blind,
placebo-controlled study [...] 【标为1】inhaled fluticasone【/】
[...] or 【标为1】placebo.【/】 Large-scale [...] of inhaled
steroid therapy on [...]
```

**金标准词元级标签（同样用 `【标为1】…【/】` 表示橙色的金标准正例跨度）：**

```text
Inhaled 【标为1】fluticasone【/】 reduces [...] double-blind,
【标为1】placebo-controlled【/】 study [...] inhaled
【标为1】fluticasone【/】 [...] or 【标为1】placebo.【/】
Large-scale [...] of inhaled 【标为1】steroid【/】 therapy on [...]
```

> 译者注：这里的文字层本身不携带完整标签边界；上述范围依据原 PDF 第 22 页的橙色文字与版面逐项核对后标出，不是猜测。

GPT-3 正确识别了两个研究组。然而，解析后的输出只是在原始输入中标记所识别研究组的词元序列，因此在若干词元上与金标准标签不一致。例如，输出包含给药途径 “inhaled”，而标注模式不保留该词（第一处 `Inhaled` 被标为 1，但金标准只标 `fluticasone`），从而损害精确率。此外，输出遗漏了 “placebo-controlled”（尽管包含 “placebo”），并且未把末尾 `steroid` 纳入正例，从而损害召回率。因此，尽管在定性上捕获了本试验的研究组，该样本的 F1 仍只有中等的 0.70。这说明就研究组识别的真正目标而言，词元级指标可能具有误导性。

### 神谕细节

**〔PDF 23／论文集 2020〕**

我们假设神谕式拆分和神谕式共指消解，以便将 PubMedBERT 基线的词元级标签整理为列表。作为神谕式拆分的例子，PubMedBERT 给跨度 `40, 120, and 240 s exposure to 3,000, 700, and 500mg l1 clove solution;` 赋了 1；该跨度实际上包含三个不同研究组。我们假设它可以被完美拆分，因为所需信息理论上存在于已识别跨度中。作为神谕式共指消解的例子，考虑这项有两个研究组的试验：卡培他滨＋奥沙利铂＋放疗（capecitabine and oxaliplatin plus radiotherapy，Cap-Oxa-CRT）与同步卡培他滨＋放疗（concurrent capecitabine and radiotherapy，Cap-CRT）。PubMedBERT 识别的跨度包括 `adjuvant concurrent chemotherapy`、`capecitabine-based concurrent chemotherapy`、`postoperative CRT of capecitabine with or without oxaliplatin`、`concurrent capecitabine and radiotherapy (Cap-CRT)` 和 `capecitabine and oxaliplatin plus radiotherapy (Cap-Oxa-CRT).`。为对基线宽松，我们假设这 5 个跨度可通过神谕式共指消解归约为两个研究组。Resolved GPT-3 不进行任何神谕式拆分或共指消解。

### 研究组识别的错误模式分析

Resolved GPT-3 在 20 个样本中的 17 个正确识别了研究组数量和内容。它漏掉的 3 个样本也都被 PubMedBERT 漏掉。在第一个含两个研究组的案例中，两种方法都把一项操作作为单独的第三个研究组；实际上该操作在两个研究组中都实施，并非干预本身。第二个案例中，提示输出未充分阐述治疗组；最后一个案例则完全解析错误。假设神谕式拆分和共指后，PubMedBERT 仍会在另外 10 个样本上出错：其中两个同样把一项共同操作作为第三个研究组，四个遗漏对照组，一个遗漏治疗组，两个研究组需要进一步的领域知识才能合并（例如 Ramipril 是一种 ACE 抑制剂治疗），还有一个需要正确合并没有词元重叠的同一疗法。

## C.3 共指消解

### 基线细节

我们使用基于 Transformer 的模型进行基准评测，该模型在三个大型共指数据集上联合训练（Toshniwal et al., 2021），可在 HuggingFace model hub 找到（`shtoshni/longformer_coreference_joint`）。

### 解析器

0-shot 非引导式提示的解析器为 50 LOC，按 Codex tokenizer 计为 973 个词元。相比之下，1-shot 引导式提示只需去掉末尾的一个引号、句号或空格，按 Codex tokenizer 计需 20 个词元。

## C.4 药物＋状态抽取

### 解析器细节

对于非引导式提示，要把 GPT-3 输出字符串映射为药物字符串列表，第一步是解析 GPT-3 生成的“项目符号列表”，将输出拆成子串；我们用正则表达式完成。该提示的输出有若干不同格式，使这一步比之前几个任务略复杂。两种基本格式是换行分隔列表和逗号分隔药名列表。修饰语也有不同表达方式：一些输出为 `{Medication}: {Status}`，另一些为 `{Medication} ({Status})`。少数示例改为按状态对药物分组，因此输出形如 `Active: {medication1}, {medication2}, Discontinued: {medication3}`。这些输出的示例见 A.4 节。

尽管存在这些变化，我们仍先把换行替换为逗号，将其归约为逗号分隔情形，然后应用两个正则表达式，从列表中提取药名和修饰语，从而输出列表。

上述步骤把 LLM 输出字符串转换为字符串列表。解析器下一步对每个列表中的单个字符串去噪：首先去除剂量和途径信息（例如 `10 mg` 或 `patch`），然后执行输入一致性检查，移除未出现在输入中的词元。最后，若某些字符串在先前去噪步骤后只由停用词组成，或主要由标点和空白组成，则从预测列表中删除。这需要 32 行代码，按字节对编码（byte-pair encoding）为 946 个词元。相比之下，使用 1-shot 提示时，只需按项目符号拆分，并从括号中提取状态，需要 8 行代码，按字节对编码为 165 个词元。

### 药物抽取基线

为进行归一化，所有实体都通过 ScispaCy 的默认字符串重叠功能链接到 UMLS（Bodenreider, 2004）。我们按语义类型过滤所得 UMLS 概念，只保留 Antibiotic、Clinical Drug、Pharmacologic Substance 和 Vitamin 类型。最后，基线预测也经过与 GPT-3 预测相同的去噪步骤，以确保公平比较。

### 状态分类：T-Few

**〔PDF 24／论文集 2021〕**

我们使用 T-Few（Liu et al., 2022b）进行药物状态分类，以 20 个额外标注样本作为少样本训练集。我们使用单一提示：

```text
In the clinical note below, what is the status of the medication Albuterol?

Albuterol 2 puffs every 4-6 hours as needed. HOSPITAL COURSE: This is an
80-year-old female who was hospitalized about 2 months ago for chronic
obstructive pulmonary disease exacerbation. At that time she was put on
prednisone and antibiotics and seemed to get better. However, she was put
on Augmentin ES and continued to have difficulty tasting food and felt
that food tasted very salty. She had no appetite and she has continued to
lose weight over the last 2 months.
```

答案选项使用 `Discontinued`、`Active` 和 `Neither`。我们未使用 IA(3) 预训练，除此之外直接遵循 T-Few 配方（所有超参数均采用默认值，包括批大小、学习率、步数、长度归一化等）。使用 T0-11B 模型。

## C.5 药物＋关系抽取

### 解析器

前两项任务的解析器逐行迭代 GPT-3 输出，抓取文本跨度和标签；文本跨度被映射到分词后的空间，所有不在标签空间中的标签（例如 `Instructions`）映射为 `None`。对于短语级标注，还会执行一个额外步骤，把标签映射为 BIO 格式。对于关系抽取任务，解析器另外假定同一行提到的所有实体都对应此行的药物。

### 序列标注基线

我们把药物＋修饰语（剂量、频率、途径、持续时间、原因）的抽取和标注建模为序列标注任务。标签空间使用 B/I/O 编码，并在 B、I 标签上添加指示实体类型的标记。训练数据方面，我们使用现成句子分割器，将 2009 i2b2 挑战的 10 篇笔记拆成较短上下文，并把少于 30 个词元的已拆分上下文合并到前一上下文。这为 PubMedBERT + CRF 模型得到 176 个训练上下文。与生物医学证据抽取一样，我们在 Zhang et al.（2021，表 10，“BERT-CRF”）报告的搜索空间中搜索超参数。最终模型根据随机选择的训练数据 10% 验证集（即 18 个上下文）上的验证 F1 选择。

### 关系抽取基线

我们在 PubMedBERT 之上使用 Shi and Lin（2019）的模型进行关系抽取。训练数据同样使用 2009 i2b2 挑战集；但由于目标是把修饰语与各药物关联，我们将 10 篇长笔记按每个药物提及周围的滚动块拆分。对于每个金标准药物实体，我们创建一个上下文，包含该实体之前和之后的 30 个词元。我们把窗口边界扩展到处于 O 标签的位置，以免实体被切到两个上下文中。

我们使用二值标签空间，因为每种修饰语类型（剂量、途径等）决定关系类型：相关任务是对一个跨度内每一对（药物，修饰语）实体是否关联进行分类。每个真正相关的（药物，修饰语）对创建一个正样本。对每个上下文，每个不相关的（药物，修饰语）对添加一个负样本。这产生 1,416 个用于训练关系抽取模型的样本（其中许多样本的上下文有很大重叠，但实体对不同）。

---

# 附录 D 实验成本

**〔PDF 25／论文集 2022〕**

在开展实验时，本工作所包含实验的成本低于 100 美元。API 成本上限的分解见下表，依据 2022 年春季 OpenAI API 定价。所有“每样本词元数”估计都是粗略上限；一些实验设置实际更便宜。

### 表 8：本工作实验运行成本估计

| 任务 | Cost/Token（每词元成本） | Tokens/Example（每样本词元数） | # of Examples（样本数） | Experimental Settings（实验设置数） | Estimated Cost（估计成本） |
|---|---:|---:|---:|---:|---:|
| Clinical sense disambiguation（临床词义消歧） | \$0（edit beta 模式免费） | 100 | 105 | 1 | \$0 |
| Biomedical evidence extraction（生物医学证据抽取） | \$0.00006 | 500 | 187 | 1 | \$6 |
| Coreference resolution（共指消解） | \$0.00006 | 300 | 105 | 11 | \$21 |
| Medication status extraction（药物状态抽取） | \$0.00006 | 300 | 105 | 16 | \$30 |
| Medication attribute extraction（药物属性抽取） | \$0.00006 | 600 | 105 | 3 | \$12 |

**表注翻译：** 本工作所含实验运行成本的估计。表中金额、单价与数量均按原文照录。**译者注：** 原文未说明 `Cost/Token` 是否以千词元等为计费单位，也未给出由这些整数复算总额的完整公式；若直接按“每词元单价”理解，部分总额只能近似吻合（例如生物医学证据抽取为 `0.00006 × 500 × 187 × 1 = 5.61`，原表列为 6 美元）。此处不擅自换算或修正。

---

# 参考文献（英文原文）

**〔PDF 10–13／论文集 2007–2010〕** 以下按原文作者字母顺序保留全部 78 条参考文献；仅合并 PDF 换行并恢复被断开的单词。

1. Adams, Griffin, Mert Ketenci, Shreyas Bhave, Adler J. Perotte, and Noémie Elhadad. 2020. Zero-shot clinical acronym expansion via latent meaning cells. In *Machine Learning for Health Workshop, ML4H@NeurIPS 2020, Virtual Event, 11 December 2020*, volume 136 of *Proceedings of Machine Learning Research*, pages 12–40. PMLR.
2. Alsentzer, Emily, John R Murphy, Willie Boag, Wei-Hung Weng, Di Jin, Tristan Naumann, and Matthew McDermott. 2019. Publicly available clinical bert embeddings. *arXiv preprint arXiv:1904.03323*.
3. Ammar, Waleed, Dirk Groeneveld, Chandra Bhagavatula, Iz Beltagy, Miles Crawford, Doug Downey, Jason Dunkelberger, Ahmed Elgohary, Sergey Feldman, Vu Ha, et al. 2018. Construction of the literature graph in semantic scholar. *arXiv preprint arXiv:1805.02262*.
4. Bastian, Hilda, Paul Glasziou, and Iain Chalmers. 2010. Seventy-five trials and eleven systematic reviews a day: how will we ever keep up? *PLoS medicine*, 7(9):e1000326.
5. Bodenreider, Olivier. 2004. The unified medical language system (umls): integrating biomedical terminology. *Nucleic acids research*, 32(suppl_1):D267–D270.
6. Brown, Tom, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared D Kaplan, Prafulla Dhariwal, Arvind Neelakantan, Pranav Shyam, Girish Sastry, Amanda Askell, et al. 2020. Language models are few-shot learners. *Advances in neural information processing systems*, 33:1877–1901.
7. Chapman, Wendy W, Will Bridewell, Paul Hanbury, Gregory F Cooper, and Bruce G Buchanan. 2001. A simple algorithm for identifying negated findings and diseases in discharge summaries. *Journal of biomedical informatics*, 34(5):301–310.
8. Chauhan, Geeticka, Ruizhi Liao, William Wells, Jacob Andreas, Xin Wang, Seth Berkowitz, Steven Horng, Peter Szolovits, and Polina Golland. 2020. Joint modeling of chest radiographs and radiology reports for pulmonary edema assessment. In *International Conference on Medical Image Computing and Computer-Assisted Intervention*, pages 529–539. Springer.
9. Chen, Irene Y, Emily Alsentzer, Hyesun Park, Richard Thomas, Babina Gosangi, Rahul Gujrathi, and Bharti Khurana. 2020. Intimate partner violence and injury prediction from radiology reports. In *BIOCOMPUTING 2021: Proceedings of the Pacific Symposium*, pages 55–66. World Scientific.
10. Cui, Leyang, Yu Wu, Jian Liu, Sen Yang, and Yue Zhang. 2021. Template-based named entity recognition using bart. *arXiv preprint arXiv:2106.01760*.
11. Devlin, Jacob, Ming-Wei Chang, Kenton Lee, and Kristina Toutanova. 2018. Bert: Pre-training of deep bidirectional transformers for language understanding. *arXiv preprint arXiv:1810.04805*.
12. Ferracane, Elisa, Iain Marshall, Byron C Wallace, and Katrin Erk. 2016. Leveraging coreference to identify arms in medical abstracts: An experimental study. In *Proceedings of the Seventh International Workshop on Health Text Mining and Information Analysis*, pages 86–95.
13. Gu, Yu, Robert Tinn, Hao Cheng, Michael Lucas, Naoto Usuyama, Xiaodong Liu, Tristan Naumann, Jianfeng Gao, and Hoifung Poon. 2021. Domain-specific language model pretraining for biomedical natural language processing. *ACM Transactions on Computing for Healthcare (HEALTH)*, 3(1):1–23.
14. Gutiérrez, Bernal Jiménez, Nikolas McNeal, Clay Washington, You Chen, Lang Li, Huan Sun, and Yu Su. 2022. Thinking about gpt-3 in-context learning for biomedical ie? think again. *arXiv preprint arXiv:2203.08410*.
15. Henry, Sam, Kevin Buchan, Michele Filannino, Amber Stubbs, and Ozlem Uzuner. 2020. 2018 n2c2 shared task on adverse drug events and medication extraction in electronic health records. *Journal of the American Medical Informatics Association*, 27(1):3–12.
16. Honovich, Or, Uri Shaham, Samuel R Bowman, and Omer Levy. 2022. Instruction induction: From few examples to natural language task descriptions. *arXiv preprint arXiv:2205.10782*.
17. Irvin, Jeremy, Pranav Rajpurkar, Michael Ko, Yifan Yu, Silviana Ciurea-Ilcus, Chris Chute, Henrik Marklund, Behzad Haghgoo, Robyn Ball, Katie Shpanskaya, et al. 2019. Chexpert: A large chest radiograph dataset with uncertainty labels and expert comparison. In *Proceedings of the AAAI conference on artificial intelligence*, volume 33, pages 590–597.
18. Jiang, Min, Yukun Chen, Mei Liu, S Trent Rosenbloom, Subramani Mani, Joshua C Denny, and Hua Xu. 2011. A study of machine-learning-based approaches to extract clinical entities and their assertions from discharge summaries. *Journal of the American Medical Informatics Association*, 18(5):601–606.
19. Johnson, Alistair EW, Tom J Pollard, Seth J Berkowitz, Nathaniel R Greenbaum, Matthew P Lungren, Chih-ying Deng, Roger G Mark, and Steven Horng. 2019. Mimic-cxr, a de-identified publicly available database of chest radiographs with free-text reports. *Scientific data*, 6(1):1–8.
20. Johnson, Alistair EW, Tom J Pollard, Lu Shen, Li-wei H Lehman, Mengling Feng, Mohammad Ghassemi, Benjamin Moody, Peter Szolovits, Leo Anthony Celi, and Roger G Mark. 2016. Mimic-iii, a freely accessible critical care database. *Scientific data*, 3(1):1–9.
21. Krishna, Kundan, Amy Pavel, Benjamin Schloss, Jeffrey P Bigham, and Zachary C Lipton. 2021. Extracting structured data from physician-patient conversations by predicting noteworthy utterances. In *Explainable AI in Healthcare and Medicine*, pages 155–169. Springer.
22. Kuhn, Ivy Fenton. 2007. Abbreviations and acronyms in healthcare: when shorter isn’t sweeter. *Pediatric nursing*, 33(5).
23. Lang, Hunter, Monica Agrawal, Yoon Kim, and David Sontag. 2022a. Co-training improves prompt-based learning for large language models. *arXiv preprint arXiv:2202.00828*.
24. Lang, Hunter, Aravindan Vijayaraghavan, and David Sontag. 2022b. Training subset selection for weak supervision. *arXiv preprint arXiv:2206.02914*.
25. Lee, Jinhyuk, Wonjin Yoon, Sungdong Kim, Donghyeon Kim, Sunkyu Kim, Chan Ho So, and Jaewoo Kang. 2020. Biobert: a pre-trained biomedical language representation model for biomedical text mining. *Bioinformatics*, 36(4):1234–1240.
26. Lee, Kenton, Luheng He, Mike Lewis, and Luke Zettlemoyer. 2017. End-to-end neural coreference resolution. *arXiv preprint arXiv:1707.07045*.
27. Levy, Ariel, Monica Agrawal, Arvind Satyanarayan, and David Sontag. 2021. Assessing the impact of automated suggestions on decision making: Domain experts mediate model errors but take less initiative. In *Proceedings of the 2021 CHI Conference on Human Factors in Computing Systems*, pages 1–13.
28. Li, Xiaoya, Jingrong Feng, Yuxian Meng, Qinghong Han, Fei Wu, and Jiwei Li. 2019a. A unified mrc framework for named entity recognition. *arXiv preprint arXiv:1910.11476*.
29. Li, Xiaoya, Fan Yin, Zijun Sun, Xiayu Li, Arianna Yuan, Duo Chai, Mingxin Zhou, and Jiwei Li. 2019b. Entity-relation extraction as multi-turn question answering. *arXiv preprint arXiv:1905.05529*.
30. Liu, Andy T, Wei Xiao, Henghui Zhu, Dejiao Zhang, Shang-Wen Li, and Andrew Arnold. 2022a. Qaner: Prompting question answering models for few-shot named entity recognition. *arXiv preprint arXiv:2203.01543*.
31. Liu, Haokun, Derek Tam, Mohammed Muqeeth, Jay Mohta, Tenghao Huang, Mohit Bansal, and Colin Raffel. 2022b. Few-shot parameter-efficient fine-tuning is better and cheaper than in-context learning. *arXiv preprint arXiv:2205.05638*.
32. Liu, Pengfei, Weizhe Yuan, Jinlan Fu, Zhengbao Jiang, Hiroaki Hayashi, and Graham Neubig. 2021. Pretrain, prompt, and predict: A systematic survey of prompting methods in natural language processing. *arXiv preprint arXiv:2107.13586*.
33. Loshchilov, Ilya, and Frank Hutter. 2018. Decoupled weight decay regularization. In *International Conference on Learning Representations*.
34. Luo, Yen-Fu, Sam Henry, Yanshan Wang, Feichen Shen, Ozlem Uzuner, and Anna Rumshisky. 2020. The 2019 n2c2/umass lowell shared task on clinical concept normalization. *Journal of the American Medical Informatics Association*, 27(10):1529–e1.
35. Mikolov, Tomas, Ilya Sutskever, Kai Chen, Greg S Corrado, and Jeff Dean. 2013. Distributed representations of words and phrases and their compositionality. *Advances in neural information processing systems*, 26.
36. Min, Sewon, Xinxi Lyu, Ari Holtzman, Mikel Artetxe, Mike Lewis, Hannaneh Hajishirzi, and Luke Zettlemoyer. 2022. Rethinking the role of demonstrations: What makes in-context learning work? *arXiv preprint arXiv:2202.12837*.
37. Mishra, Swaroop, Daniel Khashabi, Chitta Baral, Yejin Choi, and Hannaneh Hajishirzi. 2021. Reframing instructional prompts to gptk’s language. *arXiv preprint arXiv:2109.07830*.
38. Moon, Sungrim, Serguei Pakhomov, Nathan Liu, James O Ryan, and Genevieve B Melton. 2014. A sense inventory for clinical abbreviations and acronyms created using clinical notes and medical dictionary resources. *Journal of the American Medical Informatics Association*, 21(2):299–307.
39. Moradi, Milad, Kathrin Blagec, Florian Haberl, and Matthias Samwald. 2021. Gpt-3 models are poor few-shot learners in the biomedical domain. *arXiv preprint arXiv:2109.02555*.
40. Mowery, Danielle L, Brett R South, Lee Christensen, Jianwei Leng, Laura-Maria Peltonen, Sanna Salanterä, Hanna Suominen, David Martinez, Sumithra Velupillai, Noémie Elhadad, et al. 2016. Normalizing acronyms and abbreviations to aid patient understanding of clinical texts: Share/clef ehealth challenge 2013, task 2. *Journal of biomedical semantics*, 7(1):1–13.
41. Murphy, Shawn N, Griffin Weber, Michael Mendis, Vivian Gainer, Henry C Chueh, Susanne Churchill, and Isaac Kohane. 2010. Serving the enterprise and beyond with informatics for integrating biology and the bedside (i2b2). *Journal of the American Medical Informatics Association*, 17(2):124–130.
42. Neumann, Mark, Daniel King, Iz Beltagy, and Waleed Ammar. 2019. ScispaCy: Fast and Robust Models for Biomedical Natural Language Processing. In *Proceedings of the 18th BioNLP Workshop and Shared Task*, pages 319–327, Florence, Italy. Association for Computational Linguistics.
43. Névéol, Aurélie, Hercules Dalianis, Sumithra Velupillai, Guergana Savova, and Pierre Zweigenbaum. 2018. Clinical natural language processing in languages other than english: opportunities and challenges. *Journal of biomedical semantics*, 9(1):1–13.
44. Nye, Benjamin, Junyi Jessy Li, Roma Patel, Yinfei Yang, Iain J Marshall, Ani Nenkova, and Byron C Wallace. 2018. A corpus with multi-level annotations of patients, interventions and outcomes to support language processing for medical literature. In *Proceedings of the conference. Association for Computational Linguistics. Meeting*, volume 2018, page 197. NIH Public Access.
45. Ouyang, Long, Jeff Wu, Xu Jiang, Diogo Almeida, Carroll L Wainwright, Pamela Mishkin, Chong Zhang, Sandhini Agarwal, Katarina Slama, Alex Ray, et al. 2022. Training language models to follow instructions with human feedback. *arXiv preprint arXiv:2203.02155*.
46. Peters, Matthew E., Mark Neumann, Mohit Iyyer, Matt Gardner, Christopher Clark, Kenton Lee, and Luke Zettlemoyer. 2018. Deep contextualized word representations. In *Proceedings of the 2018 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies, Volume 1 (Long Papers)*, pages 2227–2237, New Orleans, Louisiana. Association for Computational Linguistics.
47. Qi, Peng, Yuhao Zhang, Yuhui Zhang, Jason Bolton, and Christopher D Manning. 2020. Stanza: A python natural language processing toolkit for many human languages. In *Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics: System Demonstrations*, pages 101–108.
48. Ratner, Alexander, Stephen H Bach, Henry Ehrenberg, Jason Fries, Sen Wu, and Christopher Ré. 2017. Snorkel: Rapid training data creation with weak supervision. In *Proceedings of the VLDB Endowment. International Conference on Very Large Data Bases*, volume 11, page 269. NIH Public Access.
49. Roberts, Kirk. 2016. Assessing the corpus size vs. similarity trade-off for word embeddings in clinical nlp. In *Proceedings of the Clinical Natural Language Processing Workshop (ClinicalNLP)*, pages 54–63.
50. Sackett, David L. 1997. Evidence-based medicine. In *Seminars in perinatology*, volume 21, pages 3–5. Elsevier.
51. Sanh, Victor, Albert Webson, Colin Raffel, Stephen H Bach, Lintang Sutawika, Zaid Alyafeai, Antoine Chaffin, Arnaud Stiegler, Teven Le Scao, Arun Raja, et al. 2021. Multitask prompted training enables zero-shot task generalization. *arXiv preprint arXiv:2110.08207*.
52. Schick, Timo, and Hinrich Schütze. 2021. Exploiting cloze-questions for few-shot text classification and natural language inference. In *Proceedings of the 16th Conference of the European Chapter of the Association for Computational Linguistics: Main Volume*, pages 255–269.
53. Shi, Peng, and Jimmy Lin. 2019. Simple bert models for relation extraction and semantic role labeling. *arXiv preprint arXiv:1904.05255*.
54. Shilo, Lotan, and Gila Shilo. 2018. Analysis of abbreviations used by residents in admission notes and discharge summaries. *QJM: An International Journal of Medicine*, 111(3):179–183.
55. Si, Yuqi, and Kirk Roberts. 2019. Deep patient representation of clinical notes via multi-task learning for mortality prediction. *AMIA Summits on Translational Science Proceedings*, 2019:779.
56. Skreta, Marta, Aryan Arbabi, Jixuan Wang, Erik Drysdale, Jacob Kelly, Devin Singh, and Michael Brudno. 2021. Automatically disambiguating medical acronyms with ontology-aware deep learning. *Nature communications*, 12(1):1–10.
57. Smith, Ryan, Jason A Fries, Braden Hancock, and Stephen H Bach. 2022. Language models in the loop: Incorporating prompting into weak supervision. *arXiv preprint arXiv:2205.02318*.
58. Sohn, Sunghwan, Cheryl Clark, Scott R Halgrim, Sean P Murphy, Christopher G Chute, and Hongfang Liu. 2014. Medxn: an open source medication extraction and normalization tool for clinical text. *Journal of the American Medical Informatics Association*, 21(5):858–865.
59. Toshniwal, Shubham, Sam Wiseman, Allyson Ettinger, Karen Livescu, and Kevin Gimpel. 2020. Learning to ignore: Long document coreference with bounded memory neural networks. *arXiv preprint arXiv:2010.02807*.
60. Toshniwal, Shubham, Patrick Xia, Sam Wiseman, Karen Livescu, and Kevin Gimpel. 2021. On generalization in coreference resolution. *arXiv preprint arXiv:2109.09667*.
61. Uzuner, Ozlem, Andreea Bodnari, Shuying Shen, Tyler Forbush, John Pestian, and Brett R South. 2012. Evaluating the state of the art in coreference resolution for electronic medical records. *Journal of the American Medical Informatics Association*, 19(5):786–791.
62. Uzuner, Özlem, Imre Solti, and Eithon Cadag. 2010. Extracting medication information from clinical text. *Journal of the American Medical Informatics Association*, 17(5):514–518.
63. Verbeke, Mathias, Vincent Van Asch, Roser Morante, Paolo Frasconi, Walter Daelemans, and Luc De Raedt. 2012. A statistical relational learning approach to identifying evidence based medicine categories. In *Proceedings of the 2012 Joint Conference on Empirical Methods in Natural Language Processing and Computational Natural Language Learning*, pages 579–589.
64. Wang, Shuohang, Yang Liu, Yichong Xu, Chenguang Zhu, and Michael Zeng. 2021. Want to reduce labeling cost? gpt-3 can help. In *Findings of the Association for Computational Linguistics: EMNLP 2021*, pages 4195–4205.
65. Wang, Yanshan, Liwei Wang, Majid Rastegar-Mojarad, Sungrim Moon, Feichen Shen, Naveed Afzal, Sijia Liu, Yuqun Zeng, Saeed Mehrabi, Sunghwan Sohn, et al. 2018. Clinical information extraction applications: a literature review. *Journal of biomedical informatics*, 77:34–49.
66. Weeber, Marc, James G Mork, and Alan R Aronson. 2001. Developing a test collection for biomedical word sense disambiguation. In *Proceedings of the AMIA Symposium*, page 746. American Medical Informatics Association.
67. Wei, Jason, Maarten Bosma, Vincent Y. Zhao, Kelvin Guu, Adams Wei Yu, Brian Lester, Nan Du, Andrew M. Dai, and Quoc V. Le. 2021. Finetuned language models are zero-shot learners. *arXiv:2109.01652*.
68. Wolf, Thomas, Lysandre Debut, Victor Sanh, Julien Chaumond, Clement Delangue, Anthony Moi, Pierric Cistac, Tim Rault, Rémi Louf, Morgan Funtowicz, et al. 2019. Huggingface’s transformers: State-of-the-art natural language processing. *arXiv preprint arXiv:1910.03771*.
69. Wu, Stephen, Kirk Roberts, Surabhi Datta, Jingcheng Du, Zongcheng Ji, Yuqi Si, Sarvesh Soni, Qiong Wang, Qiang Wei, Yang Xiang, et al. 2020. Deep learning in clinical natural language processing: a methodical review. *Journal of the American Medical Informatics Association*, 27(3):457–470.
70. Wu, Tongshuang, Michael Terry, and Carrie Jun Cai. 2022. Ai chains: Transparent and controllable human-ai interaction by chaining large language model prompts. In *CHI Conference on Human Factors in Computing Systems*, pages 1–22.
71. Wu, Yonghui, Jun Xu, Yaoyun Zhang, and Hua Xu. 2015. Clinical abbreviation disambiguation using neural word embeddings. In *Proceedings of BioNLP 15*, pages 171–176.
72. Xia, Fei, and Meliha Yetisgen-Yildiz. 2012. Clinical corpus annotation: challenges and strategies. In *Proceedings of the Third Workshop on Building and Evaluating Resources for Biomedical Text Mining (BioTxtM’2012) in conjunction with the International Conference on Language Resources and Evaluation (LREC)*, Istanbul, Turkey.
73. Yang, Xiaohan, Eduardo Peynetti, Vasco Meerman, and Chris Tanner. 2022. What gpt knows about who is who. *arXiv preprint arXiv:2205.07407*.
74. Zhang, Jieyu, Yue Yu, Yinghao Li, Yujing Wang, Yaming Yang, Mao Yang, and Alexander Ratner. 2021. Wrench: A comprehensive benchmark for weak supervision. In *Thirty-fifth Conference on Neural Information Processing Systems Datasets and Benchmarks Track (Round 2)*.
75. Zhang, Susan, Stephen Roller, Naman Goyal, Mikel Artetxe, Moya Chen, Shuohui Chen, Christopher Dewan, Mona Diab, Xian Li, Xi Victoria Lin, et al. 2022. Opt: Open pre-trained transformer language models. *arXiv preprint arXiv:2205.01068*.
76. Zhang, Zachariah, Jingshu Liu, and Narges Razavian. 2020. Bert-xml: Large scale automated icd coding using bert pretraining. *arXiv preprint arXiv:2006.03685*.
77. Zheng, Jiaping, Wendy W Chapman, Rebecca S Crowley, and Guergana K Savova. 2011. Coreference resolution: A review of general methodologies and applications in the clinical domain. *Journal of biomedical informatics*, 44(6):1113–1122.
78. Zweigenbaum, Pierre, Dina Demner-Fushman, Hong Yu, and Kevin B Cohen. 2007. Frontiers of biomedical text mining: current progress. *Briefings in bioinformatics*, 8(5):358–375.

> **参考文献编号说明（译者注）：** 原 PDF 参考文献列表中，Jiang et al.（2011）的作者行位于第 10 页末，而题名和出版信息位于第 11 页首；自动双栏提取容易将其误判为两条。本译文按视觉与原始文本核对后合并为第 18 条。编号 1–78 是本译文为检索方便所加，并非原文编号。
