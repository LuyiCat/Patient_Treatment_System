# LabVis：整合时间线图与临床笔记的原型工具可用性测试

**LabVis: usability testing of a prototype tool for integrating timeline graphs and clinical notes**

Torbjørn Torsvik¹*、Andreas Brun¹、Bjørn Ståle Benjaminsen¹、Aslak Steinsbekk²

**期刊信息**：*BMC Medical Informatics and Decision Making* (2025) **25**:337  
**DOI**：[10.1186/s12911-025-03173-7](https://doi.org/10.1186/s12911-025-03173-7)  
**收稿**：2025 年 6 月 3 日；**接受**：2025 年 8 月 27 日；**在线发表**：2025 年 9 月 26 日

> **当前 PDF 版本与翻译声明**：本译文对应任务所给的 10 页 PDF，期刊引文为 2025 年卷期、文章号 25:337。当前文件首页版权行含有 **“© The Author(s) 2025, modified publication 2026”**（2025 年作者版权，2026 年修改版）字样；PDF 元数据还显示创建于 2026-03-14、修改于 2026-03-16。该文件为开放获取文章，首页标注采用 **Creative Commons Attribution 4.0 International（CC BY 4.0）** 许可。本译文为**机器辅助翻译，并逐节对照 `pdftotext -layout` 文本和页面图像核对**，仅供研究阅读，不构成经认证的正式译本；如有歧义，应以英文原文及出版商正式版本为准。
>
> **体例**：保留原文章节顺序、PDF 页码定位、图表编号、界面代号、引文编号和全部数字。SUS、参与者人数、年龄与经验分布、患者记录量、协议修改前后的测试次数及分数均按原文译出。参考文献保留英文，不翻译题名。原文中的引语均为访谈内容的中文译文；原文未逐一标明说话者身份，因此不擅自补设身份。明显的排版或抽取问题以“译注”说明，不替作者改动研究数据。
>
> **图内信息边界**：图 1、图 2 的主要界面区域和红色标注可辨认，已在图注之外补译可可靠识别的流程与标签；但患者笔记正文在当前 PDF 中显示为不可可靠逐字识别的块状/遮盖文本，检验项目名、日期和逐个数据点也有部分无法可靠恢复，故不臆造其内容或数值。图 3 的研究流程文字可辨认，已完整转译。精确图形和截图细节请查看原 PDF 第 3–4 页。

**作者单位**

1. 挪威科技大学（Norwegian University of Science and Technology，NTNU）医学与健康科学学院神经医学与运动科学系，Trondheim N-7491, Norway。
2. 挪威科技大学医学与健康科学学院公共卫生与护理系，Trondheim N-7491, Norway。

*通讯作者：Torbjørn Torsvik；电子邮箱：`torbjorn.torsvik@ehealthresearch.no`。

〔PDF 第 1 页〕

## 摘要

### 背景

有效的患者照护要求临床医生全面理解患者的病史，而电子健康记录（EHR）的复杂性使这一任务颇具挑战。基于时间线的概览有可能简化这一过程，但已有方案往往缺乏图形摘要与自由文本笔记之间的无缝整合。本研究旨在评价原型工具 LabVis：它利用时间关系，使临床医生能够快速访问同一时期的临床笔记，从而迅速将检验图中的显著发现置于临床情境之中。

### 方法

LabVis 依据经验丰富的临床医生的意见和现有文献开发。它采用交互式时间线和语义缩放来管理数据密度，并提供将图中发现与自由文本笔记相连接的工具。该原型在 **10 名医生**中进行了测试。每次环节均包括基于任务的 LabVis 交互、直接观察、系统可用性量表（System Usability Scale，SUS）问卷和半结构化访谈。研究系统地复核观察数据，以识别可用性问题并评级；访谈转录文本则采用系统文本浓缩法（Systematic Text Condensation）分析。

### 结果

参与者报告了较高的可用性，**SUS 平均得分为 83**。他们认为时间线有助于快速识别关键事件，而整合式文档导航使其能够高效访问详细笔记。尽管参与者强调需要更强的可定制性，但对于如何在不损害可用性的前提下实现这一点，并没有一致建议。

### 结论

LabVis 展示了将基于时间线的概览与自由文本笔记相连接的有效策略。研究强调了直观导航、关键信息优先排序以及面向临床工作流的可定制视图的重要性。这些认识可用于设计更好地支持临床决策的 EHR 系统。未来仍需研究如何在真实生活环境中确保可定制性，同时不损害可用性。

**关键词**：临床数据；数据可视化；电子健康记录；检验医学；可用性测试；时间推理

**开放获取许可声明（首页版权行全译）**：© 作者，2025；2026 年修改版。本文为开放获取文章，依据 **Creative Commons Attribution 4.0 International License（CC BY 4.0）** 许可发布。该许可允许以任何媒介或格式使用、共享、改编、分发和复制，只要给予原作者和来源适当署名、提供 Creative Commons 许可链接，并说明是否作出修改。除非材料的署名行另有说明，本文中的图像或其他第三方材料也包含在文章的 Creative Commons 许可范围内。若材料未包含在文章的 Creative Commons 许可范围内，且预期使用不为法规所允许或超出许可范围，则需直接向版权持有人取得许可。许可副本见 [http://creativecommons.org/licenses/by/4.0/](http://creativecommons.org/licenses/by/4.0/)。

---

〔PDF 第 2 页〕

## 背景

为有效治疗患者，临床医生必须利用通常从病历中收集的广泛信息，全面概述患者的病史 [1]。随着患者年龄增长和可用治疗方案增多，病历可能很快变得过于庞大、难以管理，使汇编连贯概览耗时且劳动密集 [2, 3]。研究者已付出巨大努力，研究各种可视化技术如何更好地支持临床医生查找信息 [4]。尽管如此，EHR 仍常被指出与临床工作流一致性有限。布局杂乱、处理大量信息的策略不足等问题，可能妨碍临床医生访问和解释关键数据 [5]。

血液样本分析等实验室检查对许多疾病的诊断和监测至关重要。在 EHR 中，这些结果主要以报告或表格形式呈现 [6]。然而，由于检验结果具有定量性质，也可以用更直观的方式显示。例如，已知 EHR 至少会包含一些图表功能，通常以折线图呈现检验结果的时间序列 [7]。已有研究表明，这类图能够简洁概览数据趋势和变化，揭示在表格或静态报告中可能不太明显的模式 [8, 9]。

不过，孤立查看图形的效用往往有限。检验结果通常只有置于更广泛的医学情境中才具有临床意义 [10]。高级可视化可以将检验结果与可能影响它们的相关数据一同呈现在时间线上，从而改进对检验结果的解释 [11, 12]。这些可视化能够清晰、按时间顺序展示事件，并显示不同参数如何随时间波动和相互影响。

尽管基于时间线的设计很有前景，但在真实临床实践中实施仍具挑战。患者记录通常包含大量随时间分布不均的异质数据，使时间线容易杂乱且空间利用效率低下 [13–15]。此外，病历中大量重要信息无法轻易以面向时间线的显示方式呈现。在日常临床实践中，临床医生常依赖自由文本文档，因为其中包含难以用视觉方式表示的细微定性信息和丰富情境 [16, 17]。

尽管自由文本被广泛用于呈现和理解患者病史，但对于如何将这些数据与基于时间线的概览显示有效整合，关注明显不足。Ramalho 等人在一项系统综述中指出，单患者概览显示常常排除自由文本；他们推测，这一遗漏是因为缺少能够与定性数据良好融合的常用可视化技术 [18]。在纳入自由文本的实例中，Ramalho 指出，作者往往使用小型、简单的数据集，尚不清楚这些可视化在更大数据量下将如何运作。Wang 等人在对交互式 EHR 可视化最新技术的系统综述中认为，EHR 中定量与定性信息的结合，给大型患者记录带来了显著的可扩展性挑战 [19]。他们强调，需要开发有效探索和导航异质患者记录的交互技术，尤其是在时间维度上。

Sultanum 等人 [20, 21] 主张 EHR 界面应以自由文本临床笔记为中心。尽管非结构化文本带来可扩展性挑战，他们告诫不要以可视化取代文本。如果不能无缝访问底层笔记，这类工具可能无法获得用户信任，因而在真实临床实践中采用有限。Sultanum 转而倡导让自由文本内容保持核心地位，将视觉辅助整合进来，以支持文本并为其提供情境，而不是让视觉辅助作为独立功能。类似地，一项定性研究发现，医生常使用折线图检测检验结果异常，但通常会转向自由文本笔记理解临床情境 [10]。这种方法虽能有效产生洞见，却被描述为耗时，因此只被选择性使用。

基于上述认识，研究者开发了名为 LabVis 的计算机程序。LabVis 是一个原型，旨在更好地整合检验结果折线图与自由文本临床笔记。它实现了简单但可扩展的功能，使用户更容易按时间定位笔记。其基本假设是：时间上相近发生的事件往往在主题上相关；在此基础上，LabVis 使用户能够在视觉趋势及其临床情境之间流畅移动。创建 LabVis 是为了在实践中检验这些概念，并为未来设计提供依据。

本研究旨在评价 LabVis 原型：它利用时间关系，使临床医生能够快速访问同一时期的临床笔记，从而迅速为检验图中的显著发现建立情境。

## 方法

### LabVis 的描述

LabVis 用户界面使用 **Java 17** 编程，采用 **JavaFX 20** 图形框架。

LabVis 用户界面有两类主面板：时间线面板（图 1、图 2，**TP**）和文档面板（图 2，**DP**）。面板可以单独显示，也可以在一个视图中同时显示（图 1、图 2）。

〔PDF 第 3 页〕

**图 1.** 该视图包含一个时间线面板，其中有三条时间线：两个检验图（**LG**）和一个文档时间线（**DT**）。所有时间线共用显示在顶部的同一 x 轴。检验图以简单折线图显示检验结果的时间序列。y 轴表示检验值，背景中的灰色矩形表示参考范围。在文档时间线（DT）中，记录以字形符号（glyph）表示。每个字形为矩形，内含图标和表示文档类型的字母。为优化屏幕空间，字形可能在水平方向略微移位。每个字形都连接到一个锚点；锚点由彩色小矩形表示，标示其实际位置。灰色方框（**DT.1**）表示因空间限制而被压缩的一条或多条记录。检验图显示数值在 **2016 年 2 月前后**出现峰值。用户点击了约在该时期的一条代表门诊笔记的字形（**DT.2**），触发弹窗（**PU**）；弹窗以分页器显示完整记录。分页器允许使用“上一页/下一页”控件（**PU.1**）在文档之间浏览。用户可使用弹窗底部的按钮，在新窗口中打开文档（**PU.2**），或将显示该文档的文档面板添加到视图中（**PU.3**）。

**图 1 界面中可可靠辨认的补充信息**：截图顶部可见 `Max`、`Å`、`3M` 等缩放/时间范围控件，以及 **2015、2017、2018** 年份和定位时间 `03.02.16 08:59`。两条检验图的项目名均为挪威语，当前图像可辨识出分别与中性粒细胞和白细胞相关；参考范围以图中原文为准，不在此强行转写。弹窗标题可见 `Poliklinisk notat 03.02.16`（门诊笔记，2016-02-03），底部按钮分别对应在新窗口/新标签页显示文档。**弹窗内患者笔记正文无法可靠逐字识别，故不转写。**

时间线面板（图 1、图 2，TP）基于 Plaisant [22] 提出的 **LifeLines** 概念。该面板可容纳一条或多条垂直堆叠的时间线。可用时间线有两类：检验图（图 1、图 2，LG）和文档时间线（图 1，DT）。时间线可动态添加或移除。时间线上的数据按时间线性绘制在共享 x 轴上。时间线既可缩放，也可平移。

文档时间线可呈现 EHR 中的所有记录。与 LifeLines 类似，记录以可点击字形随时间显示。为在显示大量记录时减少视觉杂乱，LabVis 使用一种语义缩放变体。空间有限时，多余记录被压缩成灰色方框，表示还存在被筛除的额外内容（图 1，DT.1）。随着用户放大或缩小，元素会根据空间可用性动态显示或压缩。该方法允许在任何缩放层级访问细节。

文档时间线使用内部排序系统识别最重要的记录。笔记首先按类型排序，优先考虑出院小结和操作记录等类别，然后按文本长度排序。检验报告先按异常检验结果数量排序，再按报告中的检验项目总数降序排序。在确定显示或压缩哪些记录时，LabVis 优先处理排名最高的记录。

文档面板包含文档列表（图 2，**DL**）和时间滑块（图 2，**TS**）。文档列表以连续、按时间排序的列表显示所有文档和检验报告。文档列表在文档显示区（图 2，**DD**）呈现完整记录。文档导航器（图 2，**DN**）提供可用记录的概览。时间滑块位于文档面板顶部，以便协调文档面板与时间线面板。时间滑块具有密度图，按与时间线面板相同的时间坐标绘制文档列表中的所有记录。滑块上的手柄也按相同坐标定位，以指示文档显示区当前所示记录的时间。用户可通过拖动手柄（图 2，**TS.1**）使用时间滑块浏览文档列表。拖动手柄时，列表会调整为显示与手柄新位置所对应时间最接近的记录。类似地，在列表中导航时，滑块手柄会动态重新定位，以反映新选记录的记录时间。

〔PDF 第 4 页〕

**图 2.** 该视图由上方的时间线面板（TP）和下方的文档面板（DP）组成。文档面板包括文档列表（DL）和时间滑块（TS）。文档列表由显示完整记录的文档显示区（DD）和文档导航器（DN）组成。文档导航器以垂直堆叠的按钮显示可用记录，每个按钮均标注标题和记录时间。时间线面板包含一个检验图（LG），可见数值在 **2016 年 2 月前后**出现峰值。将时间滑块手柄（TS.1）拖到相关区域后，文档列表会调整为显示大致同一时期的文档。主窗口当前显示的记录在文档导航器中以视觉方式高亮（**DN.1**），同时在时间线面板上表示为标记（**TP.1**），并与时间滑块手柄的位置对齐。

**图 2 界面中可可靠辨认的补充信息**：文档导航器可见 `Labsvar`（检验答复/报告）、`Poliklinisk notat`（门诊笔记）、`Epikrise`（出院小结）、`Innkomstnotat`（入院笔记）等挪威语记录类型，以及 `17/02/16`、`10/02/16`、`03/02/16`、`26/01/16`、`25/01/16`、`13/01/16`、`17/12/15`、`16/12/15` 等日期和具体时刻；当前选中项为 **2016-02-03 08:59** 的门诊笔记。过滤器包括显示笔记和显示检验报告两类选项。**右侧完整文档正文在 PDF 中不可可靠逐字识别，故不转写；列表仅为可见项示例，并非完整记录清单。**

**图 3.** 研究设计。

**图 3 流程文字的完整中文转译**：

- **参与者招募**：确认资格；取得知情同意；安排测试环节。
- **测试环节**：
  - **可用性测试**：出声思考；记录屏幕与音频；观察员笔记。
  - **问卷**：SUS 评分。
  - **访谈**：半结构化；录音并转录。
- **分析**：观察资料采用 Rubin 与 Chisnell 框架；访谈采用系统文本浓缩法（STC）。
- 图中总标题为“LabVis 研究工作流”（LabVis Study Workflow）。

### 研究设计

本研究采用以定性研究为主的设计，核心是包含观察和半结构化访谈的可用性测试，并以 SUS 问卷作为补充。研究设计概览见图 3。

### 研究场景

数据收集在挪威特隆赫姆的 **St. Olavs 医院（St. Olavs Hospital，SOH）检验医学诊所**进行。该诊所的医生专攻检验医学内的不同学科，通常具有初级医疗和专科医疗两方面经验。SOH 是一所拥有约 **1,000 张床位**的大学医院，主要使用一套 EHR 记录和展示患者健康信息，包括检验结果。

〔PDF 第 5 页〕

**表 1　参与者特征**

| 特征 | 原文数据 |
|---|---|
| 性别 | 4 名男性，6 名女性 |
| 年龄 | 20–26 岁：1 人；30–39 岁：5 人；40–49 岁：4 人 |
| 临床经验 | 平均 11 年；最小值 1 年；最大值 24 年 |

### 样本

符合条件的参与者为受雇于检验医学诊所、具有专科医师资格或正在接受专科培训的医生。选择过程旨在确保性别和临床经验具有差异。研究者通过电子邮件邀请其认识的潜在候选人，邮件包含研究详情和同意书，并为同意参与者安排环节。同意书可提前签署，也可在每次环节开始时签署。每次环节持续 **1–2 小时**。共有 **10 名医生**参加。参与者特征总结于表 1。

### 用户测试与数据收集

LabVis 通过 **2022 年 1 月至 5 月**开展的一系列 **10 次用户测试**接受评价，每次测试后均进行一次个人访谈。测试旨在评价可用性，并探索临床医生如何与系统交互。

用户测试期间，参与者使用原型解释一份真实患者病例的检验结果。该患者由一名与研究团队无隶属关系的独立医生招募；这名医生识别出一例病史复杂、检验结果在评估临床进展中发挥关键作用的病例。患者提供知情同意，允许其数据用于评价。原型中呈现的病例包含 **450 余份临床记录**和 **2,000 余项单独检验结果**。

研究制定了测试流程方案，说明观察内容和应提出的问题。研究者鼓励参与者出声思考，并同时记录音频和屏幕活动。每次环节由一名研究者监督，在需要时提供帮助；另一名研究者使用观察指南观察并记录相关事件。研究特别关注参与者报告困难的事件。此时，研究者请参与者解释问题，并在相关情况下讨论可能原因和解决方案。所有观察均加时间戳并形成文档，包括问题描述、可能原因以及适用时的潜在解决方案。

**协议变化**：在前 **2 次**环节中，参与者被要求独立配置视图。初步反馈表明，在可用时间内这种方法具有挑战性，因此研究修改了协议，加入一系列预定义视图。在修改后的环节中，研究者引导参与者依次完成一系列由简单到复杂的预定义视图。这些视图旨在逐步介绍 LabVis 的功能。参与者仍可选择调整视图，但不再需要从头配置。

在最初较简单的视图中，参与者完成任务并回答问题，以熟悉 LabVis 的基本功能，例如：“放大图表的这一部分”“该图显示的最高钙值是多少？”以及“最近一次检验结果是什么时候记录的？”随着用户测试推进，视图变得更复杂，参与者被要求作出更广泛的临床评估，包括识别图中异常的可能医学解释，并形成对患者病史的总体印象，例如：“你是否注意到该图中有特别值得关注的结果？”“什么可能解释这种模式？”以及“你对该患者的总体印象如何？”完整用户测试指南见**补充文件 1**。

### 问卷

参与者在用户测试结束后立即完成 SUS 问卷 [23]。SUS 是广泛使用的标准化系统可用性评价工具，由 **10 个陈述**组成，采用从“非常不同意”到“非常同意”的**五点量表**评分。回答被转换为 **0–100 分**，分数越高表示可用性越好。**SUS 分数超过 81** 属于第 90 百分位并对应 **A 级**；低于 **68** 的分数通常被认为低于平均水平，表明系统可能需要改进。

### 访谈

完成问卷后，按照半结构化访谈指南进行焦点访谈 [24]。首先询问参与者对 LabVis 的总体看法。此后，如果参与者没有主动谈及，则引入三个主要主题：（1）数据由时间连接的体验；（2）使用标准化视图的体验；（3）LabVis 在参与者日常工作中的潜在用途。访谈录音并逐字转录。完整访谈指南见**补充文件 1**。

### 分析

观察资料采用 Rubin 和 Chisnell 框架 [25] 分析，该框架以 **1–4 分**对可用性问题评级。**4 分**表示问题使某功能实际上无法使用；**1 分**表示轻微的外观问题。问题先由研究者独立评级，然后共同复核。相似问题被归组，并纳入代表性实例，以确保有经验证据支撑。

访谈采用 Malterud 所述的系统文本浓缩法进行定性分析 [26]。该方法包括四个迭代执行的步骤：

1. **总览**：作者复核全部数据集并识别一组主题。
2. **编码**：共同确定关键主题后，制定纳入标准；随后重新查看数据集，将文本片段归入适当主题。
3. **浓缩**：将文本片段综合为代表已归组主题的构造性陈述。
4. **综合**：将这些陈述进一步提炼为描述，辅以说明性引语，并对照原始数据检查，以确保准确呈现。

在整个过程中，随着对数据集理解的深入，每一步都会多次重新审视，完善主题、编码规则和综合陈述。

〔PDF 第 6 页〕

## 结果

### 可用性

对观察到的可用性问题的分析显示，多数问题被评为中等或轻微，没有任何功能被认为完全不可用。最常见的问题涉及视图之间的导航，以及通过添加、移除或调整面板来配置视图。测试协议修改后，不再报告这些问题。其他反复出现的主题包括缺少界面元素，以及要求增强功能。尤其是，缺少自由文本搜索功能和需要更细粒度过滤这两点经常被提及。

SUS 结果表明可用性较高：全部 **10 次测试**的总体平均分为 **83**，中位数为 **85**，范围为 **55–100**，相当于 **A 级** [23]。值得注意的是，**前 2 次用户测试**的分数明显较低。调整用户测试协议后，**最后 8 次测试**显示出显著改善，平均分为 **90**，相当于 **A+ 级**。

> **译注（数据边界）**：本 PDF 未给出 10 名参与者逐人 SUS 分数、10 个量表条目的逐项结果或前 2 次测试的具体分数；此处仅译出原文明确报告的汇总统计，不据均值和范围反推缺失数值。

### 访谈分析

#### 时间线提供概览

观察显示，参与者在测试中使用时间线快速评估患者的临床状态。时间滑块中的密度图（图 2，TS）突出显示记录数量较多的时期。一些参与者指出，这使他们能够总体了解患者的病史，因为频繁的医疗接触往往表示疾病活动度较高。参与者还发现，观察随访时长以及接触频率随时间的变化很有帮助。检验图也提供了可比的洞见，突出显示检测频繁或检验结果显著波动的时期。

> “如果是一位慢性病患者，你可以在这里看到，这里非常暗［指向密度图上的暗色区域］，说明发生了很多事情。然后你可以在见到患者时说，现在情况好了，但两年前并非如此。你可以知道见面时应关注什么。”

有评论指出，孤立查看时间线的效用有限。几位参与者特别提到，密度图缺乏足够的粒度。参与者强调，他们需要访问单个事件才能作出有意义的评估。

> “我不知道它能有多大用处。它更应该让查找你正在寻找的确切信息变得更容易。”

系统可同时显示多条时间线。一些参与者认为这很有用。例如，对于检验结果，有时必须一起解释不同检测项目。参与者报告，当多条趋势线绘制在同一时间线上时，有助于识别协同变化。

> “可能还有其他检验参数会彼此相随，因此必须在情境中查看它们。例如甲状腺疾病，我们会观察一种激素如何控制另一种激素的数值。”

参与者明确表示，将检验图与文档时间线相结合是有益的。一些人解释说，解释检验图的常见策略是先单独分析图形；如果发现异常结果，就前往文档列表，搜索同一时期的文档，因为这些文档往往能提供解释。据报告，将文档时间线与检验图连接，可使定位此类文档更容易。

> “让笔记与时间线相关联非常方便。了解发生了什么以及各项工作是何时完成的很重要。要概览事件顺序，这非常整洁。它有助于在最短时间内获得总体认识。”

#### 寻找情境

参与者可点击文档时间线上的字形（图 1，DT.2）探索完整记录。点击后会触发弹窗。尽管这一功能总体受到赞赏，但几位参与者报告，弹窗缺少文档列表中已有的重要情境信息。

〔PDF 第 7 页〕

找到一份有意义的文档后，参与者常发现阅读同一时期的其他文档也有帮助。由于文档时间线筛除了许多记录，因此更难全面了解单个事件。在列表中查看文档能更清楚地了解事件如何展开。

> “是的，看到病历笔记与检验值之间的关系很有意思。但在真实的病历系统中，可能也会希望直接翻阅病历笔记。”

参与者可以放大文档时间线中的特定时间段，以查看该时期的所有文档。然而，这常使他们觉得正在失去对整体情境的把握。

> “放大以后没问题，你能看到天数，但随后需要大量横向滚动。从这个意义上说，浏览一个显示可点击文本段落的列表似乎更安全；这样不会遗漏任何内容。”

许多参与者表示偏好同时整合时间线面板和文档面板的视图（图 2）。同时显示时，参与者可拖动时间滑块手柄（图 2，TS.1），将文档列表导航到时间线上的关注区域。一些人评论说，这比使用弹窗更容易。

> “我不必考虑文档；［使用时间滑块导航时］它们就出现了。我不需要点击它们，点击次数更少。”

参与者指出，在正常浏览列表时，时间滑块还通过提供导航线索增加价值。对于记录较多的患者，为查找较早条目而过度滚动，常使参与者难以追踪自己的位置。通过在时间线面板和文档列表之间建立清晰联系，滑块帮助参与者始终意识到自己正在查看整体病史的哪一部分。

> “滑块的另一点是，你会感觉掌握了整份病历，这与列表不同。这是很大的差别。”

#### 视图的定制

参与者建议，视图可以更好地根据其具体需求调整。例如，当空间不足时，文档时间线会自动筛除被认为不重要的文档，而不是全部显示。一些参与者希望有更细粒度的优先排序和过滤，以便更大程度地控制显示哪些信息。

> “也许重要事件可以用某种方式标记出来，比如是否发生了紧急情况，或对后续治疗重要的事情。”

许多参与者建议，预先设计若干时间线和文档列表组合，以适应他们经常遇到的特定临床问题。参与者的建议存在显著差异。

> “例如，如果我是老年科医生，我可以设想将血压与药物结合，或将痴呆评估与药物结合。根据你感兴趣的内容，会寻找不同的东西。”

与此同时，一些参与者指出，可用的自定义视图过多可能带来问题，因为这可能使人们不确定参与同一患者照护的其他人员是否看到了相同信息。他们指出，让所有协作照护该患者的人看到记录中一致呈现的信息是有利的。一些人还认为，使用熟悉的视图时更容易吸收信息。

> “这既可能是好事，也可能是坏事。如果大家都以相同方式做事，协作会更容易，因为你们看到的是同样的内容。”

> “我有点反对设置太多选项。这与识别感有关；你需要一个自己习惯看到的熟悉画面。”

几位参与者建议提供一组通用视图作为起点，然后由参与者根据需要添加或移除信息进行定制。他们强调，最初应提供宽泛视图，让参与者逐步缩小关注范围，而不是从详细视图开始再扩展。大家普遍指出，这样的系统必须用户友好且易于配置。

> “我认为应该为每个人提供一个标准起点，然后你可以自行添加或移除内容。同时，默认视图应显示全部信息，而不是事先限制数据。”

〔PDF 第 8 页〕

## 讨论

本研究参与者报告，LabVis 使他们能够轻松从概览时间线导航到底层文档。参与者更愿意在文档列表中查看文档，因为这样可以在记录之间按时间顺序轻松导航。尽管参与者赞赏使用预先形成的视图，但对于在真实临床环境中应如何提供这些视图，意见相互冲突。

与其他研究一致，参与者重视检验图快速概览大量检验结果的能力 [8, 9]。同样与既往研究一致的是，他们指出，仅有这类概览通常不足以提供真正丰富的信息 [9]。为帮助参与者将图形发现与相关临床细节连接，LabVis 纳入了文档时间线；该时间线借鉴 Plaisant 等人 [22] 提出的 LifeLines 概念，能够呈现患者图表中的所有可用记录。

LabVis 使用包含数百条条目的真实患者记录进行评价。尽管受 LifeLines 启发的时间线已被广泛研究，但它们很少纳入文档，更少见尝试可视化真实数据量 [18, 27]。显著例外包括 Doccurate [28] 和 HARVEST [29]，二者旨在概览大量临床笔记并提供访问途径。与 LifeLines 类似，随着信息量增加，这两个系统都依赖抽象技术减少时间线过度拥挤。这虽保持了可读性，却掩盖细节并限制对底层数据的直接访问。两个系统均不支持从时间线直接进入原始记录，而需要经过中间层导航。LabVis 通过保留从时间线到源文档的直接链接解决这一限制：即使应用了抽象，也能在任何缩放层级单击访问细节。

缩小以显示数百条笔记时，只有关键记录保持完全可见且可交互，较不相关的记录则被抽象为灰色方框。尽管这种方法造成整体数据集视图的不平衡，参与者仍给予高度评价，表明他们主要需要文档时间线来定位和导航至笔记。这与 Sultanum 的建议一致，即设计概览显示时应优先整合自由文本笔记 [20]。广泛过滤还可能形成简化的叙事，使参与者更容易处理。相比之下，对 Doccurate 等原型的测试显示，当向用户提供全面的病史概览时，一些用户对自己的患者评估信心较低 [28]。这表明更多背景信息可能因引入更大复杂性而降低信心；反过来，有限信息也可能因过度简化情况而助长虚假信心。本研究没有评价参与者评估的质量，因此这一点仍不确定。

LabVis 使用固定排序系统确定文档时间线中突出显示的笔记，即方法部分所述优先考虑某些笔记类型。该方法受到 Hripcsak 等人的启发；他们报告，出院小结和操作记录等一些笔记类型往往比其他类型更具影响力 [30]。参与者认为这种排序合理，但指出其局限，表示需要更细粒度、能够考虑具体情境相关性的方法。然而，文档时间线不精确并未被报告为其主要限制。尽管参与者赞赏文档时间线，他们总体上更偏好将文档列表与时间滑块结合使用。有人指出，通过弹窗打开某份特定笔记时，同时查看此前或此后撰写的笔记通常也很有用。虽然弹窗允许参与者按顺序浏览记录，但参与者认为文档列表能提供更好的局部概览。对这种局部概览的强调与 Varpio 等人的发现一致：他们强调，患者数据的时间顺序组织和相互关联，对于构建连贯叙事和支持临床决策至关重要 [31]。临床笔记通常随患者故事展开而撰写，因此往往必须在其时间情境中查看，才能理解它们如何融入更广泛的叙事。参与者报告，在没有时间滑块的情况下使用文档列表时，向下滚动很远会失去方向感。因此，将文档列表与时间线面板结合，不仅有助于为图形提供情境，也有助于导航文档列表，表明二者存在协同关系。本研究结果提示，在时间中导航并保持定位的能力，被认为比精确选择单份笔记更有价值。

在最初的用户测试中，参与者被要求在极少指导下配置自己的视图。事实证明这令人不知所措。最初几名参与者花费大量时间试图理解如何使用原型，并报告可用性较低。作为回应，测试协议被修改为加入一系列预定义视图。这一变化明显缩短了任务完成时间，并提高了参与者感知的可用性。

大多数参与者通过一系列预定义视图接触 LabVis。尽管许多人表示希望进一步定制界面以适应个人需求，但对于应如何实现，意见不一。Jensen 等人指出，概览显示最适合信息需求稳定一致的临床任务 [32]。然而，对于复杂患者，很难预测临床医生需要哪些信息，因此难以设计有效的预定义显示。参与者也呼应这一担忧，质疑预先设计的、面向问题的视图能否在广泛适用性与可管理的复杂性之间取得平衡。与此同时，那些在没有预配置视图情况下使用 LabVis 的参与者报告，被迫自行配置时可用性很差。这凸显了一个核心挑战：如何最好地将 LabVis 式功能整合到真实世界系统中。Cohen 等人同样观察到，用户虽受益于控制感和透明度，但过多自由会降低可用性 [33]。在自动化与引导式交互之间取得平衡仍然是关键。近期原型探索利用机器学习动态生成定制的、面向问题的视图，并显示出性能改善和积极的用户反馈 [34, 35]。这类方法为将 LabVis 概念转化为实际应用提出了潜在路径。

### 局限性

尽管参与者报告了较高可用性，但他们是否真的因使用 LabVis 而获得更好的临床洞见仍不清楚，因为研究未测量这一点。此外，参与者主要通过预制视图接触界面，而这些视图突出展示了 LabVis 的功能。参与者来自同一家医院的一个诊所，这限制了研究结果的可推广性。其他医疗服务提供者使用检验结果的方式可能不同。所有参与者均查看相同患者记录，使用预定义视图的参与者遵循相同任务顺序。虽然同事之间可能存在一些非正式交流，但其影响可能很小，因为任务是探索性的，聚焦交互和可用性，而不是回忆或表现。

## 结论

LabVis 利用时间关系，使临床医生能够在检验图与临床笔记之间导航，更容易将检验图中的发现与其临床情境连接。提供快速概览的图形与同一时期的临床笔记直接相连，支持对异常或显著结果迅速建立情境。文档时间线可有效用于概览、快速导航和记录优先级排序，而更详细的文档列表提供局部的时间顺序概览，阐明单份文档的情境。尽管偏好有所不同，一些参与者偏好可定制视图，这凸显了在复杂临床环境中平衡标准化与适应性的挑战。未来需要进一步研究，评价在真实世界 EHR 系统中将检验数据与临床笔记按时间连接的效用。

〔PDF 第 9 页（讨论末段由第 8 页跨页续接；下列缩写、声明及参考文献首页均在本页）〕

## 缩写

| 缩写 | 英文全称 | 中文 |
|---|---|---|
| EHR | Electronic Health Record | 电子健康记录 |
| SUS | System Usability Scale | 系统可用性量表 |
| SOH | St. Olavs Hospital | 圣奥拉夫医院 |
| NSD | Norwegian Centre for Research Data | 挪威研究数据中心 |
| Sikt | Norwegian Agency for Shared Services in Education and Research | 挪威教育与研究共享服务局 |

## 补充信息

在线版本包含补充材料，见 [https://doi.org/10.1186/s12911-025-03173-7](https://doi.org/10.1186/s12911-025-03173-7)。

**补充材料 1**：原文页面仅提供“Supplementary Material 1”下载入口。根据正文说明，该材料包含完整用户测试指南和完整访谈指南；数据可得性声明还说明，实施用户测试和访谈所用指南已翻译成英文并作为补充材料提供。**该补充文件的正文不在所译的 10 页 PDF 内，因此本译文无法逐句翻译其具体任务、问题或访谈条目。**

## 致谢

作者感谢所有研究参与者。

## 作者贡献

- **T.T.**：参与概念化、调查、形式分析、软件开发、监督、可视化、原稿撰写以及稿件审阅与编辑。
- **A.B.**：参与概念化、调查、形式分析以及稿件审阅与编辑。
- **B.S.B.**：参与概念化、调查、形式分析以及稿件审阅与编辑。
- **A.S.**：参与概念化、形式分析、监督、原稿撰写以及稿件审阅与编辑。

所有作者均阅读并批准了最终稿件。

## 基金

开放获取资金由挪威科技大学（NTNU，含 St. Olavs Hospital–Trondheim University Hospital）提供。该项目得到中挪威教育、研究与创新联络委员会（The Liaison Committee for education, research, and innovation in Central Norway）支持，编号：**2015/1459**。

## 数据可得性

根据 **NSD 批准的项目方案**，软件、患者记录、音频文件以及用户测试和访谈的转录文本均不能共享。用于实施用户测试和访谈的指南已翻译成英文，并作为补充材料提供。

## 声明

### 伦理批准与参与同意

所有参与者均提供知情同意，所有程序均按照相关指南和法规实施，包括《赫尔辛基宣言》。研究方案经挪威研究数据中心（Norwegian Centre for Research Data，NSD）审查和批准；该机构现为 **Sikt——挪威教育与研究共享服务局**的一部分（参考编号：**NSD, 52772/3/HIT**）。

### 发表同意

不适用。

### 利益冲突

作者声明不存在利益冲突。

## 参考文献

> 以下按原编号保留英文。为便于阅读，仅合并 PDF 换行并清除抽取时产生的零宽字符；文献内容、年份、卷期页码及原文中的特殊著录（如第 29 条）不作研究性更正。

1. Varpio L, Rashotte J, Day K, King J, Kuziemsky C, Parush A. The EHR and Building the patient’s story: a qualitative investigation of how EHR use obstructs a vital clinical activity. Int J Med Inf. 2015;84:1019–28. https://doi.org/10.1016/j.ijmedinf.2015.09.004.
2. Koopman RJ, Steege LMB, Moore JL, Clarke MA, Canfield SM, Kim MS, et al. Physician information needs and electronic health records (EHRs): time to reengineer the clinic note. J Am Board Fam Med. 2015;28:316–23. https://doi.org/10.3122/jabfm.2015.03.140244.
3. Nijor S, Rallis G, Lad N, Gokcen E. Patient safety issues from information overload in electronic medical records. J Patient Saf. 2022;18:e999. https://doi.org/10.1097/PTS.0000000000001002.
4. Rostamzadeh N, Abdullah SS, Sedig K. Visual analytics for electronic health records: a review. Informatics. 2021;8:12. https://doi.org/10.3390/informatics8010012.
5. Carayon P, Hoonakker P. Human factors and usability for health information technology: old and new challenges. Yearb Med Inf. 2019;28:71–7. https://doi.org/10.1055/s-0039-1677907.
6. Cadamuro J, Hillarp A, Unger A, von Meyer A, Bauçà JM, Plekhanova O, et al. Presentation and formatting of laboratory results: a narrative review on behalf of the European federation of clinical chemistry and laboratory medicine (EFLM) working group postanalytical phase (WG-POST). Crit Rev Clin Lab Sci. 2021;58:329–53. https://doi.org/10.1080/10408363.2020.1867051.
7. Sittig DF, Murphy DR, Smith MW, Russo E, Wright A, Singh H. Graphical display of diagnostic test results in electronic health records: a comparison of 8 systems. J Am Med Inf Assoc. 2015;22:900–4. https://doi.org/10.1093/jamia/ocv013.
8. Bauer DT, Guerlain S, Brown PJ. The design and evaluation of a graphical display for laboratory data. J Am Med Inf Assoc JAMIA. 2010;17:416–24. https://doi.org/10.1136/jamia.2009.000505.
9. Torsvik T, Lillebo B, Mikkelsen G. Presentation of clinical laboratory results: an experimental comparison of four visualization techniques. J Am Med Inf Assoc JAMIA. 2013;20:325–31. https://doi.org/10.1136/amiajnl-2012-001147.
10. Torsvik T, Lillebo B, Hertzum M. How do experienced physicians access and evaluate laboratory test results for the chronic patient? A qualitative analysis. Appl Clin Inf. 2018;09:403–10. https://doi.org/10.1055/s-0038-1653967.
11. Ledieu T, Bouzillé G, Thiessard F, Berquet K, Van Hille P, Renault E, et al. Timeline representation of clinical data: usability and added value for pharmacovigilance. BMC Med Inf Decis Mak. 2018;18:86. https://doi.org/10.1186/s12911-018-0667-x.
12. Zhang Y, Chanana K, Dunne C, IDMVis. Temporal event sequence visualization for type 1 diabetes treatment decision support. IEEE Trans Vis Comput Graph. 2019;25:512–22. https://doi.org/10.1109/TVCG.2018.2865076.
13. Bui AAT, Aberle DR, Kangarloo H. TimeLine: visualizing integrated patient records. IEEE Trans Inf Technol Biomed. 2007;11:462–73. https://doi.org/10.1109/TITB.2006.884365.
14. West VL, Borland D, Hammond WE. Innovative information visualization of electronic health record data: a systematic review. J Am Med Inf Assoc. 2015;22:330–9. https://doi.org/10.1136/amiajnl-2014-002955.
15. Berends L. Embracing the visual: using timelines with In-Depth interviews on substance use and treatment. Qual Rep. 2011;16:1–9.
16. Brown PJ, Marquard JL, Amster B, Romoser M, Friderici J, Goff S, et al. What do physicians read (and Ignore) in electronic progress notes? Appl Clin Inf. 2014;5:430–44. https://doi.org/10.4338/ACI-2014-01-RA-0003.
17. Rosenbloom ST, Denny JC, Xu H, Lorenzi N, Stead WW, Johnson KB. Data from clinical notes: a perspective on the tension between structure and flexible Documentation. J Am Med Inf Assoc JAMIA. 2011;18:181–6. https://doi.org/10.1136/jamia.2010.007237.
18. Ramalho B, Gama S, Nunes F. Patient dashboards of electronic health record data to support clinical care: a systematic review. In: 2023 IEEE 11th International Conference on Healthcare Informatics (ICHI). 2023;407–19. https://doi.org/10.1109/ICHI57859.2023.00060.
19. Wang Q, Laramee Rs. EHR STAR: the State-Of-the-Art in interactive EHR visualization. Comput Graph Forum. 2022;41:69–105. https://doi.org/10.1111/cgf.14424.
20. Sultanum N, Brudno M, Wigdor D, et al. More Text Please! understanding and supporting the use of visualization for clinical text overview. Comput Syst. 2018;1–13. https://doi.org/10.1145/3173574.3173996. Proc 2018 CHI Conf Hum Factors.
21. Sultanum N, Naeem F, Brudno M, Chevalier F, ChartWalk. Navigating large collections of text notes in electronic health records for clinical chart review. IEEE Trans Vis Comput Graph. 2023;29:1244–54. https://doi.org/10.1109/TVCG.2022.3209444.
22. Plaisant C, Mushlin R, Snyder A, Li J, Heller D, Shneiderman B. LifeLines: using visualization to enhance navigation and analysis of patient records. Proc AMIA Symp. 1998;76–80.
23. Lewis JR. The system usability scale: past, present, and future. Int J Human–Computer Interact. 2018;34:577–90. https://doi.org/10.1080/10447318.2018.1455307.
24. Merton RK, Kendall PL. The focused interview. Am J Sociol. 1946;51:541–57. https://doi.org/10.1086/219886.
25. Rubin J, Chisnell D. Handbook of usability testing: how to plan, design, and conduct effective tests. Wiley; 2008.
26. Malterud K. Systematic text condensation: A strategy for qualitative analysis. Scand J Public Health. 2012;40:795–805. https://doi.org/10.1177/1403494812465030.
27. Fan H, Hardi A, Yen P-Y. Supporting clinical reasoning through visual summarization and presentation of patient data: a systematic review. J Am Med Inf Assoc. 2025;ocaf103. https://doi.org/10.1093/jamia/ocaf103.
28. Sultanum N, Singh D, Brudno M, Chevalier F, Doccurate. A curation-based approach for clinical text visualization. IEEE Trans Vis Comput Graph. 2019;25:142–51. https://doi.org/10.1109/TVCG.2018.2864905.
29. Hirsch JS, Tanenbaum JS, Gorman SL, Liu C, Schmitz E, Hashorva D et al. HARVEST, a longitudinal patient record summarizer. J Am Med Inf Assoc. 2014;:amiajnl-2014.
30. Hripcsak G, Albers DJ, Perotte A. Exploiting time in electronic health record correlations. J Am Med Inf Assoc. 2011;18(Supplement 1):i109–15. https://doi.org/10.1136/amiajnl-2011-000463.
31. Varpio L, Day K, Elliot-Miller P, King JW, Kuziemsky C, Parush A, et al. The impact of adopting ehrs: how losing connectivity affects clinical reasoning. Med Educ. 2015;49:476–86. https://doi.org/10.1111/medu.12665.
32. Jensen LG, Bossen C. Factors affecting physicians’ use of a dedicated overview interface in an electronic health record: the importance of standard information and standard Documentation. Int J Med Inf. 2016;87:44–53. https://doi.org/10.1016/j.ijmedinf.2015.12.009.
33. Beal Cohen A, Alexeeva A, Alcock M, Surdeanu K. M. The Grid: A semi-automated tool to support expert-driven modeling. In: Peled-Cohen L, Calderon N, Lissak S, Reichart R, ed. Proceedings of the 1st Workshop on NLP for Science (NLP4Science). Miami, FL, USA: Association for Computational Linguistics; 2024;219–29. https://doi.org/10.18653/v1/2024.nlp4science-1.19.
34. Liang JJ, Tsou C-H, Dandala B, Poddar A, Joopudi V, Mahajan D et al. Reducing physicians’ cognitive load during chart review: a problem-oriented summary of the patient electronic record. AMIA Annu Symp Proc. 2022;2021:763–72.
35. Dymek C, Kim B, Melton GB, Payne TH, Singh H, Hsiao C-J. Building the evidence-base to reduce electronic health record–related clinician burden. J Am Med Inf Assoc. 2021;28:1057–61. https://doi.org/10.1093/jamia/ocaa238.

〔PDF 第 10 页为参考文献续页及出版者声明。〕

## 出版者声明

Springer Nature 对已出版地图中的管辖权主张和机构隶属关系保持中立。
