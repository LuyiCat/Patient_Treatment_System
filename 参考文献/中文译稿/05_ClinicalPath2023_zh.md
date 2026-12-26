# ClinicalPath：一种用于改善临床决策中电子健康记录评估的可视化工具

**ClinicalPath: a Visualization tool to Improve the Evaluation of Electronic Health Records in Clinical Decision-Making**

Claudio D. G. Linhares、Daniel M. Lima、Jean R. Ponciano、Mauro M. Olivatto、Marco A. Gutierrez、Jorge Poco、Caetano Traina Jr.、Agma J. M. Traina

> **版本与页码说明**：本译文所译对象是 **arXiv:2205.13570v1 [cs.HC]，2022 年 5 月 26 日公开的 arXiv 稿，共 14 页**，不是 IEEE 排版版本。正式发表信息为 *IEEE Transactions on Visualization and Computer Graphics*, 2023, 29(10): 4031–4046。下文页码均指所译 PDF 的顺序页码（PDF 第 1–14 页），不是正式版页码 4031–4046。
>
> **翻译原则**：这是机器辅助翻译，仅供阅读研究使用，**一切以英文原文为准**。保留原文的 S1–S6、T1–T6、AQ1–AQ5、LQ1–LQ4 编号，以及数字、日期、阈值、百分比、样本量和评价分母。原文中以逗号作为小数分隔符的统计数字（如 `83,3`、`90,4`）按原样保留。明显的原文排版或前后不一致之处以“译注”标出，不擅自改算或替作者修正。
>
> **图内文字说明**：图 1–8 的图注均已翻译。图 3–7 是系统界面或图表截图，其中密集的逐日日期、检验项目缩写、患者编号、坐标刻度和逐点数值，无法仅凭文本层全部可靠恢复；下文只转写能够可靠识别且与正文理解直接相关的图例、标签和数值，**不逐项臆造截图中的全部文字**。图 8 未在每个条形上印出具体百分比，因此不补造各题数值；如需精确图形值，应回看 PDF 原图。凡无法可靠辨认的图内细节，均应以原 PDF 图像为准。

**作者单位（原文脚注）**

- 通讯作者：C. Linhares。
- C. Linhares、D. Lima、C. Traina Jr.、A. Traina：巴西圣保罗大学圣卡洛斯数学与计算机科学研究所。电子邮件：`{claudiodgl, danielm}@usp.br`，`{caetano, agma}@icmc.usp.br`。
- D. Lima、M. Gutierrez：巴西圣保罗大学医学院临床医院心脏研究所生物医学信息学实验室（Laboratorio de Informatica Biomedica, Instituto do Coracao, Hospital das Clinicas HCFMUSP, Faculdade de Medicina, Universidade de Sao Paulo, Sao Paulo, SP, Brazil）。电子邮件：`{daniel.lima, marco.gutierrez}@incor.usp.br`。
- J. Ponciano、J. Poco：巴西里约热内卢 Getulio Vargas 基金会应用数学学院。电子邮件：`{jean.ponciano, jorge.poco}@fgv.br`。
- M. Olivatto：巴西 Chapecó，南边境联邦大学医学研究生课程。电子邮件：`mauro_olivatto@hotmail.com`。

〔PDF 第 1 页〕

## 摘要

医生的工作日程非常紧张，需要决策支持工具帮助他们及时、可靠地改进并完成工作。翻阅一叠叠检验结果单，或使用几乎没有可视化支持的系统作出诊断，是令人望而生畏的任务；但这仍然是医生日常工作的常见方式，在发展中国家尤其如此。电子健康记录（Electronic Health Records, EHR）系统旨在保存患者病史并减少分析患者数据所需的时间。然而，仍需要更好的决策支持工具。本文提出 ClinicalPath，这是一种可视化工具，使用户能够通过一系列检验和数据追踪患者的临床路径，从而辅助治疗和诊断。我们的工作聚焦于患者数据分析，以纵向方式呈现检验结果和临床病史。可视化设计和系统功能均与医学领域专家密切合作开发，以确保技术方案真正契合专业人员的实际需求。我们通过案例研究和用户评估，基于医生日常活动中的任务验证了所提出的可视化。结果表明，所提出的系统改善了医生在决策任务中的体验，使他们能够更有信心地作决策并更好地利用时间，从而把时间用于患者所需的其他照护。

**关键词**：信息可视化；交互可视化；人机交互；电子健康记录。

## 1 引言

在医疗中心和医院工作的卫生专业人员，其日常活动充满挑战。医生经常要对患者病情作出精细且影响重大的决定，而且必须迅速、准确。合适的工具可以节省专业人员的时间、改进诊断流程并提高患者生活质量。对于长期疾病或危重患者，检查和比较大量数据可能令人迷失方向、疲惫，并产生误导性印象。COVID-19 大流行加剧了所有这些问题：卫生专家需要长时间轮班并额外投入时间，导致用于解释患者检验病史的时间更少。提供良好的医疗服务是巴西等发展中国家以及其他国家面临的重大挑战之一 [37]。尽管最近的研究表明 EHR 已在这些国家使用，但主要集中在首都和较发达地区 [5]。

EHR 系统的提出是为了存储患者临床病史、支持临床决策并加快患者分析。这些系统可以增强医生对患者数据的感知并提高诊断准确性 [29]。EHR 可以支持解释、预测和监测任务 [30]，并经常采用信息可视化技术。根据预期分析目标，许多系统聚焦于来自一名或多名患者的信息 [30]。尽管如此，仍需要具有更好视觉表示和可扩展性、并符合医生需求的工具，以支持识别诊断假设、治疗方案，或将患者检验结果演变纳入考虑的任务。

本文提出 ClinicalPath 系统，这是一个交互式、免费提供的¹可视化工具，用于协助医生日常工作。该系统纳入患者信息演变的纵向地图，并使用符号和其他视觉隐喻呈现患者检验结果与临床病史。ClinicalPath 的初步构想曾在 Interoperable Covid Visualizer（I-CovidVis）工具 [21] 中提出，作为最初基线。为测试系统，我们从 FAPESP COVID-19 Data Sharing/BR 数据库 [14, 24] 中选取病例；该数据库包含巴西五家医疗机构的数据，其中有超过 3,000 万条来自 COVID-19 患者或疑似患者的实验室检验结果。

本文主要贡献概括如下：

- 一种有效的 EHR 可视化技术，使用户能够追踪患者的临床路径，并在用户指定的时间范围内快速分析检验结果。
- ClinicalPath：一个交互式、免费提供的软件，实现所提出的可视化及多种交互工具。该系统与医生密切合作开发，其中包括临床医学方向的领域专家。
- 通过案例研究和用户评估，对系统的功效（efficacy）、有效性（effectiveness）、直观性和可用性进行稳健分析。

¹ `github.com/claudiodgl/ClinicalPath`

## 2 相关工作与概念

EHR 系统可用于分析从患者病史到治疗效果的各种信息，从而极大地有益于临床决策 [30]。信息可视化技术可以改进 EHR，例如采用合适的布局、视觉编码和交互工具。近期综述发现，EHR 主要聚焦两类系统：面向人群的系统和单患者系统 [30]。EHR 包含三项主要任务：**数据解释**，即检测患者记录中的模式；**预测**，即估计患者结局或未来疾病的几率；**监测**，即研究所聚合事件的序列 [30]。鉴于 ClinicalPath 的使用场景，本节其余部分讨论那些布局部分或全部用于分析检验结果或临床病史的单患者和人群级可视化系统。

〔PDF 第 2 页〕

面向人群的工具聚焦于同时可视化的患者记录的一般行为。该类别中最受欢迎的两种工具是 LifeLines2 [41] 和 VISITORS [19]：前者侧重随时间汇总患者记录，并检测/比较群体中的模式；后者聚合多名患者的原始数据并随时间展示，用于临床数据的探索性任务。两种系统都适用于解释和监测任务 [30]。也有一些系统具有其他目标，例如评估对治疗计划的依从性 [17]，或评估患者队列 [1]，即患有共同疾病、接受共同治疗或具有共同合并症的人群组。

尽管面向人群的工具目前最受欢迎 [30]，但它们通常聚焦一般任务，例如基于一组患者获得洞见，以发现检验结果的相似性或趋势。因此，面向人群的 EHR 工具并不用于个体诊断假设或患者临床分析。

另一方面，单患者工具聚焦于可视化某一患者记录的局部行为，例如比较检验结果并理解其随时间的变化。流行工具包括 MIVA [13]、HARVEST [18] 和 Dabek 等人的系统 [12]。MIVA 显示来自床旁生物特征设备和重症监护病房（ICU）医疗护理的数据。该可视化将生物特征信息显示为行、时间戳显示为列，使用点图显示检验值并追踪随时间的变化。尽管 MIVA 的关注点与我们相似，但其可视化对每项检验使用一个散点图，需要大量屏幕空间，因而妨碍视觉可扩展性。该方案在我们的场景中不可行，因为若要呈现等量信息，需要许多用户交互步骤（例如调整筛选器）。HARVEST 侧重使用文本可视化、词云和时间线表示来汇总患者数据，协助医生进行交互式搜索，以改善患者照护 [18]。尽管一些视觉编码旨在帮助领域专家，但它们依赖文本信息；专家必须阅读可能冗长的文字描述，而不是查看检验结果的视觉表示，因此需要更多时间执行所需临床任务。最后，Dabek 等人 [12] 提出了一个聚焦汇总和简化的系统，为诊断、药物和患者病史提供多种视觉编码。然而，该系统仍缺乏领域专家评估，以证明其有用性和可用性。

还有其他聚焦单患者分析的系统，如 CareVis [2]、Steinhauer 等人的系统 [34]、VisuExplore [28] 和 Midgaard [4]。CareVis 对每项随时间变化的检验使用散点图，造成屏幕空间闲置。VisuExplore 通过面向单患者和多患者的交互可视化技术聚焦慢性病；系统针对不同数据类型和任务设有多个视图，检验结果使用折线图，其他视图使用条形图、字形和时间线。Midgaard 依靠交互可视化，尤其是时间线导航，创建时间扭曲，以改进对图表和折线图的探索。Steinhauer 等人的系统展示计算机断层扫描和磁共振成像等图像数据，使用信息架构组织相关临床信息，聚焦皮肤科医生和肿瘤科医生这一医学专业方向。可视化分为两个主要部分：(i) 治疗数据；(ii) 检验结果。治疗数据由表示临床阶段的不同符号组成，检验则由折线图表示，同样存在前述可扩展性问题。

