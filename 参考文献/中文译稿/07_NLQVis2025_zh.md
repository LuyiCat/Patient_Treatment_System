# 借助自然语言查询实现电子病历可视化

**Towards Visualizing Electronic Medical Records via Natural Language Queries**

Haodi Zhang、Siqi Ning、Qiyong Zheng、Jinyin Nie、Liangjie Zhang、Weicheng Wang、Yuanfeng Song

> **版本**：arXiv:2506.12837v1 [cs.DB]，2025 年 6 月 15 日，共 8 页。本文是预印本译文，不代表正式期刊或会议版本。
>
> **许可**：原文许可为 **CC BY-NC-SA 4.0**。复用、改编或再分发时请以 arXiv 记录及许可全文为准，并遵守署名、非商业使用和相同方式共享等要求。
>
> **翻译说明**：这是机器辅助中文翻译，仅供研究阅读，**一切以英文原文为准**。保留原文的章节、图表、公式、编号和参考文献；DVQ/SQL、字段名、模型名及参考文献不翻译。原文中的数字、阈值、样本量、拼写和前后不一致之处原则上照录，不自行修正、统一、推算或解释。
>
> **章节完整性说明**：所译 PDF 的正文依次为摘要、I 引言、II 相关工作、III 数据集构建、IV MedicalVis 数据集分析、V 基于 LLM 的文本到可视化方法、VI 实验与分析、VII 结论，其后为参考文献。**原文没有第 VIII 节，也没有独立的“局限（Limitations）”章节或算法伪代码**；因此下文不虚构这些内容。式 (1)、式 (2) 是原文仅有的编号公式。原文第 I 节末尾的结构说明也只写到第 VII 节结论。
>
> **图内文字说明**：图 1–4 的图注均已翻译，主要流程、提示词和示例文字尽量转写。密集代码、极小的坐标刻度、逐点数值及缩小的截图文字无法仅凭文本层或页面图像全部可靠恢复；不能确认处已明确标为“未能可靠辨认”，不臆造具体内容。精确图形请对照原 PDF。

**作者单位（原文脚注）**

- Haodi Zhang、Siqi Ning、Jinyin Nie、Liangjie Zhang：深圳大学计算机与软件学院，中国深圳。
- Haodi Zhang：香港科技大学（广州），中国广州。
- Qiyong Zheng：深圳大学数学科学学院，中国深圳。
- Yuanfeng Song：微众银行 AI 组，中国深圳。
- Weicheng Wang：香港科技大学，中国香港。

〔PDF 第 1 页〕

## 摘要

电子病历（EMR）包含用于患者照护和临床研究的重要数据。随着 EHR 中结构化和非结构化数据日益多样，数据可视化成为管理和解释这些复杂性的宝贵工具。然而，相关医学可视化数据稀缺，而开发此类数据集所需的人工标注成本高昂，这些都为推进医学可视化技术带来重大挑战。为解决这一问题，我们提出一种创新方法，利用大语言模型（LLM）生成可视化数据，无需劳动密集型的人工标注。我们引入一条新的流水线，用于构建适合 EMR 的文本到可视化基准，使用户能够通过自然语言查询（NLQ）将 EMR 统计数据可视化。本文呈现的数据集主要由成对的文本病历、NLQ 及对应可视化组成，形成首个面向电子病历信息的大规模文本到视觉数据集 **MedicalVis**，包含 **35,374** 个样本。此外，我们提出一种名为 **MedCodeT5** 的基于 LLM 的方法，展示其从 NLQ 生成 EMR 可视化的可行性，并优于多种强大的文本到可视化基线。我们的工作有助于对 EMR 可视化方法进行标准化评估，同时为研究人员提供推进这一具有影响力的应用领域的工具。简而言之，本研究和数据集有潜力推动通过可视化获取医学洞见的进展。

**索引词**：电子病历；数据可视化；文本到可视化；提示方法；基准数据集

## I. 引言

电子病历（EMR）[5] 已成为医疗服务提供者获取患者信息的重要来源。EMR 包含患者健康数据的全面历史，包括诊断、药物、实验室检验结果、医学影像、医生笔记等。这些结构化和非结构化数据为改进临床决策和医学研究提供了宝贵洞见。然而，高效分析 EMR 数据仍是一个悬而未决的挑战。临床笔记等 EMR 条目的自由文本特性以及数据类型的多样性，使提取关键信息和趋势十分困难。尽管医学领域的文本到 SQL 方法已取得一些进展，例如 MIMICSQL [3] 和 EHRSQL [4] 的发展，但通过结构化查询语言（SQL）语句检索的数据仍缺乏直观清晰性，需要进一步分析和探索。

一种有前景的解决方案是应用数据可视化技术，将 EMR 数据转换为直观的图形摘要。数据可视化包括选择数据属性、转换数据、选择视觉编码方法以及绘制图形表示。要在数据库上获得数据可视化，关键一步是用声明式可视化语言（DVL，例如 Vega-Lite [6]）编写可视化规范，列明所需数据及其视觉表示。然而，熟练掌握 DVL 需要深入了解特定领域的数据并具备这些语言的专业知识，这对初学者和非技术用户构成重大障碍；现有医学可视化工具有限，且大多数只聚焦单一数据类型，例如基因组序列 [1] 和流行病学领域 [2]。当前的文本到可视化基准聚焦跨领域应用，仍然缺乏对统一 EMR 可视化的研究，以容纳病历中多样的内容。尽管一些学者（例如 Cai 等 [15]）提出了基于弱监督的稳健预训练方法（WSRP），作为缺乏大规模标注可视化医学数据时的解决方案，但研究人员仍非常缺乏有效的可视化工具来高效探索和分析 EMR 数据库，这构成该领域一个关键的未解决问题。此外，迫切需要建立一个基准，以系统比较 EMR 可视化技术。然而，将现有文本到可视化方法直接应用于 EMR 主要面临两个挑战：（1）医学术语缩写；（2）缺乏大规模医疗文本到可视化数据集。

为推进医学领域的自动数据可视化技术，我们提出一种新的数据创建流水线方法，利用 LLM（例如 GPT-4 [11]）开发面向 EMR 的文本到可视化基准。图 1 展示了 MedicalVis 数据集中提供的一个文本到可视化功能示例。在该实例中，一个 NLQ 和数据库模式作为输入，要求文本到可视化模型有效理解文本、提取用于可视化的相关信息，并确保所得信息图元素之间的一致性和连贯性。具体而言，数据集构建流水线包括三个关键步骤：（i）**DVQ 生成¹**。通过设计合适的 SQL 到 DVQ 提示，利用 LLM 将 EHR 领域的 SQL 语句（例如 MIMICSQL [3]）转换为潜在 DVQ。（ii）**DVQ 过滤**。由 DVQ 生成的可视化可能包含不充分或不合适的组成部分，例如饼图扇区过多，或查询只产生单个数据点，因而不适合有效可视化。为处理这些潜在问题，我们实施了一套全面标准，根据候选 DVQ 的数据可视化对其进行过滤和改进。（iii）**NLQ 生成**。在最后一步，通过设计合适的 DVQ 到 NLQ 提示，我们采用 LLM 作为标注者，为每个 DVQ 生成命令式和疑问式 NLQ。

