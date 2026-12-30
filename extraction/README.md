# Mini 临床实体抽取与测试集

从仓库根目录使用现有虚拟环境。仅生成本地 JSONL，不写医院数据库，不做关系抽取、跨记录去重、知识图谱或问答。

```sh
./.venv/bin/python -m extraction prepare
./.venv/bin/python -m pytest -q tests/test_extraction.py
```

## 直取和文本

[结构化映射](data.py)按患者与住院号校验来源，保留源表名和从 1 开始的数据行序号。输出位于仓库根目录的 .extraction，含受限病历，禁止发布。summary.json 记录条数和问题计数。structured.jsonl 的各行代表来源记录，不能直接相加作为独立临床事件数。

| 来源 | 标签及断言含义 | 时间 |
|---|---|---|
| diagnoses_icd | condition，编码存在，含病史、症状码等，未推断疾病活动状态 | 仅知住院归属，具体时间空 |
| procedures_icd | procedure，按版本查字典 | chartdate 到日 |
| labevents、microbiologyevents | measurement，记录存在，不能据此推断阳性或已完成 | charttime，微生物允许退至 chartdate |
| prescriptions、pharmacy | medication，order 仅指有该医嘱记录，保留药房状态 | 开始、停止时间，倒置时仅保留原始停止值至 attributes.raw_stoptime |
| emar、emar_detail | medication，administration 按动作判断执行、未执行、待核，明细附在父行 | charttime |

缺药名、缺开始时间、时间倒置、执行情况不确定等进入 issues。多种问题可能同时存在。结构化表没有独立症状表，症状主要从文书抽取。药品不同来源可能重复，停药等动作保留 event_txt。时间沿用数据集的脱敏日期。

[切分程序](notes.py)按章节和段落切分，长度上限 1400 个字符。chunks.jsonl 覆盖两类文书全文，各块无重叠。长段落可能跨块丢失上下文，核对这类错误时保留来源片段。文书时间 charttime 与事件时间 event_time 分开。

## 本地模型

只使用有权处理数据的本机离线服务，确认模型实际在本地推理，禁用云端转发与请求日志。接口使用 OpenAI 兼容的 /v1/chat/completions，默认 127.0.0.1 的 11434 端口，可用 --port 调整。需支持 JSON 对象输出，建议上下文至少 16K。请将下面的 local-model 改为已安装生成模型的固定版本标识。

```sh
./.venv/bin/python -m extraction infer demo --model local-model
./.venv/bin/python -m extraction infer dev --model local-model --limit 3
./.venv/bin/python -m extraction infer dev --model local-model
```

demo 是 6 条独立合成文本，含 10 个实体和一个空样本，仅用于验证接口。dev、test 仅运行抽样文书。完整语料用 infer chunks，包含测试患者，应在正式评测结束后再查看。命令打印运行目录，含 config.json、逐块缓存和完整运行的 predictions.jsonl。相同配置会复用已有成功片段，更换权重须换模型版本名。输出格式或证据错误重试一次，失败写入 failures.jsonl，修复后重复运行。服务连接、HTTP 错误会中止，已成功的片段仍保留。

[项目原始提示词](prompt.txt)是针对五类任务新写的英文模板，使用合成示例。仅传入片段、文书类别和章节。每条实体需通过[字段和证据校验](entities.py)。原文位置由程序在 CSV 解码后的文书字符串内计算，按 Unicode 字符从 0 开始，右端不包含。校验只证明引文存在，语义仍需评测。

## 如何构造金标准

1. 以患者为单位，按 HF、T2DM 与 ICD9、ICD10、mixed 的组合形成六层。每层按固定种子 mini-v1 的散列顺序取 2 人做测试、1 人做开发，其余 22 人留作扩展。同一患者全部住院和文书始终属于同一分组。每名入选患者按 note-v1 排序各取一份出院小结与放射报告，两份可能来自不同住院。全篇标注，保留阴性片段。
2. 开发集 6 人 12 份文书，先小规模试标，讨论边界并固定规则。测试集 12 人 24 份文书，HF、T2DM 各 6 人。测试患者的其他文书也不得用作提示词示例。这个规模适合试点，稀有类型需报告样本量。
3. 两名具备临床文本理解能力的标注者分别填写 test.A.jsonl 和 test.B.jsonl。不得查看对方答案、模型输出或将结构化账单当作真值。按行填写 entities，核完后改 reviewed 为 true，无目标项也需明确确认空数组。保留原 id、section、text，不改换行和空格。开发集同理。字段示例见 [synthetic.jsonl](synthetic.jsonl)。
4. 运行 compare test 查看一致性，A 作参考，B 作预测。test.conflicts.jsonl 列出分歧，test.draft.jsonl 自动填入一致项，分歧项保持未复核。将草稿作为 test.gold.jsonl 的起点，逐项由第三人或共识会议裁决，填写最终答案、reviewed 和可选的行级 review_note。再次 compare 会重建草稿，不覆盖 gold。重新 prepare 也保留现有人工标注。
5. 在评测前冻结 gold、提示词、模型版本、参数和代码版本。仅在开发集调整，不据测试结果反复改提示词。记录错因与患者数，必要时按患者重采样估计置信区间。

## 标注边界

- 每次提及单独标注，用最短完整的原文术语作 name，包含必要部位与分型，不含剂量、否定词或日期。condition 为诊断，symptom 为症状、体征或临床发现，medication 为药品，measurement 为化验、影像或检查，procedure 为手术、侵入性或治疗性处置。
- evidence 是本块内连续原文，包含 name 和有关修饰词。重复证据用 occurrence 标明第几次，证据内重名用 name_occurrence，均从 1 开始。可选 cue、dose、route、frequency、value、time_text 均须逐字摘自证据。剂量和结果带原单位。没有依据就省略。
- assertion 用 present 肯定、absent 明确否定、possible 可能、conditional 条件性、unknown 不明。排除某病与尚不能排除某病分别标 absent 和 possible。明确计划做检查可标 present 加 hypothetical。否定检查结果不代表未做检查。
- subject 用 patient、family、other、unknown。temporality 用 current、past、hypothetical、unknown。时间短语含介词和参照点。程序仅换算合法 ISO 日期与明确相对入出院的天数，无法换算则保留原词且日期为空。当前自动换算不覆盖所有英文时间写法及跨段参照。

## 评分

```sh
./.venv/bin/python -m extraction compare test
./.venv/bin/python -m extraction infer test --model local-model
./.venv/bin/python -m extraction score .extraction/test-运行编号/predictions.jsonl test
```

评分时将路径换为实际运行目录，末尾的 test 可换为 dev 或 demo。缺块、重复块、未复核、引用不符或整套参考为空时拒绝评分。

[评分器](score.py)按同一片段内的类别和精确起止位置一对一匹配，重复预测计多报。span 是实体识别结果，strict 额外要求主体、断言、时态、时间原词及换算日期相同。时间原词按字面评分，换算使用同一个规则函数，不能单独验证日期换算算法。另报各类型、各断言类别及时间、剂量、检验结果的精确率、召回率、F1 和支持数。分母为零显示 null。各属性指标均包含实体定位错误。严格指标不包含剂量和检验值。