另一个单患者系统是 MTSA [25]，它使用动画径向平行坐标可视化多变量数据，例如实验室和生理数据。MTSA 的方法不同于其他系统，因为它依赖动画而不是基于时间线的可视化。动画可能损害用户对心理地图的保持。此外，由于视觉杂乱，这种径向方法限制了屏幕上可显示的检验数量，并使同时比较和检查多个结果更加困难。最后，还有提供临床事件时间线可视化的单患者商业系统，例如 ICUdata [35]；它们同样聚焦用折线图表示检验结果，存在前述问题。

我们的重点是分析由多条记录组成的检验结果和临床病史，以建立诊断假设。现有系统满足了医护人员的部分需求 [16, 20, 23, 43]，而我们的系统为其他与数据分析相关的特征提供可视化，以满足领域专家提出的需求（详见第 3 节）。我们还遵循多项适用于 EHR 的设计指南，例如 [13] 中所述：“保持显示简单、无杂乱”“提供定位线索”“加入适当图形以支持和阐明数据”“提供与参考值和正常限值的比较”等。我们保留时间线方式，因为它几乎是所有 EHR 提供的主要布局，专业人员已经习惯。因此，从 ClinicalPath 最初的交互版本 [21] 起就使用时间线，并通过多项改进加以扩展。

表 1 根据与本工作目标相关的一些成熟方面 [29, 30]，比较了 ClinicalPath 与多个 EHR 系统。受 [33] 启发，我们依据相应论文的描述、软件图像、案例研究、综合综述（如 [29, 30]）以及可获得的外部视频进行比较。

前三个方面是选择（1）、分组（2）和筛选（3）。为便于比较，这些方面与检验和时间间隔相关。我们还考虑检验结果分类（4）、临床病史与结局（5），以及系统是否经过领域专家评估（6）。最后考虑与视觉可扩展性（7）相关的方面，即系统在不需要大量屏幕空间的情况下容纳大量信息的能力。根据所提出的方面，VISITORS 和 LifeLines2 是与我们最相似的系统；但它们是面向人群的工具，因此不满足 ClinicalPath 的目标。

**表 1.** 按七个不同方面比较 EHR 系统：(1) 选择；(2) 分组；(3) 筛选；(4) 检验结果分类；(5) 临床病史与结局；(6) 用户评估；(7) 检验随时间的可扩展性。原文以 X 标记；下表转为 ✓，空白表示原文未作标记。

| 系统 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| VISITORS [19] | ✓ | ✓ | ✓ | ✓ |  | ✓ |  |
| LifeLines2 [41] | ✓ | ✓ | ✓ | ✓ |  | ✓ |  |
| MIVA [13] | ✓ |  | ✓ |  |  | ✓ |  |
| Dabek 等 [12] | ✓ |  | ✓ | ✓ |  |  | ✓ |
| HARVEST [18] |  | ✓ | ✓ |  | ✓ | ✓ |  |
| CareVis [2] | ✓ | ✓ |  |  |  | ✓ |  |
| VisuExplore [28] | ✓ | ✓ | ✓ |  |  | ✓ |  |
| Midgaard [4] | ✓ |  | ✓ |  |  |  | ✓ |
| Steinhauer 等 [34] | ✓ |  |  | ✓ | ✓ | ✓ |  |
| MTSA [25] | ✓ |  | ✓ | ✓ |  | ✓ |  |
| **ClinicalPath（本文）** | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

## 3 需求与任务

我们的系统根据领域专家提出的需求设计，以满足其需要和建议。需求的识别与形成基于本文作者每周会议中的讨论；作者们分别是视觉分析、生物医学信息学和医学领域的专家。我们围绕用户潜在兴趣提出需求（由生物医学信息学和医学专家主导），随后设计视觉分析任务（由视觉分析专家主导）。最后，我们说明一次医疗就诊的临床工作流程，展示医生使用 ClinicalPath 系统的决策过程。

### 3.1 系统需求

我们识别并强调领域专家的关键需要，以列举系统的主要需求，并将其组织为医生希望了解的六项陈述：

- **S1.** 检验结果如何随时间变化。
- **S2.** 在特定某一天或某一时间段进行了哪些检验。
- **S3.** 比较同一患者随时间的检验结果（患者病史）。
- **S4.** 患者当前或曾经位于医疗机构的哪些科室。
- **S5.** 患者事件病史中是否有可用部分，以及哪一部分可用。

〔PDF 第 3 页〕

- **S6.** 按目标专科分析检验结果，例如内分泌、心脏、肾脏相关专科。

### 3.2 设计任务

我们设计以下可视化任务，以满足所提出的需求，为目标用户提供有意义且有价值的工具。我们根据抽象可视化任务类型学 [8] 对任务分类。该分类包括高层目标（为什么），如发现、搜索和比较；低层目标（如何），如筛选、排列、导航；以及用户特定任务（是什么），如输入和输出。

- **T1——展示并分类检验结果（如何）**：可视化应按时间顺序安排检验结果的出现方式，还应突出它们与相应参考值的接近或远离程度（S1、S3）。
- **T2——按日期选择检验和结果（如何）**：可视化应支持在布局中导航，允许选择单日或一个时间间隔内的不同检验及其结果（S2）。
- **T3——仅筛选有检验进行的日期（如何）**：可视化应支持按日期筛选，以便于随时间选择（S2）和比较（S3）检验结果。
- **T4——随时间比较一组检验结果（为什么）**：可视化应允许快速、直观地比较不同日期中不同但相关的检验结果（S3）。
- **T5——映射临床病史和结局（是什么）**：可视化应允许理解患者事件，包括与患者照护相关的事件以及适用时的相应结局（S4、S5）。
- **T6——对检验分组和排序（如何）**：可视化应识别不同检验组并定义其排序方式，使结果易于比较（S3），并指导针对不同专科的分析（S6）。

### 3.3 临床工作流程

基于先前研究 [38]，我们在图 1 中说明了常规临床工作流程，以展示医生在一次就诊中的步骤。第一步，医生收集关键患者数据，如年龄、性别、职业、患者地址和体重，并理解就诊目的。随后，医生检查患者既往病历，以核对所描述的病症；这些病历可直接在 ClinicalPath 系统中查阅。然后，医生进行体格检查并查看患者病史，例如疾病家族史（如遗传病）、持续用药、既往手术史、住院史、过敏史等。在决策阶段，医生可以形成假设，进而准备即时照护计划以缓解紧迫问题，并随后进行额外检验以确认或排除该假设。此外，如果医生已有足够信息，可以给出诊断并开始治疗患者问题的疗法。患者未来复诊时，医生可以再次执行该临床工作流程，以验证治疗是否成功。请注意，在准备个体化照护计划这一步，ClinicalPath 还发挥关键作用：帮助医生分析检验结果，以给出适当的药物剂量或推荐操作。

**图 1.** 医生在常规医疗就诊中的临床工作流程概述，以及 ClinicalPath 系统在帮助医生决策过程中的重要性。图中可辨识的流程节点包括：确定就诊目的；分析病历；患者病史与体格检查；进行额外检验；形成假设；诊断；医生决策；准备个体化照护计划。两处 `ClinicalPath` 标记分别对应病历分析和决策/照护计划环节。图中箭头及分区的精确视觉走向以原图为准。

## 4 数据集

FAPESP COVID-19 Data Sharing/BR 数据库 [14] 包含与 COVID-19 相关的匿名患者信息，例如临床检验、结局和人口统计信息（年龄、性别、出生地）[24]。数据库经常随巴西新机构和新数据更新。以下讨论基于 2021 年 1 月可获得的数据，其中包含五家机构的数据：Albert Einstein Hospital、Fleury laboratories、Sírio-Libanês Hospital、Beneficência Portuguesa/SP Hospital 和 Hospital das Clinicas；下文分别称为 HF1、HF2、HF3、HF4、HF5。每条实验室结果包含检验标识、分析物（即被测量的材料或化学成分）、获得值与参考值以及计量单位。为简单起见，本文将检验和分析物都称为“检验”。两家机构（HF3 和 HF4）还提供患者结局。表 2 显示五家机构各类实体的基数。

**表 2.** 患者、检验/测量结果和结局的数量，以及五家机构的总量。HF1、HF2 和 HF5 不提供患者结局。`K` 按原文表示千。

| 实体 | HF1 | HF2 | HF3 | HF4 | HF5 | 总计 |
|---|---:|---:|---:|---:|---:|---:|
| 患者（patients） | 79K | 470K | 4K | 39K | 3K | 595K |
| 结果（results） | 3,415K | 19,274K | 631K | 6,329K | 2,498K | 32,147K |
| 结局（outcomes） | — | — | 16K | 217K | — | 233K |
| 检验类型（test types） | 63 | 830 | 537 | 716 | 435 | 2,581 |
| 分析物类型（analytes types） | 126 | 1K | 731 | 1K | 896 | 3,753 |

先前使用该数据集的研究强调了数据问题，并证明数据清洗和规范化步骤对于真实世界分析的重要性 [31]。不同目标引导了考虑该数据集的研究。其中一项研究聚焦发现患者性别、年龄与 COVID-19 免疫反应之间的关系，发现确诊 COVID 的重症患者炎症标志物水平极高，并随性别和年龄而变化 [39]。另一项研究分析了该数据集的检验与另一个胸部 X 光图像数据集之间的相似性和相关性 [9]；他们发现，男性患者的肺炎与 COVID 阳性检验之间存在强相关性。尽管现有研究也聚焦 EHR 系统，但它们集中于涉及检验和患者的全局、一般性发现，而不是针对每位患者诊断假设的局部分析。

## 5 数据预处理