经过上述流水线，我们获得首个面向 EMR 的大规模文本到可视化数据集，名为 MedicalVis，包含 **35,374** 个样本。经过全面分析和评估，我们利用 MedicalVis 数据集考察了多种文本到可视化模型的表现，即 Seq2Vis [7]、ncNet [10] 和 codeT5 [16]。实验结果表明，文本到可视化方法在促进 EMR 数据库的可视化分析方面具有成效，不仅揭示了 EMR 中封装的信息，也验证了数据集的高质量。

本文贡献概括如下：

- 我们发布 **MedicalVis**，这是首个面向 EMR 领域文本到可视化的大规模基准。该数据集将促进 EMR 自动数据可视化与分析的进一步研究。
- 我们提出一种创新的数据创建流水线，利用 LLM 生成大规模、高质量的文本到可视化数据集，从而减少劳动密集型人工标注需求。
- 我们提出 **MedCodeT5**，一种基于 CodeT5 的多任务预训练模型，并针对多种文本到可视化基线广泛评估其性能。实验验证了通过自然语言交互分析和可视化 EMR 数据的可行性。

本文其余部分组织如下。第 II 节回顾相关工作。第 III 节深入讨论 EMR 领域文本到可视化任务的基本概念。第 IV 节介绍我们新提出的数据集 MedicalVis。第 V 节说明所设计方法的细节。第 VI 节展示实验结果，随后第 VII 节给出结论。

---

¹ 数据可视化使用一种称为数据可视化查询（data visualization query, DVQ）的中间形式；遵循一般文本到可视化研究 [7], [9] 的既有做法，DVQ 可被执行以获得规范和图表。

### 图 1：MedicalVis 数据集中的文本到可视化示例

**图注译文**：图 1 是我们提出的 MedicalVis 数据集中的一个文本到可视化示例，展示用户如何通过自然语言查询（NLQ）以可视化方式探索电子病历（EMR）数据。

**图内主要文字与可辨认内容**：

- 上方左侧框 **NLQ**：英文原句为 “How does the bar chart visualize the count of unique subjects by admission type after merging the DEMOGRAPHIC table with the PROCEDURES table based on hospital admission ID?” 可译为：在根据住院接诊 ID（hospital admission ID）合并 DEMOGRAPHIC 表与 PROCEDURES 表后，条形图如何按入院类型可视化唯一受试者的数量？
- 上方右侧 **Table**：可见字段包括 `subject_id`、`hadm_id`、`marital_status` 及省略列；示例行可见 `22`、`165315`、`MARRIED`，以及 `135`、`199634`、`DIVORCED`，其余行以省略号表示。
- 中间流程标签：**Text2Visualization**（文本到可视化）。
- 下方左侧为 DVQ 与 Vega-Lite 规范代码；可可靠辨认的 DVQ 主结构为：

```sql
Visualize BAR
SELECT DEMOGRAPHIC.ADMISSION_TYPE,
       COUNT(DISTINCT DEMOGRAPHIC.SUBJECT_ID)
FROM DEMOGRAPHIC
INNER JOIN PROCEDURES
  ON DEMOGRAPHIC.HADM_ID = PROCEDURES.HADM_ID
GROUP BY DEMOGRAPHIC.ADMISSION_TYPE
```

- Vega 部分可见 `"data"`、`"values"`、`"mark": "bar"`、`"encoding"`、`"x"`、`"y"` 等字段；下方右侧标为 **Vega-Lite visualization**（Vega-Lite 可视化），是按 `DEMOGRAPHIC.ADMISSION_TYPE` 分组的条形图，纵轴为唯一 `SUBJECT_ID` 的计数。
- **未能可靠辨认部分**：Vega 数据数组中每个示例值的全部数字、完整 JSON 标点以及图中很小的坐标刻度未逐项转录；以上 DVQ 按图中可见子句分行，不声称保留原图的每一处空格或换行。

〔PDF 第 2 页〕

## II. 相关工作

我们从两个领域回顾相关工作：EMR 数据分析，以及自然语言处理（NLP）中的文本到可视化。

### A. EMR 数据分析

EMR 和医学影像是医学大数据的重要组成部分，提供庞大而多样的数据集。Eladio 等 [18] 使用 SQuAD V2.0 框架开发医学数据集，丰富了 EMR 问答中可用的医学信息。深度学习的最新进展彻底改变了 EMR 数据的分析和利用，增强了医疗中的洞见与应用。例如，Liang 等 [19] 提出一种整合特征表示与学习的深度学习方法，以克服传统医疗决策模型的局限。其使用改进的卷积深度信念网络，在预测高血压和中国医学诊断结局方面表现出优于浅层模型的性能。Gao 等 [17] 提出 SMP-Graph，这是一种由结构信息增强的无监督语义图表示新方法，旨在提高 EMR 中医疗操作编码的效率。该方法将上下文信息整合到图框架中，促进更准确、更细致的医学数据分析。Jia 等 [20] 引入时空自编码器（STAE），用于从大规模患者数据中学习特征；这类数据通常包含空间和时间维度，并可能存在缺失观测。STAE 能有效识别患者数据中的模式和依赖关系，通过紧凑的患者表示改进分类。另一个例子是 GenoREC [1]，它根据特定数据和任务要求推荐交互式基因组数据可视化，使分析人员能够有效探索和应用推荐的可视化。

此外，文本到 SQL 方法在自然语言处理中越来越多地用于管理 EMR 数据 [3], [4]。这些方法聚焦为特定查询提取相关数据，但可能无法满足全面的数据分析需求。相比之下，文本到可视化方法专为支持数据分析任务而定制，使用户无需纠结于数据格式或可视化方法等技术细节，就能发现关键洞见。

此外，文本到可视化在使非专家用户创建数据可视化方面显示出前景。Zhang 等 [22] 提出 HealthLens，这是 EMR 领域首个用户友好的可视化工具，无需事先具备 DVL 知识。鉴于 EMR 中信息丰富，需要进一步发展和专门化文本到可视化方法与数据集，以提高患者照护效率并推进临床研究。

### B. NLP 中的文本到可视化

文本到可视化研究已跨越数十年。最初，文本到可视化系统依赖基于符号的自然语言处理方法，采用启发式、基于规则的架构和概率语法方法解释查询。

