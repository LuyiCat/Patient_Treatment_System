# MIMIC-IV：一个可自由获取的电子健康记录数据集

**原文题名：** MIMIC-IV, a freely accessible electronic health record dataset

**作者：** Alistair E. W. Johnson^{1,2} ✉, Lucas Bulgarelli^{1}, Lu Shen^{3}, Alvin Gayles^{3}, Ayad Shammout^{3}, Steven Horng^{3}, Tom J. Pollard^{1}, Sicheng Hao^{1}, Benjamin Moody^{1}, Brian Gow^{1}, Li-wei H. Lehman^{1}, Leo A. Celi^{1,3}, Roger G. Mark^{1}

**单位：**

1. 麻省理工学院（Massachusetts Institute of Technology），美国马萨诸塞州剑桥市。
2. 病童医院（The Hospital for Sick Children），加拿大安大略省多伦多市。
3. 贝斯以色列女执事医疗中心（Beth Israel Deaconess Medical Center），美国马萨诸塞州波士顿市。

✉ 通讯邮箱：aewj@mit.edu

**文章类型：** Data Descriptor（数据描述符）

**原文版本与出处：** *Scientific Data*，(2023) 10:1；2022 年 8 月 15 日收稿，2022 年 12 月 14 日录用，2023 年 1 月 3 日发表，2023 年更正发布（corrected publication 2023）。