**数据清洗与规范化。** 每家医疗机构使用不同类型的检验、分析物（通常具有不同词汇和拼写）以及计量单位（大多遵循国际单位制，但尺度不同）。原始数据包含噪声、字符拼写错误、多余标点和缺失数据。为进行分析并在各机构之间建立等价关系，使数据可互操作，我们必须规范化和清洗全部原始数据，包括检验和分析物名称、调整尺度并统一表示（如 [21] 所述）。此外，我们选择丢弃含噪声和缺失数据的检验，例如无法理解的检验名称、不完整的值（检验结果、日期、尺度）等。

清洗和规范化后，检验类型从 **2,581 种减少到 73 个唯一值**。尽管检验类型数量大幅减少，但此处的规范化减少了变量数量，却不一定丢弃数据。例如，由于该数据集来自五家不同机构，同一检验存在许多不同拼写变体，若干 COVID 检验就是这种情况。此外，我们丢弃了非常罕见的检验，因为没有足够数据来估计异常范围分布；这是本工作的目标之一，下文将详细说明。原始数据中超过 **3,200 万条检验结果**减少到 **1,000 万条**。由于我们聚焦分析来自不同机构的单患者，这些清洗和规范化步骤是机构间可互操作数据共享的核心，但对我们的分析影响很小或没有影响，第 9 节将讨论这一点。检验、分析物和其他描述的列表见补充材料。

**检验结果分类。** 根据专家需求，我们以参考值为基线，将检验结果离散化为五类，具体如下。当结果位于该检验类型的最小参考值（`refmin`）和最大参考值（`refmax`）之间时，设为**正常**。否则，结果设为**低**或**高**，并再次细分为低/很低或高/很高。例如，在图 2 中，超过 `refmax` 的平均红细胞体积（Mean Corpuscular Volume, MCV）结果，根据高于参考值的数值集合的中位数被设为“高”或“很高”；该中位数经计算为 **98.8**。参考值根据患者风险组按个体变化。我们使用的数据预处理步骤最初在 [21] 中以 Python 3.8 实现，并免费提供²。

² `bitbucket.org/gbdi/CovDaSh`

〔PDF 第 4 页〕

**图 2.** 使用参考值以及低/高子集的中位数计算五类结果的示例。图中可可靠辨识：横轴为平均红细胞体积 MCV（fL），刻度约为 70、80、90、100、110；蓝色阶梯线表示频数分布，黑色和红色竖线标示参考/中位数边界。正文只明确给出高值侧中位数 **98.8**；`refmin`、`refmax` 及低值侧中位数的具体数值未在正文中逐项给出，无法从文本层可靠确认，故不臆造。

## 6 ClinicalPath

为评估患者状况，我们提出 ClinicalPath 系统，其中包含多项功能，以改进医生的 EHR 分析任务。

**视觉设计。** 图 3 展示 ClinicalPath 的主要特征。系统基于时间线表示，将大量患者信息纳入简单、直观且紧凑的可视化中（T1）。我们利用类似表示中使用的多项原则，如排序、时间组织和与布局交互，并使其适应我们的场景。ClinicalPath 按患者分别可视化，遵循单患者工具的结构。

我们工具的目标受众是医生，他们在日常工作中经常处理诊断假设。诊断假设的例子包括分析所请求的实验室检验，并假设哪种疾病导致患者症状。图 3(A) 展示按预定义垂直顺序排列的检验组（T6；有关分组详见补充材料）。顺序由一位领域专家手工定义，覆盖数据集中的全部检验。最前面的类别是全科医生和从业者最常见的检验（例如血常规），随后是更具体的检验（肾功能、心脏等）。每组内部的顺序也可能具有临床意义，把经常一起分析的检验安排得更近。不过，该顺序可能随情境改变：例如，对于一家高度专业化于心脏病的医院，另一种顺序可能更合适。

图 3(B) 根据临床路径突出时间域中的临床病史（T5）。每个患者检验的时间戳显示在一个矩形中，其颜色与患者在医院的结局相关。它表示患者是住院（红色）、前往外部服务（绿色）、门诊照护（蓝色）、出院（黄色）还是死亡（橙色）。这有助于理解例如患者此前在医院内的位置或可能结局，这些信息对指导诊断很有价值。用户也可以自定义这些预选颜色。

图 3(C) 根据不同时间戳，以不同颜色和形状呈现检验结果（T1、T4）。为可视化检验结果，我们决定使用冗余编码，即通过颜色和形状两个视觉通道表示同一信息，以避免色盲问题并强化信息 [42]。第 5 节所述的检验结果分类通过五个符号在视觉上识别：很低、低、正常、高、很高。很低/低以及高/很高所用颜色选自基于温度的可视化中常用的颜色；系统也允许用户根据偏好自定义颜色。我们决定以这种符号技术作为主要可视化，因为需要减少屏幕空间而无需过多交互，以便在时间轴上容纳更多信息（例如检验结果的文本和数值）。尽管该技术可能减少垂直屏幕空间，却可能需要更多水平空间，因此我们还决定把通过交互访问的折线图作为补充功能。结合图 7 可可靠辨认：低/很低使用向下方向标记，高/很高使用向上方向标记，很高/很低采用双重标记，正常为绿色菱形；精确形状与配色仍以原图和系统图例为准。

图 3(D) 展示一个折线图，红线表示特定检验结果随时间的变化（T1、T4）。深蓝色线表示低、高参考值，浅蓝色线表示很低、很高值，有助于理解检验结果，突出结果是高于还是低于所定义阈值。我们还显示橙色竖线，指示检验结果变化较大的时间戳；该功能将在分析图 3(F) 时说明。这种可视化对于在小屏幕空间内表示结果的完整变化非常有用，可选择具有有趣变化的感兴趣区域（时间戳）。双击图 3(A) 中的检验名称即可访问该折线图。每个折线图在不同窗口打开，并可手动定位，以便轻松比较不同检验。或者，用户可以选择多个检验并在单个窗口中打开，如图 3(E) 所示。在这种情况下，隐藏表示参考值的线和高变化时间戳，以减少杂乱。不同检验沿其折线关联不同颜色和符号。

图 3(F) 展示一种自动突出检验结果随时间相关变化的视觉方法：对图 3(C) 中定义的符号施加强橙色边框。通过这种方式，我们在布局中加入“提示”，引导用户关注检验结果的有意义变化，即使这种变化并不意味着结果类别发生改变。例如，在图 3(D) 橙色竖线的例子中，检验结果自上一个时间戳起大幅上升，但仍处于正常值范围。在此类情况下，提醒医生可能很重要，以指示强烈变化并防止该值进一步升高。该变化使用公式 1 所示的变化率（或百分比变化，RC）计算，其中 `Vlt` 是较晚时间的值，`Vet` 是较早时间的值。当两个时间点有两个值（`Vet` 和 `Vlt`）时（例如不同时间戳的检验结果），可以计算两个时间之间值变化了多少。为决定某时间戳的检验结果是否相关，我们凭经验定义阈值：若变化率绝对值 `|RC|` **高于 100**（原文括号解释为相对于上一个结果增加或减少**大于或等于 100%**），则该检验结果具有重要变化。

\[
RC = [(V_{lt}-V_{et})-1] * 100 \tag{1}
\]

**译注（公式与阈值）**：上式按 arXiv PDF 逐字转写。它与正文所称“变化率/百分比变化”的通常比值形式不一致：若按上式，`Vlt`、`Vet` 必须先经某种归一化才可能得到百分比；原文未进一步说明。正文同时使用“高于 100”和“大于或等于 100%”，严格不等号也不完全一致。此处不将公式擅自改成 `[(Vlt/Vet)-1]×100`，请以原文为准。

〔PDF 第 5 页〕

图 3(G) 展示专用于患者信息的区域，其中包含随时间变化的全局和局部信息。将鼠标悬停在人物图标上时，会显示含患者特定元信息的工具提示。此外，在至少有一次检验的时间戳会出现黑色圆圈；在具有相关变化检验结果的时间戳，可用橙色边框突出显示这些圆圈。将鼠标悬停在圆圈上时，系统显示当日主要活动的摘要工具提示，包括检验数量、正常值和异常值数量，以及该特定时间戳的相关变化数量。类似地，图 3(H) 给出折线图，汇总检验数量和相关变化随时间的情况。所有这些功能都帮助用户找到感兴趣的相关时间戳。

**用户交互。** 我们提出多种交互工具以改善用户体验并促进导航和决策过程，例如图 4 所示。在可用交互中，系统允许缩放和平移，以便于导航和探索（图 4(a)）。用户还可以通过点击特定检验/时间戳进行选择，或绘制选择区域以突出感兴趣区域并聚焦当前目标（T2、T4；图 4(b、c)）。最后，当鼠标悬停在感兴趣的检验结果对应符号上时，系统提供有关该结果的额外信息，如图 4(d) 所示。

另一组交互聚焦日期操作（T3）。除常规选项（例如更改感兴趣的开始和结束日期，以及按升序或降序排列日期）外，系统还提供仅显示至少有一个检验结果之日的筛选选项（“Only days with tests”标志，见图 6）。该筛选对于隐藏没有活动的连续日期至关重要，可通过在水平方向上拉近检验结果并减少所需屏幕空间来改善可视化。对于零星进行检验的患者，该筛选尤其关键，如图 5 所示。请注意，使用此筛选时，时间线中的事件与实际变化的时间间隔并不匹配。此外，尽管被隐藏的时间戳没有检验信息，它们仍是患者临床病史的一部分（即包含时间信息），因此可能产生误导。用户可自由决定何时使用该筛选。其他操作，如更改界面主题（浅色/深色）、自定义元素颜色和导出结果，可通过系统界面中的按钮/标志访问（见图 6）。