Flowsense [12] 将先进的语义解析技术集成到数据流系统中，使用户能够通过查询执行各种数据流图编辑任务，从而进一步推进文本到可视化。值得注意的是，它向用户提供关于已识别数据集和特定图表指令的明确信息，以增强数据流上下文感知。Python 工具包 NL4DV [13] 紧随其后，在接收表格数据集和相应查询后，以 JSON 格式提供解析后的规范模型。该工具包还包括与输入查询关联的 Vega-Lite 规范列表和分析属性。然而，这些方法受基于规则方法的约束，限制了其对多样化用户输入的适应性，并阻碍对自由形式查询的支持。近期进展转向语言表示模型等深度学习 NLP 技术，以解决这些局限。例如，ADViSor [14] 引入基于深度学习的流水线，根据有关表格数据的自然语言问题生成可视化策略。ADViSor 流程包括两个主要步骤：NLQ 到 SQL 的数据提取，以及基于规则的视觉生成。自 2021 年以来，跨领域 NvBench [7] 数据集可用，促进了利用大量（NLQ，Visualization）对进行广泛的神经网络模型训练。ncNet [10] 使用 Transformer 将查询转换为视觉结果。RGVisNet [9] 以混合检索—生成框架进行创新，采用搜索与生成方法。Prompt4Vis [8] 将上下文学习引入文本到可视化任务，集成多目标示例挖掘模块以识别真正有效的示例。

尽管已有这些努力，电子医学领域的可视化工作仍然不足。我们的工作首次通过构建医学数据可视化基准数据集来填补这一空白。我们在该数据集上验证了多种基于 DNN 和基于 LLM 的方法的性能，从而推进医学数据可视化领域。通过这些开创性贡献，我们为进一步发展铺平道路，使未来能够通过有效视觉表示从 EMR 数据中获取洞见。

## III. 数据集构建

本节介绍我们提出的框架，该框架利用 LLM 能力自动生成用于 EMR 可视化的数据。该方法利用 LLM 的优势从 EMR 中提取相关信息，随后将这些信息用于医学数据可视化。

### A. 总体流水线

如图 2 所示，总体数据生成流水线由以下三个主要阶段组成。第一阶段是 **DVQ 候选生成**，我们使用 LLM 的提示技术将结构化 SQL 查询转换为可理解、可分析的 DVQ。下一阶段是 **DVQ 过滤与检查**，我们采用基于规则的过滤器筛选候选可视化查询。此步骤过滤掉过于复杂、繁琐和不合理的 DVQ 语句，确保只保留高质量且信息丰富的可视化结果。通过这一过程，消除模型生成的潜在误导或不完整的可视化查询。最后阶段是 **NLQ 生成**，重点是将生成的数据可视化结果转换为可理解的自然语言问题。在这一阶段，我们将生成的自然语言与经筛选的 DVQ 子集进行人工对齐，并开展匹配测试，以确保生成的自然语言流畅，且指向 DVQ 的语法完全正确。以下各节将详细说明上述每个步骤。

〔PDF 第 3 页；III.B 始于本页〕

### B. DVQ 候选生成

LLM 的使用为转换 SQL 查询提供了便利。我们使用提示方法将 SQL 查询转换为 DVQ，如图 2 的步骤 1 所示。将 SQL 查询 \(Q_{sql}\) 初始转换为可视化查询 \(Q_{dvq}\) 的过程可形式化描述如下：向模型提供 SQL 查询 \(Q_{sql}\)，使用 GPT-4 等 LLM 解析 \(Q_{sql}\) 并将其重组为可视化查询 \(Q_{dvq}\)。该过程可表示为：

\[
Q_{dvq}=\operatorname{LLM}(Q_{sql};P_{S2D}) \tag{1}
\]

其中，LLM 表示解释并转换 SQL 查询的大语言模型，\(P_{S2D}\) 表示我们精心设计的 SQL 到 DVQ 提示。所得 \(Q_{dvq}\) 提供生成所需数据可视化的指令。

为实现这一点，使用图 2 中 SQL-to-DVQ Prompt 示例所示的指令提示 \(P_{S2D}\)。该提示指导模型如何将 SQL 查询转换为 DVQ，目标是保留 SQL 查询的基本要素，同时将其重新格式化为适合可视化的 DVQ。例如，我们将如下 SQL 语句：

```sql
SELECT "DISCHTIME", count("DAYS STAY")
FROM DEMOGRAPHIC
WHERE "SUBJECT ID" = "9575"
GROUP BY "DISCHTIME"
```

转换为如下 DVQ 语句：

```sql
Visualize SCATTER
SELECT "DISCHTIME", count("DAYS STAY")
FROM DEMOGRAPHIC
WHERE "SUBJECT ID" = "9575"
GROUP BY "DISCHTIME"
BIN "DISCHTIME" BY MONTH
```

在本例中，SQL 查询 \(Q_{sql}\) 用于统计与 `DISCHTIME` 对应的 `DAYS STAY` 数量。LLM 将其转换为可视化查询 \(Q_{dvq}\)，具体为散点图，并增加按月对 `DISCHTIME` 分组的设置。

### C. DVQ 检查与过滤

我们利用基于规则的过滤器 \(R(\cdot)\)，根据候选 DVQ 的数据可视化消除不良候选。给定 DVQ \(q\) 时，\(R(q)\) 输出 true（表示可视化良好的 DVQ）或 false（表示可视化较差的 DVQ）。表 I 列出了一组检查和过滤 DVQ 的规则，旨在从候选 DVQ 集合 \(T_Q\) 中检测并移除不令人满意的可视化。对每个 DVQ 应用基于规则的过滤器后，满足表中规定条件的 DVQ 将从 \(T_Q\) 中剪除。

