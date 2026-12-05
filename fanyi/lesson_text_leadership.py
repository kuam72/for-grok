"""Built-in lesson texts: 领导与管理."""

TEXTS = {
    "领导与管理": {
        "管理者做什么": """## 升了组长，反而更累了

小唐是组里写代码最快的工程师，三个月前被提拔为组长，带 6 个人。他发现自己比以前更累：白天被会议和消息切成碎片，晚上加班写代码“补回来”；下属遇到难题来问，他嫌讲起来慢，干脆自己上手改。可组里的交付反而越来越慢。

小唐并不是不努力。他的问题是还没想明白：**管理者的工作和骨干的工作不是一回事**。

## 管理：通过他人完成任务

管理最常用的定义是：**通过他人把事情做成**。骨干的成绩是“我做了多少”，管理者的成绩是“我带的团队做成了多少”。一个人再能干，一天也只有十来个小时；6 个人每人多发挥一成，加起来就超过半个人的产出。所以管理者的时间应当主要花在让别人做得更好上，而不是替他们做。

管理工作通常分成四项**职能**，首尾相接，循环往复：

<svg viewBox="0 0 600 290" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="m1a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="60" y="24" width="200" height="64" rx="8" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="2"/>
<text x="160" y="50" text-anchor="middle" fill="#1d2a25" font-size="16" font-weight="bold">计划</text>
<text x="160" y="74" text-anchor="middle" fill="#1d2a25" font-size="13">定目标、排优先级</text>
<rect x="340" y="24" width="200" height="64" rx="8" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="2"/>
<text x="440" y="50" text-anchor="middle" fill="#1d2a25" font-size="16" font-weight="bold">组织</text>
<text x="440" y="74" text-anchor="middle" fill="#1d2a25" font-size="13">分工、配人、给资源</text>
<rect x="340" y="196" width="200" height="64" rx="8" fill="#fbe6cf" stroke="#d08a1d" stroke-width="2"/>
<text x="440" y="222" text-anchor="middle" fill="#1d2a25" font-size="16" font-weight="bold">领导</text>
<text x="440" y="246" text-anchor="middle" fill="#1d2a25" font-size="13">沟通、激励、辅导</text>
<rect x="60" y="196" width="200" height="64" rx="8" fill="#f6d6d2" stroke="#d0453a" stroke-width="2"/>
<text x="160" y="222" text-anchor="middle" fill="#1d2a25" font-size="16" font-weight="bold">控制</text>
<text x="160" y="246" text-anchor="middle" fill="#1d2a25" font-size="13">跟进、对比、纠偏</text>
<line x1="262" y1="56" x2="336" y2="56" stroke="#1d2a25" stroke-width="2" marker-end="url(#m1a)"/>
<line x1="440" y1="90" x2="440" y2="192" stroke="#1d2a25" stroke-width="2" marker-end="url(#m1a)"/>
<line x1="338" y1="228" x2="264" y2="228" stroke="#1d2a25" stroke-width="2" marker-end="url(#m1a)"/>
<line x1="160" y1="194" x2="160" y2="92" stroke="#1d2a25" stroke-width="2" marker-end="url(#m1a)"/>
<text x="300" y="138" text-anchor="middle" fill="#1d2a25" font-weight="bold">管理＝通过他人完成任务</text>
<text x="300" y="162" text-anchor="middle" fill="#1d2a25" font-size="13">四项职能循环往复</text>
</svg>

- **计划**：定目标、排优先级、想清楚路径，例如这个季度团队要交付哪三个功能。
- **组织**：分工、配人、给资源、定规则：谁负责哪块，卡住了找谁。
- **领导**：沟通、激励、辅导，让人既愿意做，也做得了。
- **控制**：跟进进度，把实际和计划对比，发现偏差就纠正，再回到计划。

## 管理者实际在扮演哪些角色

四项职能讲的是“应当做什么”。管理学者明茨伯格（Henry Mintzberg）在 1970 年代跟踪记录管理者每天实际在干什么，发现他们的工作零碎、节奏快，很少有大段安静思考的时间。他把管理者的活动归纳为三类、十种**角色**：

<svg viewBox="0 0 620 292" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<rect x="15" y="10" width="190" height="40" rx="6" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="2"/>
<text x="110" y="36" text-anchor="middle" fill="#1d2a25" font-size="16" font-weight="bold">人际角色</text>
<rect x="215" y="10" width="190" height="40" rx="6" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="2"/>
<text x="310" y="36" text-anchor="middle" fill="#1d2a25" font-size="16" font-weight="bold">信息角色</text>
<rect x="415" y="10" width="190" height="40" rx="6" fill="#fbe6cf" stroke="#d08a1d" stroke-width="2"/>
<text x="510" y="36" text-anchor="middle" fill="#1d2a25" font-size="16" font-weight="bold">决策角色</text>
<g fill="none" stroke="#1d2a25" stroke-width="1.2">
<rect x="15" y="60" width="190" height="48" rx="5"/><rect x="15" y="116" width="190" height="48" rx="5"/><rect x="15" y="172" width="190" height="48" rx="5"/>
<rect x="215" y="60" width="190" height="48" rx="5"/><rect x="215" y="116" width="190" height="48" rx="5"/><rect x="215" y="172" width="190" height="48" rx="5"/>
<rect x="415" y="60" width="190" height="48" rx="5"/><rect x="415" y="116" width="190" height="48" rx="5"/><rect x="415" y="172" width="190" height="48" rx="5"/><rect x="415" y="228" width="190" height="48" rx="5"/>
</g>
<g fill="#1d2a25" text-anchor="middle">
<text x="110" y="80" font-weight="bold">挂名首脑</text><text x="110" y="99" font-size="13">出席仪式、签字</text>
<text x="110" y="136" font-weight="bold">领导者</text><text x="110" y="155" font-size="13">招人、激励、带人</text>
<text x="110" y="192" font-weight="bold">联络者</text><text x="110" y="211" font-size="13">对外建立关系网</text>
<text x="310" y="80" font-weight="bold">监控者</text><text x="310" y="99" font-size="13">收集内外信息</text>
<text x="310" y="136" font-weight="bold">传播者</text><text x="310" y="155" font-size="13">把信息传给团队</text>
<text x="310" y="192" font-weight="bold">发言人</text><text x="310" y="211" font-size="13">代表团队对外说话</text>
<text x="510" y="80" font-weight="bold">企业家</text><text x="510" y="99" font-size="13">发起改进和新项目</text>
<text x="510" y="136" font-weight="bold">混乱驾驭者</text><text x="510" y="155" font-size="13">处理突发问题和争执</text>
<text x="510" y="192" font-weight="bold">资源分配者</text><text x="510" y="211" font-size="13">决定钱、人、时间给谁</text>
<text x="510" y="248" font-weight="bold">谈判者</text><text x="510" y="267" font-size="13">与各方谈条件</text>
</g>
</svg>

对照一位部门经理的一天：上午陪客户参观工厂（挂名首脑），中午在行业群里看到对手降价（监控者），下午把消息告诉团队并提出调整报价（传播者、企业家），傍晚处理两名下属抢同一个客户的争执（混乱驾驭者、资源分配者）。认识这些角色，就能看出自己偏重哪几种、忽视了哪几种。从骨干升上来的人，最常忽视的是“领导者”和“资源分配者”。

## 领导与管理有什么不同

两个词常被混用，但侧重点不同。哈佛学者科特（John Kotter）的概括是：**管理应对复杂，领导应对变化**。

| | 管理 | 领导 |
|---|---|---|
| 关心 | 把现有的事做稳、做对 | 往哪里去、为什么要变 |
| 手段 | 计划、预算、分工、检查 | 指方向、凝聚人心、激励 |
| 缺了会怎样 | 混乱、失控、质量不稳 | 按部就班，跟不上变化 |

好的组长两样都要：既让每周的交付稳定可靠，也让大家知道为什么做、往哪里去。

## 从记录一周的时间开始

德鲁克说，管理者要管好别的，先得知道自己的时间去了哪里。人对自己时间的记忆很不准，所以要**记录，而不是回忆**：

1. 连续一周，每隔一两个小时记下刚才做了什么，精确到 15 分钟就够；
2. 周末把每一项归到计划、组织、领导、控制，或者“自己做具体业务”，算出各占多少小时、百分之几；
3. 问自己三个问题：哪些事根本不必做？哪些事可以交给别人？哪项管理职能几乎是空白？

下面的例题就是小唐的一周记录，可以看看问题出在哪里。

## 常见误区

- **把自己当成“更高级的骨干”**：仍以亲自干活多为荣，团队却没人带。
- **以为管理就是盯人**：控制只是四项之一；计划、组织和领导做好了，需要“盯”的反而少。
- **只管理不领导，或只领导不管理**：只会排表检查，团队没有方向感；只会讲愿景，事情落不了地。

### 自测

1. 用一句话说出管理是什么。
2. “两名下属吵起来，组长出面调解”属于明茨伯格的哪种角色？
3. 科特怎样区分管理和领导？

答案：1. 通过他人完成任务。2. 决策角色中的混乱驾驭者。3. 管理应对复杂，把事情做稳做对；领导应对变化，指明方向、凝聚人心。""",
        "时间与精力": """## 忙了一整天，重要的事一件没动

部门主管小梁早上 9 点打开电脑，计划写下季度的人员规划。结果先是三个同事来问事，接着是一个临时会，午饭后回了四十条消息，下午老板要一组数据，傍晚客户来电话投诉。晚上 7 点她发现：人员规划一个字都没写，而它月底就要交。

这不是小梁一个人的处境。上一课说过，管理者的工作天然零碎。如果不主动安排，时间就会被别人的事情占满。

## 艾森豪威尔矩阵：重要和紧急是两回事

按两个问题给每件事分类：它**重要**吗（关系到目标和长期成果）？它**紧急**吗（必须马上处理）？据说艾森豪威尔说过：“重要的事很少紧急，紧急的事很少重要。”于是有了四类：

<svg viewBox="0 0 600 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<text x="212" y="34" text-anchor="middle" fill="#1d2a25" font-size="16" font-weight="bold">紧急</text>
<text x="457" y="34" text-anchor="middle" fill="#1d2a25" font-size="16" font-weight="bold">不紧急</text>
<text x="50" y="120" text-anchor="middle" fill="#1d2a25" font-size="16" font-weight="bold">重要</text>
<text x="50" y="250" text-anchor="middle" fill="#1d2a25" font-size="16" font-weight="bold">不重要</text>
<rect x="90" y="48" width="245" height="135" fill="#f6d6d2" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="335" y="48" width="245" height="135" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="90" y="183" width="245" height="135" fill="#fbe6cf" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="335" y="183" width="245" height="135" fill="#eef1f0" stroke="#1d2a25" stroke-width="1.5"/>
<text x="212" y="78" text-anchor="middle" fill="#d0453a" font-weight="bold">第一类：马上做</text>
<text x="212" y="106" text-anchor="middle" fill="#1d2a25" font-size="13">客户系统故障</text>
<text x="212" y="128" text-anchor="middle" fill="#1d2a25" font-size="13">今天截止的报价</text>
<text x="212" y="160" text-anchor="middle" fill="#1d2a25" font-size="13">越少越好，多了说明计划不足</text>
<text x="457" y="78" text-anchor="middle" fill="#2f8f5b" font-weight="bold">第二类：排进日历</text>
<text x="457" y="106" text-anchor="middle" fill="#1d2a25" font-size="13">人员规划、培养下属</text>
<text x="457" y="128" text-anchor="middle" fill="#1d2a25" font-size="13">改进流程、学习</text>
<text x="457" y="160" text-anchor="middle" fill="#2f8f5b" font-size="13">管理者的长期成果多在这里</text>
<text x="212" y="213" text-anchor="middle" fill="#d08a1d" font-weight="bold">第三类：委派、拒绝或压缩</text>
<text x="212" y="241" text-anchor="middle" fill="#1d2a25" font-size="13">与你无关的临时会议</text>
<text x="212" y="263" text-anchor="middle" fill="#1d2a25" font-size="13">别人急着要的小事</text>
<text x="212" y="295" text-anchor="middle" fill="#1d2a25" font-size="13">最容易被误当成重要</text>
<text x="457" y="213" text-anchor="middle" fill="#1d2a25" font-weight="bold">第四类：删掉</text>
<text x="457" y="241" text-anchor="middle" fill="#1d2a25" font-size="13">漫无目的地刷群、刷网页</text>
<text x="457" y="263" text-anchor="middle" fill="#1d2a25" font-size="13">没人看的例行报表</text>
</svg>

关键在**第二类**：没人催，所以总被推后；可它决定了团队半年后的样子。拖得越久，它越会变成第一类，比如人员规划拖到最后一天，培养新人拖到新人出错。

## 二八法则：少数事带来大部分结果

意大利经济学家帕累托注意到，少数人占有了大部分土地。后人把这类现象概括为**二八法则**：大约 20% 的投入带来大约 80% 的结果。比如：少数几个大客户贡献了大部分销售额，少数几类故障占了大部分投诉。

“二八”只是形容不均衡的经验说法，实际可能是三七，也可能是一九。用法是：先找出那少数关键的事，把最好的时间给它们，其余的事做到“够用”就行。

## 整块时间与精力

写规划、做分析、想方案，这类**深度工作**需要连续、不被打断的时间。每被打断一次，重新进入状态都要花不少时间，切成十个 6 分钟，远不如一个完整的 1 小时。做法：

- 在日历上为第二类事务预约整块时间，例如每周二、周四上午 9 点到 11 点，像对待会议一样守住它；
- 这段时间关掉消息提醒，手机放远，告诉团队“急事打电话”；
- 把回消息、审批等零碎事务**集中**在一两个时段批量处理。

时间是固定的，**精力**却有高有低。把最难的事放进自己精力最好的时段，把例行事务放进低谷：

<svg viewBox="0 0 600 270" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<rect x="111" y="28" width="102" height="182" fill="#e3f1e8"/>
<text x="162" y="46" text-anchor="middle" fill="#2f8f5b" font-weight="bold">整块深度工作</text>
<line x1="60" y1="210" x2="580" y2="210" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="60" y1="210" x2="60" y2="22" stroke="#1d2a25" stroke-width="1.5"/>
<text x="38" y="34" text-anchor="middle" fill="#1d2a25" font-size="14">精力</text>
<text x="60" y="228" text-anchor="middle" fill="#1d2a25">8:00</text>
<text x="162" y="228" text-anchor="middle" fill="#1d2a25">10:00</text>
<text x="264" y="228" text-anchor="middle" fill="#1d2a25">12:00</text>
<text x="366" y="228" text-anchor="middle" fill="#1d2a25">14:00</text>
<text x="468" y="228" text-anchor="middle" fill="#1d2a25">16:00</text>
<text x="570" y="228" text-anchor="middle" fill="#1d2a25">18:00</text>
<path d="M60,150 C100,80 130,64 165,64 C220,64 260,120 300,150 C330,170 350,165 370,150 C400,120 430,104 460,104 C500,104 540,140 570,170" fill="none" stroke="#3a7bd5" stroke-width="3"/>
<text x="340" y="196" text-anchor="middle" fill="#d08a1d">低谷：回消息、例行事务</text>
<text x="470" y="88" text-anchor="middle" fill="#1d2a25">小高峰：开会、沟通</text>
<text x="300" y="258" text-anchor="middle" fill="#1d2a25">精力曲线因人而异：先观察自己一周，再把最难的事放进高峰</text>
</svg>

恢复精力同样要安排：睡够觉，每工作一个多小时起身走动几分钟，午饭不要在电脑前吃。长期靠熬夜换时间，白天的效率会更低。

## 学会拒绝

每答应一件事，就少一份做别的事的时间。拒绝不必生硬：

- **说明取舍**：“这周我在赶人员规划，如果接这个，规划就要推迟，您看哪个优先？”这句话常用来回应上级。
- **给替代方案**：“我抽不开身，小周做过类似的，可以问问他。”
- **先缓一缓**：“我看一下日程，下午回复你。”避免当场习惯性地答应。

## 每周用矩阵整理任务

每周一早上花 15 分钟：把本周所有待办写下来，逐项放进四个格子；第二类先排进日历，第三类想好交给谁或怎样拒绝，第四类直接划掉。下面的例题就是一位主管用矩阵整理周一的六件事。

## 常见误区

- **把紧急当重要**：整天救火，觉得很充实，重要的事却没进展。
- **只排任务不排时间**：清单很长，日历却是空的，第二类永远“等有空再做”。
- **靠多任务并行**：同时开着五件事来回切换，看似高效，每件都做得浅。

### 自测

1. “培养一名新人接替自己的部分工作”属于哪一类？该怎样安排？
2. 二八法则中的“二”和“八”必须是精确的 20% 和 80% 吗？
3. 同事临时请你帮忙做一件与你目标无关的事，有哪些不伤关系的回应？

答案：1. 重要但不紧急的第二类，应在日历上预约整块时间去做。2. 不是，它只是形容少数投入带来多数结果的经验说法。3. 说明自己的取舍、推荐更合适的人，或先说“我看一下日程再回复你”。""",
        "目标与习惯": """## “今年一定要……”

每到年初，许多人会写下“今年要提升管理能力”“要多读书”“要学会数据分析”。到了三月，大多已经没了下文。问题往往不在毅力，而在目标本身：它太模糊，不知道今天该做什么，也不知道做到什么程度算完成。

上一课讲了怎样安排时间。这一课讲：时间要投给什么目标，以及怎样让行动天天发生。

## SMART：把愿望写成目标

一个好目标要满足五个条件，取英文首字母叫 **SMART**：

- **S 具体**（Specific）：说清做什么，而不是“提升”“加强”。
- **M 可衡量**（Measurable）：有数字或明确的完成标准，到时能判断达没达成。
- **A 可达成**（Achievable）：有挑战，但在现有时间和资源下做得到。
- **R 相关**（Relevant）：和你的岗位、团队目标或长期方向有关。
- **T 有时限**（Time-bound）：有截止日期。

对比一下：

| 模糊的愿望 | SMART 目标 |
|---|---|
| 提高数据分析能力 | 12 周内学会用 Excel 数据透视表和图表，独立做出部门月度销售分析，并在 3 月 31 日的部门会上讲 10 分钟 |
| 和下属多沟通 | 从下周起，每两周与 5 名下属各做一次 30 分钟的一对一面谈，一个季度共 30 次 |

## 把目标拆到每一周

三个月的目标仍然太远。要一路拆下去，拆到“这一周做什么”，最好是“周几、什么时候、做多少”：

<svg viewBox="0 0 620 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="m3a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="130" y="12" width="360" height="56" rx="8" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="2"/>
<text x="310" y="36" text-anchor="middle" fill="#1d2a25" font-size="15" font-weight="bold">三个月目标</text>
<text x="310" y="57" text-anchor="middle" fill="#1d2a25">12 周后独立做出月度销售分析并在部门会上讲</text>
<line x1="230" y1="70" x2="110" y2="104" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#m3a)"/>
<line x1="310" y1="70" x2="310" y2="104" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#m3a)"/>
<line x1="390" y1="70" x2="510" y2="104" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#m3a)"/>
<rect x="20" y="108" width="180" height="56" rx="6" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="1.5"/>
<text x="110" y="131" text-anchor="middle" fill="#1d2a25" font-weight="bold">第 1～4 周</text>
<text x="110" y="152" text-anchor="middle" fill="#1d2a25">学会数据透视表</text>
<rect x="220" y="108" width="180" height="56" rx="6" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="1.5"/>
<text x="310" y="131" text-anchor="middle" fill="#1d2a25" font-weight="bold">第 5～8 周</text>
<text x="310" y="152" text-anchor="middle" fill="#1d2a25">用真实数据做图表</text>
<rect x="420" y="108" width="180" height="56" rx="6" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="1.5"/>
<text x="510" y="131" text-anchor="middle" fill="#1d2a25" font-weight="bold">第 9～12 周</text>
<text x="510" y="152" text-anchor="middle" fill="#1d2a25">写报告、试讲、修改</text>
<line x1="110" y1="166" x2="110" y2="196" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#m3a)"/>
<rect x="20" y="200" width="300" height="84" rx="6" fill="#fbe6cf" stroke="#d08a1d" stroke-width="1.5"/>
<text x="34" y="222" fill="#1d2a25" font-weight="bold">第 1 周的行动（写进日历）</text>
<text x="34" y="244" fill="#1d2a25">周二、周四 7:30～8:10 跟教程练习</text>
<text x="34" y="266" fill="#1d2a25">周六用上月销售数据做一张透视表</text>
<text x="340" y="232" fill="#1d2a25">每一层都回答：</text>
<text x="340" y="254" fill="#1d2a25">做到什么程度算完成？</text>
<text x="340" y="276" fill="#1d2a25">什么时候做？</text>
</svg>

拆分的标准：**看到这一条，就知道第一个动作是什么**。如果还要想“从哪开始”，说明拆得不够细。

## 习惯回路：让行动自动发生

靠意志力每天提醒自己，坚持不了多久。更可靠的是把行动变成习惯。一个习惯由三个环节组成，称为**习惯回路**：

<svg viewBox="0 0 600 270" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<defs><marker id="m3b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="200" y="14" width="200" height="70" rx="10" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="2"/>
<text x="300" y="42" text-anchor="middle" fill="#1d2a25" font-size="16" font-weight="bold">提示</text>
<text x="300" y="66" text-anchor="middle" fill="#1d2a25" font-size="13">周五 16:00 日历提醒响起</text>
<rect x="380" y="170" width="200" height="70" rx="10" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="2"/>
<text x="480" y="198" text-anchor="middle" fill="#1d2a25" font-size="16" font-weight="bold">行为</text>
<text x="480" y="222" text-anchor="middle" fill="#1d2a25" font-size="13">花 20 分钟写本周复盘</text>
<rect x="20" y="170" width="200" height="70" rx="10" fill="#fbe6cf" stroke="#d08a1d" stroke-width="2"/>
<text x="120" y="198" text-anchor="middle" fill="#1d2a25" font-size="16" font-weight="bold">奖励</text>
<text x="120" y="222" text-anchor="middle" fill="#1d2a25" font-size="13">划掉清单，泡一杯好茶</text>
<line x1="390" y1="86" x2="450" y2="164" stroke="#1d2a25" stroke-width="2" marker-end="url(#m3b)"/>
<line x1="376" y1="205" x2="226" y2="205" stroke="#1d2a25" stroke-width="2" marker-end="url(#m3b)"/>
<line x1="150" y1="164" x2="210" y2="86" stroke="#1d2a25" stroke-width="2" marker-end="url(#m3b)"/>
<text x="300" y="262" text-anchor="middle" fill="#1d2a25" font-size="13">奖励让大脑记住“提示之后做这件事是值得的”，下次更容易开始</text>
<text x="300" y="132" text-anchor="middle" fill="#2f8f5b" font-size="13">重复几周后</text>
<text x="300" y="152" text-anchor="middle" fill="#2f8f5b" font-size="13">逐渐变成自动</text>
</svg>

- **提示**：一个固定、明显的触发点，最好挂在已有的习惯后面，如“到工位泡完咖啡之后”“周五 16:00 提醒”。
- **行为**：小到不需要下决心，例如“打开表格练 20 分钟”，而不是“学数据分析”。
- **奖励**：做完马上得到的一点满足：打勾、看到进度条变长、喝杯喜欢的饮料。

## 每周复盘

目标定了不等于会实现，计划总会遇到意外。每周固定 20 分钟复盘，回答四个问题：

1. 这周计划了什么？完成了什么？
2. 没完成的，原因是什么：时间被占、任务太大，还是目标本身不合适？
3. 学到了什么？
4. 下周最重要的三件事是什么？分别排在哪个时段？

复盘不是检讨大会，而是调整计划。连续两三周都完成不了，就该把行动拆得更小，或者修改目标。

## 常见误区

- **目标太多**：同时立十个目标，等于没有目标。一个季度个人目标最好不超过三个。
- **只定结果，不定行动**：“季度销售额增长 20%”是结果，还要写出每周拜访几个客户这样的行动。
- **一次中断就全盘放弃**：漏了一天很正常，关键是第二天接上，不要连漏两天。

现在就动手：写下你未来三个月的一个 SMART 目标，并拆出下周的两项行动，放进日历。下面的例题示范了怎样改写一个“年年放弃”的目标。

### 自测

1. “下季度做好客户服务”缺了 SMART 中的哪些条件？
2. 习惯回路的三个环节是什么？
3. 连续三周没完成每周行动，复盘后可以怎么办？

答案：1. 不具体、不可衡量，“下季度”也只是模糊的时限，应写成如“6 月 30 日前把客户投诉的平均处理时间从 3 天降到 1 天”。2. 提示、行为、奖励。3. 把行动拆得更小、换更可靠的提示，或者重新评估目标是否可达成。""",
        "决策基础": """## 拍脑袋，还是想清楚

主管小葛要决定：要不要花 5 万元、两名员工三周的时间，去竞标一个大项目？老板说“你定”。有人劝他“试试呗，万一中了呢”，也有人说“中标率太低，别浪费钱”。

管理者每天都在做决定，大的如招不招人、接不接单，小的如先做哪个功能。决策不可能每次都对，但可以用一套方法，让它**想得更清楚，错了也错得起**。

## 第一步：界定问题，列出备选方案

很多坏决策，错在一开始问错了问题。“要不要投标”背后真正的问题可能是：“怎样在下半年补上 100 万元的业绩缺口？”这样一问，备选方案就多了：投标、深挖老客户、推出新服务包……

两个实用做法：

- **把问题写成一句话**，并写出判断好坏的标准，例如“利润、风险、占用多少人手”。
- **至少列出三个方案**，包括“不做”和“先小规模试一试”。只有“做还是不做”两个选项时，往往漏掉了更好的路。

## 第二步：算期望值

结果不确定时，可以用**期望值**来比较方案：

`期望值 = 结果1 × 概率1 + 结果2 × 概率2 + …`

各种可能结果的概率加起来要等于 1（100%）。期望值可以理解为：如果同样的决定重复做很多次，平均每次能得到多少。

小葛估计：准备投标要花 5 万元，不论中不中都要花；中标的可能约 30%，中标后项目利润约 40 万元。画成**决策树**：

<svg viewBox="0 0 620 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<rect x="30" y="135" width="30" height="30" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="2"/>
<text x="45" y="190" text-anchor="middle" fill="#1d2a25" font-size="13">决策</text>
<line x1="60" y1="150" x2="232" y2="94" stroke="#1d2a25" stroke-width="2"/>
<line x1="60" y1="150" x2="380" y2="226" stroke="#1d2a25" stroke-width="2"/>
<text x="120" y="102" text-anchor="middle" fill="#1d2a25" font-weight="bold">投标</text>
<text x="190" y="212" text-anchor="middle" fill="#1d2a25" font-weight="bold">不投标</text>
<circle cx="246" cy="90" r="14" fill="#fbe6cf" stroke="#d08a1d" stroke-width="2"/>
<text x="246" y="128" text-anchor="middle" fill="#d08a1d" font-size="13">机会节点</text>
<line x1="260" y1="86" x2="380" y2="44" stroke="#1d2a25" stroke-width="2"/>
<line x1="260" y1="94" x2="380" y2="136" stroke="#1d2a25" stroke-width="2"/>
<text x="318" y="52" text-anchor="middle" fill="#1d2a25" font-size="13">中标 30%</text>
<text x="330" y="140" text-anchor="middle" fill="#1d2a25" font-size="13">不中 70%</text>
<rect x="384" y="26" width="220" height="36" rx="6" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="1.5"/>
<text x="494" y="49" text-anchor="middle" fill="#1d2a25" font-size="13">40 − 5 ＝ ＋35 万元</text>
<rect x="384" y="118" width="220" height="36" rx="6" fill="#f6d6d2" stroke="#d0453a" stroke-width="1.5"/>
<text x="494" y="141" text-anchor="middle" fill="#1d2a25" font-size="13">准备费白花：−5 万元</text>
<rect x="384" y="208" width="220" height="36" rx="6" fill="#eef1f0" stroke="#1d2a25" stroke-width="1.5"/>
<text x="494" y="231" text-anchor="middle" fill="#1d2a25" font-size="13">什么都不变：0 万元</text>
<text x="310" y="284" text-anchor="middle" fill="#1d2a25" font-size="13">投标的期望值 ＝ 0.3×35 ＋ 0.7×(−5) ＝ 10.5 − 3.5 ＝ 7 万元 ＞ 0</text>
</svg>

投标的期望值是 7 万元，比不投标的 0 高，按期望值应该投。再往前想一步：中标率要多低，投标才不划算？设中标概率为 p，令 `p×35 − (1−p)×5 = 0`，得 `40p = 5`，`p = 12.5%`。只要小葛有把握中标率明显高于 12.5%，投标就值得。这种“让一个假设变一变，看结论变不变”的做法，能帮你找出最该核实的那个数字。

期望值不是全部。还要问：**最坏结果承受得起吗？**亏 5 万元对这家公司无伤大雅；如果最坏结果会让公司发不出工资，期望值再高也要慎重。

## 可逆与不可逆

决策还要看**能不能撤回**。亚马逊创始人贝索斯把决策比作门：

- **双向门**（可逆）：走过去发现不对，可以退回来。如调整排班、试用一个新工具、改一版文案。这类决定要**快**，让离问题最近的人去定。
- **单向门**（不可逆或代价极高）：如签长期租约、裁撤一个部门、大额投资。这类决定要**慢**，多收集信息、多听反对意见。

常见的错误是方向反了：小事开三次会，大事拍脑袋。

## 三个常见的思维陷阱

- **确认偏误**：只找支持自己想法的证据。小葛如果已经想投标，就容易只记得“上次中过”，忘了“上三次都没中”。对策：专门请一位同事唱反调，问“什么证据会让我改主意？”
- **锚定**：最先看到的数字会拖住后面的判断。对方开价 100 万元，即使你心里觉得只值 60 万元，还价也容易落在 80 万元附近。对策：先独立估算，再看别人的数字。
- **沉没成本**：已经花掉、收不回的钱和时间，不该影响今后的选择。“已经投了 20 万元，不能半途而废”，正确的问法是：“从今天起再投入，值不值？”

## 决策日志

重要的决定，做的时候花 5 分钟写下：**日期、要解决的问题、考虑过的方案、选了哪个、为什么、预计结果和概率、当时的心情**。三个月或半年后翻看，对照实际结果。

这样做是为了区分“决策好坏”和“运气好坏”：好决策也可能碰上坏结果，坏决策也可能侥幸成功。只看结果，人容易学错教训；有了日志，才知道当初的判断哪里准、哪里偏。

下面的例题比较一个稳定订单和一个新产品，也会提醒你只看期望值够不够。

### 自测

1. 一个方案有 60% 的可能赚 20 万元，40% 的可能亏 10 万元，期望值是多少？
2. “试用一款新的在线文档工具一个月”是单向门还是双向门？该怎样决定？
3. “这个项目已经投了半年，现在停掉太可惜”犯了哪种陷阱？

答案：1. 0.6×20 ＋ 0.4×(−10) ＝ 12 − 4 ＝ 8 万元。2. 双向门，可以撤回，应快速决定、让使用的人参与选择。3. 沉没成本，应只看今后继续投入是否值得。""",
    },
}