**设计决策。** 多年来，人们提出了许多改进设计的指南，例如关于格式塔定律、字形基础、Shneiderman 箴言等的传统指导方法 [7, 10, 11, 26, 32, 40]。我们以这些概念为指导，并考虑了替代方案。例如，我们考虑过其他显示检验结果的设计选择（图 3(C)）。一种选择是为每项检验显示一系列连续折线图。然而，取决于折线图高度和同时显示的检验数量，可能难以看到结果随时间的变化。为最大化屏幕上可显示的检验数量，我们使用符号表示检验结果随时间的变化，并选择允许通过交互访问折线图。使用符号表示检验结果后，我们必须在显示全部五类符号与优先展示“关键”类别（表示低/很低或高/很高结果）之间作出选择。根据健康专家的意见，由于一种疾病可能以某些检验的“正常”结果和另一些检验的“关键”结果为特征，全部五类应具有同等重要性，以加强诊断假设分析。因此，我们的决定旨在满足他们的需求。

关于时间戳信息（图 3(B)），另一种方法可以是创建不同字形或符号来表示每一条信息。尽管其中一些时间信息具有直观且可识别的字形（例如用骷髅或坟墓表示“死亡”），但对于其他值（例如门诊照护、出院、住院和外部服务），找到直观符号或字形并非易事 [7]。此外，这些信息可能因医院而异，难以建立可使用的标准字形集合。由于颜色简单且被普遍接受，我们因此决定使用颜色指示时间信息，并以工具提示展示时间信息值作为支持。

最后，关于检验结果相关变化的突出显示（橙色边框，图 3(F)），其他设计替代方案可以包括使用不同符号大小或不透明度，以区分有无相关变化的检验（二元输出）。我们还考虑使用计算得到的变化率，通过根据其数值调整大小或不透明度来超越这种二元输出。然而，除了“检验结果符号对分析具有同等重要性”的讨论外，使用大小和/或不透明度连续变化的符号会导致布局不那么美观、组织性较差，从而违背格式塔的接近律和连续律 [40]。此外，我们放弃了涉及不透明度的更改，因为该属性此前已用于多种用户交互（见图 4）。

**实现细节。** ClinicalPath 是免费提供的系统³，使用 Java 开发，支持多个平台。它还使用 JGraphX 库对具有交互的几何形状建模，使用 JFreeChart 对交互式折线图建模。ClinicalPath 还要求数据以图格式表示，其中源节点是患者，目标节点是检验，边是每个时间戳的检验结果。由于 Data Sharing/BR 数据库的分辨率，每个时间戳代表一天；这种格式也有助于理解患者与检验之间的关系。

³ `github.com/claudiodgl/ClinicalPath`

**图 3.** ClinicalPath 临床路径可视化示例，分为主要特征：(A) 检验分类；(B) 带颜色编码的时间戳信息——注意日期采用巴西格式（日/月/年，dd/MM/yyyy）；(C) 检验结果的颜色和形状编码（符号）；(D) 显示检验结果随时间变化的折线图；(E) 组合不同检验结果随时间变化的折线图；(F) 自动突出检验结果随时间的相关变化；(G) 患者随时间的全局和局部信息；(H) 显示患者信息随时间变化的折线图。

**图 3 图内可可靠识别的信息**：检验组包括“RED SERIES HEMOGRAM（红细胞系列血常规）”和“WHITE SERIES HEMOGRAM（白细胞系列血常规）”，项目包括 MVC/MCV、HB、HCT、Erythrocytes、Monocyte、Lymphocyte、Basophil、Eos、Neutrophil、WBC 等；这些名称在截图不同语言版本中存在缩写或葡语/英语差异，不统一改写。图例为：Very low（很低）、Low（低）、Normal（正常）、High（高）、Very high（很高）；时间信息为 Discharged（出院）、Hospitalized（住院）、External service（外部服务）、Died（死亡）、Outpatient care（门诊照护）、Relevant changes（相关变化）。图中患者编号 `103007`、部分日期和坐标可辨认，其中图 3(D) 纵轴可见刻度 `78、80、82、84、86、88、90、92、94、96、98`，图 3(H) 的检验计数纵轴可见 `0、2……26`；全部逐日标签及每个符号的精确值未逐项转录。

〔PDF 第 6 页〕

**图 4.** ClinicalPath 上的用户交互：(a) 缩放和平移功能；(b) 节点选择；(c) 时间戳选择；(d) 含补充信息的工具提示。注意，选中和未选中元素以不同不透明度显示。图中可可靠辨认患者编号 `1591522`，工具提示示例为：检验 `Erythrocytes`，日期 `07/10/2020`，结果 `3,73`，参考范围 `[3,9 - 5]`，变化 `-1,53%`；这里的小数逗号、负号和数值均按图中转写。其余密集日期与项目标签未逐项识别。

## 7 案例研究

为选择合适的患者病例进行分析，我们与领域专家合作，选取具有足够相关信息的病例，以建立诊断假设并识别检验结果的重要变化。本节和下一节使用的病例，是从那些进行了多项检验、且我们能够构建有趣临床病史的病例中手工选出的。

ClinicalPath 是一种以新颖且可定制的方式理解数据演变并追踪患者病情细节的新工具。我们在此描述如何使用 ClinicalPath 在两个真实场景中完成所要求的六项任务（T1–T6）和临床工作流程步骤，如图 6 和图 7 所示。

图 6 表示一名患者连续数日活动的临床路径。图中突出两个检验类别：红细胞系列血常规和 COVID 检验。在第一个病例中，可以看到不同日期的多项检验呈现异常结果。就血红蛋白（HB）而言，结果连续数日为很低符号，可能导致贫血或红细胞总质量减少状态。此外，红细胞分布宽度（RDW）呈现很高值，提示应调查大细胞性贫血诊断，这与红细胞系列结果相关。另外，从 COVID 检验可以看到，首次 PCR 检验出现异常结果，表明患者感染了 COVID。随后进行的其他 COVID 检验中，PCR 为正常符号，表明患者已从 COVID 中恢复，但 IgG 和 IgM 异常，说明患者此前曾患该病，这也与先前的 PCR 检验一致。还可以看到，COVID 感染可能加重了贫血。所有这些信息都可以直接从一个屏幕/图表中获得，使医生能够一次看到全部信息。

图 7 展示另一名危重患者。他 **66 岁**，患有高血压、糖尿病，且身体质量指数较高，表明存在肥胖。尽管折线图和符号显示的是互补测量，但二者结果之间存在相关性。查看时间戳颜色可以看到，患者在某些日期交替处于住院（红色）和门诊照护（蓝色）之间，表明病情不稳定。可以注意到，肌酐和尿素结果在连续数日接受检测，几乎始终异常，尤其是尿素结果很高，肌酐则在高和很高之间交替。这些结果表明患者患有严重肾脏疾病。

此外，关于肝功能检验，总胆红素（TBIL）结果在最初约 **9 天**内保持稳定，在正常和高之间交替。然而，在 **05/07/2020**（日期格式为 dd/MM/yyyy）之后，TBIL 结果急剧增加，表明肝脏无法正常工作，促使医生决定让患者住院。住院 **6 天**后，患者因情绪问题要求出院。由于患者病情仍不稳定，医生在照护计划中指示患者维持定期检验，例如腹膜透析，并偶尔返回门诊照护。在 **21/07/2020** 之后，可以注意到肌酐和尿素值大幅升高、尿量清除恶化，TBIL 为高值，白蛋白为很低值，这导致下肢水肿加重。此外，在所有这些既有病症下，凝血酶原时间（PT）在 **22/07/2020** 的增加变得危急，因为它提示肝衰竭。因此，病情的重要恶化导致 **23/07/2020** 再次住院。在这一新病例中，医生在新的照护计划中指示了白蛋白替代等治疗。

〔PDF 第 7 页〕

**图 5.** “Only days with tests（仅显示有检验的日期）”筛选对一名检验结果零星的患者所需屏幕空间的影响。筛选启用（a）和禁用（b）。突出区域显示空白空间减少。注意，(a) 中放大的区域所涵盖的时间间隔大于 (b)，却使用更少屏幕空间。截图中可可靠辨认患者编号 `103007`、项目 RBC、MCV、Hb、HCT、MCHC、RDW、MCH，以及若干日期；未逐日转录全部时间标签。

〔PDF 第 8 页〕

**图 6.** ClinicalPath 中另一患者随时间的活动，显示系统内的 COVID 和红细胞系列血常规检验信息。图中可可靠辨认患者编号 `1262563`，时间范围从 `02/03/2020` 到 `31/08/2020`，项目包括 RDW、MCH、HCT、RBC、MVC/MCV、HB、MCHC，以及 Covid_pcr、Covid_serum、Covid_igg、Covid_igm；分组为 RED SERIES HEMOGRAM 和 COVID tests。每个日期的具体符号及数值未全部转录，以原图为准。

## 8 用户评估

为验证 ClinicalPath，我们进行了用户评估实验，重点考察系统如何用于帮助医生执行诊断。我们提供两个新病例供参与者评估；参与者此前对这些病例一无所知。由于时间有限，我们将评估聚焦于系统的主要功能。

### 8.1 实验设置

研究以在线和远程方式进行，每位参与者在不同时间使用个人计算机回答问题，因此我们无法控制研究环境。我们向每位参与者提供两段视频：一段是系统安装步骤教程，另一段包含系统基本功能说明。功能视频时长 **5 分钟**，实验期间可持续观看。

### 8.2 在线问卷

所有问题均由一名领域专家医生创建或验证，以避免误导并确保缩写、术语和知识正确。问卷使用巴西葡萄牙语，这是所有参与者的母语。所有检验名称、类别、诊断和描述均转换为参与者母语。问题分为：(i) 背景与经验；(ii) 三个基本问题，即答案不需要参与者医学知识的问题；(iii) 五个高级问题，即回答需要医学知识的问题，其中包含一个虚构患者的病史（四个选择题和一个开放题）；(iv) 基于 Likert 量表、用于评估用户对系统偏好的问题，另有一个证明其选择理由的开放题；(v) 混合选择题和开放题，收集用户对系统的反馈。完整问题及可能答案见补充材料。该问题结构基于可视化领域评估布局或系统的类似用户研究 [3, 22, 27, 36]。