**DOI：** [10.1038/s41597-022-01899-x](https://doi.org/10.1038/s41597-022-01899-x)

**原文页码范围：** 所给 PDF 第 1–9 页，共 9 页；期刊页脚页码亦为 1–9。任务描述所记“30 页”与实际文件不符，本译稿按实际 PDF 完整翻译。

**版权许可：** © The Author(s) 2023, corrected publication 2023。原文依据 [Creative Commons Attribution 4.0 International License（CC BY 4.0）](http://creativecommons.org/licenses/by/4.0/) 许可发布。

> **翻译说明：** 中文为机器辅助翻译，仅供研读，以英文原文为准。数字、样本量、年份、字段名、URL 和代码标识符均按原文保留；原文中个别重复字段及数字不一致之处也未擅自更正，必要时以“译注”标明。

## 摘要

在常规临床实践中进行数字化数据采集，如今在医院中已十分普遍。这些数据包含有关患者照护及其治疗反应的宝贵信息，为研究提供了令人振奋的机会。通常，数据存储在并非为支持研究而设计的归档系统中。研究人员往往无法访问这些系统，而且系统结构以优化存储为目标，而非便于解释和分析。本文介绍 MIMIC-IV，这是一个源自贝斯以色列女执事医疗中心电子健康记录的公开数据库。可用信息包括患者测量值、医嘱、诊断、操作、治疗以及经去标识化的自由文本临床病历。MIMIC-IV 旨在支持广泛的研究和教学材料，帮助减少开展临床研究的障碍。

## Background（背景）

得益于电子健康记录系统的广泛采用，在常规临床实践中采集的数据如今已以数字形式存储于美国各地医院。尽管这些数据被广泛存储，归档系统通常并非为支持研究而设计，因而难以浏览和访问。此外，常规采集的临床数据往往零散且充满噪声，反映了其产生过程；可以理解，与提供高质量医疗相比，数据采集质量处于次要位置。

重症监护室（ICU）是数据尤其丰富的环境，因为患者需要密切监测。ICU 患者疾病通常具有急性特征，且立即干预十分重要，这也使该环境受到研究人员的高度关注。独特的是，目前已有多个公开的重症照护数据集，推动了该领域的研究。这些项目在很大程度上建立在 MIMIC 的基础上；MIMIC 是一个波形数据库，并通过纸质记录数字转录了 90 余名患者的人口统计学信息[1]。随后，由于临床信息完全来自各种数字信息系统，MIMIC-II 的样本量和信息广度显著增加[2]。更近一些，MIMIC-III 于 2015 年发表，显著扩展了 MIMIC-II，包含 40,000 余名患者的数据[3]。在 MIMIC 项目之外，还有多个其他重症照护数据集向全球研究界开放。eICU 合作研究数据库（eICU Collaborative Research Database，eICU-CRD）v2.0 包含美国本土 208 家医院的 ICU 和过渡监护病房（step-down units）共 200,859 次住院[4]。AmsterdamUMCdb 为荷兰一所学术医疗中心收治的 20,109 名不同个体的 23,106 次入院提供详尽信息[5]。HiRID 数据库包含 2008–2016 年间瑞士伯尔尼大学医院近 34,000 次入院的高分辨率数据[6,7]。HiRID 包含 712 个常规采集的生理变量，每两分钟记录一条数据。儿科重症监护（Pediatric Intensive Care，PIC）数据库源自浙江大学医学院附属儿童医院，包含 2010–2018 年间入院的 12,881 名患者和 13,941 次 ICU 住院[8]。

尽管可供研究的公开数据集不断增加令人鼓舞，但仍有若干需要改进之处。不同数据集的数据内容差异很大，各有特定优势。HiRID 包含高分辨率生理变量，eICU-CRD 覆盖数百家不同医院，而 PIC 包含儿科患者。临床实践快速演变，需要持续更新资源，才能使衍生研究保持时效性。最后，大多数数据集仅包含一种信息模态，即临床观察，而遗漏其他重要领域，例如影像、自由文本、生理波形和基因组学。

本文介绍 MIMIC-IV 的公开发布；这是一个当代电子健康记录数据集，覆盖 2008 年至 2019 年间十年的入院记录。MIMIC-IV 从多个方面补充了不断发展的公开重症照护数据集领域。第一，MIMIC-IV 具有当代性，包含 2008–2019 年的信息。第二，MIMIC-IV 纳入了新的精确数字数据源，例如电子用药管理记录。第三，MIMIC-IV 对组成数据采用模块化组织，使数据库能够与外部科室及不同数据模态相连接。

## Methods（方法）

MIMIC-IV 是贝斯以色列女执事医疗中心（BIDMC）与麻省理工学院（MIT）合作的成果。BIDMC 在常规临床照护中采集的数据经去标识化和转换后，提供给已完成人体研究培训并签署数据使用协议的研究人员。BIDMC 的机构审查委员会批准豁免知情同意，并同意共享该研究资源。总体而言，MIMIC 的创建包括三个不同步骤：数据获取、转换和去标识化。图 1 概述了数据获取、转换和去标识化过程。

### Acquisition（数据获取）

MIMIC-IV 中的大部分数据由 BIDMC 在常规临床照护及相关活动（例如监测、医疗服务提供者下单和计费）中产生并归档。这些数据最初汇集到医院安全数据仓库内的 Microsoft SQL Server 数据库。随后，通过虚拟专用网络（VPN）连接，将数据传输至 MIT 安全服务器上的 PostgreSQL 数据库系统（PostgreSQL 12.8，PostgreSQL Global Development Group）。补充数据集，例如编码系统定义（如国际疾病分类（ICD））和州死亡记录，则独立于 BIDMC 获取，并加载到位于 MIT 的 PostgreSQL 数据库中。

### Clinical cohort（临床队列）

我们获取了 BIDMC 中 2008–2019 年间所有曾入住急诊部或 ICU 的患者信息。若患者在首次就诊时未满 18 岁，或属于已知需要加强保护的人员名单，则予以排除。少数对应同一个体的病历号被合并。

为从 BIDMC 提取电子健康记录数据，我们访问了前文所述的综合数据仓库，以及重症监护单元使用的 MetaVision（iMDsoft，以色列）床旁临床信息系统。由于全院电子健康记录会将信息推送至 MetaVision（例如，HL7 集成引擎会自动同步检验结果），两个系统中的部分数据元素存在重复。数据使用 PGLoader 导出工具传输至 MIT[9]。

### External data sources（外部数据源）

临床数据通常需要外部数据源（例如编码系统）才能解释。这类系统的例子包括诊断相关组（Diagnosis Related Groups，DRG）、国际疾病分类（ICD）和医疗保健通用操作编码系统（Healthcare Common Procedure Coding System，HCPCS）。我们从公开来源获取这些参考系统，并将其纳入数据库以便分析。对于 DRG，我们加载了两个版本的编码系统：All Payer（AP-DRG）和 Medicare Severity（MS-DRG）。AP-DRG 的描述取自 MassHealth 发布的 DRG 及相关费用出版物[10]。MS-DRG 的描述取自医疗保健成本与利用项目（Healthcare Cost and Utilization Project，HCUP）工具[10]。

ICD 编码同时获取了第 9 版和第 10 版编码系统。编码取自医疗保险与医疗补助服务中心（Centers for Medicare & Medicaid Services，CMS）[11,12]。ICD 编码系统每年更新，会根据需要新增、删除或修改编码。由于 MIMIC-IV 的数据采集跨越十年，一些历史上使用过的编码后来已从最新版本中删除。为解释这些历史编码，我们首先以相应的 2020 年版本初始化 ICD 维度表，然后遍历既往版本，按顺序加入已不再存在的编码。MIMIC-IV 创建结束时，我们核实了 MIMIC-IV 中的所有 ICD 编码均在数据集中有描述。需要注意，我们对 MIMIC-IV 中所有版本和系统的 ICD 都执行了这一顺序处理，即 ICD-9-CM、ICD-9-PCS、ICD-10-CM 和 ICD-10-PCS。

### Out-of-hospital mortality（院外死亡）

由于对社会保障死亡总文件（Social Security Death Master File，SSDMF）[13]的数据质量存在担忧，我们未尝试将患者与 SSDMF 关联以确定院外死亡率。取而代之的是，我们将患者记录与马萨诸塞州生命记录与统计登记处（Massachusetts State Registry of Vital Records and Statistics）[14]进行关联。我们使用 RecordLinkage 库 v0.15[15]，通过姓名、社会安全号码和出生日期进行匹配，创建了一套自定义算法。

我们的匹配算法首先要求以下三个特征组合中至少有一个精确匹配，从而生成候选匹配列表：名字与姓氏、社会安全号码，或姓氏与出生日期。随后，我们使用模糊匹配方法对匹配质量排序。精确匹配排名最高；其次为近似匹配，其中姓名使用 Jaro-Winkler 编辑距离，社会安全号码使用 Levenshtein 编辑距离，日期使用特定于日期的编辑距离。排序后，我们依次应用一系列自定义匹配规则，直到剩下的仅是不太可能的匹配。这些自定义规则设定了将两条记录配对所需的最小距离，以及用于链接的标识符顺序。我们的目标是在链接过程中最大化灵敏度。

在 BIDMC 电子健康记录中最初的 590,325 名不同个体中，我们的初始候选列表为 150,832 名不同个体产生了 717,092 条链接，即 25.6% 的个体具有潜在匹配。最终，我们将 150,832 名不同个体中的 65,805 人（43.6%）与州死亡记录关联。大多数链接通过姓氏、出生日期和社会安全号码的精确匹配完成（51,022/65,803，77.5%）。匹配数量第二多的方式是姓氏和出生日期精确匹配、名字近似匹配（11,634/65,803，17.7%）。其余匹配均匀分布于其他规则；这些规则通常要求一个高基数标识符（例如姓氏和出生日期）精确匹配，同时另一个标识符近似匹配。

> **译注：** 原文此处最终链接人数写作 65,805，而随后两个比例的分母均写作 65,803。上述数字均按原文保留，未作推算或修改。

### Transformation（转换）

我们使用自定义结构化查询语言（Structured Query Language，SQL）脚本，将数据转换为最终的 MIMIC 结构。在此过程中遵循两项原则。第一，力求保持与 MIMIC-III 的向后兼容性。第二，尽量减少处理，使发布的数据尽可能贴近临床实践中记录的数据。

MIMIC-IV 采用关系型结构，预定义关系存储于各表和各列之间。数据分为三个模块：`hosp`、`icu` 和 `note`。这些模块在用途上类似于数据库组织中的模式（schema），因为它们有助于人们理解底层数据结构。从概念上讲，一个模块包含来源或内容相似的信息子集（图 2）。MIMIC-IV 中的模块包括 `hosp`、`icu` 和 `note`。模块化结构旨在使 MIMIC-IV 未来能够与来自其他科室、具有不同信息模态的数据进行链接。

入院/出院/转科（admission/discharge/transfer，ADT）记录与其他全院数据一起置于 `hosp` 模块，例如实验室检验值、微生物培养、药物医嘱以及源自医院计费实践的管理数据。需要注意，虽然大多数信息在 BIDMC 采集，但也有部分信息由门诊诊所转至 BIDMC。

`icu` 模块包含在 ICU 床旁记录的数据，包括静脉输注、患者排出量、图表记录的观察值以及正在进行的操作的文档。`note` 模块包含出院小结和放射学报告。为支持将自由文本病历与结构化信息配对，我们为每种病历类型创建了单一的实体—属性—值（entity-attribute-value）表。例如，`radiology_detail` 表包含通常随放射学报告采集的定量信息。

创建完成后，按照 RFC-4180 备忘录将各表导出为逗号分隔值（comma separated value，CSV）文件，以便共享和复用[16]。

### Deidentification（去标识化）

《健康保险流通与责任法案》（Health Insurance Portability and Accountability Act，HIPAA）的安全港（Safe Harbor）条款规定了 18 类标识符（例如姓名、地点、序列号和年龄），数据集必须移除这些标识符才能被视为已去标识化。去标识化后，数据可在最初采集和处理所涉及的受管辖实体之外共享。我们开发了自定义算法来查找并移除 HIPAA 标识符。

我们使用查找表，为患者随机分配唯一标识符 `subject_id`，为住院事件随机分配唯一标识符 `hadm_id`。日期通过患者级别的偏移进行扰动。该偏移可保留同一患者两个时间点之间的间隔。

最后，我们组合了两种已发表的自由文本 PHI 移除算法[17,18]。如果任一算法将某个实体识别为受保护健康信息（protected health information，PHI），该实体就会从数据库中移除，并替换为三个连续下划线（“___”）。我们将此方法应用于 `note` 模块中的自由文本临床病历，以及结构化数据中的自由文本元素（例如注释字段）。我们通过全面的人工审查验证去标识化方法，并在可能的情况下创建详尽的允许列表，在发布前过滤数据。

## Data Records（数据记录）

MIMIC-IV 通过 PhysioNet 提供访问[19]。MIMIC-IV 中的 `hosp` 和 `icu` 模块可在 PhysioNet 的 MIMIC-IV 项目中获取[20]。`note` 模块可从 PhysioNet 的“MIMIC-IV-Note: Deidentified free-text clinical notes”项目获取[21]。

表 1 汇总了 MIMIC-IV 中 ICU 患者的人口统计学资料。图 3 展示了一名患者的过程：因心脏骤停入住 ICU，出院至普通病房，进入手术室，术后按计划再次入住 ICU，最终出院回家。

**表 1.** MIMIC-IV v2.2 中入住重症监护室（ICU）患者的人口统计学资料。

| 项目 | 医院入院 / 住院（Hospital admissions） | ICU 入院 / 住院（ICU admissions） |
|---|---:|---:|
| 住院次数（Number of stays） | 431,231 | 73,181 |
| 不同患者数（Unique patients） | 180,733 | 50,920 |
| 年龄，均值（SD） | 58.8（19.2） | 64.7（16.9） |
| 女性行政性别，n（%） | 224,990（52.2） | 32,363（44.2） |
| 保险，n（%） |  |  |
| Medicaid（医疗补助） | 41,330（9.6） | 5,528（7.6） |
| Medicare（医疗保险） | 160,560（37.2） | 33,091（45.2） |
| Other（其他） | 229,341（53.2） | 34,562（47.2） |
| 住院时长，均值（SD） | 4.5（6.6） | 11.0（13.3） |
| 院内死亡（率），n（%） | 8,974（2.1） | 8,519（11.6） |
| 一年死亡（率），n（%） | 106,218（24.6） | 28,274（38.6） |

> **译注：** 表头及各行按原文译出。原文“Number of stays”和“Female Administrative Gender”等计数与百分比分母对应住院记录，而不是将“Unique patients”误作各行百分比的分母；本译文未重新计算。

### 医院模块（`hosp`）

`hosp` 模块存储有关患者转科、计费事件、药物处方、用药管理、实验室检验值、微生物学测量和医疗服务提供者医嘱的信息。所有表中均有 `subject_id` 列，可链接至 `patients` 表中的患者人口统计学信息。所有表中也均有 `hadm_id` 列，表示单次住院；没有 `hadm_id` 的行对应住院就诊之外采集的数据。大多数表无需与其他表交叉链接即可解释。包含 `item_ids` 的表是例外，必须链接到以 `d_` 为前缀的维度表，才能获得人类可理解的 `item_ids` 描述。其他表，例如 `emar` 和 `poe`，可与“detail”表（`emar_detail` 和 `poe_detail`）链接，后者为每一行提供附加信息。

### 患者追踪（Patient tracking）

患者人口统计学信息和院内流动由三张表描述：`patients`、`admissions` 和 `transfers`。每名不同患者均分配有 `subject_id`，且 `patients` 表每行具有唯一的 `subject_id`。`patients` 表提供患者的行政性别、年龄和死亡日期。

为适当去除患者住院确切日期的标识，`patients` 表包含 `anchor_year` 列。该列将 `patients` 表中存储的数据“锚定”到其去标识化时间线中的某一年（例如 2150 年）。在这个去标识化年份，患者年龄由 `anchor_age` 列提供，实际入院的大致年份由 `anchor_year_group` 列提供。例如，如果一名患者的 `anchor_age` 为 50，`anchor_year` 为 2150，那么该患者在 2150 年为 50 岁。继续此例，如果该患者的 `anchor_year_group` 为 2011–2013，那么我们知道，发生在去标识化年份 2150 年（即 `anchor_year`）的任何住院，实际上发生于 2011 年至 2013 年之间的某个时间，并且在此期间其年龄为 50 岁。MIMIC-IV 加入 `anchor_year_group` 列，是为了支持纳入医疗实践随时间变化的分析。

最后，患者死亡日期可在 `dod` 列中获得。死亡日期以患者最后一次出院后一年为审查截止点。因此，死亡日期为空表示患者至少在该时间点仍然存活。不能使用 MIMIC-IV 推断一年之后的患者死亡情况。大多数患者死亡信息来自医院记录，即患者在 BIDMC 或其附属机构内死亡时获得。

### 管理（Administration）

`hosp` 模块中的三张表提供与管理相关的信息：`services`、`poe` 和 `poe_detail`。`services` 表提供患者住院所属医院相关服务的信息。`poe` 和 `poe_detail` 表包含医疗服务提供者医嘱录入（provider order entry，POE）系统中下达的医嘱。医院使用 POE 系统下达与诊断、影像、会诊和治疗相关的医嘱。通常，`poe` 表提供检查（例如 X 射线研究）、药物医嘱或营养医嘱的日期和时间，但对医嘱本身提供的细节有限。

### 计费（Billing）

计费信息存储于 `diagnoses_icd`、`procedures_icd`、`drgcodes` 和 `hcpcsevents` 表。`diagnoses_icd` 表包含代表本次住院的编码诊断，这些诊断由受训专业人员在审阅已签署的患者病历后确定。`diagnoses_icd` 表的本体为《国际疾病分类第九版临床修订本》（ICD-9-CM）诊断和《ICD 第十版临床修订本》（ICD-10-CM）诊断。ICD 编码的定义由 `d_icd_diagnoses` 表提供。单次医院就诊最多可计费 39 项诊断，`seq_num` 提供诊断的近似排序。然而，计费部门几乎没有动力确保 `seq_num` 是诊断重要性的完美等级排序，因此在研究中使用 `seq_num` 时应谨慎。计费操作采用类似的表结构，存储于 `procedures_icd` 表，编码描述由 `d_icd_procedures` 表提供。

诊断使用 ICD-9-CM 或 ICD-10-CM 本体记录，而操作使用 ICD-9-PCS 或 ICD-10-PCS 本体记录。由于这些本体在 MIMIC-IV 整个数据采集期间不断更新，`d_icd_diagnoses` 和 `d_icd_procedures` 表包含 2008–2019 年期间任意时点有效的所有编码。

诊断相关组（DRG）是用于为一次住院分配总体费用的可计费编码。DRG 编码存在多种本体，`drg_type` 列存储给定行所用的本体。最后的计费表是 `hcpcsevents` 及其关联维度表 `d_hcpcsevents`。`hcpcsevents` 表记录医院为所提供服务收取的费用，例如机械通气或 ICU 照护。

### 测量（Measurement）

来自患者来源标本的测量可在 `microbiologyevents` 和 `labevents` 表中获得，`d_labitems` 表提供 `labevents` 表中概念的定义。与微生物学测量相比，实验室测量的结构更简单，尽管两者都涉及患者来源的标本，例如血液。单个标本通常会进行多项测量，在 `labevents` 表中由 `specimen_id` 列、在 `microbiologyevents` 中由 `micro_specimen_id` 列加以区分。例如，对同一样本进行的血气测量将共享相同的 `specimen_id`，其中一个概念用于指定标本类型（动脉、静脉等）。

微生物学测量存储于单张表中，各列专门用于特定领域的概念。测量遵循标本、生物体、分离株、抗生素和稀释度的有向层级。为简化这些数据的分析，层级中较高元素（例如标本和生物体）会针对较低元素（例如抗生素和稀释度）重复出现。微生物培养通常会向照护提供者报告中期结果，但本表不捕获这些信息；本表仅提供在 `storetime` 记录的微生物培养最终解释。

最后，`omr` 表提供患者在线病历（Online Medical Record，OMR）中的信息。OMR 是一个通用系统，用于记录患者在 BIDMC 附属机构就诊的信息。截至 MIMIC-IV v2.2，`omr` 表包含五种测量的数据：血压、身高、体重、体重指数和估算肾小球滤过率（estimated glomerular filtration rate，eGFR）。这些值可来自住院和门诊就诊，并且在许多情况下可获得患者住院前的“基线”值。

### 药物（Medication）

`hosp` 模块中有四张表跟踪药物处方和用药管理：`prescriptions`、`pharmacy`、`emar` 和 `emar_detail`。`prescriptions` 和 `pharmacy` 表旨在一起使用：`prescriptions` 包含医疗服务提供者下达的医嘱，`pharmacy` 存储有关所处方制剂的详细信息。并非所有处方制剂都与 `pharmacy` 表中的条目相关联。

另外两张药物相关表 `emar` 和 `emar_detail` 源自电子用药管理记录（electronic Medicine Administration Record，eMAR）。eMAR 系统要求在给药时扫描患者腕带和药物条码，并于 2014–2016 年间在整个 BIDMC 部署。到 2016 年，医院所有单元均已部署 eMAR 系统，因此预计 2016 年以后的所有住院在 eMAR 中都有记录。与存储用药请求的 `prescriptions` 表不同，eMAR 系统记录实际给药。`emar` 表每次给药对应一行，`emar_id` 唯一标识各行，`emar_seq` 是按时间顺序对事件排序的单调递增整数。`poe_id` 和 `pharmacy_id` 列允许分别链接至 `poe` 和 `pharmacy` 表。重要的是，`emar` 中的每一行都链接至 `emar_detail` 中的一行或多行。由于工作流程中必须扫描每个处方制剂剂量，若给药 200 mg、而处方制剂剂量为 100 mg，则会在 `emar_detail` 中产生三行：一行对应总体给药（其 `parent_field_ordinal` 值缺失），另外两行对应每次扫描的处方制剂剂量（`parent_field_ordinal` 值递增）。描述整个给药事件的列，例如 `complete_dose_not_given` 和 `dose_due`，仅存在于主行。大多数列涉及各个处方制剂剂量（`dose_given`、`product_description` 等），并且仅存在于处方制剂剂量行。

图 4 展示了单名患者在 `emar`、`emar_detail`、`prescriptions` 和 `inputevents` 表中的互补信息。

### ICU 模块（`icu`）

MetaVision 临床信息系统（iMDsoft，以色列）是 ICU 患者数据的来源。在 MIMIC-IV 的数据采集期间，MetaVision 是 ICU 中唯一使用的临床信息系统。`icu` 模块中的表包括 `chartevents`、`d_items`、`datetimeevents`、`icustays`、`inputevents`、`outputevents` 和 `procedureevents`。`icu` 模块采用星型模式，所有事件表均引用 `d_items` 来定义 `itemid`，并引用 `icustays` 来定义 `stay_id`。

`stay_id` 列是 `icustays` 表的主键，因此每行均唯一。ICU 住院由患者院内流动的管理记录定义，也就是说，`icustays` 表源自 `hosp` 模块中的 `transfers` 表。ICU 住院通过将物理位置匹配至 ICU 成本中心的查找表来识别。每次对应 ICU 住院的转科都会分配一个 `stay_id`，连续转科会合并为同一个 `stay_id`。`icustays` 表为每次 ICU 住院提供入院时间（`intime`）和出院时间（`outtime`）。重要的是，如果两次 ICU 住院之间发生向非 ICU 病房的转科，则两次住院将分别分配唯一的 `stay_id`。

在 `icu` 模块中，每个记录项目通常俗称为一个“事件”，事件根据底层数据类型分组到不同表中。对应日期的事件（例如上次透析时间）存储于 `datetimeevents`，其中 `value` 列对应日期。连续输注和推注输注在 `inputevents` 中提供，包含 `starttime`、`endtime`、`rate` 和 `amount`。患者排出量记录于 `outputevents`，在单个 `charttime` 对应一个数值。`procedureevents` 表捕获具有 `starttime` 和 `endtime` 的过程，包括机械通气等器官支持治疗。最后，`chartevents` 是所有事件表中最大的一张，充当床旁记录的汇总表。`chartevents` 中每行都有 `charttime`（表示测量相关的时间）和 `value` 列（存储记录值）。所有事件表均包含患者 `subject_id`、`hadm_id` 和 `stay_id`，以及 `storetime`（表示测量经床旁工作人员验证的时间）。

### 病历模块（`note`）

`note` 模块包含经去标识化的自由文本临床病历。病历组织为两张表：`discharge` 和 `radiology`。`discharge` 表中的出院小结是深入详尽的病历，概述患者在给定住院期间的病史和诊疗过程。出院小结分为多个部分，包括主诉、现病史、既往史、简要住院过程、体格检查和出院诊断。作为去标识化过程的一部分，社会史（Social History）和出院指导（Discharge Instructions）部分已被移除。这些部分通常包含社会和后勤信息，与医疗照护无关，但与其他部分相比带来更高的再识别风险。与每份病历相关的辅助信息存储于带“`_detail`”后缀的实体—属性—值表中。对于出院小结，这些数据可在 `discharge_detail` 表中获得。

`radiology` 表包含针对所执行影像检查的放射科医生报告。放射学报告覆盖多种影像模态，包括 X 射线、计算机断层扫描、磁共振成像（MRI）和超声。放射学报告遵循结构化报告最佳实践，并设有专门部分说明影像检查的适应证、对比、发现和印象。对于更深入的影像扫描（例如全身 MRI），报告可能按照所检查的身体系统组织发现。关联的 `radiology_detail` 表提供放射学检查的编码本体，以及每次检查的现行操作术语（current procedural terminology，CPT）编码。如果报告存在增补（addendum），`radiology_detail` 会提供关联的 `note_id`。

### 在早期 MIMIC 版本基础上构建

MIMIC-IV 在许多方面与早期版本的 MIMIC 相似。MIMIC-III 和 MIMIC-IV 中同名的表大体兼容。这些相似性有助于确保代码和分析能够从基于早期数据库版本开发的研究中延续使用。表 2 汇总了从 MIMIC-III 过渡到 MIMIC-IV 的用户需注意的主要变化。

重要的是，MIMIC-IV 已重新生成所有患者标识符。因此，即使 MIMIC-III 和 MIMIC-IV 的数据采集期存在重叠（特别是 2008–2012 年），也无法使用 `subject_id` 等标识符跨数据库链接患者。为支持跨越 MIMIC-III（2002–2008 年）和 MIMIC-IV（2008–2019 年）时期的研究，我们发布了 MIMIC-III 临床数据库 CareVue 子集[22]。CareVue 子集仅包含 MIMIC-III 中不在 MIMIC-IV 内的患者。

**表 2.** MIMIC-III v1.4 与 MIMIC-IV v2.2 之间的主要变化。

| MIMIC-IV 表 | 变化说明 |
|---|---|
| `emar`、`emar_detail`、`ingredientevents`、`omr`、`poe`、`poe_detail`、`pharmacy` | 仅存在于 MIMIC-IV 的新表。 |
| `labevents` | 新增以下列：`storetime`、`specimen_id`、`ref_range_lower`、`ref_range_upper`、`priority` 和 `comments`。 |
| `microbiologyevents` | 新增以下列：`micro_specimen_id`、`test_seq`、`storedate`、`storetime`、`test_name`、`test_name`、`quantity` 和 `comments`。 |
| `labevents` | 新增以下列：`storetime`、`specimen_id`、`ref_range_lower`、`ref_range_upper`、`priority` 和 `comments`。 |
| `hcpcsevents`、`d_hcpcs` | 替换 `cptevents` 和 `d_cpt` 表。 |
| `prescriptions` | 由于现在可获得相关时间，`starttime` 和 `endtime` 列替换了 `startdate` 和 `enddate`。 |
| `prescriptions` | 移除 `drug_name_generic` 和 `drug_name_poe` 列。 |
| `prescriptions` | 新增 `pharmacy_id`、`form_rx` 和 `pharmacy_id` 列。 |
| `inputevents` | 重命名；等同于 MIMIC-III 中的 `inputevents_mv`。`inputevents_cv` 已移除。 |
| `procedureevents` | 重命名；等同于 MIMIC-III 中的 `procedureevents_mv`。 |
| `icustays` | 单元级标识符 `icustay_id` 已替换为基于位置的通用标识符 `stay_id`。`stay_id` 用于识别在单一位置停留的一段时间。 |

> **译注：** 原文表 2 中 `labevents` 的变化行重复出现，`microbiologyevents` 行中的 `test_name` 重复，`prescriptions` 的新增列中 `pharmacy_id` 也重复；表中的 `d_hcpcs` 同样按原文保留。未据此修正原文。

## Technical Validation（技术验证）

MIMIC-IV 的创建遵循科学计算最佳实践[23]。一个由科学家和临床医生组成的跨学科团队在开发过程中评估 MIMIC-IV、进行代码审查，并使用工单系统跟踪问题。代码使用版本控制软件管理。数据转换由单一、可复现的构建脚本执行。构建过程的验证评估了数据完整性、数据一致性和去标识化。开发期间创建了单元测试来执行这些检查。

完整性检查用于确保数据库结构的完整性。例如，一个简单的单元测试会验证 `diagnoses_icd` 中的每个诊断编码均存在于关联维度表 `d_icd_diagnoses` 中。另一项检查会确保每张包含患者数据的表都在 `patients` 表中有对应条目。对于具有 `hadm_id` 列的表，也使用 `admissions` 表执行类似的完整性检查。

一致性检查用于确认数据中的信息与已知事实相符。例如，几乎所有 ICU 住院都应有计费诊断。因此，我们的测试框架要求 `icustays` 表中至少 99% 的 `hadm_id` 存在于 `diagnoses_icd` 表中。类似地，我们核实了 `icustays` 表中 99% 的 ICU 住院在 `chartevents` 表中至少有一次心率测量。我们还将 MIMIC-IV 与早期版本的 MIMIC 进行了比较（例如，核实 `labevents` 表中一部分 `itemid` 与 MIMIC-III v1.4 中的值匹配）。

去标识化检查用于确认去标识化流程已成功应用于数据集。例如，测试会提取某张表中某一列的所有唯一值，并验证每个值均存在于人工整理的允许列表中。其他检查试图验证日期已被扰动，以及种族等敏感属性已得到充分聚合。

## Usage Notes（使用说明）

MIMIC-IV 包含大量有关临床照护的信息。与数据库早期版本一样，我们预计其具有广泛的下游用途，包括研究、教育和技术开发。

### Access（访问）

有兴趣访问 MIMIC-IV 的个人必须完成一项涉及人类参与者的研究培训课程，并签署数据使用协议（DUA）。DUA 要求用户充分保护数据集、不得试图重新识别个体、不得共享数据，并报告与去标识化有关的问题。

### Derived tables（派生表）

MIMIC 代码库（MIMIC Code Repository）最初为 MIMIC-III 创建，旨在使研究人员能够共享和复用代码[24]。例如，该代码库包含用于提取具有临床意义的信息子集的 SQL 脚本，例如血气、通气设置和血管加压药治疗。我们将继续把 MIMIC 代码库用于 MIMIC-IV[25]。将 MIMIC-IV 数据加载到多种关系数据库管理系统（例如 PostgreSQL、MySQL 和 Google BigQuery）的脚本已经提供。此外，许多现有的 MIMIC-III 代码已迁移至 MIMIC-IV。

在可能的情况下，我们已使 MIMIC-IV 以及由 MIMIC 代码库中的代码生成的重组数据可直接在云端查询。我们还以可执行文档（例如 Jupyter Notebooks、RMarkdown）的形式分享了示例分析和教程。除 MIMIC 代码库之外，我们还发布了可完整复现一项已发表 MIMIC-IV 研究的源代码，希望这能成为未来研究的模板[26]。

## Code availability（代码可用性）

由于涉及敏感患者信息，无法公开完整构建过程。我们的去标识化方法将基于规则的方法与神经网络相结合。基于规则的方法已发表并公开可用[27]。神经网络也已公开可用，并在另一篇文献中进行了描述[18]。详细描述数据库的在线文档位于 [https://mimic.mit.edu](https://mimic.mit.edu)。生成该文档的源代码开放供贡献[28]。

**出版时间：** 2022 年 8 月 15 日收稿；2022 年 12 月 14 日录用；2023 年 1 月 3 日发表。

## 图注

**图 1.** MIMIC 开发过程概述。数据来自 BIDMC 数据仓库、ICU 信息系统（MetaVision）和外部来源（“获取”）。结构化查询语言（SQL）脚本将各种数据源合并为单一模式（“转换”）。最后，应用去标识化算法，从重新格式化的模式中有选择地移除受保护健康信息。MIMIC-IV 中包含的各表位于图的最右侧，并按其所属模块列出。在 MIMIC 代码库（MIMIC Code Repository）上提出的问题会得到评估，并在适当情况下用于改进构建过程。

*图内文字未逐项识别。*

**图 2.** MIMIC-IV 采用模块化结构。各模块可通过 `subject_id`、`hadm_id` 以及经去标识化的日期和时间等标识符链接。图中展示了每个模块的示例内容。

*图内文字未逐项识别。*

**图 3.** 单名患者住院期间 MIMIC-IV 内数据的可视化：`hadm_id` 28503629。三个垂直堆叠的面板突出显示可用信息的多样性。顶部面板显示生命体征：请注意，由于使用目标温度管理，ICU 住院开始时体温的数据采集频率要高得多。中间面板显示来自多个来源的操作，包括计费信息、医疗服务提供者医嘱录入系统以及 ICU 信息系统。底部面板显示患者的实验室测量值。请注意，频繁的生命体征仅在患者位于 ICU 时可用，而实验室测量在其整个住院期间均可获得。

*图内文字未逐项识别。*

**图 4.** 单名患者住院期间 MIMIC-IV 中记录的药物信息可视化：`hadm_id` 28503629。带注释的灰色线表示患者整个住院期间所在的照护单元。推注药物以标记表示，连续输注以线表示，剂量范围以填充框表示。例如，在住院第 5 天，患者有两项有效的肝素处方（一项为 1600–3500 单位肝素，棕色填充框；另一项为 1000 单位肝素，带三角形的粉色线）。此外，在第 5 天，根据 eMAR，患者继续接受肝素（橙色圆形），并即将转至内科/心脏病学过渡病房。

*图内文字未逐项识别。*

## References（参考文献，英文原文）

1. Moody, G. B. & Mark, R. G. A database to support development and evaluation of intelligent intensive care monitoring. In *Computers in Cardiology 1996*, 657–660 (IEEE, 1996).
2. Saeed, M. et al. Multiparameter intelligent monitoring in intensive care ii (MIMIC-II): a public-access intensive care unit database. *Critical care medicine* 39, 952 (2011).
3. Johnson, A. E. et al. MIMIC-III, a freely accessible critical care database. *Scientific data* 3, 1–9 (2016).
4. Pollard, T. J. et al. The eICU collaborative research database, a freely available multi-center database for critical care research. *Scientific data* 5, 1–13 (2018).
5. Thoral, P. J. et al. Sharing ICU patient data responsibly under the society of critical care medicine/european society of intensive care medicine joint data science collaboration: the amsterdam university medical centers database (AmsterdamUMCdb) example. *Critical care medicine* 49, e563 (2021).
6. Hyland, S. L. et al. Early prediction of circulatory failure in the intensive care unit using machine learning. *Nature medicine* 26, 364–373 (2020).
7. Faltys, M. et al. Hirid, a high time-resolution ICU dataset (version 1.1.1). PhysioNet (2021).
8. Zeng, X. et al. PIC, a paediatric-specific intensive care database. *Scientific data* 7, 1–8 (2020).
9. Fontaine, D. PGLoader. ver. 3.6.2. https://github.com/dimitri/pgloader (2020).
10. MassHealth. Special notices for acute hospitals. https://www.mass.gov/service-details/special-notices-for-acute-hospitals (2020).
11. for Medicare & Medicaid Services, C. ICD-9-CM Diagnosis and Procedure Codes: Abbreviated and Full Code Titles. https://www.cms.gov/Medicare/Coding/ICD9ProviderDiagnosticCodes/codes (2020).
12. for Medicare & Medicaid Services, C. ICD-10. https://www.cms.gov/Medicare/Coding/ICD10 (2020).
13. Levin, M. A., Lin, H.-M., Prabhakar, G., McCormick, P. J. & Egorova, N. N. Alive or dead: Validity of the social security administration death master file after 2011. *Health Serv Res* 51, 24–33 (2019).
14. Mass.gov. Registry of Vital Records and Statistics (RVRS). https://www.mass.gov/orgs/registry-of-vital-records-and-statistics (2022).
15. de Bruin, J. et al. J535d165/recordlinkage: Release v0.15. Zenodo https://doi.org/10.5281/zenodo.6470616 (2022).
16. Shafranovich, Y. Common Format and MIME Type for Comma-Separated Values (CSV) Files. https://datatracker.ietf.org/doc/html/rfc4180.
17. Neamatullah, I. et al. Automated de-identification of free-text medical records. *BMC medical informatics and decision making* 8, 1–17 (2008).
18. Johnson, A. E. W., Bulgarelli, L. & Pollard, T. J. Deidentification of free-text medical records using pre-trained bidirectional transformers. In *Proceedings of the ACM Conference on Health, Inference, and Learning*, 214–221 (2020).
19. Goldberger, A. L. et al. Physiobank, physiotoolkit, and physionet: components of a new research resource for complex physiologic signals. *circulation* 101, e215–e220 (2000).
20. Johnson, A. E. W. et al. MIMIC-IV (latest version). PhysioNet https://doi.org/10.13026/07hj-2a80 (2022).
21. Johnson, A. E. W. et al. MIMIC-IV-Note: Deidentified free-text clinical notes (latest version). PhysioNet https://doi.org/10.13026/1cjn-2370 (2022).
22. Johnson, A. E. W., Pollard, T. J. & Mark, R. G. MIMIC-III clinical database carevue subset (version 1.4). PhysioNet https://doi.org/10.13026/8a4q-w170 (2022).
23. Wilson, G. et al. Best practices for scientific computing. *PLoS biology* 12, e1001745 (2014).
24. Johnson, A. E. W., Stone, D. J., Celi, L. A. & Pollard, T. J. The mimic code repository: enabling reproducibility in critical care research. *Journal of the American Medical Informatics Association* 25, 32–39 (2018).
25. Johnson, A. E. W. et al. MIT-LCP/mimic-code: MIMIC Code v1.4.2. Zenodo https://doi.org/10.5281/zenodo.3233003 (2019).
26. Johnson, A. E. W. alistairewj/mimic-iv-aline-study: MIMIC-IV aline study v0.1. Zenodo https://doi.org/10.5281/zenodo.5579577 (2021).
27. Douglass, M., Long, W. J., Neamatullah, I. & wei Lehman, L. Deidentification software package. PhysioNet https://doi.org/10.13026/C20M3F (2007).
28. Pollard, T. J. et al. MIT-LCP/mimic-website: MIMICWebsite v1.0. Zenodo https://doi.org/10.5281/zenodo.7373912 (2022).

## Acknowledgements（致谢）

MIMIC-IV 的创建得到美国国家卫生研究院（National Institutes of Health）资助（grant NIH-R01-EB017205）。作者还感谢 Carolyn Conti 及贝斯以色列女执事医疗中心的工作人员对数据库开发的支持。我们还要感谢 Erin Hong 和 Tianshu Feng 协助创建图 1。

## Author contributions（作者贡献）

A.E.W.J.、L.B. 和 T.J.P. 构建了 MIMIC-IV 数据库。L.S.、A.G.、A.S.、S.H.、B.G. 和 S.H. 支持源数据提取。A.E.W.J.、S.H. 和 B.G. 验证了构建过程并编写了在线文档。所有作者都对数据库开发过程提出意见，并参与论文撰写。

## Competing interests（利益冲突）

作者声明不存在相互竞争的利益。

## Additional information（附加信息）

**通讯与材料索取：** 应致函 A.E.W.J.。

**重印与许可：** 重印和许可信息可在 [www.nature.com/reprints](http://www.nature.com/reprints) 获取。

**出版者声明：** Springer Nature 对已发表地图中的管辖权主张和机构隶属关系保持中立。

**开放获取：** 本文依据 Creative Commons Attribution 4.0 International License 许可发布。该许可允许以任何媒介或格式使用、共享、改编、分发和复制，前提是适当注明原作者和来源、提供 Creative Commons 许可链接，并说明是否作出修改。除非材料的署名行另有说明，本文中的图像或其他第三方材料均包含在本文的 Creative Commons 许可中。如果材料未包含在本文的 Creative Commons 许可中，且您的预期使用不被法规允许或超出许可范围，则需要直接从版权持有人处获得许可。要查看该许可副本，请访问 [http://creativecommons.org/licenses/by/4.0/](http://creativecommons.org/licenses/by/4.0/)。

© The Author(s) 2023, corrected publication 2023.
