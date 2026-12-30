# 两病种纵向小数据集

本数据集从 MIMIC-IV 3.1 与 MIMIC-IV-Note 2.2 抽取，用于心力衰竭（HF）与 2 型糖尿病（T2DM）的病历抽取试点、事件时间线验证和 E-R 图重构。

## 1. 范围与规模

- 患者：40 名，HF 20 名，T2DM 20 名。
- 住院：149 条目标病种主诊断住院；HF 75 条，T2DM 74 条。
- 每条住院的原始结构化记录：诊断、操作、检验、微生物、处方、药房、eMAR、eMAR 明细、转科、服务、转诊。
- 文本：134 条 discharge 记录，358 条 radiology 记录，覆盖目标住院。
- 本批范围限定为目标病种主诊断住院。其余住院记录留待后续扩展。

## 2. 病种与纳入规则

| 病种 | 编码范围 | 患者纳入条件 |
|---|---|---|
| HF | ICD-9-CM：`428*`；ICD-10-CM：`I50*`、`I11.0`、`I13.0`、`I13.2` | 至少 2 条以 HF 为主诊断的住院；年龄 ≥18；T2DM 主诊断住院为 0 条。 |
| T2DM | ICD-9-CM：`250x0`、`250x2`；ICD-10-CM：`E11*` | 至少 2 条以 T2DM 为主诊断的住院；年龄 ≥18；HF 主诊断住院为 0 条。 |

- “主诊断”取 `diagnoses_icd.seq_num = 1`。
- 两组患者互斥；同一患者的其他诊断保留，供共病与鉴别分析使用。
- 抽样要求：每位患者至少有 2 条带 discharge 记录的目标住院。
- 分层：每组 7 名仅含 ICD-9 目标编码的患者、7 名仅含 ICD-10 目标编码的患者、6 名同时含两版编码的患者。
- 随机种子：HF `20261226`；T2DM `20261227`。
- 完整编码清单见 `disease_codes.csv`（HF 47 条，T2DM 136 条，共 183 条；列名与 `ref.disease_code` 对齐）。

## 3. 数据构成

| 文件 | 行数 | 说明 |
|---|---:|---|
| `cohort_patients.csv` | 40 | 每名患者一行：病种、编码版本组、年龄、性别、目标住院数、文本数、首末目标住院时间。 |
| `target_admissions.csv` | 149 | 目标病种主诊断住院：病种、主诊断编码、编码版本。 |
| `patients.csv` | 40 | MIMIC-IV 患者原始字段。 |
| `admissions.csv` | 149 | 目标住院的 MIMIC-IV 住院原始字段。 |
| `diagnoses_icd.csv` | 2,464 | 目标住院的全部诊断编码。 |
| `procedures_icd.csv` | 246 | 目标住院的全部操作编码。 |
| `labevents.csv` | 33,918 | 目标住院的检验事件。 |
| `microbiologyevents.csv` | 570 | 目标住院的微生物检验。 |
| `prescriptions.csv` | 8,036 | 目标住院的用药医嘱。 |
| `pharmacy.csv` | 7,254 | 目标住院的药房记录。 |
| `emar.csv` | 21,268 | 目标住院的用药管理记录。 |
| `emar_detail.csv` | 44,401 | 目标住院的 eMAR 明细。 |
| `services.csv` | 165 | 目标住院的科室服务变更。 |
| `transfers.csv` | 550 | 目标住院的转科记录。 |
| `discharge.csv` | 134 | 目标住院的出院小结。 |
| `radiology.csv` | 358 | 目标住院的放射报告。 |
| `d_labitems.csv` | 1,650 | 检验项目字典。 |
| `d_icd_diagnoses.csv` | 761 | 样本诊断编码的字典。 |
| `d_icd_procedures.csv` | 165 | 样本操作编码的字典。 |
| `disease_codes.csv` | 183 | 两病种主诊断编码定义，列名对齐 `ref.disease_code`。 |
| `summary.csv` | 2 | 两病种的汇总统计。 |
| `manifest.csv` | 20 | 文件行数、列数、来源数据集与来源表。 |

## 4. 样本概况

| 病种 | 患者 | 目标住院 | discharge | radiology | 平均年龄 | 女 / 男 | ICD-9 / ICD-10 / 混合 |
|---|---:|---:|---:|---:|---:|---:|---:|
| HF | 20 | 75 | 67 | 182 | 67.8 | 7 / 13 | 7 / 7 / 6 |
| T2DM | 20 | 74 | 67 | 176 | 63.3 | 5 / 15 | 7 / 7 / 6 |
| 合计 | 40 | 149 | 134 | 358 | — | 12 / 28 | 14 / 14 / 12 |

- 患者年龄取自 `patients.anchor_age`。
- 住院时长均值 6.35 天，中位数 4.24 天，范围 0.64–34.20 天。
- discharge 字符数 4,163–24,883；radiology 字符数 196–6,706。

## 5. 文本覆盖

- discharge：134 份，覆盖 134 条目标住院与 40 名患者。
- radiology：358 份，覆盖 120 条目标住院与 40 名患者。
- 每名患者的文本数见 `cohort_patients.csv` 的 `n_discharge_notes` 与 `n_radiology_notes`。
- 文本覆盖差异保留在原始覆盖关系中；后续抽取实验可以将“仅有结构化记录”的住院作为文本覆盖差异测试。
- 本批纳入 discharge 与 radiology 主表。MIMIC-IV-Note 的 detail 表属于后续扩展材料。

## 6. 字段与来源

- 原始表字段保持 MIMIC-IV / MIMIC-IV-Note 的列名与行粒度。
- 新增文件：
  - `cohort_patients.csv`：按病种与患者汇总的派生表。
  - `target_admissions.csv`：目标住院及主诊断标签。
  - `disease_codes.csv`：两病种 ICD 编码定义。
  - `summary.csv`：病种汇总。
- 原始键保留：`subject_id`、`hadm_id`、`labevent_id`、`emar_id`、`pharmacy_id`、`poe_id`、`note_id` 等。
- 诊断与操作字典分别按样本中出现的编码过滤；`d_labitems.csv` 保留完整字典。
- 文本的 `text` 列包含 MIMIC 的去标识内容；继续使用应遵循 MIMIC-IV 数据使用协议。
- 数据来源：MIMIC-IV 3.1（hosp 模块）与 MIMIC-IV-Note 2.2（discharge、radiology）。

## 7. 文件加载建议

1. 用 `cohort_patients.csv` 选定患者，用 `target_admissions.csv` 选定目标住院。
2. 以 `subject_id` / `hadm_id` 连接结构化表；以 `subject_id` / `hadm_id` / `note_id` 连接文本表。
3. 日期时间字段保持 MIMIC 的脱敏时间原样。
4. 事件抽取阶段以 `hadm_id` 作为住院边界，以 `charttime` / `chartdate` 作为事件时间候选。
5. 先完成两病种的事件模式，再将同一抽取流程扩展到其他病种。

## 8. 与数据库设计的对应

- 住院上下文：`core.encounter` 对应 `admissions.csv` 的目标住院。
- 来源层：`raw.source_doc` 保存结构化行或文本 note；`source_pk` 保留源表主键。
- 事件层：`core.clinical_event` 与五类明细承接来源抽取后的统一事件。
- 语义层：`ref.disease`、`ref.disease_code`、`ref.disease_metric` 保存病种定义与关键指标配置。
- 队列层：`core.patient_disease` 保存患者与目标病种的归属及入组依据。
- 证据层：`core.evidence`、`core.event_evidence` 将文本片段或结构字段回链到源记录。