我们设计简单问题，以验证参与者是否理解工具的基本功能和本工作提出的视觉编码。高级问题背后的目标是验证参与者能否基于虚构描述、临床病史和可用检验结果分析患者状况。该临床病史包含有关患者性别、年龄、症状和当前状况的额外信息。我们用缩写 AQ1、AQ2、AQ3、AQ4、AQ5 指代高级问题。前四个问题（AQ1–AQ4）的目标是引导参与者关注布局中的特定感兴趣区域。这四个问题要求用户验证他们是否同意所描述的诊断假设以及检验中的相关变化。最后，我们要求参与者填写开放题 AQ5，列出他们是否发现任何额外诊断假设和/或相关变化。该开放题旨在鼓励用户探索系统并自由寻找更多模式。

### 8.3 试点研究

第一次实验有两名参与者（未纳入最终分析），作为试点评估，以初步了解响应时间、系统总体正确性、问卷理解、教学视频是否充分以及高级问题难度。根据收到的反馈，我们意识到需要安装视频。实验第一版原有五个高级选择题；之后删除了一个被两名参与者评为困难的问题，替换为一个开放题，以刺激参与者对布局进行探索性分析。参与者认为响应时间令人满意，教学视频足以理解系统的可用性。

〔PDF 第 9 页〕

**图 7.** 使用所提出的 ClinicalPath 系统可视化患者随时间的活动，聚焦肾脏和肝功能检验。图中显示肌酐（creatinine）、尿素（urea）、凝血酶原时间（PT）、总胆红素（TBIL）和白蛋白（albumin）的符号，以及详细展示随时间变化的折线图。布局还在每个时间戳突出患者临床演变。结果显示，该患者连续多日的肌酐和尿素检验值很高，表明肾脏疾病。TBIL 和 PT 均升高表明肝脏无法正常工作。

**图 7 图内可可靠识别的信息**：肾功能组 `KIDNEY FUNCTION` 包含 Urea、Creatinine；肝功能/凝血因子组 `LIVER FUNCTION / COAGULATION FACTORS` 包含 albumin、TBIL、TBIL/albumin、PT。肌酐折线图纵轴刻度为 `0,5、1,0、1,5、2,0`，尿素为 `0、50、100、150、200、250`，TBIL/白蛋白图为 `0,6、1,0、1,4、1,8、2,2、2,6、3,0`；横轴为 2020 年 6 月 28 日至 7 月 21 日前后。图例标明 `Low / High` 与 `Very Low / Very High` 参考线。患者编号 `1395592`，部分日期（如 26/06/2020、05/07/2020、21/07/2020、23/07/2020）可辨识。图中各点的精确数值未全部以文本标出，以上坐标范围不代表每位患者的具体测量值。

### 8.4 参与者

我们招募了 **15 名参与者**，均为巴西医学毕业生。参与者中，**66% 为男性、33% 为女性**；**60% 的参与者年龄在 24 岁及以下**。我们还询问他们是否有住院医师培训之外的医疗保健工作经验，大多数给出肯定回答。他们自愿参加实验。

### 8.5 结果

我们精心准备问题，只要求参与者具备基础医学知识，以评估布局质量。因此，高级问题的设计不要求既往专业知识，并引导出更直接的答案。前四个高级问题有三个答案选项：“是”“否”和“我不知道”。其设计使得当参与者选择“我不知道”时，可以有把握地假定他们不记得评估该点所需的知识，因此我们不计算该问题。为排除“我不知道”意味着布局某部分妨碍分析的可能性，我们要求他们在一个开放题中提供反馈，以评估真实原因。在高级选择题的 **60 份可用答案**（每名参与者四个问题）中，**6 份**被标记为“我不知道”。因此，我们假定在大多数情况下，参与者具备评估研究所需的既往知识。此外，参与者回答全部问题平均花费 **28 分钟**，标准差为 **24 分 14 秒**，表明响应时间存在显著差异。

我们根据参与者的自我描述属性，从两个方面评估分析，然后将每组划分为具有不同特征的子组（表 3）。各组规模始终相对接近。有趣的是，完成实验的总时间与所有参与者的平均时间（**27 分 36 秒**）相近且差异很大，女性子组除外。完成实验最快的子组是年龄较大者和女性。

**表 3.** 各组的属性、规模和完成问卷的分钟数。符号 ± 表示标准差。原文表中数值形似 `27.36 ± 24.14`，正文则分别解释为 27 分 36 秒和 24 分 14 秒；以下原样保留，不换算为十进制小时或分钟。

| 组 | 子组 | 规模 | 总时间 |
|---|---|---:|---:|
| 所有参与者 | — | 15 | 27.36 ± 24.14 |
| 年龄组 | ≤ 24 | 9 | 30.26 ± 27.11 |
| 年龄组 | ≥ 25 | 6 | 23.19 ± 20.37 |
| 性别 | 男 | 10 | 28.36 ± 29.42 |
| 性别 | 女 | 5 | 25.36 ± 7.57 |

表 4 给出选择题正确答案的比例，结果分为简单问题和高级问题。简单问题的准确率为 **100%**，即所有参与者在三个基于可视化、不需要既往医学知识的问题上均给出正确答案。对于需要医学知识的高级问题，考虑所有参与者时，成功率接近 **83%**。四个问题中，AQ2 的准确率最高，AQ3 最低。我们无法控制研究环境，因此无法确认参与者为何在 AQ3 上比其他问题遇到更多困难。我们假设，显示器分辨率以及分析多项检验时需要滚动屏幕（请记住，该问题比其他问题要求更多检验比较）可能对 AQ3 结果产生负面影响。综合简单和高级问题，所有参与者的答案达到令人满意的 **90,4%**。结果最好的参与者是女性和原文所称“**less than 24 years old**”者；但表 3、表 4 的实际年龄分组为 **≤ 24**，此处保留这一措辞差异。女性子组的正确率为 **94,2%**，且没有问题被标记为“我不知道”。此外，年龄较大组的正确答案结果最差，“我不知道”选择比例最高。

**表 4.** 问卷正确答案百分比，按简单/高级分类，并按两个组别的划分列出。IDK 表示回答为“我不知道”的问题。第一行表示所有参与者的答案；随后各行是表 3 中的两种组别划分。`Sim.` 为简单问题，`Adv.` 为高级问题。数字中的逗号为原文小数分隔符。

| 正确率（%） | Sim. | Adv. | AQ1 | AQ2 | AQ3 | AQ4 | IDK | 总计 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 所有参与者 | 100 | 83,3 | 86,6 | 93,3 | 73,3 | 80 | 10 | 90,4 |
| ≤ 24 | 100 | 94,4 | 88,8 | 100 | 100 | 88,8 | 5,5 | 96,4 |
| ≥ 25 | 100 | 66,6 | 83,3 | 83,3 | 33,3 | 66,6 | 16,6 | 80,9 |
| 男 | 100 | 80 | 90 | 90 | 60 | 80 | 15 | 88,5 |
| 女 | 100 | 90 | 80 | 100 | 100 | 80 | 0 | 94,2 |

**译注（评价分母与口径）**：原文明确给出高级选择题总答案数为 **15×4=60**，其中 **6** 份为 IDK（表中总体 IDK 为 10%）；简单问题为 **15×3=45**。按表中各 AQ 数值与每组人数可见，各题百分比以该组人数为分母（全体为 15，≤24 为 9，≥25 为 6，男为 10，女为 5）；高级总体 `83,3%` 与四个 AQ 的正确数合计 **13+14+11+12=50**、即 **50/60** 相符。若把 3 道简单题和 4 道高级选择题等权合并，则全体为 **(45+50)/(45+60)=95/105≈90.476%**，按截尾至一位小数可写为 `90,4%`。女性组为 **(15+18)/(15+20)=33/35≈94.286%**，男性组为 **(30+32)/(30+40)=62/70≈88.571%**，≥25 岁组为 **(18+16)/(18+24)=34/42≈80.952%**，均可近似对应表中总计；但 ≤24 岁组按表中 AQ 正确数 **8+9+9+8=34** 计算应为 **(27+34)/(27+36)=61/63≈96.825%**，与表中 `96,4` 不一致。正文又称选择 IDK 后“不计算该问题”，却未清楚说明这与表中分母及上述差异的关系。此处保留原表数值，不擅自更改分母或补造计算过程。

〔PDF 第 10 页〕

在使用患者临床病史的高级问题中，我们还通过一个开放题询问参与者是否发现任何额外诊断假设和/或检验结果相关变化。其中，**40%** 的参与者至少提到一个新结果。**4 名参与者**提到血糖升高提示糖尿病，**2 名参与者**提到高钾性急性肾衰竭和呼吸性碱中毒。此外，提出的其他可能问题包括高钾血症、易栓症、遗传性凝血疾病和胎盘床复旧不全。这些在探索性分析中发现的结果由一名医生根据临床病史和检验结果验证，并归类为正确答案。

我们还使用 **5 点 Likert 量表**问卷询问参与者对系统的偏好（图 8）。我们将选择归纳为四个问题，分别询问对以下方面的同意程度：界面与可用性的直观性（LQ1）；系统优化分析时间的效率（LQ2）；易用性（LQ3）；系统学习的容易程度（LQ4）。图 8 使用发散堆叠条形图，这是此类数据推荐的形式 [22]。蓝色条表示参与者同意，红色条表示不同意。条形以中性选项（灰色）为中心，即“我不知道”选项。随后，我们将结果转换为对所提出四个问题（LQ1–LQ4）同意或不同意的参与者频率（百分比）。总体而言，关于 ClinicalPath 的直观性，LQ1 获得超过 **80%** 的正面回答（同意或非常同意），验证了系统的直观性。三名不同参与者与其他人意见不同，分别在前三个问题上各有一题提出异议。所有其他参与者只选择中性或同意。最后，在 **60 份可用答案**中，**50 份**被标记为“同意”或“非常同意”，得到 **83%** 正面回答的满意水平。