表 I 中的规则按图表类型分类。对于所有图表类型，如果 DVQ 满足某些条件，就会被消除，例如检索过多值（\(N>10000\) 或 \(N=1\)），或具有名义 y 轴值。此外，如果折线图和散点图恰好检索两个值且 x 轴值为名义值，则会被移除。饼图在检索超过十个值时移除，条形图在检索超过二十六个值时移除。通过遵守这些规则，我们可以有效从候选可视化集合 \(T_Q\) 中消除不令人满意的可视化，得到一组精炼的、令人满意的可视化，记为 \(T'_Q\)。

**表 I：DVQ 检查与过滤规则**

\(N\)：查询检索的值数量。

| 图表类型 | 规则（照录原式的分行与措辞） |
|---|---|
| All（所有） | \(N>10000 \vee N=1\)，<br>\(v\) with nomianl y-axis values（具有名义 y 轴值的 \(v\)；原文 `nomianl` 为原文拼写） |
| Line/Scatter（折线图/散点图） | \(N=2\)，<br>\(v\) with nomianl x-axis values（具有名义 x 轴值的 \(v\)） |
| Pie（饼图） | \(N>10\) |
| Bar（条形图） | \(N>26\) |

**规则排版说明**：表 I 没有用显式布尔符号说明 All 和 Line/Scatter 两行中上下两个条件是“或”还是其他组合；正文只概括为“满足某些标准”即删除。译文不自行补写原文未明示的逻辑关系。

〔PDF 第 4 页；图 2 位于页首，III.B 末段与 III.C 续于本页。下图为浮动图的集中转录，不代表原文阅读顺序被调整〕

### 图 2：EMR 文本到可视化基准数据集的提出流水线

**图注译文**：图 2 展示用于创建 EMR 文本到可视化基准数据集的提出流水线。该流水线包括三个关键阶段：（i）从 EMR 数据生成 DVQ；（ii）过滤 DVQ 以检查质量并确保高质量可视化；（iii）由作为标注者的 LLM 将数据可视化转换为文本描述，从而生成 NLQ。

**图中阶段标题**：

1. **DVQs Generation**：DVQ 生成；**Generating DVQs by LLMs**：由 LLM 生成 DVQ。
2. **DVQs Filter**：DVQ 过滤；**Filtrring DVQs by Rules**：通过规则过滤 DVQ（`Filtrring` 为图中原文拼写）。
3. **NLQs Generation**：NLQ 生成；**Generating NLQs by LLMs**：由 LLM 生成 NLQ。
4. 右侧最终产物标为 **MedicalVis**。

**图中 SQL-to-DVQ Prompt 的可辨认全文（保留英文提示）**：

```text
### Convert the given SQL statement into a DVQ statement that can select data for plotting.
### The following are examples of converting SQL to DVQ.
### The structure of a DVQ is: Visualize Chart_type SQL (There can be only two elements in SQL SELECT part).
### You must select one of (PIE, BAR, SCATTER, LINE) as Chart_type.
### The columns in DVQ must be in original SQL.
### Examples:
# SQL: SELECT count(*) FROM Faculty WHERE building='education'
# DVQ: Visualize PIE SELECT Building, count(*) FROM Faculty GROUP BY building
...
# SQL: SELECT date_of_birth, COUNT(date_of_birth) FROM Guests WHERE gender_code = "Male"
# DVQ: Visualize LINE SELECT date_of_birth, COUNT(date_of_birth) FROM Guests WHERE gender_code = "Male" BIN date_of_birth BY YEAR
### Target-SQL:
### Now, return 10 different DVQ statements. Return DVQ only without explanation.
```

中文含义依次为：将给定 SQL 转换为可选择绘图数据的 DVQ；给出 SQL 到 DVQ 的示例；DVQ 结构为 `Visualize Chart_type SQL`，SQL 的 SELECT 部分只能有两个元素；图表类型必须从 `PIE`、`BAR`、`SCATTER`、`LINE` 中选择；DVQ 中的列必须来自原始 SQL；最后给出目标 SQL，并要求返回 10 条不同 DVQ，只返回 DVQ、不作解释。示例中的 `Faculty`、`Building`、`Guests` 等为提示中的非 EMR 示例，照录。

**图中 DVQ-to-NLQ Prompt 的可辨认全文（保留英文提示）**：

```text
### Try to describe what a given visual query DVQ is trying to do in imperative and interrogative sentences, as shown in the following example:
### Examples:
# DVQ: Visualize PIE SELECT Building, COUNT(*) FROM Faculty GROUP BY Building
# Imperative: Show all the buildings along with the number of faculty members the buildings have in a pie chart.
# Interrogative: How many faculty members does each building have? List the result with the name of the building in a pie chart.
### Target-DVQ:
### Imperative:
### Interrogative:
```

中文含义为：尝试用命令式和疑问式句子描述给定可视化查询 DVQ 要做什么；示例要求以饼图展示所有建筑物及其教员人数，并询问每栋建筑物有多少教员、在饼图中连同建筑物名称列出结果；随后留出目标 DVQ、命令式和疑问式输出位置。

**图 2 右侧 MedicalVis 示例**：

- `"dvq"` 字段以 `"Visualize PIE SELECT..."` 开头；其 Vega 代码片段可见：

```json
{
  "vega": {
    "data": {
      "values": [
        {"x_data": 0, "y_data": 369},
        {"x_data": 1, "y_data": 1},
        {"x_data": 16, "y_data": 1}
      ]
    },
    "mark": "arc",
    "encoding": {
      "theta": {"field": "y_data"},
      "color": {"field": "x_data"}
    }
  }
}
```

  图中在若干数组项和编码对象后使用省略号；上面按可见内容转录，不表示完整 JSON。

- `"nlq"` 字段包含：
  - **imperative（命令式）**：“Create a pie chart to display the count of distinct subjects younger than 20 years old, grouped by age, for those identified as Hispanic or Latino from the demographic data.” 译为：创建饼图，针对人口统计数据中被识别为西班牙裔或拉丁裔的人群，按年龄分组，显示 20 岁以下不同受试者的数量。
  - **interrogative（疑问式）**：“How can we display the distribution of distinct subjects under the age of 20, categorized by age, for individuals identified as Hispanic or Latino in the demographic data, using a pie chart?” 译为：对于人口统计数据中被识别为西班牙裔或拉丁裔的个体，如何使用饼图按年龄显示 20 岁以下不同受试者的分布？
- 右下饼图图例标题为 **AGE**，可见类别 `0`、`1`、`16`、`17`、`18`、`19`。图中 `0` 类占绝大部分；未印出各扇区百分比。
- 中间黄色候选 DVQ 框可辨认出 `DVQ10`、`PIE`、`AGE`、`COUNT(DISTINCT SUBJECT_ID)`、`DEMOGRAPHIC`、`ETHNICITY = 'HISPANIC OR LATINO'`、`GROUP BY AGE`、`HAVING AGE < 20` 等片段；其他叠放的 DVQ 卡片有遮挡，未逐项补全。

〔PDF 第 5 页；III.D、IV、图 3、表 II–III 位于本页〕

### D. NLQ 生成

图表等可视化以视觉方式编码复杂信息。要从这些可视化生成解释性文本，需要更系统地分析可视化的不同元素，以解释其表示。首先，必须通过检查标题、轴标签和图对应的其他文本组件，确定可视化的主题或目的。随后，必须拆解条形图、折线图、饼图等各种视觉组件，并分析它们彼此之间的关系及所用尺度。例如，在条形图中，较高的条形表示较高的值。趋势和模式通过视觉表示中数值随时间的变化来识别。这些观察为生成句子和段落、阐明可视化中的关键点奠定基础。使用精确语言指代特定数据点和比较值来描述模式、趋势及所获得的洞见至关重要。

最终目标是用清晰语言表达复杂的视觉展示。图 2 所示的 DVQ 到 NLQ 提示设计，旨在使自然语言设计更符合视觉效果，同时契合人类使用习惯。

## IV. MedicalVis 数据集分析

### A. 总体统计

MedicalVis 数据集包含 **35,374** 个（NLQ，DVQ）对，表 III 提供了基本统计信息。数据集由分布在 **5** 张表中的 DVQ 组成，共涉及 **49** 列。这种多样性使研究人员能够探索不同层次的数据粒度。平均而言，每个 DVQ 有 **1.10** 个聚合列，并包含 **1.41** 个条件。这支持全面的汇总和分析操作，包括计算平均值、总和以及医学分析所需的其他统计量。

### B. 详细分析

MedicalVis 数据集包含 **35,374** 个（NLQ，DVQ）对和 **17,687** 个不同可视化。以下各节将更详细地讨论该数据集。

#### 1) 可视化类型

MedicalVis 包含 **17,687** 个不同可视化，分为四类：条形图（直方图）、饼图、折线图和散点图。散点图最常见，接近总数的 **29%**，而饼图最少。散点图在医疗数据可视化中发挥关键作用，对于相关性分析和趋势观察可能至关重要，使医疗专业人员能够可视化并理解变量之间的关系，并帮助识别异常值或不寻常的数据点。

#### 2) 可视化难度

直观而言，并非所有 NLQ2DVQ 任务都同样困难。与 nvBench 类似，我们将 DVQ 分为四个级别：简单（easy）、中等（medium）、困难（hard）和额外困难（extra hard）。

为评估 DVQ 的复杂度，我们引入评分框架，根据 DVQ 的结构组件将其归入不同级别。每个组件都会贡献总体复杂度分数 \(S_{total}\)，该分数通过聚合以下各子句的分数计算：\(S_{select}\)（SELECT 部分中聚合器和不同列的数量）、\(S_{table}\)（FROM 部分中 JOIN 操作的数量）、\(S_{group}\)（GROUP BY 部分中的子句数量）、\(S_{order}\)（ORDER BY 部分中的子句数量）、\(S_{conditions}\)（WHERE、HAVING 和 LIMIT 部分中的条件数量），以及 \(S_{bin}\)（如果 DVQ 中存在 BIN BY 部分则为 1，否则为 0）。

\(S_{total}\) 通过对上述所有子句的分数求和计算。问题的难度级别可划分为：Easy（\(S_{total}\le 2\)）、Medium（\(2<S_{total}\le 4\)）、Hard（\(4<S_{total}\le 6\)）和 Extra Hard（\(S_{total}>6\)）。

#### 3) NLQ

表 II 显示不同可视化类型的 DVQ 数量以及相应类型 NLQ 的长度。平均而言，每个 NLQ 约由 **23** 个词组成。由于视觉查询的复杂性，一些 NLQ 的词数更高，可能涉及过滤和连接操作。同时，面向医学领域，为使 NLQ 的表达不含歧义，这通常也使我们的 NLQ 长度总体上更长。

**表 II：MedicalVis 中的 NLQ 类型和词数（#-W）**

| Vis Types（可视化类型） | #-vis（可视化数） | Avg. #-W（平均词数） | Max #-W（最大词数） | Min #-W（最小词数） |
|---|---:|---:|---:|---:|
| Bar（条形图） | 4179 | 23 | 52 | 10 |
| Pie（饼图） | 3352 | 21 | 52 | 11 |
| Line（折线图） | 5068 | 24 | 63 | 10 |
| Scatter（散点图） | 5088 | 25 | 60 | 11 |
| All Type（全部类型） | 17687 | 23 | 63 | 10 |

**表 III：MedicalVis 数据集统计**

| Data（数据项） | Value（值） |
|---|---:|
| # of tables involved（涉及表数） | 5 |
| # of columns involved（涉及列数） | 49 |
| # Average DVQ length（平均 DVQ 长度） | 21 |
| # Average aggregation columns（平均聚合列数） | 1.10 |
| # Average conditions（平均条件数） | 1.41 |

### 图 3：可视化类型与难度

**图注译文**：图 3 展示可视化类型与难度的关系。

热图行标签为 **Hardness**（难度）：Easy、Medium、Hard、Extra Hard、All；列标签为 **Bar、Pie、Line、Scatter、All**。右侧色条标题为 **Total Number**（总数），可见下端刻度 **25**、上端刻度 **17687**。

| Hardness（难度） | Bar | Pie | Line | Scatter | All |
|---|---:|---:|---:|---:|---:|
| Easy | 182 | 160 | 53 | 140 | 535 |
| Medium | 2508 | 2193 | 1748 | 1757 | 8206 |
| Hard | 1390 | 974 | 2849 | 2850 | 8063 |
| Extra Hard | 99 | 25 | 418 | 341 | 883 |
| All | 4179 | 3352 | 5068 | 5088 | 17687 |

〔PDF 第 6 页；图 4 位于页首，IV.B.3 末段、V 与 VI.A 位于本页〕

## V. 基于 LLM 的文本到可视化方法

本节探讨从 EMR 中的自然语言描述生成可视化的可行性。如图 4 所示，我们对 MedCodeT5 模型进行混合任务预训练，纳入三个关键任务：NLQ2DVQ、DVQ2NLQ 和序列到序列 CLM。这种全面的预训练方法使模型能够学习有意义的上下文表示，并有效恢复复杂 DVQ 中缺失的信息。

### A. 我们提出的方法：MedCodeT5

鉴于 LLM 在 NLP 任务中的广泛采用，Wang 等 [16] 开发的 CodeT5 模型专门面向代码相关任务，为改善我们的结果提供了巨大潜力。为增强其在医学可视化中的性能，我们使用 MedicalVis 数据集优化 CodeT5，并训练一个专门用于医学 DVQ 和 NLQ 生成的版本，命名为 **MedCodeT5**。在 MedCodeT5 训练期间，我们专门在序列到序列和 CLM 任务上训练 CodeT5，以增强其语言生成性能。这种混合任务预训练包括将自然语言查询转换为数据可视化查询（NLQ2DVQ）以及反向转换（DVQ2NLQ）。此外，我们采用序列到序列 CLM，增强模型生成连贯且上下文准确语言的能力。参照 CodeT5+ [21] 的方法，我们随机选择一个枢轴位置，将 NLQ 作为源序列、随后的 DVQ 作为目标输出。为实现序列到序列 CLM 目标，我们将枢轴位置限制在整个序列的 **10% 到 80%** 之间进行均匀采样，同时在整个序列开头添加特殊标记 `[CLM]`。序列到序列训练涉及使用 Transformer 架构的编码器—解码器结构将输入序列映射到输出序列，而 CLM 聚焦预测序列中的下一个 token，以改进流畅文本生成。通过利用这些任务，我们稳健地训练 MedCodeT5，使其处理医学数据可视化和 NLQ 生成的独特要求，从而提高准确性并增强语言生成的稳健性。这种优化使 MedCodeT5 能够交付针对医学数据可视化和 NLQ 生成特定要求量身定制的高性能。

### 图 4：MedCodeT5 模型的混合任务预训练方法

**图注译文**：图 4 展示 MedCodeT5 模型混合任务预训练方法的示意图。该方法包括：（i）将自然语言查询转换为数据可视化查询（NLQ2DVQ）；（ii）将数据可视化查询转换为自然语言（DVQ2NLQ）；（iii）序列到序列因果语言建模（CLM）。

**图内结构与示例**：

- **Task 1: Seq2Seq**（任务 1：序列到序列）：数据库图标 **DB** 与文本一并输入 MedCodeT5。
- 左上方框标签 `<NLQ2DVQ>`，英文为：“How many unique subjects per marital status have a Homocysteine lab result, visualized in a pie chart?” 可译为：拥有同型半胱氨酸（Homocysteine）检验结果的受试者中，每种婚姻状态各有多少名不同受试者，用饼图展示？
- 左下方框标签 `<DVQ2NL>`，所含 DVQ 为：

```sql
Visualize LINE
SELECT DOB_YEAR, COUNT(DISTINCT SUBJECT_ID)
FROM DEMOGRAPHIC
GROUP BY DOB_YEAR
HAVING MARITAL_STATUS = 'WIDOWED' AND DOB_YEAR < '1846'
```

- **Task 2: CLM**（任务 2：CLM）：输入框标签 `<CLM>`，内容与上述 Homocysteine/婚姻状态自然语言问题相同。
- 右上方输出框标签 `<NLQ2DVQ>`，对应 DVQ 为：

```sql
Visualize PIE
SELECT MARITAL_STATUS, COUNT(DISTINCT SUBJECT_ID)
FROM DEMOGRAPHIC
INNER JOIN LAB ON HADM_ID = HADM_ID
WHERE LABEL = 'Homocysteine'
GROUP BY MARITAL_STATUS
```

  图中 `LAB ON HADM_ID = HADM_ID` 未显示表名限定的连接字段，照录可见形式，不擅自补全。

- 右中方框的标签在原图中也是 `<NLQ2DVQ>`（尽管内容是自然语言问题，此处照录，不改为 `<DVQ2NLQ>`）：“How can we visualize the count of distinct subjects who are widowed and born before 1846, grouped by their year of birth, using a line chart?” 可译为：如何使用折线图，按出生年份分组，可视化丧偶且出生于 1846 年之前的不同受试者数量？
- 右下方框标签 `<CLM>`，输出与右上方基本相同的 PIE DVQ，句首为 `Visualize PIE SELECT MARITAL_STATUS, COUNT(DISTINCT SUBJECT_ID)...`，并含 `DEMOGRAPHIC INNER JOIN LAB ON HADM_ID = HADM_ID WHERE LABEL = 'Homocysteine' GROUP BY MARITAL_STATUS`。
- 图中没有给出模型层数、参数量、优化器、学习率或训练轮数等其他训练细节。

## VI. 实验与分析

本节描述实验设置并呈现评估结果。通过这些实验设置和评估过程，我们验证 MedicalVis 数据集处理复杂文本到可视化任务的有效性和可行性。

### A. 实验设置

#### 1) 数据集

根据 MIMICSQL 数据集的划分，我们对 MedicalVis 数据集进行类似分区，将其分为三个不同子集：训练集、验证集和测试集。训练集由 **8000** 个样本组成，验证集和测试集各由 **1000** 个样本组成。

**样本划分原文含糊处（不作推算）**：原文只报告上述 8000/1000/1000 的数量，没有说明它们与全文反复出现的 **35,374** 个（NLQ，DVQ）对及 **17,687** 个不同可视化之间的对应关系，也没有说明其余样本的去向、划分比例、随机种子，或同一可视化的多个 NLQ 是否被隔离在同一子集。本译文不自行补全这些信息，也不据此计算未报告的总数或比例。

#### 2) 文本到可视化方法

我们选择以下方法，因为它们是文本到可视化领域最流行的方法。

- **Seq2Vis** [7]：Seq2Vis 是一种广泛使用的模型，采用带注意力机制的标准编码器—解码器架构来增强性能。
- **ncNet** [10]：ncNet 是一种基于 Transformer 的模型，允许用户选择图表模板作为额外输入。这使模型能够将所选图表模板的信息纳入自然语言处理。
- **CodeT5** [16]：CodeT5 是一种基于 Transformer 的模型，面向代码生成和理解而设计，利用多任务预训练在代码补全和翻译等任务中表现出色。
- **MedCodeT5**：MedCodeT5 擅长在 NLQ 与 DVQ 之间双向转换，促进与医学数据库的无缝交互。其在多种任务上的稳健预训练确保其在理解和生成医学数据可视化方面具有高性能。

〔PDF 第 7 页；VI.A.2 末项、评估指标、表 IV–V 与案例研究开头位于本页〕

#### 3) 评估指标

为更好地探索数据集在不同模型上的表现，我们采用精确匹配准确率作为可视化所用组件的度量，包括可视化匹配准确率、数据值匹配准确率、轴匹配准确率和总体匹配准确率。

\[
M_{vis}=\frac{V_{correct}}{N_{total}},\qquad
M_{data}=\frac{D_{correct}}{N_{total}},\qquad
M_{axis}=\frac{A_{correct}}{N_{total}} \tag{2}
\]

其中，\(M\) 表示匹配准确率，\(V\)、\(D\) 和 \(A\) 分别表示可视化图表类型、数据、水平轴和垂直轴。\(N_{total}\) 表示数据项总数，即数据集中 DVQ 的总数，或 Vega-Lite 转换后的总体数据项数。总体匹配准确率的计算遵循相同过程，我们通过评估预测 DVQ 与真实值之间的精确匹配来确定总体匹配程度。值得一提的是，我们使用严格匹配指标：即使 DVQ 的 SQL 部分中只有数据值错误，或者列名 A 与列名 B 以相反顺序出现，我们也会整体判定为不匹配。

### B. 实验分析

#### 1) 性能比较

我们使用数据集对多种大规模语言模型和深度学习生成模型的基准进行比较分析，包括 Seq2Vis、ncNet、CodeT5 和 MedCodeT5。对于大规模语言模型训练，我们利用数据微调，以利用预训练模型在广泛数据集上的能力。此外，在采用 LLM 进行少样本学习时，我们引入自一致性技术来改善结果。我们多次查询 CodeT5 输出（实验中 \(N=3\)），并选择概率最高的答案。通过结合数据微调和自一致性技术，我们充分利用大模型的优势，同时克服少样本学习中潜在的不稳定性，以获得更准确、可靠的预测。

表 IV 展示各种方法生成数据可视化查询的性能。MedCodeT5 以 **60.4%** 的最高总体准确率和 **97.2%** 的出色轴准确率脱颖而出。CodeT5 和 MedCodeT5 均达到 **97.2%** 的高数据准确率和 **100%** 的完美可视化类型准确率。MedCodeT5 卓越的总体性能可能源于其对多任务学习的使用，这增强了其处理多样数据的能力，并改善了跨任务泛化。

**表 IV：匹配准确率（%）**

| Method（方法） | Data（数据） | Axis（轴） | Vis_type（可视化类型） | Overall（总体） |
|---|---:|---:|---:|---:|
| Seq2Vis | 33.6 | 22.6 | 71.0 | 8.7 |
| ncNet | 85.9 | - | 100.0 | 55.0 |
| CodeT5 | 97.2 | 90.3 | 100.0 | 46.0 |
| MedCodeT5 | 97.2 | 97.2 | 100.0 | **60.4** |

注：ncNet 的 `Axis` 值在原表中为 `-`，此处照录；原文未说明该符号表示未报告、不适用还是其他含义，不擅自改为 0。

#### 2) 详细分析

为更详细地比较模型之间的性能差异，我们比较了数据集的难度。在前述数据集分析中，我们根据 DVQ 的组成结构将其难度分为四级：简单、中等、困难和极端困难。随着难度级别上升，组成结构变得更加复杂，涉及日益复杂的子句和嵌套关系。

四种方法在不同难度问题上的性能比较见表 V，包括 Seq2Vis、ncNet、CodeT5 和 MedCodeT5。分析结果表明，MedCodeT5 在所有难度级别均表现出优越性能，总体得分为 **60.4%**，尤其在极端困难问题上获得 **21.8%**，展示出其强大的适应性和有效性。ncNet 在中等和具有挑战性的问题上也表现强劲，总体得分为 **55.0%**。相比之下，CodeT5 在各难度级别表现出一致的效率，但总体得分较低，为 **46.0%**。另一方面，Seq2Vis 在困难和极端困难问题上表现较差，总体得分仅为 **8.7%**，表明其处理复杂问题的能力有限。

**表 V：难度比较（%）**

| Method（方法） | Easy（简单） | Medium（中等） | Hard（困难） | Ex. Hard（极端困难） | Overall（总体） |
|---|---:|---:|---:|---:|---:|
| Seq2Vis | 33.3 | 14.9 | 1.86 | 0 | 8.7 |
| ncNet | 72.0 | 58.9 | 47.8 | 12.1 | 55.0 |
| CodeT5 | 50.0 | 51.5 | 45.4 | 11.9 | 46.0 |
| MedCodeT5 | 75.4 | 66.4 | 59.1 | **21.8** | **60.4** |

#### 3) 案例研究

本节展示 EMR 可视化数据集的实际应用，并通过一个具体案例研究比较 MedCodeT5 与其他基线的性能。给定 NLQ：“Create a scatter plot to display the count of hospital admissions for each age group under 80 with a history of venous thrombosis or embolisms”（创建散点图，显示 80 岁以下、有静脉血栓或栓塞病史的每个年龄组的住院接诊次数），我们的 DVQ 评估聚焦几个关键方面。首先，必须识别 80 岁以下、有静脉血栓或栓塞病史的患者。随后，生成的 DVQ 必须细致地汇总和分析每个年龄组的接诊记录，以确保准确性。最后，可将数据转换为散点图，清晰、直观地在视觉上呈现关键发现和研究结果。

Seq2Vis 设法完成 DVQ 的基本部分，但生成的版本不完整，缺少一个条件和 GROUP BY 子句，未能捕捉查询的全部复杂性。同时，ncNet 错误处理了列和条件选择。尽管 CodeT5 几乎生成了正确的 DVQ，却错误选择了条件列。相比之下，MedCodeT5 能根据 NLQ 输入更合理地生成对应 DVQ。

〔PDF 第 8 页；表 VI 位于页首，案例分析结尾、VII 结论与参考文献位于本页〕

### 表 VI：案例研究——不同文本到可视化方法在 MedicalVis 上生成的 DVQ 及其对应图表

**图注译文**：表 VI 展示不同文本到可视化方法在 MedicalVis 上生成的 DVQ，并附有相应图表（错误以红色标示）。

下表逐行保留 NLQ、目标 DVQ 和各方法输出。为便于 Markdown 阅读，SQL 使用代码块；原图用于标示错误的红色在下面以“原图红色错误片段/标记”说明，不把中文译注混入 SQL。字符串、年龄比较符、引号、字段名及括号均按页面图像照录。

**NLQ**

```text
Create a scatter plot to display the count of hospital admissions for each age group under 80 years with a history of venous thrombosis or embolisms.
```

**Target DVQ（目标 DVQ）**

```sql
Visualize SCATTER SELECT AGE, COUNT(HADM_ID) FROM DEMOGRAPHIC INNER JOIN DIAGNOSES ON DEMOGRAPHIC.HADM_ID = DIAGNOSES.HADM_ID WHERE AGE ≤ 80 AND SHORT_TITLE = 'Hx-ven thrombosis/embols' GROUP BY AGE
```

对应图为散点图：横轴为 `AGE`，纵轴为 `COUNT(HADM_ID)`。小字号刻度和逐点数值未逐项转录。

**Seq2Vis（原图正误标记：×）**

```sql
Visualize SCATTER SELECT AGE, COUNT(*) FROM DEMOGRAPHIC INNER JOIN DIAGNOSES ON DEMOGRAPHIC.HADM_ID = DIAGNOSES.HADM_ID WHERE AGE < 62 AND SHORT_TITLE =
```

原图在 `SHORT_TITLE =` 后紧接红色 `(X)`，没有给出该条件的值，也没有 `GROUP BY AGE`。其中 `COUNT(*)` 与未完成的 `SHORT_TITLE =` 等错误处以红色显示。右侧对应图表区域几乎为空白，仅可见计数标题和图框；细小坐标文字未能可靠辨认。

**ncNet（原图正误标记：×）**

```sql
Visualize SCATTER SELECT AGE, COUNT(AGE) FROM DEMOGRAPHIC WHERE AGE < '80' AND LONG_TITLE = 'tietze's disease' GROUP BY AGE
```

原图以红色标示 `COUNT(AGE)`、`LONG_TITLE = 'tietze's disease'` 等错误选择，句末为红色 `(X)`；没有 DEMOGRAPHIC 与 DIAGNOSES 的 JOIN。右侧同样为近乎空白的图框，仅可见计数标题，细小刻度未转录。

**CodeT5（原图正误标记：×）**

```sql
Visualize SCATTER SELECT AGE, COUNT(HADM_ID) FROM DEMOGRAPHIC INNER JOIN DIAGNOSES ON DEMOGRAPHIC.HADM_ID = DIAGNOSES.HADM_ID WHERE AGE < 80 AND LONG_TITLE = 'Hx-ven thrombosis/embols' GROUP BY AGE
```

原图以红色标示错误的 `LONG_TITLE` 条件列，句末为红色 `(X)`。右侧为近乎空白的图框，仅可见计数标题，细小刻度未转录。

**MedCodeT5（原图正误标记：✓）**

```sql
Visualize SCATTER SELECT AGE, COUNT(HADM_ID) FROM DEMOGRAPHIC INNER JOIN DIAGNOSES ON DEMOGRAPHIC.HADM_ID = DIAGNOSES.HADM_ID WHERE AGE < 80 AND SHORT_TITLE = 'Hx-ven thrombosis/embols' GROUP BY AGE
```

原图句末为绿色 `(✓)`，未以红色标示错误。对应图为与目标形态相近的散点图，横轴 `AGE`、纵轴为接诊 ID 计数；具体坐标刻度和逐点数值不逐项辨认。

**案例中的原文差异（不统一）**：NLQ 使用 “under 80”；目标 DVQ 使用 `AGE ≤ 80`；MedCodeT5 输出使用 `AGE < 80`。Seq2Vis 另使用 `AGE < 62`。这些比较符和数字均照原文保留，不将目标或模型输出改写为一致形式。

## VII. 结论

我们提出一种新颖流水线，用于创建面向 EMR 的文本到可视化基准数据集。该数据集使用户能够根据有关 EMR 数据的 NLQ 生成可视化。它由成对的病历、NLQ 和对应可视化组成。为减少人工标注工作，我们利用 LLM 创建数据。我们在这些新数据集上评估最先进的文本到可视化技术和基于 LLM 的方法，确认从 NLQ 生成 EMR 可视化的可行性。我们的工作有助于对 EMR 可视化方法进行标准化评估，推进这一具有影响力的应用领域，并促进通过可视化获取医学洞见。

## 参考文献

以下参考文献保留英文原文及原有编号；仅合并 PDF 换行，不翻译标题、期刊、会议、作者或 DOI。

[1] A. Pandey, S. L’Yi, Q. Wang, M. A. Borkin, and N. Gehlenborg, “Genorec: a recommendation system for interactive genomics data visualization,” *TVCG*, vol. 29, no. 1, pp. 570–580, 2022.

[2] A. Crisan, S. E. Fisher, J. L. Gardy, and T. Munzner, “Gevitrec: Data reconnaissance through recommendation using a domain-specific visualization prevalence design space,” *TVCG*, vol. 28, no. 12, pp. 4855–4872, 2021.

[3] P. Wang, T. Shi, and C. K. Reddy, “Text-to-sql generation for question answering on electronic medical records,” in *Proceedings of The Web Conference 2020*, 2020, pp. 350–361.

[4] G. Lee, H. Hwang, S. Bae, Y. Kwon, W. Shin, S. Yang, M. Seo, J.-Y. Kim, and E. Choi, “Ehrsql: A practical text-to-sql benchmark for electronic health records,” *NIPS*, vol. 35, pp. 15 589–15 601, 2022.

[5] F. Williams and S. A. Boren, “The role of the electronic medical record (emr) in care delivery development in developing countries: a systematic review.” *Informatics in primary care*, vol. 16, no. 2, 2008.

[6] A. Satyanarayan, D. Moritz, K. Wongsuphasawat, and J. Heer, “Vega-lite: A grammar of interactive graphics,” *TVCG*, vol. 23, no. 1, pp. 341–350, 2016.

[7] Y. Luo, N. Tang, G. Li, C. Chai, W. Li, and X. Qin, “Synthesizing natural language to visualization (nl2vis) benchmarks from nl2sql benchmarks,” in *SIGMOD*, 2021.

[8] S. Li, X. Chen, Y. Song, Y. Song, and C. Zhang, “Prompt4vis: Prompting large language models with example mining and schema filtering for tabular data visualization,” *CoRR*, 2024.

[9] Y. Song, X. Zhao, R. C.-W. Wong, and D. Jiang, “Rgvisnet: A hybrid retrieval-generation neural framework towards automatic data visualization generation,” in *KDD*, 2022.

[10] Y. Luo, N. Tang, G. Li, J. Tang, C. Chai, and X. Qin, “Natural language to visualization by neural machine translation,” *TVCG*, vol. 28, no. 1, pp. 217–226, 2021.

[11] J. Achiam, S. Adler, S. Agarwal, L. Ahmad, I. Akkaya, F. L. Aleman, D. Almeida, J. Altenschmidt, S. Altman, S. Anadkat et al., “Gpt-4 technical report,” *arXiv preprint arXiv:2303.08774*, 2023.

[12] B. Yu and C. T. Silva, “Flowsense: A natural language interface for visual data exploration within a dataflow system,” *TVCG*, 2019.

[13] A. Narechania, A. Srinivasan, and J. Stasko, “Nl4dv: A toolkit for generating analytic specifications for data visualization from natural language queries,” *TVCG*, vol. 27, no. 2, pp. 369–379, 2020.

[14] C. Liu, Y. Han, R. Jiang, and X. Yuan, “Advisor: Automatic visualization answer for natural-language question on tabular data,” in *PacificVis*, 2021, pp. 11–20.

[15] F. Cai, D. Cao, and H. Ye, “Graph representation of chinese emrs and its short-text classification application1,” in *BIBM*, 2023, pp. 4513–4519.

[16] S. J. S. C. H. Yue Wang, Weishi Wang, “Codet5: Identifier-aware unified pre-trained encoder-decoder models for code understanding and generation,” in *EMNLP*, 2021.

[17] Y. Gao, X. Fu, X. Liu, K. Zhou, and J. Wu, “Smp-graph: Structure-enhanced unsupervised semantic graph representation for precise medical procedure coding on emrs,” in *BIBM*. IEEE, 2021, pp. 1303–1308. [Online]. Available: https://doi.org/10.1109/BIBM52615.2021.9669522

[18] J. Eladio and H. Wu, “emrqa-msquad: A medical dataset structured with the squad V2.0 framework, enriched with emrqa medical information,” *CoRR*, vol. abs/2404.12050, 2024. [Online]. Available: https://doi.org/10.48550/arXiv.2404.12050

[19] Z. Liang, G. Zhang, J. X. Huang, and Q. V. Hu, “Deep learning for healthcare decision making with emrs,” in *2014 BIBM*, 2014, pp. 556–559.

[20] Y. Jia, C. Zhou, and M. Motani, “Spatio-temporal autoencoder for feature learning in patient data with missing observations,” in *2017 BIBM*, 2017, pp. 886–890.

[21] Y. Wang, H. Le, A. D. Gotmare, N. D. Bui, J. Li, and S. C. H. Hoi, “Codet5+: Open code large language models for code understanding and generation,” *arXiv preprint*, 2023.

[22] H. Zhang, S. Ning, Q. Zheng, Y. Song, and L.-J. Zhang, “Healthlens: A natural language querying system for interactive visualization of electronic health records,” in *Proceedings of the Thirty-Fourth International Joint Conference on Artificial Intelligence*, ser. IJCAI, 2025.