**图 8.** 参与者对系统用户偏好的回答。条长为选择特定 Likert 等级的受访者百分比。图中问题描述为：LQ1——ClinicalPath 的界面和可用性直观；LQ2——ClinicalPath 高效，并会优化我的时间；LQ3——ClinicalPath 易于使用；LQ4——容易学会如何使用 ClinicalPath。Likert 等级从左至右为：非常不同意（Strongly Disagree）、不同意（Disagree）、我不知道（I don’t know）、同意（Agree）、非常同意（Strongly Agree）；横轴为频率（%）。**原图未在各段标注具体数值，仅凭文本层无法可靠恢复 LQ1–LQ4 各自的精确百分比，故不列出近似值；总体 50/60、83% 来自正文。**

为理解用户在 5 点 Likert 量表上的偏好，我们还收集了一个开放题，请他们说明选择理由。首先，我们分析三名标记“不同意”的参与者的回答。对可用性（LQ1）持负面选择的参与者提出一些改进建议，称“滚动时保持检验和时间标签可见会对医生有帮助”。对效率问题（LQ2）不同意的参与者建议将系统与他/她熟悉的文本病历系统集成。最后，对系统易用性（LQ3）不同意的参与者解释其选择说，“如果我有更多熟悉时间，它应该会变得更容易使用”。另一项担忧是日期不容易看清。这两个有关工具改进的方面将集成到系统未来版本中。

关于提到的正面方面，一些人表示系统可以节省时间，例如：“很棒的工具，非常实用。它会大大节省患者检验分析的时间。”其他一些参与者还评论了符号和时间演变：“通过符号以图形方式展示参考值的想法，使了解患者随时间的临床状况更容易”；“这是一个好系统，尤其是因为它使用不同颜色和模式，能够快速可视化以支持决策”。另一些参与者提到该工具适合临床使用，称“该工具直观、易用，具有巨大的临床应用潜力。我推荐使用它”。

我们还收集了参与者关于 ClinicalPath 提供的最有用视觉辅助的意见。尽管一些回答与 5 点 Likert 量表中正面评价的动机重叠，但参与者对其视觉方面偏好的描述更具体。在 **15 份回答**中，**12 份**提到用颜色和符号（上下箭头）表示检验结果，这是系统提供的最受偏好的视觉资源。其他人提到纵向方面（随时间的变化）、字幕/图例、屏幕上的患者数据摘要、图表以及检验选择。

### 8.6 参与者熟悉的其他支持系统

我们的领域专家（实验作者和参与者）在日常活动中用于探索诊断假设的传统系统与私有系统相连，因此无法用于创建直接比较。不过，我们请一些专业人员详细描述这些系统，以理解其工作方式以及与我们方案的不同之处。首先，从可视化角度看，它们仅以文本和选项卡形式显示信息。其次，它们局限于单个日期的检验列表。要比较不同日期，用户需要打开新选项卡（每个日期或所请求检验一个选项卡）。

当检验结果变化显著且需要比较许多检验和日期时，逐项查看每项检验（在传统系统中可能对应一个选项卡）所需的时间使任务更加困难、耗时。此外，这种选项卡系统使人们难以看到全局。而且，为分析病历，医生需要手动把异常检验结果录入系统。由于没有在单一屏幕上比较结果的工具，他们不得不为这些任务花费更多时间。

此外，在这些传统 EHR 系统中难以比较患者病史，因为每次住院或服务结束后，病历会因计费目的而关闭。总体而言，这些系统专注于满足医院某些部门（例如行政和财务部门）的需求，而不是（在很大程度上）医生的需求；ClinicalPath 则不同。理想情况下，我们的 ClinicalPath 系统可以集成到这些 EHR 系统中，以兼得两者优势。

## 9 讨论与局限

正如案例研究和用户评估所表明的，ClinicalPath 是医生执行决策任务的直观且重要的工具。然而，数据集和系统都存在局限，需要进一步改进。

**数据库。** Data Sharing/BR 数据库缺乏对变量、所涉及实验室方法、采集和校准协议以及测量误差的详细描述。简化的内部词汇、不同记法以及用自由文本书写的可选观察结果使问题更加严重，妨碍以一致方式一次处理全部数据。因此，我们不得不筛除若干可能有助于识别假设诊断或确定患者状况的检验。然而，这正是真实健康数据库的典型情形。此外，由于数据匿名，它们缺乏既往患者病史，导致我们在问卷评估中创建了一段虚构病史，无法完美代表真实患者状况。另一方面，最终缺失的检验或属性（由于清洗和规范化步骤中的大幅减少）对我们的最终分析影响很小或没有影响，因为我们引导参与者寻找聚焦于可用检验的相关病例，以便在虚构患者病史中形成假设诊断，从而降低不可用数据的重要性。在真实场景中这也不应成为问题，因为医院医生处理的是该医院患者的已整理数据，并且可以下达必要检验。另外，由于缺乏有关处方、在用药物和随访结局的患者信息，我们没有为这些信息项加入特殊视觉隐喻；这是未来开发的主题。

由于真实场景中每天都会产生新的检验结果，一个相关方面是如何将其纳入系统。考虑到医院信息系统（Hospital Information System, HIS）集成医院数据库，一旦新结果插入所使用的数据库，ClinicalPath 自然会显示这些结果。ClinicalPath 也可以成为嵌入 HIS 主干的新模块。尽管当前版本的 ClinicalPath 以“只读”方式访问数据库，但更多扩展可以改变这一方向，使医生也能使用系统作注释并向数据库馈送信息。与 HIS 集成是我们非常感兴趣的任务，但需要双方进一步的技术努力和领域决策。

**图像数据。** 将检验图像集成到系统中（例如磁共振、X 光和断层扫描检查）将极大有助于验证诊断假设并比较异常发现的发展（例如吸入性肺炎的损害控制）。然而，EHR 通常主要包含与计费相关的信息，这些信息并不反映患者的健康状况、患者是否同意特定治疗，以及许多与治疗决策相关的其他方面，例如图像数据 [6, 15]。因此，这种情况不在本工作范围内。作为未来方向，我们的系统可以调整以考虑这些图像：在特定时间戳将它们添加为布局中的圆点，并分类到相应检验类别。这些圆点可以通向新窗口，由用户交互以全分辨率显示图像。这些功能需要进一步测试和用户验证，以确认其可用性。

〔PDF 第 11 页〕

**视觉可扩展性。** 尽管本研究没有直接认证视觉可扩展性，但我们在用户评估中使用的一名患者有 **46 项检验、448 个时间戳**（超过一年的每日信息），包含分布在不同日期的近 **10,000 次检验**，形成了相当数量的信息。由于该工具有助于随访危重患者，这一数据量在预期之内。尽管如此，用户评估中的参与者并未抱怨屏幕上的信息量；相反，他们正面强调了系统能够同时支持的细节量。此外，我们提供多种时间戳筛选器，例如搜索特定日期和仅显示有检验的日期；鉴于清洗过程后只有 **73 种不同检验**（见第 5 节），且可能只加入少数其他检验，我们没有实现按检验筛选，因为我们认为检验分类已足以进行分析。此外，这种分类非常适合所分析的临床路径和全科医生任务。不过，在不同情境下可能需要新类别，例如来自其他专科的医生。

**视觉改进。** 根据用户评估，可视化中有一些小方面可以改进。在问卷中，我们特别要求参与者提出改进建议。**4 名参与者**建议更改日期表示，将标签从垂直位置改为水平位置，以便查看。然而，垂直表示节省屏幕空间并支持纵向比较，因此形成一个相互冲突的设计决策。另一种可能的解决方案是将日期倾斜 **60 或 70 度**，以提高可读性并减少所需垂直空间。此外，检验结果符号（上下箭头）是为具有参考范围的定量值设计的。对于具有分类结果的定性测量，可能不存在该范围，因此需要调整检验结果设计。一种可能方案是使用圆点指示存在检验的时间戳（类似于图像数据的建议），并通过用户交互在工具提示中显示其对应类别。另外，由于我们将数据集转换为单日时间分辨率（即每列涵盖一天的间隔），同一时间没有两个或更多检验结果。如果在某些情况下需要以不同时间分辨率保存这些信息（例如秒、分钟或小时），例如处理重症监护病房患者的实时信息，那么一旦将数据集转换为所需分辨率，可视化自然会适应新的时间尺度。另外，我们凭经验将变化率阈值定义为 **100%**；不过，其他值对用户分析也可能有意义。我们打算在系统中保留这一默认阈值以供未来改进，并允许用户动态调整该值。

其他更改也可以改进布局。在当前版本中，缩放交互期间需要滚动条时，检验名称和日期等标签信息会随感兴趣区域而消失。尽管我们已尝试通过将这些信息放入工具提示来克服该问题，但一些用户认为始终保持标签信息可见更直观；我们计划在未来版本中实现这一点。参与者还建议更改快捷键：当前版本中，放大/缩小由鼠标滚轮控制；但一些参与者表示，该快捷键应与平移而不是缩放关联，更像他们以前使用的系统。此外，我们计划将工具改编为 Web 应用，以便在不同环境中运行并省去安装步骤。除此之外，我们计划继续与领域专家合作，改进系统的数据收集和可视化资源。最后，得益于审稿人的意见和一次专家会议，我们在用户评估之后向系统加入了一些新功能（相关变化，以及在单视图折线图中组合不同检验）。尽管这些新功能不属于用户评估，也未直接影响所报告结果，但与医生的非正式交谈突出了这些功能的相关性；我们计划在后续研究中测试它们。

**向面向人群工具的扩展。** ClinicalPath 的另一个未来扩展是在系统中纳入多名患者病史。一种可能方案是选择一项或多项检验，以针对特定检验比较多名患者，而不是在初始屏幕中选择患者。我们将不再比较单名患者的多项检验，而是针对所有患者比较一项或多项检验。在当前实现中，ClinicalPath 可视化显示按不同检验分类分组的检验列表。将我们的可视化适配为面向人群工具的一种可能方式，是根据所执行的检验对患者分组。例如，这将能够比较执行相同检验的患者（他们可能患有相似疾病）。可以选择相同检验并在同一折线图中展示，类似于图 3(E)。这样，系统将需要一套新的交互技术，并需要新的用户评估以提供适当验证。

## 10 结论

信息可视化在理解和解释数据方面发挥关键作用。此外，电子健康记录（EHR）系统对于促进医生感知患者状况和辅助诊断任务也至关重要。EHR 与可视化技术相结合，可以成为富有洞察力、信息丰富的系统的基础。本文提出并评估了 ClinicalPath，这是一种重要的 EHR 工具，使用户能够追踪患者的临床演变，只需一个屏幕视图即可揭示其随时间变化的检验信息。我们的提案与领域专家密切合作开发，以确保技术方面切实匹配医疗从业者的真实需求。在案例研究中，我们分析了两名分别可能存在肾脏问题和 COVID/贫血问题的患者。此外，我们用一组 **15 名领域专家**评估了提案。我们使用选择题验证可视化系统，检查参与者是否能够使用工具并为所提出任务找到正确答案；还通过开放题确认参与者是否能够在探索性研究中产生新洞见。总体而言，参与者取得了 **超过 90% 的正确答案**；原文还称 **83% 的参与者只提到正面方面**，包括系统易于学习，并具有高水平的可用性、效率和直观性。

**译注（结论中的 83%）**：结论的“83% 的参与者只提到正面方面”与第 8.5 节的统计口径不一致。第 8.5 节明确给出的是 **60 份 Likert 答案中有 50 份**为“同意”或“非常同意”，即 **50/60 ≈ 83%**，并非“83% 的参与者”。此处按原文保留两种说法，不擅自统一。

〔PDF 第 12 页；第 10 节结论由第 11 页末续至本页〕

## 致谢

本研究得到以下资助：Sao Paulo Research Foundation（FAPESP）资助项目 **#2020/10049-0、#2020/07200-9 和 #2016/17078-0**；Conselho Nacional de Desenvolvimento Cientifico e Tecnologico（CNPq）资助项目 **#312483/2018-0**，以及 Coordenação de Aperfeicoamento de Pessoal de Nivel Superior（CAPES）；Rio de Janeiro Research Foundation（FAPERJ）资助项目 **#E-26/201.424/2021**；以及 AIMED-CATI **030/2007 FOXCONN-001/2019** 项目，参与方包括 Foxconn Technology Group、Zerbini Foundation 和 Getulio Vargas Foundation。

## 参考文献（保留英文）

[1] S. S. Abdullah, N. Rostamzadeh, K. Sedig, A. X. Garg, and E. McArthur. Visual analytics for dimension reduction and cluster analysis of high dimensional electronic health records. *Informatics*, 7(2), 2020. doi: 10.3390/informatics7020017

[2] W. Aigner and S. Miksch. CareVis: Integrated visualization of computerized protocols and temporal patient data. *Artificial Intelligence in Medicine*, 37(3):203–218, 2006. Knowledge-Based Data Analysis in Medicine. doi: 10.1016/j.artmed.2006.04.002

[3] S. K. Badam, Z. Liu, and N. Elmqvist. Elastic documents: Coupling text and tables through contextual visualizations for enhanced document reading. *IEEE Transactions on Visualization and Computer Graphics*, 25(1):661–671, 2019. doi: 10.1109/TVCG.2018.2865119

[4] R. Bade, S. Schlechtweg, and S. Miksch. Connecting time-oriented data and information to a coherent interactive visualization. In *Proceedings of the SIGCHI Conference on Human Factors in Computing Systems*, CHI ’04, p. 105–112. Association for Computing Machinery, New York, NY, USA, 2004. doi: 10.1145/985692.985706

[5] C. Barriviera, Rodolfo abd Maziero and C. Trelha. Analysis of medical records management in Brazilian basic healthcare units: A qualitative approach. In *HEALTHINFO 2017*, pp. 46–51, 2017.

[6] J. Bernard, D. Sessler, T. May, T. Schlomm, D. Pehrke, and J. Kohlhammer. A visual-interactive system for prostate cancer cohort analysis. *IEEE Computer Graphics and Applications*, 35(3):44–55, 2015. doi: 10.1109/MCG.2015.49

[7] R. Borgo, J. Kehrer, D. H. S. Chung, E. Maguire, R. S. Laramee, H. Hauser, M. Ward, and M. Chen. Glyph-based Visualization: Foundations, Design Guidelines, Techniques and Applications. In M. Sbert and L. Szirmay-Kalos, eds., *Eurographics 2013 - State of the Art Reports*. The Eurographics Association, 2013. doi: 10.2312/conf/EG2013/stars/039-063

[8] M. Brehmer and T. Munzner. A multi-level typology of abstract visualization tasks. *IEEE Transactions on Visualization and Computer Graphics*, 19(12):2376–2385, 2013. doi: 10.1109/TVCG.2013.124

[9] M. Cazzolato, L. Rodrigues, M. Ribeiro, M. Gutierrez, C. T. Jr., and A. Traina. Similarity search and correlation-based exploratory analysis in EHRs: A case study with COVID-19 databases. In *Anais do XXXVI Simpósio Brasileiro de Bancos de Dados*, pp. 25–36. SBC, Porto Alegre, RS, Brasil, 2021. doi: 10.5753/sbbd.2021.17863

[10] D. Ceneda, T. Gschwandtner, T. May, S. Miksch, H.-J. Schulz, M. Streit, and C. Tominski. Characterizing guidance in visual analytics. *IEEE Transactions on Visualization and Computer Graphics*, 23(1):111–120, 2017. doi: 10.1109/TVCG.2016.2598468

[11] D. Ceneda, T. Gschwandtner, and S. Miksch. A Review of Guidance Approaches in Visual Data Analysis: A Multifocal Perspective. *Computer Graphics Forum*, 2019. doi: 10.1111/cgf.13730

[12] F. Dabek, E. Jimenez, and J. J. Caban. A timeline-based framework for aggregating and summarizing electronic health records. In *2017 IEEE Workshop on Visual Analytics in Healthcare (VAHC)*, pp. 55–61, 2017. doi: 10.1109/VAHC.2017.8387501

[13] A. Faiola and C. Newlon. Advancing critical care in the ICU: A human-centered biomedical data visualization systems. In M. M. Robertson, ed., *Ergonomics and Health Aspects of Work with Computers*, pp. 119–128. Springer Berlin Heidelberg, Berlin, Heidelberg, 2011.

[14] FAPESP. FAPESP COVID-19 Data Sharing/BR, 2021.

[15] C. Floricel, N. Nipu, M. Biggs, A. Wentzel, G. Canahuate, L. V. Dijk, A. Mohamed, C. Fuller, and G. Marai. Thalis: Human-machine analysis of longitudinal symptoms in cancer therapy. *IEEE Transactions on Visualization & Computer Graphics*, 28(01):151–161, jan 2022. doi: 10.1109/TVCG.2021.3114810

[16] B. S. Glicksberg, B. Oskotsky, P. M. Thangaraj, N. Giangreco, M. A. Badgeley, K. W. Johnson, D. Datta, V. A. Rudrapatna, N. Rappoport, M. M. Shervey, R. Miotto, T. C. Goldstein, E. Rutenberg, R. Frazier, N. Lee, S. Israni, R. Larsen, B. Percha, L. Li, J. T. Dudley, N. P. Tatonetti, and A. J. Butte. PatientExploreR: an extensible application for dynamic visualization of patient clinical history from electronic health records in the OMOP common data model. *Bioinformatics*, 35(21):4515–4518, Nov. 2019. doi: 10.1093/bioinformatics/btz409

[17] T. Gschwandtner, W. Aigner, K. Kaiser, S. Miksch, and A. Seyfang. CareCruiser: Exploring and visualizing plans, events, and effects interactively. In *2011 IEEE Pacific Visualization Symposium*, pp. 43–50, 2011. doi: 10.1109/PACIFICVIS.2011.5742371

[18] J. S. Hirsch, J. S. Tanenbaum, S. Lipsky Gorman, C. Liu, E. Schmitz, D. Hashorva, A. Ervits, D. Vawdrey, M. Sturm, and N. Elhadad. HARVEST, a longitudinal patient record summarizer. *Journal of the American Medical Informatics Association*, 22(2):263–274, Mar. 2015. doi: 10.1136/amiajnl-2014-002945

[19] D. Klimov, Y. Shahar, and M. Taieb-Maimon. Intelligent visualization and exploration of time-oriented data of multiple patients. *Artificial Intelligence in Medicine*, 49(1):11–31, May 2010. doi: 10.1016/j.artmed.2010.02.001

[20] B. C. Kwon, M.-J. Choi, J. T. Kim, E. Choi, Y. B. Kim, S. Kwon, J. Sun, and J. Choo. RetainVis: Visual analytics with interpretable and interactive recurrent neural networks on electronic medical records. *IEEE Transactions on Visualization and Computer Graphics*, 25(1):299–309, 2019. doi: 10.1109/TVCG.2018.2865027

[21] C. D. G. Linhares, D. M. Lima, C. C. Bones, M. F. S. Rebelo, M. A. Gutierrez, C. Traina, and A. J. M. Traina. I-CovidVis – a visual analytics tool for interoperable healthcare databases using graphs. In *2021 IEEE 34th International Symposium on Computer-Based Medical Systems (CBMS)*, pp. 125–130, 2021. doi: 10.1109/CBMS52027.2021.00059

[22] C. D. G. Linhares, J. R. Ponciano, J. G. S. Paiva, B. A. N. Travençolo, and L. E. C. Rocha. A comparative analysis for visualizing the temporal evolution of contact networks: a user study. *Journal of Visualization*, 24(5):1011–1031, Oct 2021. doi: 10.1007/s12650-021-00759-x

[23] L. Lins, M. Heilbrun, J. Freire, and C. Silva. VisCareTrails: Visualizing trails in the electronic health record with timed word trees, a pancreas cancer use case. *Proceedings of the IEEE VisWeek Workshop on Visual Analytics in Health Care*, pp. 13–16, 01 2011.

[24] L. E. Mello, A. Suman, C. B. Medeiros, C. A. Prado, E. G. Rizzatti, F. L. S. Nunes, G. F. Barnabé, J. E. Ferreira, J. Sá, L. F. L. Reis, L. V. Rizzo, L. Sarno, R. de Lamonica, R. M. d. B. Maciel, R. M. Cesar-Jr, and R. Carvalho. Opening Brazilian COVID-19 patient data to support world research on pandemics, July 2020. doi: 10.5281/zenodo.3966427

[25] P. Ordonez, T. Oates, M. E. Lombardi, G. Hernandez, K. W. Holmes, J. Fackler, and C. U. Lehmann. Visualization of multivariate time-series data in a neonatal ICU. *IBM Journal of Research and Development*, 56(5):7:1–7:12, 2012. doi: 10.1147/JRD.2012.2200431

[26] E. Packer, P. Bak, M. Nikkilä, V. Polishchuk, and H. J. Ship. Visual analytics for spatial clustering: Using a heuristic approach for guided exploration. *IEEE Transactions on Visualization and Computer Graphics*, 19(12):2179–2188, 2013. doi: 10.1109/TVCG.2013.224

[27] L. E. Resck Domingues, J. R. Ponciano, L. G. Nonato, and J. Poco. LegalVis: Exploring and inferring precedent citations in legal documents. *IEEE Transactions on Visualization and Computer Graphics*, pp. 1–1, 2022. doi: 10.1109/TVCG.2022.3152450

〔PDF 第 13 页〕

[28] A. Rind, W. Aigner, S. Miksch, S. Wiltner, M. Pohl, T. Turic, and F. Drexler. Visual exploration of time-oriented patient data for chronic diseases: Design study and evaluation. In *Proceedings of USAB 2011: Information Quality in e-Health*, vol. 7058, 11 2011. doi: 10.1007/978-3-642-25364-5_22

[29] A. Rind, T. D. Wang, W. Aigner, S. Miksch, K. Wongsuphasawat, C. Plaisant, and B. Shneiderman. Interactive information visualization to explore and query electronic health records. *Foundations and Trends in Human-Computer Interaction*, 5(3):207–298, Feb. 2013. doi: 10.1561/1100000039

[30] N. Rostamzadeh, S. Abdullah, and K. Sedig. Data-driven activities involving electronic health records: An activity and task analysis framework for interactive visualization tools. *Multimodal Technologies and Interaction*, 4:7, 03 2020. doi: 10.3390/mti4010007

[31] J. E. C. Saire. Data mining approach to analyze COVID-19 dataset of Brazilian patients, 2020.

[32] B. Shneiderman. The eyes have it: a task by data type taxonomy for information visualizations. In *Proceedings 1996 IEEE Symposium on Visual Languages*, pp. 336–343, 1996. doi: 10.1109/VL.1996.545307

[33] B. Shneiderman, C. Plaisant, and B. W. Hesse. Improving healthcare with interactive visualization. *Computer*, 46(5):58–66, 2013. doi: 10.1109/MC.2013.38

[34] N. Steinhauer, M. Hörbrugger, A. D. Braun, T. Tüting, S. Oeltze-Jafra, and J. Müller. Comprehensive Visualization of Longitudinal Patient Data for the Dermatological Oncological Tumor Board. In A. Kerren, C. Garth, and G. E. Marai, eds., *EuroVis 2020 - Short Papers*. The Eurographics Association, 2020. doi: 10.2312/evs.20201067

[35] K. Suchodolski, F. von Dincklage, G. Lichtner, W. Friesdorf, B. Podtschaske, and M. Ragaller. ICUData. https://imeso.de/icu-data/. Accessed: 2022-04-18.

[36] N. Sultanum, D. Singh, M. Brudno, and F. Chevalier. Doccurate: A curation-based approach for clinical text visualization. *IEEE Transactions on Visualization and Computer Graphics*, 25(01):142–151, jan 2019. doi: 10.1109/TVCG.2018.2864905

[37] V. Sun, L. V. d. Sandes-Guimarães, M. Araujo, and N. Reinhard. Information technology in health: The use of electronic medical records by Brazilian healthcare providers. In *EnANPAD 2018 Proceedings*, 10 2018.

[38] M. Szelagowski, J. Berniak-Woźny, and C. Lipiński. BPM support for patient-centred clinical pathways in chronic diseases. *Sensors (Basel)*, 21(21):7383, Nov. 2021.

[39] F. ten Caten, P. Gonzalez-Dias, Ícaro Castro, R. L. Ogava, J. Giddaluru, J. C. S. Silva, F. Martins, A. N. Gonçalves, A. G. Costa-Martins, J. D. Araujo, A. C. Viegas, F. Q. Cunha, S. Farsky, F. A. Bozza, A. S. Levin, P. S. Pannaraj, T. I. de Silva, P. Minoprio, F. Pinheiro da Silva, B. B. Andrade, and H. I. Nakaya. In-depth analysis of laboratory parameters reveals the interplay between sex, age, and systemic inflammation in individuals with COVID-19. *International Journal of Infectious Diseases*, 105:579–587, 2021. doi: 10.1016/j.ijid.2021.03.016

[40] J. Wagemans, J. Feldman, S. Gepshtein, R. Kimchi, J. Pomerantz, P. van der Helm, and C. Leeuwen. A century of gestalt psychology in visual perception: II. conceptual and theoretical foundations. *Psychological Bulletin*, 138:1218–1252, 07 2012. doi: 10.1037/a0029334

[41] T. D. Wang, C. Plaisant, B. Shneiderman, N. Spring, D. Roseman, G. Marchand, V. Mukherjee, and M. Smith. Temporal summaries: Supporting temporal categorical searching, aggregation and comparison. *IEEE Transactions on Visualization and Computer Graphics*, 15(6):1049–1056, 2009. doi: 10.1109/TVCG.2009.187

[42] C. Ware. *Information Visualization (Third Edition)*, p. 514. Interactive Technologies. Morgan Kaufmann, Boston, 2013.

[43] K. Wongsuphasawat and B. Shneiderman. Finding comparable temporal categorical records: A similarity measure with an interactive visualization. In *2009 IEEE Symposium on Visual Analytics Science and Technology*, pp. 27–34, 2009. doi: 10.1109/VAST.2009.5332595

## 作者简介（补译）

**Claudio D. G. Linhares** 是巴西圣保罗大学 ICMC 的博士后研究员。他分别于 2012 年、2016 年和 2020 年在巴西乌贝兰迪亚联邦大学获得计算机科学学士、硕士和博士学位。研究兴趣包括人机交互、信息可视化、网络可视化和视觉可扩展性，尤其关注医疗健康应用。

**Daniel M. Lima** 是巴西圣保罗大学 ICMC 博士生。他于 2008 年在 Piauí Federal Institute 获得信息系统学位，并于 2013 年在 ICMC/USP 获得计算机科学硕士学位。研究兴趣包括数据库、信息可视化和深度学习，尤其关注自动化、能源和医疗健康应用。

**Jean R. Ponciano** 目前是巴西 Fundação Getulio Vargas 应用数学学院博士后研究员。他分别于 2012 年、2016 年和 2020 年在巴西乌贝兰迪亚联邦大学获得计算机科学学士、硕士和博士学位。研究兴趣包括信息可视化、视觉分析、网络科学和数据流。他曾担任 IEEE Vis、EuroVis 和 ASONAM 等相关会议的程序委员会成员或外部审稿人。

**Mauro M. Olivatto** 是巴西南边境联邦大学医学生（2016–2022），并已获得护理学毕业资格，具有自 2006 年起的医院工作经验。他自 2018 年起在 Faculdade SENAC-Chapecó 担任护理技术课程讲师，并在同一机构担任急救讲师，还曾在 Escola Técnica Danoliper-2018 担任放射技术课程讲师。此外，他曾在不同机构从事病历系统相关工作，包括 Hospital Regional do Oeste、Hospital Regional São Paulo、Santa Casa de Misericórdia de São Carlos，以及以下城市的 USF（家庭健康单位）：Chapecó-SC、Xanxerê-SC、Marema-SC 和 Pinhalzinho-SC。

**Marco A. Gutierrez** 分别于 1985 年和 1995 年在巴西圣保罗大学获得电气工程学士和博士学位。他目前是圣保罗大学心脏研究所（InCor）生物医学信息学实验室主任，并当选国际健康科学信息学院院士。研究兴趣包括生物医学信号、图像处理和可视化。

**Jorge Poco** 是巴西里约热内卢 Fundação Getúlio Vargas 应用数学学院副教授。他于 2015 年在纽约大学获得计算机科学博士学位，2010 年在巴西圣保罗大学获得计算机科学硕士学位，2008 年在秘鲁国立圣奥古斯丁大学获得系统工程学士学位。研究兴趣包括数据可视化、视觉分析、机器学习和数据科学。他曾在多个程序委员会任职，包括 IEEE SciVis、IEEE InfoVis、VAST 和 EuroVis。

〔PDF 第 14 页〕

**Caetano Traina Jr.** 在巴西圣卡洛斯的圣保罗大学获得计算物理学博士学位，并于 1986 年、1982 年和 1977 年分别在该校获得计算机科学硕士和电气工程学士学位（原文将三个学位按博士、硕士、学士顺序叙述，并对应上述年份）。他是圣保罗大学圣卡洛斯分校计算机科学系正教授。研究兴趣包括复杂数据上的相似性查询、多媒体数据库、数据科学以及大数据查询与分析。他已指导这些领域的 **70 多名研究生**，并在期刊和会议上发表 **250 多篇论文**。他是巴西计算机学会、ACM 和 IEEE 计算机学会成员。

**Agma J. M. Traina** 分别于 1983 年、1987 年和 1991 年在巴西圣保罗大学获得计算机科学学士、硕士和计算应用物理学博士学位。她还于 1998–2000 年在卡内基梅隆大学计算机科学系休假担任访问研究员，从事多媒体数据库研究。自 2008 年起，她担任圣保罗大学数学与计算机科学研究所正教授。研究兴趣包括复杂数据的基于内容索引与检索、相似性查询、数据可视化、视觉数据挖掘，以及图像和视频处理。Agma 一直致力于将其研究方向的成果与医学应用相结合，以开发应用型计算系统。她是巴西计算机学会、ACM 和 IEEE 计算机学会成员。
