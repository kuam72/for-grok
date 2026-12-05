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
        "自我认知与情绪": """## 最难管的是自己

财务主管小严业务过硬，可团队里的人都怕跟她开会：数据一有错，她当场脸色一沉，语气变冲。她自己并不觉得，还常说“我对事不对人”。直到一位老同事私下提醒，她才知道大家私下叫她“冷面判官”。

前几课讲了管时间、定目标、做决策。所有这些都要靠一个前提：**你对自己有清楚的认识，并且管得住自己的情绪**。

## 认清自己的长处和价值观

德鲁克在《管理自己》（1999）一文中提出，每个人都应当回答几个问题：

- **我的长处是什么？**多数人以为自己知道，其实常常说错。德鲁克建议用**反馈分析法**：做一件重要的事之前，写下你预期的结果；九到十二个月后，把实际结果和预期对照。几次下来，就能看出自己在哪些事上一贯做得好、哪些事上一贯失手。
- **我怎样做事最有效？**有人是“读者”，看材料才理解得透；有人是“听者”，要当面谈才明白。有人适合独自做，有人在团队里更有效。
- **我的价值观是什么？**如果公司鼓励的做法和你内心认定的对错长期冲突，再好的待遇也会让人消耗。
- **我该在哪里、做出什么贡献？**把精力放在发挥长处上，而不是费力把弱项提高到平庸。

## 你看不见的那一块

心理学家勒夫特和英厄姆提出的**乔哈里窗**，把一个人的信息分成四块：

<svg viewBox="0 0 600 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="m5a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<text x="230" y="34" text-anchor="middle" fill="#1d2a25" font-size="15" font-weight="bold">自己知道</text>
<text x="450" y="34" text-anchor="middle" fill="#1d2a25" font-size="15" font-weight="bold">自己不知道</text>
<text x="62" y="120" text-anchor="middle" fill="#1d2a25" font-size="15" font-weight="bold">别人知道</text>
<text x="62" y="250" text-anchor="middle" fill="#1d2a25" font-size="15" font-weight="bold">别人不知道</text>
<rect x="120" y="50" width="220" height="130" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="340" y="50" width="220" height="130" fill="#f6d6d2" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="120" y="180" width="220" height="130" fill="#e1ebf8" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="340" y="180" width="220" height="130" fill="#eef1f0" stroke="#1d2a25" stroke-width="1.5"/>
<text x="230" y="80" text-anchor="middle" fill="#2f8f5b" font-size="16" font-weight="bold">公开区</text>
<text x="230" y="104" text-anchor="middle" fill="#1d2a25">双方都清楚的部分</text>
<text x="450" y="80" text-anchor="middle" fill="#d0453a" font-size="16" font-weight="bold">盲区</text>
<text x="450" y="104" text-anchor="middle" fill="#1d2a25">别人看得见，你看不见</text>
<text x="450" y="126" text-anchor="middle" fill="#1d2a25">例：一着急语气就冲</text>
<text x="230" y="230" text-anchor="middle" fill="#3a7bd5" font-size="16" font-weight="bold">隐藏区</text>
<text x="230" y="254" text-anchor="middle" fill="#1d2a25">你知道，但没说出来</text>
<text x="230" y="276" text-anchor="middle" fill="#1d2a25">例：其实不擅长做预算</text>
<text x="450" y="230" text-anchor="middle" fill="#1d2a25" font-size="16" font-weight="bold">未知区</text>
<text x="450" y="254" text-anchor="middle" fill="#1d2a25">双方都还没发现</text>
<line x1="270" y1="160" x2="410" y2="160" stroke="#d0453a" stroke-width="2.5" marker-end="url(#m5a)"/>
<text x="340" y="150" text-anchor="middle" fill="#d0453a" font-weight="bold">征求反馈</text>
<line x1="170" y1="124" x2="170" y2="206" stroke="#3a7bd5" stroke-width="2.5" marker-end="url(#m5a)"/>
<text x="178" y="150" fill="#3a7bd5" font-weight="bold">坦诚</text>
</svg>

小严的“冷面”就在**盲区**里。盲区只能靠别人告诉你，所以管理者要**主动征求反馈**。

## 主动征求反馈

别问“你觉得我怎么样？”这样的问题，对方只会客气。要问得具体、让对方好开口：

- “我在会上有什么做法，如果改掉，对你帮助最大？”
- “有哪件事我应当开始做，哪件应当继续做？”

找**三位**与你经常共事的人：一位下属、一位平级同事、一位上级或合作方，分别私下问。听的时候只做三件事：**感谢、追问例子、记下来**，不辩解。三个人都提到的事，基本可以确认是真的。然后挑一件去改，过一个月再回头问：“最近我在这方面有变化吗？”

## 情绪智力：先察觉，再选择

心理学家萨洛维和梅耶在 1990 年提出**情绪智力**，后来戈尔曼的书让它广为人知。它指察觉、理解和调节自己与他人情绪的能力，包括：自我觉察、自我调节、自我激励、同理心、社交技能。

情绪本身没有对错，问题在于被它推着走。情绪来了，可以按四步走：

<svg viewBox="0 0 620 150" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="m5b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="10" y="20" width="130" height="96" rx="8" fill="#f6d6d2" stroke="#d0453a" stroke-width="2"/>
<rect x="166" y="20" width="130" height="96" rx="8" fill="#fbe6cf" stroke="#d08a1d" stroke-width="2"/>
<rect x="322" y="20" width="130" height="96" rx="8" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="2"/>
<rect x="478" y="20" width="130" height="96" rx="8" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="2"/>
<g fill="#1d2a25" text-anchor="middle">
<text x="75" y="46" font-size="15" font-weight="bold">1 察觉</text><text x="75" y="72">心跳加快、</text><text x="75" y="92">想马上打断</text>
<text x="231" y="46" font-size="15" font-weight="bold">2 命名</text><text x="231" y="72">“我在恼火，</text><text x="231" y="92">因为怕延期”</text>
<text x="387" y="46" font-size="15" font-weight="bold">3 暂停</text><text x="387" y="72">慢呼吸几次，</text><text x="387" y="92">先不开口</text>
<text x="543" y="46" font-size="15" font-weight="bold">4 选择回应</text><text x="543" y="72">对事不对人：</text><text x="543" y="92">“我们看看原因”</text>
</g>
<line x1="142" y1="68" x2="162" y2="68" stroke="#1d2a25" stroke-width="2" marker-end="url(#m5b)"/>
<line x1="298" y1="68" x2="318" y2="68" stroke="#1d2a25" stroke-width="2" marker-end="url(#m5b)"/>
<line x1="454" y1="68" x2="474" y2="68" stroke="#1d2a25" stroke-width="2" marker-end="url(#m5b)"/>
<text x="310" y="140" text-anchor="middle" fill="#1d2a25">在“情绪”和“反应”之间留出几秒钟，就有了选择</text>
</svg>

管理者的情绪会传染：你皱一次眉，下属可能一整天都不敢说坏消息。

## 成长型思维

心理学家德韦克区分了两种看法：**固定型思维**认为能力是天生的，失败说明“我不行”；**成长型思维**认为能力可以通过努力、方法和别人的帮助提高，失败说明“这个方法还不行”。

对管理者，这意味着：把批评当信息而不是攻击；把“我不擅长做预算”改成“我还没学会做预算”；对下属也一样，表扬努力和方法，而不只表扬“聪明”。要注意，成长型思维不是盲目乐观，努力也要配上对的方法。

## 压力与复原力

适度的压力让人专注，持续过大的压力则使判断变差、脾气变坏、身体出问题。**复原力**是从挫折和压力中恢复的能力，可以练：

- **守住基本盘**：睡眠、运动、按时吃饭，这些最先被牺牲，也最影响状态；
- **分清能控制和不能控制的**：只把精力放在前者；
- **有人可以说**：一位可以倾诉的同事、朋友或导师；
- **换个说法**：“这个项目砸了”换成“这个项目让我知道了什么”。

如果长期失眠、情绪低落、对什么都提不起兴趣，应当寻求专业帮助。

## 常见误区

- **把反馈当攻击**：急着解释“我不是那个意思”，以后就没人再说真话。
- **压抑情绪**：硬憋着不等于调节，迟早会在别处爆发。
- **只看弱点**：花大力气补短板，忘了把长处用到极致。

下面的例题讲一位主管收到三位同事同样的反馈后，应当怎样对待。

### 自测

1. 德鲁克的反馈分析法怎样做？
2. 乔哈里窗中，靠什么缩小盲区？
3. 下属汇报一个坏消息，你很恼火。按四步法，第一步做什么？

答案：1. 做重要的事之前写下预期结果，九到十二个月后与实际结果对照，看出自己的长处。2. 主动征求别人的反馈。3. 察觉自己的情绪信号，例如心跳加快、想打断对方。""",
        "从骨干到管理者": """## 最好的销售，不一定是最好的销售主管

小霍连续三年是公司的销售冠军，今年升为主管，带 5 个人。她的想法很简单：“我把自己的方法用出来，再带一带大家就行。”一个月后，她累到每天加班，下属却越来越没劲：大客户都被她接过去谈了，方案她看不顺眼就自己重写。

从骨干到管理者，是职业生涯中最难的一次转变之一。哈佛学者希尔（Linda Hill）长期跟踪新任经理，发现很多人头一年都经历了困惑和挫败：他们以为当了经理就有了权力和自由，实际上却被更多人、更多事牵着走。

## 角色变了：成果来自团队

第一课讲过，管理是通过他人完成任务。落到每天，就是几项根本的转变：

| | 骨干 | 管理者 |
|---|---|---|
| 成绩怎么算 | 我做出了多少 | 团队做出了多少 |
| 满足感来自 | 亲手解决难题 | 看到别人成长、做成 |
| 主要时间 | 做具体业务 | 计划、分工、辅导、协调 |
| 关系 | 同事 | 要对他们的发展和绩效负责 |

时间分配也要跟着变：

<svg viewBox="0 0 620 210" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<text x="20" y="58" fill="#1d2a25" font-size="14" font-weight="bold">骨干</text>
<rect x="110" y="36" width="384" height="36" fill="#d08a1d"/>
<rect x="494" y="36" width="96" height="36" fill="#3a7bd5"/>
<text x="302" y="59" text-anchor="middle" fill="#ffffff" font-weight="bold">亲自做业务 约 80%</text>
<text x="542" y="59" text-anchor="middle" fill="#ffffff">协作 20%</text>
<text x="20" y="130" fill="#1d2a25" font-size="14" font-weight="bold">新任组长</text>
<rect x="110" y="108" width="168" height="36" fill="#d08a1d"/>
<rect x="278" y="108" width="312" height="36" fill="#2f8f5b"/>
<text x="194" y="131" text-anchor="middle" fill="#ffffff" font-weight="bold">亲自做 约 35%</text>
<text x="434" y="131" text-anchor="middle" fill="#ffffff" font-weight="bold">计划、分工、辅导、协调 约 65%</text>
<line x1="110" y1="160" x2="590" y2="160" stroke="#1d2a25" stroke-width="1"/>
<text x="110" y="178" text-anchor="middle" fill="#1d2a25">0</text>
<text x="350" y="178" text-anchor="middle" fill="#1d2a25">50%</text>
<text x="590" y="178" text-anchor="middle" fill="#1d2a25">100%</text>
<text x="310" y="202" text-anchor="middle" fill="#1d2a25">示意：比例因岗位而异，团队越大，亲自做的部分越少</text>
</svg>

## 新任管理者的典型错误

**事必躬亲。**自己做又快又好，交给别人还要解释、等待、返工。可每接手一次，下属就少一次练习的机会，也学会了“反正她会改”。结果是管理者越来越忙，团队越来越弱。

**回避冲突。**昨天还是同事，今天要指出对方的问题，很多人开不了口，于是对迟到、抢单、敷衍装作没看见。小问题拖成大问题，做得好的人也会觉得不公平。

还有几个常见的：

- **急着证明自己**：上任第一周就推翻前任的做法，没弄清来龙去脉；
- **只对下、不对上**：埋头带团队，却不知道上级到底期待什么；
- **想当“好人”**：希望人人满意，结果什么决定都拖着不做。

## 上任头 90 天

沃特金斯（Michael Watkins）在《The First 90 Days》一书中提出，新领导者头几个月的表现，很大程度上决定了以后的局面。可以分三段：

<svg viewBox="0 0 620 210" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="m6a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<line x1="20" y1="40" x2="600" y2="40" stroke="#1d2a25" stroke-width="2" marker-end="url(#m6a)"/>
<circle cx="20" cy="40" r="6" fill="#1d2a25"/>
<circle cx="210" cy="40" r="6" fill="#1d2a25"/>
<circle cx="400" cy="40" r="6" fill="#1d2a25"/>
<circle cx="590" cy="40" r="6" fill="#1d2a25"/>
<text x="20" y="24" text-anchor="start" fill="#1d2a25">上任</text>
<text x="210" y="24" text-anchor="middle" fill="#1d2a25">第 30 天</text>
<text x="400" y="24" text-anchor="middle" fill="#1d2a25">第 60 天</text>
<text x="580" y="24" text-anchor="end" fill="#1d2a25">第 90 天</text>
<rect x="24" y="60" width="180" height="130" rx="8" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="2"/>
<rect x="216" y="60" width="180" height="130" rx="8" fill="#fbe6cf" stroke="#d08a1d" stroke-width="2"/>
<rect x="408" y="60" width="180" height="130" rx="8" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="2"/>
<g fill="#1d2a25" text-anchor="middle">
<text x="114" y="86" font-size="15" font-weight="bold">听和学</text>
<text x="114" y="112">和每位下属一对一</text><text x="114" y="134">与上级对齐期望</text><text x="114" y="156">弄清业务和数字</text><text x="114" y="178">少下结论</text>
<text x="306" y="86" font-size="15" font-weight="bold">定重点、拿小胜</text>
<text x="306" y="112">选两三件要改的事</text><text x="306" y="134">先做一件看得见的</text><text x="306" y="156">处理拖着的问题</text><text x="306" y="178">开始放手委派</text>
<text x="498" y="86" font-size="15" font-weight="bold">建机制</text>
<text x="498" y="112">固定周会和一对一</text><text x="498" y="134">明确分工和规则</text><text x="498" y="156">定下季度目标</text><text x="498" y="178">向上级回顾进展</text>
</g>
</svg>

“小胜”是指几周内就能见效、大家都看得见的改进，比如把每天一小时的拖沓例会改成 15 分钟站会。它让团队相信“换了主管，情况确实在变好”。

## 与上级对齐期望

很多新主管觉得干好活自然会被看见，结果做了半年，才发现上级关心的根本是另一件事。上任第一两周，就和上级专门谈一次，问清楚：

1. **成功的标准**：半年后，怎样才算我干得好？看哪些数字？
2. **优先级**：最想先解决的两三个问题是什么？
3. **权限**：哪些事我可以直接定，哪些要先请示？比如招人、调薪、花多少钱以内。
4. **沟通方式**：多久汇报一次？书面还是当面？什么情况要立刻告诉您？

谈完写一页纸的要点发给上级确认，以后有分歧时有据可查。

## 你的上任清单

- 第一周：与每位下属各谈 30 分钟，问三个问题：哪些做法要保留？哪些需要改？你希望我怎样帮你？
- 前两周：与上级对齐期望，并写成书面要点；
- 第一个月：弄清团队的主要指标、客户、流程和卡点，认识兄弟部门的关键人；
- 第二个月：选定一件小胜，把一项自己做惯的业务交给下属；
- 第三个月：建立固定的会议和一对一节奏，与上级回顾 90 天的进展。

下面的例题分析销售冠军小霍上任一个月犯了哪些错误。

### 自测

1. 新任管理者最典型的两个错误是什么？
2. 与上级对齐期望时至少要问清哪几件事？
3. 上任头 30 天的重点是什么？

答案：1. 事必躬亲、回避冲突。2. 成功的标准、优先级、自己的权限、沟通方式。3. 听和学：和下属一对一、与上级对齐、弄清业务，少下结论。""",
        "团队怎样运转": """## 同一群人，为什么有时好、有时差

一个新项目组刚成立时，大家客客气气、干劲十足；两个月后开始为分工争执，有人私下抱怨“凭什么听他的”；又过了一段时间，规矩慢慢定下来，配合越来越顺。很多团队都走过这样一条路。

上一课讲了管理者个人角色的转变。这一课讲**团队**作为一个整体，是怎样运转起来的。

## 塔克曼模型：团队的四个阶段

心理学家塔克曼在 1965 年总结出小团队发展的四个阶段，后来又加了第五个“解散期”。

<svg viewBox="0 0 620 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<rect x="60" y="20" width="135" height="200" fill="#e1ebf8"/>
<rect x="195" y="20" width="135" height="200" fill="#f6d6d2"/>
<rect x="330" y="20" width="135" height="200" fill="#fbe6cf"/>
<rect x="465" y="20" width="135" height="200" fill="#e3f1e8"/>
<text x="127" y="42" text-anchor="middle" fill="#1d2a25" font-size="15" font-weight="bold">形成期</text>
<text x="262" y="42" text-anchor="middle" fill="#1d2a25" font-size="15" font-weight="bold">震荡期</text>
<text x="397" y="42" text-anchor="middle" fill="#1d2a25" font-size="15" font-weight="bold">规范期</text>
<text x="532" y="42" text-anchor="middle" fill="#1d2a25" font-size="15" font-weight="bold">执行期</text>
<line x1="60" y1="220" x2="604" y2="220" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="60" y1="220" x2="60" y2="16" stroke="#1d2a25" stroke-width="1.5"/>
<text x="30" y="120" text-anchor="middle" fill="#1d2a25" font-size="14" transform="rotate(-90 30 120)">团队效能</text>
<path d="M60,160 C100,140 150,140 195,150 C230,160 250,190 280,186 C310,182 330,150 370,120 C410,90 440,74 480,68 C520,62 560,60 600,60" fill="none" stroke="#1d2a25" stroke-width="3"/>
<g fill="#1d2a25" text-anchor="middle">
<text x="127" y="242">客气、试探</text><text x="127" y="262">讲清目标和角色</text>
<text x="262" y="242">争执、不服</text><text x="262" y="262">把冲突引向事</text>
<text x="397" y="242">定下规矩</text><text x="397" y="262">让大家参与定规则</text>
<text x="532" y="242">自主、高效</text><text x="532" y="262">授权、提更高目标</text>
</g>
<text x="330" y="290" text-anchor="middle" fill="#1d2a25">每格上一行：团队的样子；下一行：领导者该做什么</text>
</svg>

- **形成期**：成员彼此不熟，客气、观望，依赖领导者给方向。领导者要讲清目标、每个人的角色和工作方式。
- **震荡期**：真实的分歧冒出来：方案之争、分工不满、谁说了算。效能常常下降。这是正常阶段，不是失败。领导者不要压制争论，而要把冲突引向“事”，尽快定下分工和决策规则。
- **规范期**：大家逐渐形成共同的做事方式，彼此接受。领导者可以让成员一起定规则，开始放手。
- **执行期**：团队能自己解决问题，精力用在任务上。领导者多授权，提出更有挑战的目标。

阶段不是一次走完的：换了成员、换了目标、来了新领导，团队可能退回震荡期。

**诊断你所在的团队**：会上发言是否只有两三个人？分歧是公开讨论，还是私下抱怨？有没有大家都认的规则（比如谁来拍板、多久回消息）？遇到问题是等领导，还是自己先想办法？

## 心理安全感：敢不敢说真话

哈佛学者埃德蒙森（Amy Edmondson）研究医院团队时发现一个反常现象：好的团队报告的用药差错反而更多。原因是这些团队的成员**敢报告**差错，而不是犯得更多。她把这种“在团队里冒人际风险是安全的”共同感受称为**心理安全感**：提问、承认错误、提出不同意见，不会被嘲笑或惩罚。谷歌的一项内部研究（“亚里士多德项目”）也发现，在影响团队效能的因素中，心理安全感排在首位。

心理安全感不等于一团和气、降低要求。埃德蒙森把它和绩效标准放在一起看：

<svg viewBox="0 0 600 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="m7a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="100" y="20" width="230" height="110" fill="#e1ebf8" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="330" y="20" width="230" height="110" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="100" y="130" width="230" height="110" fill="#eef1f0" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="330" y="130" width="230" height="110" fill="#f6d6d2" stroke="#1d2a25" stroke-width="1.5"/>
<text x="215" y="62" text-anchor="middle" fill="#3a7bd5" font-size="16" font-weight="bold">舒适区</text>
<text x="215" y="88" text-anchor="middle" fill="#1d2a25">相处愉快，但不求进步</text>
<text x="445" y="62" text-anchor="middle" fill="#2f8f5b" font-size="16" font-weight="bold">学习区</text>
<text x="445" y="88" text-anchor="middle" fill="#1d2a25">敢说真话，也追求高标准</text>
<text x="215" y="172" text-anchor="middle" fill="#1d2a25" font-size="16" font-weight="bold">冷漠区</text>
<text x="215" y="198" text-anchor="middle" fill="#1d2a25">不敢说，也不在乎</text>
<text x="445" y="172" text-anchor="middle" fill="#d0453a" font-size="16" font-weight="bold">焦虑区</text>
<text x="445" y="198" text-anchor="middle" fill="#1d2a25">压力大，出了错就藏</text>
<line x1="100" y1="240" x2="574" y2="240" stroke="#1d2a25" stroke-width="2" marker-end="url(#m7a)"/>
<line x1="100" y1="240" x2="100" y2="14" stroke="#1d2a25" stroke-width="2" marker-end="url(#m7a)"/>
<text x="330" y="264" text-anchor="middle" fill="#1d2a25" font-size="14">绩效标准（低 → 高）</text>
<text x="60" y="130" text-anchor="middle" fill="#1d2a25" font-size="14" transform="rotate(-90 60 130)">心理安全感（低 → 高）</text>
</svg>

营造心理安全感，领导者可以这样做：

- **把工作说成学习问题**：“这个项目有很多不确定，需要每个人的眼睛和耳朵。”
- **承认自己会犯错**：“我可能漏了什么，你们看看。”
- **多问问题，认真回应**：有人提出坏消息或反对意见，先说“谢谢你说出来”，再讨论内容。
- **点名邀请**：会上请平时不发言的人先说，避免总是那两三个人。

## 团队规范：写下来的“我们怎么做事”

规范是团队里大家默认遵守的规矩。不说清楚，就会各按各的习惯：有人凌晨发消息等回复，有人觉得会上沉默就是同意。可以和团队一起写一页“工作约定”，例如：

- 消息工作日 4 小时内回复，紧急事打电话；
- 会议提前一天发议程，没有议程可以拒绝参加；
- 会上可以反对，散会后按决定执行，不在背后翻案；
- 出了错 24 小时内说出来，先解决、再复盘，不追究说出来的人。

## 信任怎样建立

信任不是靠团建喝出来的，而是一次次小事积累的：

- **说到做到**：答应下周给答复，就下周给；做不到，提前说。
- **前后一致**：对不同的人用同一套标准。
- **先表现出信任**：把重要的事交给下属，而不是处处设防。
- **示弱**：领导者先承认自己的错误和不懂的地方，别人才敢承认自己的。

信任建立得慢，失去得快。一次当众羞辱、一次说话不算数，就可能抵消几个月的积累。

下面的例题是一个成立两个月的项目组，可以判断它处于哪个阶段。

### 自测

1. 团队开始为分工争执、效率下降，说明团队失败了吗？
2. 心理安全感高、绩效标准低的团队处于哪个区？
3. 举出两个领导者营造心理安全感的具体做法。

答案：1. 不是，这通常是震荡期的正常表现，关键是把冲突引向事、定下规则。2. 舒适区。3. 例如承认自己会犯错、点名邀请不发言的人、对坏消息先表示感谢。""",
        "委派与授权": """## “交给他，还不如我自己做”

主管小柯每月要花一整天做供应商对账。她想过交给下属，但又想：“教他要两个小时，他做还要三天，错了我还得改。”于是一年又一年，她每月都自己做这件事，团队里也始终没有第二个人会做。

前面几课反复说过：管理者的成果来自团队。**委派**就是把一项工作连同相应的权限交给别人。委派不是甩手，而是一项需要学习的管理技能。

## 哪些事该委派，哪些不该

**适合委派的：**

- 反复出现的例行工作，如对账、周报、排班；
- 别人能做到你八成水平的事，差的两成往往不影响结果；
- 能锻炼下属的事，即使他一开始做得慢；
- 下属比你更接近一线信息的事。

**不宜委派的：**

- 对下属的绩效评价、奖惩、辞退；
- 团队方向和优先级的最终决定；
- 涉及机密或敏感人事的事；
- 上级明确交给你本人的事，以及出了问题必须由你出面承担的危机。

还要算一笔账：教会小柯的下属对账，第一个月可能多花 10 小时，但以后每月都省下 8 小时，两个月就回本。

## 情境领导：因人而异

同一件事交给不同的人，方式应当不同。赫塞和布兰查德提出的**情境领导**模型认为：没有一种最好的领导方式，要看下属在这件事上的**能力**和**意愿**（包括信心）。领导者的行为分两种：**指导**（告诉做什么、怎么做、何时做）和**支持**（倾听、鼓励、让对方参与决定）。组合起来有四种方式：

<svg viewBox="0 0 620 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="m8a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="80" y="20" width="250" height="100" fill="#e1ebf8" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="330" y="20" width="250" height="100" fill="#fbe6cf" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="80" y="120" width="250" height="100" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="330" y="120" width="250" height="100" fill="#f6d6d2" stroke="#1d2a25" stroke-width="1.5"/>
<g text-anchor="middle" fill="#1d2a25">
<text x="205" y="58" font-size="16" font-weight="bold">S3 支持</text><text x="205" y="84">高支持、低指导：一起商量</text>
<text x="455" y="58" font-size="16" font-weight="bold">S2 教练</text><text x="455" y="84">高指导、高支持：讲清并解释</text>
<text x="205" y="158" font-size="16" font-weight="bold">S4 授权</text><text x="205" y="184">低指导、低支持：放手去做</text>
<text x="455" y="158" font-size="16" font-weight="bold">S1 指令</text><text x="455" y="184">高指导、低支持：一步步告诉</text>
</g>
<line x1="80" y1="220" x2="596" y2="220" stroke="#1d2a25" stroke-width="2" marker-end="url(#m8a)"/>
<line x1="80" y1="220" x2="80" y2="12" stroke="#1d2a25" stroke-width="2" marker-end="url(#m8a)"/>
<text x="330" y="240" text-anchor="middle" fill="#1d2a25" font-size="14">指导行为（低 → 高）</text>
<text x="44" y="120" text-anchor="middle" fill="#1d2a25" font-size="14" transform="rotate(-90 44 120)">支持行为（低 → 高）</text>
<rect x="80" y="252" width="125" height="58" fill="#e3f1e8" stroke="#1d2a25"/>
<rect x="205" y="252" width="125" height="58" fill="#e1ebf8" stroke="#1d2a25"/>
<rect x="330" y="252" width="125" height="58" fill="#fbe6cf" stroke="#1d2a25"/>
<rect x="455" y="252" width="125" height="58" fill="#f6d6d2" stroke="#1d2a25"/>
<g text-anchor="middle" fill="#1d2a25">
<text x="142" y="275" font-weight="bold">D4 → 授权</text><text x="142" y="297">能力强、意愿强</text>
<text x="267" y="275" font-weight="bold">D3 → 支持</text><text x="267" y="297">能力够、信心不稳</text>
<text x="392" y="275" font-weight="bold">D2 → 教练</text><text x="392" y="297">学了一些、受挫</text>
<text x="517" y="275" font-weight="bold">D1 → 指令</text><text x="517" y="297">新手、热情高</text>
</g>
</svg>

图下方一排是下属在**这项任务上**的状态，从右往左越来越成熟：

- **新手、热情高**：用**指令**式，讲清步骤，示范一遍，勤检查。
- **学了一些、开始受挫**：用**教练**式，仍然多指导，同时解释原因、鼓励、听他的想法。
- **能力够、但信心不稳**：用**支持**式，少告诉怎么做，多问“你打算怎么做？”，给信心。
- **能力强、意愿强**：用**授权**式，讲清结果，放手，只在约定的检查点看一看。

注意“状态”是针对具体任务的：一位资深销售谈客户是“能力强、意愿强”，第一次做预算却可能是新手。

## 委派时讲清三件事

不论用哪种方式，交代任务时都要讲清：

1. **期望的结果**：做成什么样、什么时候交、质量标准是什么。例如“每月 5 日前完成上月对账，差异超过 500 元的逐笔列出原因”。
2. **边界**：能动用哪些资源、可以自己决定什么、什么情况必须先问。例如“供应商要求改付款条件，先告诉我”。
3. **检查点**：什么时候看进度。新手第一次做，可以第二天就看一次初稿；熟手可能只看最终结果。

交代完，请对方用自己的话复述一遍，这比问“清楚了吗？”可靠得多。

授权也有程度之分，可以随着对方成长一级级往上放：

<svg viewBox="0 0 600 220" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<rect x="20" y="150" width="112" height="50" fill="#f6d6d2" stroke="#1d2a25"/>
<rect x="132" y="120" width="112" height="80" fill="#fbe6cf" stroke="#1d2a25"/>
<rect x="244" y="90" width="112" height="110" fill="#eef1f0" stroke="#1d2a25"/>
<rect x="356" y="60" width="112" height="140" fill="#e1ebf8" stroke="#1d2a25"/>
<rect x="468" y="30" width="112" height="170" fill="#e3f1e8" stroke="#1d2a25"/>
<g text-anchor="middle" fill="#1d2a25">
<text x="76" y="170" font-weight="bold">第 1 级</text><text x="76" y="190">照我说的做</text>
<text x="188" y="140" font-weight="bold">第 2 级</text><text x="188" y="160">调研后汇报</text>
<text x="300" y="110" font-weight="bold">第 3 级</text><text x="300" y="130">提方案我来定</text>
<text x="412" y="80" font-weight="bold">第 4 级</text><text x="412" y="100">你定，事后说</text>
<text x="524" y="50" font-weight="bold">第 5 级</text><text x="524" y="70">全权负责</text>
</g>
<text x="300" y="216" text-anchor="middle" fill="#1d2a25">下属越成熟，授权级别越高；交代任务时直接说明是第几级</text>
</svg>

## 演练一次委派

挑一件你本周想交出去的事，写下：交给谁？他在这件事上处于哪种状态？用哪种方式？结果、边界、检查点各是什么？然后找他当面谈 15 分钟。

## 常见误区

- **交出去就不管**：叫“授权”，其实是放任，出了问题又收回来，下属更没信心。
- **交了又收**：看到做法和自己不同就接过来重做。只要结果达标，允许别人用不同的方法。
- **只交苦活**：好的、露脸的事都留给自己，下属学不到东西。
- **对所有人用同一种方式**：对新手放手是放任，对老手盯步骤是不信任。

下面的例题是把同一件事交给三位状态不同的下属，可以看看怎样各用一种方式。

### 自测

1. 下属的绩效评价能不能委派给另一位下属来做？
2. 一位老员工能力很强，但最近因家事状态低落、没信心，接手一项熟悉的工作，宜用哪种方式？
3. 委派时要讲清哪三件事？

答案：1. 不能，绩效评价是管理者本人的职责。2. 支持式：少指导，多倾听、鼓励，帮他恢复信心。3. 期望的结果、边界、检查点。""",
        "沟通与会议": """## 说了，不等于说清楚了

周一例会上，经理说：“这个月大家抓紧点，客户那边比较关注。”散会后，有人以为要加班赶进度，有人以为要提高质量，有人以为要多给客户打电话。月底复盘，经理很生气：“我不是早就说过了吗？”

管理者的大部分工作都通过沟通完成：布置任务、听取汇报、向上请示、开会协调。沟通的效果不看你说了什么，而看**对方理解了什么、做了什么**。

## 先学会听和问

管理者容易犯的毛病是说得多、听得少。下属话说一半，就被打断给出了答案。

**积极倾听**有三个动作：

- **专注**：放下手机，看着对方，不急着想怎么回答；
- **复述确认**：“你的意思是，供应商下周交不了货，主要是因为原料涨价，对吗？”
- **追问感受和原因**：“这件事你最担心的是什么？”

**提问**分两种。**封闭式问题**用“是不是”“几号”来确认事实；**开放式问题**用“怎么看”“发生了什么”“你打算怎么做”来打开话题。想了解情况、培养下属，多用开放式问题；要确认决定时，用封闭式问题收口。

## 金字塔原理：结论先行

麦肯锡顾问芭芭拉·明托（Barbara Minto）提出的**金字塔原理**，是汇报和写作最实用的结构：

<svg viewBox="0 0 620 280" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<rect x="185" y="14" width="250" height="52" rx="8" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="2"/>
<text x="310" y="36" text-anchor="middle" fill="#2f8f5b" font-size="14" font-weight="bold">结论（先说）</text>
<text x="310" y="56" text-anchor="middle" fill="#1d2a25">建议把华东仓搬到嘉兴</text>
<line x1="250" y1="66" x2="110" y2="104" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="310" y1="66" x2="310" y2="104" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="370" y1="66" x2="510" y2="104" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="20" y="104" width="180" height="52" rx="6" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="1.5"/>
<rect x="220" y="104" width="180" height="52" rx="6" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="1.5"/>
<rect x="420" y="104" width="180" height="52" rx="6" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="1.5"/>
<g text-anchor="middle" fill="#1d2a25">
<text x="110" y="126" font-weight="bold">理由一</text><text x="110" y="146">租金每年省 120 万元</text>
<text x="310" y="126" font-weight="bold">理由二</text><text x="310" y="146">到主要客户更近</text>
<text x="510" y="126" font-weight="bold">理由三</text><text x="510" y="146">搬迁风险可控</text>
</g>
<g stroke="#1d2a25" stroke-width="1"><line x1="110" y1="156" x2="110" y2="180"/><line x1="310" y1="156" x2="310" y2="180"/><line x1="510" y1="156" x2="510" y2="180"/></g>
<rect x="20" y="180" width="180" height="56" rx="6" fill="#eef1f0" stroke="#1d2a25"/>
<rect x="220" y="180" width="180" height="56" rx="6" fill="#eef1f0" stroke="#1d2a25"/>
<rect x="420" y="180" width="180" height="56" rx="6" fill="#eef1f0" stroke="#1d2a25"/>
<g text-anchor="middle" fill="#1d2a25">
<text x="110" y="202">两地租金报价对比</text><text x="110" y="222">合同条款</text>
<text x="310" y="202">前十大客户位置</text><text x="310" y="222">平均运输时间</text>
<text x="510" y="202">分两批搬、周末作业</text><text x="510" y="222">备用仓库</text>
</g>
<text x="310" y="264" text-anchor="middle" fill="#1d2a25">自上而下：先结论，再理由，最后数据；同一层的理由互不重叠</text>
</svg>

四条规则：

1. **结论先行**：第一句话就说结论或要对方做的决定；
2. **以上统下**：上一层是下一层的概括，下一层支撑上一层；
3. **归类分组**：同一层的理由属于同一类，互不重叠，最好不超过三五条；
4. **逻辑递进**：按时间、重要性或结构排序。

为什么要结论先行？因为上级时间少、被打断多。按“背景、过程、结论”的顺序讲，对方往往听到一半就走神，最关键的那句话反而没听到。

## 书面沟通

邮件和工作消息被转发、被存档，比口头话更需要写清楚：

- **标题就是摘要**：“【需决定】华东仓搬迁方案，请周五前回复”，比“关于仓库的事”有用得多；
- **一封邮件一件事**，要对方做什么放在最前面；
- **短句、分点、给数字**，长背景放附件；
- **发出前读一遍**：假如对方只读第一段，他知道要做什么吗？

改写练习：把一封冗长的邮件压缩成三句话，依次是“结论或请求、主要理由、下一步或可选方案”。下面的例题就是这样一次改写。

## 向上沟通

和上级沟通，常见的问题是只带问题不带方案，或者报喜不报忧。几条原则：

- **带着方案去**：“A 和 B 两个方案，我建议 A，因为……需要您定的是预算。”
- **坏消息早说**：问题刚冒头时上级还有回旋余地，拖到最后就只能救火；
- **说清要什么**：是让上级知道、给意见，还是做决定？
- **用对方关心的语言**：上级关心成本、风险和对目标的影响，而不是技术细节。

## 会议：议程、结论、负责人

很多会议开了一小时，散会时没人说得清定了什么。一次有效的会议有三样东西：

<svg viewBox="0 0 620 200" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="m9a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="15" y="16" width="180" height="150" rx="8" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="2"/>
<rect x="220" y="16" width="180" height="150" rx="8" fill="#fbe6cf" stroke="#d08a1d" stroke-width="2"/>
<rect x="425" y="16" width="180" height="150" rx="8" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="2"/>
<line x1="197" y1="90" x2="216" y2="90" stroke="#1d2a25" stroke-width="2" marker-end="url(#m9a)"/>
<line x1="402" y1="90" x2="421" y2="90" stroke="#1d2a25" stroke-width="2" marker-end="url(#m9a)"/>
<g text-anchor="middle" fill="#1d2a25">
<text x="105" y="42" font-size="15" font-weight="bold">会前：议程</text>
<text x="105" y="70">会议目的：定什么</text><text x="105" y="94">每项议题和时间</text><text x="105" y="118">只请必要的人</text><text x="105" y="142">提前发材料</text>
<text x="310" y="42" font-size="15" font-weight="bold">会中：结论</text>
<text x="310" y="70">按议程、控时间</text><text x="310" y="94">先听少数意见</text><text x="310" y="118">每项议题收口</text><text x="310" y="142">当场念一遍决定</text>
<text x="515" y="42" font-size="15" font-weight="bold">会后：负责人</text>
<text x="515" y="70">24 小时内发纪要</text><text x="515" y="94">每件事一个负责人</text><text x="515" y="118">写明截止日期</text><text x="515" y="142">下次会先查进度</text>
</g>
<text x="310" y="192" text-anchor="middle" fill="#1d2a25">纪要不记“谁说了什么”，只记“定了什么、谁、哪天之前”</text>
</svg>

不是所有事都要开会。只需要通知的事，发消息；需要讨论和决定的事，才开会。

## 常见误区

- **把沟通当成“我说过了”**：没有确认对方的理解，就不算沟通完成；
- **汇报从头讲起**：结论埋在最后；
- **会而不议、议而不决、决而不行**：没有议程、没有结论、没有负责人。

### 自测

1. 金字塔原理的第一条规则是什么？
2. “你觉得这个方案的最大风险是什么？”是开放式还是封闭式问题？
3. 一份合格的会议纪要至少写清哪几项？

答案：1. 结论先行。2. 开放式问题。3. 定了什么、由谁负责、什么时候之前完成。""",
        "反馈与一对一": """## “你要更主动一点”

年中面谈时，主管对小冉说：“你整体还行，就是要更主动一点。”小冉点头称是，回去想了一晚上也不知道该改什么：是多发言？多加班？还是多向上级汇报？半年后，他还是“不够主动”。

这句反馈的问题在于：**太笼统**，对方无从下手。上一课讲了怎样把话说清楚，这一课讲管理者最常用、也最难说好的一种话：反馈。

## SBI 模型：情境、行为、影响

美国创新领导力中心（CCL）提出的 **SBI 模型**，把反馈分成三部分：

<svg viewBox="0 0 620 230" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="m10a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="15" y="16" width="180" height="140" rx="8" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="2"/>
<rect x="220" y="16" width="180" height="140" rx="8" fill="#fbe6cf" stroke="#d08a1d" stroke-width="2"/>
<rect x="425" y="16" width="180" height="140" rx="8" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="2"/>
<line x1="197" y1="86" x2="216" y2="86" stroke="#1d2a25" stroke-width="2" marker-end="url(#m10a)"/>
<line x1="402" y1="86" x2="421" y2="86" stroke="#1d2a25" stroke-width="2" marker-end="url(#m10a)"/>
<g text-anchor="middle" fill="#1d2a25">
<text x="105" y="42" font-size="15" font-weight="bold">S 情境</text>
<text x="105" y="66">什么时候、在哪里</text>
<text x="105" y="102" fill="#3a7bd5">“周三下午</text><text x="105" y="122" fill="#3a7bd5">和物流部的协调会上”</text>
<text x="310" y="42" font-size="15" font-weight="bold">B 行为</text>
<text x="310" y="66">看得见、听得到的事</text>
<text x="310" y="102" fill="#d08a1d">“你先拿出了三种</text><text x="310" y="122" fill="#d08a1d">发货方案和成本对比”</text>
<text x="515" y="42" font-size="15" font-weight="bold">I 影响</text>
<text x="515" y="66">对人、对事的结果</text>
<text x="515" y="102" fill="#2f8f5b">“会议半小时就定了，</text><text x="515" y="122" fill="#2f8f5b">物流部也很认可”</text>
</g>
<rect x="15" y="172" width="590" height="44" rx="8" fill="#eef1f0" stroke="#1d2a25"/>
<text x="310" y="199" text-anchor="middle" fill="#1d2a25">改进性反馈再加一步：问对方的想法，一起商定下一次怎么做</text>
</svg>

- **情境**要具体到时间和场合，让对方马上想起是哪件事；
- **行为**只说你看到、听到的，不加评价。“你在会上打断了小林三次”是行为；“你不尊重人”是评价，对方只会反驳；
- **影响**说清这个行为带来的结果，对客户、对团队、对你自己的感受。

拿开头的“要更主动一点”来改：“上周供应商延期（情境），你是到周五才告诉我的（行为），我们来不及调整，客户的交期只好推迟了两天（影响）。以后遇到这种情况，你觉得怎样能更早让我知道？”

## 肯定性反馈与改进性反馈

**肯定性反馈**告诉对方“这样做很好，继续”。它不是客套，而是让好的行为重复出现。“干得不错”没什么用，要用 SBI 说具体：好在哪里，带来了什么。

**改进性反馈**告诉对方“这样做有问题，要改”。几个要点：

- **及时**：事情过去几天以内说，别攒到年底一起算；
- **私下**：肯定可以当众，批评要关起门来；
- **对事不对人**：说行为，不给人贴标签；
- **问而不是训**：说完影响，问“你当时是怎么考虑的？”，也许对方有你不知道的原因；
- **约定下一步**：最后落到一个具体的改进行动。

两种反馈都要有。只有批评，下属会害怕和防御；只有表扬，问题会越积越多。

## 一对一面谈

**一对一**是管理者和每位下属定期的单独谈话，比如每一两周一次、每次 30 分钟。它是反馈、辅导和了解下属最好的场合，也最容易被“今天太忙”取消。一个常用的议程：

<svg viewBox="0 0 620 150" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<rect x="20" y="30" width="290" height="50" fill="#e3f1e8" stroke="#1d2a25"/>
<rect x="310" y="30" width="116" height="50" fill="#e1ebf8" stroke="#1d2a25"/>
<rect x="426" y="30" width="116" height="50" fill="#fbe6cf" stroke="#1d2a25"/>
<rect x="542" y="30" width="58" height="50" fill="#eef1f0" stroke="#1d2a25"/>
<g text-anchor="middle" fill="#1d2a25">
<text x="165" y="52" font-weight="bold">下属的议题（他先说）</text><text x="165" y="70">近况、卡点、需要的帮助</text>
<text x="368" y="52" font-weight="bold">双向反馈</text><text x="368" y="70">你对我、我对你</text>
<text x="484" y="52" font-weight="bold">成长与发展</text><text x="484" y="70">想学什么</text>
<text x="571" y="52" font-weight="bold">待办</text><text x="571" y="70">记下</text>
</g>
<g text-anchor="middle" fill="#1d2a25">
<text x="24" y="102">0</text><text x="310" y="102">15 分钟</text><text x="426" y="102">21</text><text x="542" y="102">27</text><text x="594" y="102">30</text>
</g>
<text x="310" y="136" text-anchor="middle" fill="#1d2a25">一次 30 分钟的一对一：约一半时间留给下属的议题</text>
</svg>

要点是：**这是下属的会，不是你的进度检查会**。进度可以在周会和系统里看，一对一谈的是表格里看不到的东西：他卡在哪里、在担心什么、想往哪里发展。谈完把双方的待办记下来，下次先看上次的待办。

## 艰难对话的准备

有些话很难开口：绩效不达标、和同事冲突、没能晋升。斯通、巴顿和希恩在《高难度谈话》中指出，每场艰难对话里其实有三层：**发生了什么事**、**双方的感受**、**这件事对“我是谁”的冲击**（比如“我是个能干的人”）。准备时：

1. **写下事实**：具体的 SBI，最好有数据和记录；
2. **想清目的**：希望谈完之后对方做什么改变？
3. **站到对方那边想**：他会怎么看这件事？他可能感到委屈、羞愧还是愤怒？
4. **准备开场白**：开门见山，例如“我想和你谈谈本季度的回款情况，我有些担心”；
5. **预演一遍**：可以请一位同事扮演下属，练一次。

谈的时候，说完事实就停下来，让对方说。沉默一会儿没关系。

## 练习：写一段 SBI

想一位下属最近做的一件事，好事和要改进的事各写一段 SBI，读给同事听：对方能否一下子明白是哪件事、为什么重要？下面的例题示范了怎样把“太不专业”改写成 SBI。

### 自测

1. “你最近态度有问题”为什么不是好的反馈？
2. 一对一面谈应当以谁的议题为主？
3. 改进性反馈在 SBI 之后，通常还要加哪一步？

答案：1. 没有具体情境和行为，只有评价，对方不知道指的是什么，也容易产生抵触。2. 以下属的议题为主。3. 询问对方的想法，并一起商定下一步的具体改进。""",
        "激励": """## 涨了工资，还是留不住人

技术骨干小汤提出离职。主管很意外：上个月刚给他涨了工资。和他聊完才知道，他在意的是“两年一直修旧系统，学不到东西”。另一个组的小罗却不一样：她刚买房，最关心的就是收入和稳定。

同样是“激励”，每个人在意的东西不同。管理者不能只靠一招。这一课介绍几种经典理论，它们各从一个角度回答：**人为什么愿意投入？**

## 需要的层次：马斯洛

心理学家马斯洛在 1943 年提出，人的需要由低到高分为五层：

<svg viewBox="0 0 620 270" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<polygon points="160,20 200,20 240,70 120,70" fill="#e3f1e8" stroke="#1d2a25"/>
<polygon points="120,70 240,70 280,120 80,120" fill="#e1ebf8" stroke="#1d2a25"/>
<polygon points="80,120 280,120 320,170 40,170" fill="#fbe6cf" stroke="#1d2a25"/>
<polygon points="40,170 320,170 340,200 20,200" fill="#f6d6d2" stroke="#1d2a25"/>
<polygon points="20,200 340,200 340,240 20,240" fill="#eef1f0" stroke="#1d2a25"/>
<g text-anchor="middle" fill="#1d2a25" font-weight="bold">
<text x="180" y="58">自我实现</text>
<text x="180" y="100">尊重</text>
<text x="180" y="150">社交与归属</text>
<text x="180" y="190">安全</text>
<text x="180" y="226">生理</text>
</g>
<g fill="#1d2a25">
<text x="360" y="58">有挑战、能成长的工作</text>
<text x="360" y="100">被认可、头衔、话语权</text>
<text x="360" y="150">融洽的团队、被接纳</text>
<text x="360" y="190">稳定的合同、社保、安全</text>
<text x="360" y="226">按时足额发工资、能休息</text>
</g>
<text x="310" y="262" text-anchor="middle" fill="#1d2a25">左：需要的层次　右：在职场中的样子</text>
</svg>

马斯洛的提醒有用：一个担心下个月房租的人，很难被“使命感”打动。但后来的研究并不支持“必须先满足低层、再追求高层”的严格顺序，人可以同时有多种需要。把它当作一份检查清单，而不是阶梯。

## 保健因素与激励因素：赫茨伯格

心理学家赫茨伯格在 1950 年代末调查工程师和会计师，问他们什么时候对工作特别满意、什么时候特别不满。他发现两类因素作用不同：

| | 保健因素 | 激励因素 |
|---|---|---|
| 例子 | 工资、公司政策、工作条件、与上级的关系、工作保障 | 成就感、被认可、工作本身、责任、成长 |
| 缺了 | 产生不满 | 没有满意，但不一定不满 |
| 有了 | 消除不满，但不带来干劲 | 带来满意和投入 |

所以，工资太低会让人不满、离开；但工资合理之后，再加钱带来的干劲有限，要靠工作本身让人投入。

## 自主、胜任、归属：自我决定论

心理学家德西和瑞安的**自我决定论**认为，人有三种基本心理需要，满足了就会产生发自内心的动力：

- **自主**：对怎么做有选择权。管理者可以只定结果，让下属决定方法；
- **胜任**：感到自己能做好、在进步。给略高于现有水平的任务，并给反馈；
- **归属**：和他人有联结，被团队接纳。

这引出**内在激励**与**外在激励**的区别。内在激励是事情本身有意思、有意义；外在激励是做了能得到奖金、晋升，或者避免惩罚。两者都需要。但研究发现，对本来就有兴趣的事，如果被处处用奖惩去控制，内在的兴趣可能被削弱。需要创造力的工作，更要给自主空间。

## 期望理论：三个环节相乘

心理学家弗鲁姆的**期望理论**把一个人愿意付出多少努力，看成三个环节的乘积：

<svg viewBox="0 0 620 200" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="m11a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="10" y="40" width="110" height="50" rx="8" fill="#eef1f0" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="250" y="40" width="110" height="50" rx="8" fill="#eef1f0" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="490" y="40" width="120" height="50" rx="8" fill="#eef1f0" stroke="#1d2a25" stroke-width="1.5"/>
<g text-anchor="middle" fill="#1d2a25" font-size="15" font-weight="bold"><text x="65" y="70">努力</text><text x="305" y="70">绩效</text><text x="550" y="70">奖励</text></g>
<line x1="122" y1="65" x2="246" y2="65" stroke="#3a7bd5" stroke-width="2.5" marker-end="url(#m11a)"/>
<line x1="362" y1="65" x2="486" y2="65" stroke="#d08a1d" stroke-width="2.5" marker-end="url(#m11a)"/>
<text x="185" y="30" text-anchor="middle" fill="#3a7bd5" font-weight="bold">期望</text>
<text x="185" y="114" text-anchor="middle" fill="#1d2a25">“我努力就能做到吗？”</text>
<text x="425" y="30" text-anchor="middle" fill="#d08a1d" font-weight="bold">工具性</text>
<text x="425" y="114" text-anchor="middle" fill="#1d2a25">“做到了真会有回报吗？”</text>
<text x="550" y="114" text-anchor="middle" fill="#2f8f5b" font-weight="bold">效价</text>
<text x="550" y="134" text-anchor="middle" fill="#1d2a25">“这回报我在乎吗？”</text>
<text x="310" y="170" text-anchor="middle" fill="#1d2a25">动力 ≈ 期望 × 工具性 × 效价：任何一环接近零，动力就接近零</text>
</svg>

用它来诊断：目标定得太高，没人相信做得到（期望低）；去年说好的奖金没兑现（工具性低）；奖励是一张购物卡，可大家更想要调休（效价低）。对策分别是：把目标定在够得着的地方并提供支持、说到做到、问清对方在乎什么。

## 公平感

心理学家亚当斯的**公平理论**指出，人不只看自己得到多少，还会把“自己的投入和回报之比”同别人比较。觉得吃亏，就可能减少投入、抱怨或离开。所以奖励的**标准要公开、程序要一致**：同样的业绩，不能因为谁跟领导关系近就拿得多。即使结果有差别，程序公正也能让人接受。

## 找出一位成员的激励因素

理论最终要落到具体的人。每个人在意的不一样，最好的办法是**问**。在一对一时问：

- “过去一年，哪一刻你觉得工作特别带劲？为什么？”
- “什么样的事最让你泄气？”
- “如果可以改变工作中的一件事，你会改什么？”
- “接下来一两年，你最想学会什么？”

把答案对照上面几种理论，看他最在乎的是收入、认可、成长、自主还是团队关系，然后找一件你能改变的事去做。下面的例题就是一位刚涨了工资仍要离职的骨干。

### 自测

1. 按赫茨伯格的理论，提高工资能带来持续的干劲吗？
2. 自我决定论说的三种基本需要是什么？
3. 团队完成了目标，承诺的奖金却一拖再拖，期望理论中哪个环节出了问题？

答案：1. 工资是保健因素，合理的工资能消除不满，但持续的干劲主要来自成就、认可、成长等激励因素。2. 自主、胜任、归属。3. 工具性，即“做到了真会有回报吗”。""",
        "招聘与面试": """## 聊得投缘，为什么招来就不合适

某公司招一名运营主管，部门经理和候选人聊了半小时，从老家聊到爱好，越聊越投缘，当场拍板。三个月后发现，这个人很会说，却做不出数据分析，也带不动人。

招错一个人代价很高：几个月的工资、团队的时间、重新招聘的成本，还有被打乱的士气。前面几课讲的委派、反馈和激励，前提都是有对的人。所以有人说：管理者最重要的决定之一，就是选人。

## 先画岗位画像

招人之前先回答：**这个岗位一年后做出什么样的成果，才算招对了人？**把答案写成一份**岗位画像**：

- **核心职责和成果**：例如“负责天猫店铺运营，一年内月销售额从 200 万元提高到 300 万元”；
- **关键能力**：数据分析、活动策划、跨部门协调，各自要到什么程度；
- **硬性条件**：必须有的经验或资质，越少越好，只留真正必要的；
- **加分项和排除项**：有了更好的，以及绝对不能接受的。

岗位画像要和用人部门、上级一起定。很多招聘失败，是因为面试官心里各有一个标准，事先没对齐。

## 结构化面试：同样的问题，同样的标准

随意聊天式的面试，凭的是面试官的感觉，而感觉很容易被候选人的口才、外貌、是否“合眼缘”左右。**结构化面试**的做法是：

- 根据岗位画像，事先定好要考察的能力和题目；
- 每位候选人回答同样的问题；
- 每道题有统一的评分标准，比如 1 到 5 分，每一档写清什么样的回答对应几分；
- 每位面试官**独立打分**，交了分再讨论。

大量研究的汇总分析发现，结构化面试对未来工作表现的预测，明显好于不设结构的随意交谈。

## 行为面试与 STAR 追问

结构化面试里最常用的是**行为面试题**：问候选人**过去实际做过**什么，而不是“如果遇到……你会怎么做”。后一种问法，人人都能说出漂亮的标准答案；过去的行为则更能反映将来。

候选人的回答常常很笼统，“我们团队做了很多优化”。这时用 **STAR** 追问，把一个真实的故事问清楚：

<svg viewBox="0 0 620 246" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="m12a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="10" y="20" width="135" height="60" rx="8" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="2"/>
<rect x="165" y="20" width="135" height="60" rx="8" fill="#fbe6cf" stroke="#d08a1d" stroke-width="2"/>
<rect x="320" y="20" width="135" height="60" rx="8" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="2"/>
<rect x="475" y="20" width="135" height="60" rx="8" fill="#f6d6d2" stroke="#d0453a" stroke-width="2"/>
<line x1="147" y1="50" x2="161" y2="50" stroke="#1d2a25" stroke-width="2" marker-end="url(#m12a)"/>
<line x1="302" y1="50" x2="316" y2="50" stroke="#1d2a25" stroke-width="2" marker-end="url(#m12a)"/>
<line x1="457" y1="50" x2="471" y2="50" stroke="#1d2a25" stroke-width="2" marker-end="url(#m12a)"/>
<g text-anchor="middle" fill="#1d2a25">
<text x="77" y="46" font-size="15" font-weight="bold">S 情境</text><text x="77" y="68">当时什么情况？</text>
<text x="232" y="46" font-size="15" font-weight="bold">T 任务</text><text x="232" y="68">你要负责什么？</text>
<text x="387" y="46" font-size="15" font-weight="bold">A 行动</text><text x="387" y="68">你具体做了什么？</text>
<text x="542" y="46" font-size="15" font-weight="bold">R 结果</text><text x="542" y="68">结果怎样？</text>
</g>
<rect x="10" y="100" width="600" height="130" rx="8" fill="#eef1f0" stroke="#1d2a25"/>
<text x="26" y="124" fill="#1d2a25" font-weight="bold">追问示例（题目：讲一次你让店铺销售额明显提升的经历）</text>
<text x="26" y="150" fill="#1d2a25">S：是哪一年、哪个店？当时销售额多少，问题出在哪？</text>
<text x="26" y="172" fill="#1d2a25">T：你的角色是什么？目标是谁定的？</text>
<text x="26" y="194" fill="#1d2a25">A：你本人做了哪三件事？哪个决定是你做的？遇到反对怎么办？</text>
<text x="26" y="214" fill="#1d2a25">R：提升了多少，怎么知道是你的做法带来的？回头看，哪里会做得不同？</text>
</svg>

追问的重点在 **A**：把“我们”问成“你”。真做过的人，细节越问越具体；没做过的人，越问越含糊。

## 工作样本：让候选人做一做

最直接的办法是让候选人做一小段真实的工作：招运营的，给一份脱敏的店铺数据，请他用 40 分钟找出问题并提三条建议；招客服主管的，请他处理一个模拟的客户投诉；招程序员的，写一段代码或修一个缺陷。工作样本要短、贴近真实工作，并且同样有评分标准。

## 减少偏见

面试官都有偏见，关键是用制度去减少它的影响：

- **相似偏见**：喜欢和自己学校、老乡、爱好相同的人。对策：严格按评分表打分。
- **第一印象和晕轮效应**：一个亮点让人觉得样样都好。对策：每道题、每项能力分开打分。
- **对比效应**：前一位很差，下一位显得特别好。对策：对照标准打分，而不是和前一位比。
- **群体压力**：最高职位的人先说，其他人跟着附和。对策：先独立交分，职位低的先发言。

另外要注意合规：不问与工作无关、可能构成歧视的问题，如婚育计划、籍贯、宗教信仰。

## 为一个岗位设计面试

动手做一次：选一个你熟悉的岗位，写出岗位画像，挑出三到四项关键能力，每项写一道行为面试题和三个追问，定好 1 到 5 分的评分标准，再设计一个 30 到 60 分钟的工作样本。下面的例题就是为客服主管设计的一套面试。

### 自测

1. “如果客户当面骂你，你会怎么办？”和“讲一次你被客户当面指责的经历”，哪个是行为面试题？
2. STAR 追问中，最要问细的是哪一部分？
3. 为什么要求面试官先独立打分再讨论？

答案：1. 后一个，它问的是过去实际发生的事。2. A 行动，要问清候选人本人具体做了什么。3. 避免受职位高的人或先发言者影响，减少从众和偏见。""",
        "培养与教练": """## 培训上了不少，能力没见长

某公司每年给新晋主管安排三天的管理培训，课程评分很高。可半年后再看，大家带团队的方式和培训前差不多。原因很简单：坐在教室里听懂了，不等于回到岗位上会做了。

招到对的人只是开始。这一课讲管理者怎样**培养**下属，尤其是用“教练”的方式，让人自己想清楚、自己成长。

## 70-20-10：能力主要在工作中长出来

美国创新领导力中心的研究者在 1980 年代访谈了许多成功的经理人，问他们是什么经历让自己成长最多。由此形成一条流传很广的经验法则：

<svg viewBox="0 0 620 210" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<rect x="20" y="30" width="406" height="56" fill="#2f8f5b"/>
<rect x="426" y="30" width="116" height="56" fill="#3a7bd5"/>
<rect x="542" y="30" width="58" height="56" fill="#d08a1d"/>
<text x="223" y="64" text-anchor="middle" fill="#ffffff" font-size="16" font-weight="bold">70% 在工作中历练</text>
<text x="484" y="64" text-anchor="middle" fill="#ffffff" font-size="15" font-weight="bold">20% 向人学</text>
<text x="571" y="64" text-anchor="middle" fill="#ffffff" font-size="15" font-weight="bold">10%</text>
<g fill="#1d2a25">
<text x="20" y="114">挑战性任务、轮岗、</text>
<text x="20" y="134">带新项目、处理难题</text>
<text x="426" y="114">教练、导师、</text>
<text x="426" y="134">反馈、观察榜样</text>
<text x="542" y="114">课程、</text>
<text x="542" y="134">读书</text>
</g>
<line x1="20" y1="156" x2="600" y2="156" stroke="#1d2a25" stroke-width="1"/>
<text x="310" y="182" text-anchor="middle" fill="#1d2a25">比例只是经验说法，不是精确测量；要点是三者配合，以历练为主</text>
</svg>

这个比例并不是精确的研究结论，各家说法也不一。它的价值在于提醒管理者：**培养人的主战场在日常工作中**。上课学到的东西，要配上实际的任务去用，再有人给反馈，才会变成能力。

## 用挑战性任务培养人

最有效的培养，是给一项“够一够才能做到”的任务：

- 让一位只做过执行的骨干，牵头一次跨部门的小项目；
- 让一位技术员给客户做一次方案讲解；
- 让一位老员工带一名新人。

挑选时注意三点：任务的难度要比他现有的能力高一截，但不是高到注定失败；事先讲清目标和你会提供的支持；做的过程中定期复盘，做完一起总结学到了什么。前面讲的委派，正是培养人最常用的机会。

## 教练：多问，少说

**教练**和指导不同。指导是“我告诉你怎么做”；教练是通过提问，帮对方自己看清目标、现状和路径。自己想出来的办法，人更愿意去做，也学得更深。

教练学者惠特默（John Whitmore）推广的 **GROW 模型**，把一次教练对话分成四步：

<svg viewBox="0 0 620 250" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="m13a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="10" y="16" width="140" height="190" rx="8" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="2"/>
<rect x="166" y="16" width="140" height="190" rx="8" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="2"/>
<rect x="322" y="16" width="140" height="190" rx="8" fill="#fbe6cf" stroke="#d08a1d" stroke-width="2"/>
<rect x="478" y="16" width="132" height="190" rx="8" fill="#f6d6d2" stroke="#d0453a" stroke-width="2"/>
<line x1="152" y1="56" x2="162" y2="56" stroke="#1d2a25" stroke-width="2" marker-end="url(#m13a)"/>
<line x1="308" y1="56" x2="318" y2="56" stroke="#1d2a25" stroke-width="2" marker-end="url(#m13a)"/>
<line x1="464" y1="56" x2="474" y2="56" stroke="#1d2a25" stroke-width="2" marker-end="url(#m13a)"/>
<g text-anchor="middle" fill="#1d2a25">
<text x="80" y="44" font-size="15" font-weight="bold">G 目标</text><text x="80" y="64" font-size="13">Goal</text>
<text x="80" y="98">“这次谈完，</text><text x="80" y="118">你希望得到什么？”</text><text x="80" y="150">“做到时是</text><text x="80" y="170">什么样子？”</text>
<text x="236" y="44" font-size="15" font-weight="bold">R 现状</text><text x="236" y="64" font-size="13">Reality</text>
<text x="236" y="98">“现在进展到哪了？”</text><text x="236" y="130">“已经试过什么？</text><text x="236" y="150">结果如何？”</text><text x="236" y="182">“卡在哪里？”</text>
<text x="392" y="44" font-size="15" font-weight="bold">O 选择</text><text x="392" y="64" font-size="13">Options</text>
<text x="392" y="98">“有哪些办法？”</text><text x="392" y="130">“还有呢？”</text><text x="392" y="162">“如果没有限制，</text><text x="392" y="182">你会怎么做？”</text>
<text x="544" y="44" font-size="15" font-weight="bold">W 行动</text><text x="544" y="64" font-size="13">Will / Way</text>
<text x="544" y="98">“你先做哪一步？</text><text x="544" y="118">什么时候？”</text><text x="544" y="150">“需要我</text><text x="544" y="170">支持什么？”</text>
</g>
<text x="310" y="236" text-anchor="middle" fill="#1d2a25">顺序可以来回，但最后一定要落到有日期的行动</text>
</svg>

比如下属小温说：“我一上台讲方案就紧张。”急着给建议的主管会说：“多练几次就好了。”用 GROW，可以先问“这次你想解决到什么程度？”（目标），再问“最近一次讲的时候，具体在哪个环节最紧张？”（现状），接着问“你觉得有哪些办法能缓解？还有呢？”（选择），最后问“下周例会之前，你打算先做哪一件？”（行动）。很可能他自己就会提出“先在组内试讲一次”。

教练时管理者要忍住给答案的冲动。一个粗略的标准：**对方说的时间应当多于你**。当然，对方确实缺知识或经验时，直接教更合适；教练适合对方有能力想出办法、只是需要理一理的时候。

## 个人发展计划

谈完之后，把成长目标写进一页**个人发展计划**，每半年回顾一次：

| 项目 | 示例 |
|---|---|
| 发展目标 | 一年内能独立负责一个 5 人以内的项目 |
| 现状与差距 | 执行扎实；缺少做计划和跨部门协调的经验 |
| 历练（70） | 下季度牵头仓库盘点改进项目 |
| 向人学（20） | 每月与项目部老周交流一次；主管每两周反馈一次 |
| 课程（10） | 参加项目管理基础课程 |
| 检查点 | 每季度在一对一中回顾，项目结束后总结 |

## 常见误区

- **把培养等同于送去上课**：课程只是一小部分，关键是回到岗位上的任务和反馈。
- **只培养“自己喜欢的人”**：每位下属都应有发展计划，哪怕目标是把现在的岗位做精。
- **假教练**：嘴上问问题，心里早有答案，一步步把对方往自己的答案上引。对方很快会察觉。
- **只谈不落地**：聊得很好，却没有行动和日期，下次见面一切照旧。

下面的例题示范怎样用 GROW 和一位想独立带项目的下属谈一次。

### 自测

1. 70-20-10 中的“70”指什么？
2. GROW 四个字母分别代表什么？
3. 下属是刚入职、完全没接触过的新手，你会优先用教练还是直接教？

答案：1. 在工作中历练，如挑战性任务、轮岗、处理难题。2. 目标、现状、选择、行动（意愿）。3. 优先直接教，新手缺的是知识和方法，等他有了一定基础再多用教练。""",
        "绩效管理": """## 年底的“惊喜”

年终评估时，主管给小鲁打了“待改进”。小鲁当场愣住：“这一年你从来没说过我哪里不好啊？”主管说：“你的报告老是拖。”小鲁说：“我一直以为报告晚一两天没关系。”两人不欢而散，小鲁三个月后离职了。

好的绩效管理，年底不应该有“惊喜”。它不是一年一次的打分，而是一个**全年循环**：

<svg viewBox="0 0 620 280" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="m14a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="210" y="14" width="200" height="56" rx="8" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="2"/>
<rect x="410" y="112" width="200" height="56" rx="8" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="2"/>
<rect x="210" y="210" width="200" height="56" rx="8" fill="#fbe6cf" stroke="#d08a1d" stroke-width="2"/>
<rect x="10" y="112" width="200" height="56" rx="8" fill="#f6d6d2" stroke="#d0453a" stroke-width="2"/>
<g text-anchor="middle" fill="#1d2a25">
<text x="310" y="38" font-size="15" font-weight="bold">1 明确期望</text><text x="310" y="58">目标、标准、行为要求</text>
<text x="510" y="136" font-size="15" font-weight="bold">2 持续反馈</text><text x="510" y="156">一对一、及时肯定和纠正</text>
<text x="310" y="234" font-size="15" font-weight="bold">3 定期评估</text><text x="310" y="254">季度回顾、年度评估</text>
<text x="110" y="136" font-size="15" font-weight="bold">4 结果应用</text><text x="110" y="156">发展、调薪、改进计划</text>
</g>
<path d="M412,44 C480,50 510,80 510,108" fill="none" stroke="#1d2a25" stroke-width="2" marker-end="url(#m14a)"/>
<path d="M510,170 C510,210 470,236 414,238" fill="none" stroke="#1d2a25" stroke-width="2" marker-end="url(#m14a)"/>
<path d="M208,238 C150,236 110,210 110,172" fill="none" stroke="#1d2a25" stroke-width="2" marker-end="url(#m14a)"/>
<path d="M110,110 C110,80 140,50 206,44" fill="none" stroke="#1d2a25" stroke-width="2" marker-end="url(#m14a)"/>
<text x="310" y="136" text-anchor="middle" fill="#1d2a25" font-weight="bold">全年循环</text>
<text x="310" y="156" text-anchor="middle" fill="#1d2a25">评估只是其中一环</text>
</svg>

## 明确期望

很多绩效问题其实是期望问题：下属根本不知道什么算“做得好”。年初或岗位变化时，要和每个人谈清楚：

- **结果目标**：做出什么，用什么衡量，例如“月度报表每月 3 日前提交，差错不超过 1 处”；
- **行为要求**：怎样做事，例如“发现进度风险，当天告知”；
- **权重**：哪几项最重要。

谈完写下来，双方都留一份。

## 持续反馈与定期评估

平时用前面讲的 SBI 反馈和一对一，让下属随时知道自己做得怎样。每季度做一次简短回顾，看目标进展、调整目标。到年底的正式评估，内容应当都是双方早已谈过的事，评估只是汇总和确认。

评估要基于**全年的事实记录**。建议给每位下属建一份简单的记录：日期、发生了什么、结果如何，好事和问题都记。

## 评分时的三种偏差

即使有记录，人在打分时仍会不自觉地走偏：

- **晕轮效应**：一个突出的优点或缺点，影响了对其他各项的判断。口才好的人，各项都被打了高分。对策：每一项单独对照证据打分。
- **近因效应**：只记得最近一两个月的表现，前面的都忘了。对策：翻全年记录再打分。
- **趋中倾向**：怕得罪人或怕麻烦，人人都打“中等”，做得好与差的拉不开。另一种相反的偏差是**宽大倾向**，人人都打高分。对策：用具体的行为描述定义每一档，并在管理者之间对照校准。

## 写一份绩效评语

好的评语有事实、有平衡、有方向。结构可以是：

1. **总体结论**，一句话；
2. **主要成绩**，两三条，每条有数据或事例；
3. **需要改进**，一两条，用行为描述，并说明影响；
4. **下一阶段的期望和支持**。

对比：“工作认真，有待提高”几乎没有信息；“全年 12 期月报全部按时，差错率从上半年的每期 3 处降到下半年的不到 1 处；主导了报销流程的简化，平均审批时间从 5 天缩短到 2 天。需要改进的是跨部门沟通：两次需求变更没有及时同步给销售部，导致返工。明年希望牵头一项跨部门项目，我会每月和你复盘一次”，下属才知道哪些该保持、哪些该改。

## 绩效改进计划与辞退

如果下属持续达不到要求，可以制定**绩效改进计划**：写明差距、具体目标、期限（常见 30 到 90 天）、公司提供的支持和检查节点。它的本意是给真正的改进机会，而不是走过场。

<svg viewBox="0 0 620 230" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="m14b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="10" y="20" width="130" height="56" rx="6" fill="#eef1f0" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="164" y="20" width="130" height="56" rx="6" fill="#fbe6cf" stroke="#d08a1d" stroke-width="1.5"/>
<rect x="318" y="20" width="140" height="56" rx="6" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="1.5"/>
<rect x="484" y="20" width="126" height="56" rx="6" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="1.5"/>
<rect x="318" y="140" width="140" height="56" rx="6" fill="#fbe6cf" stroke="#d08a1d" stroke-width="1.5"/>
<rect x="484" y="140" width="126" height="56" rx="6" fill="#f6d6d2" stroke="#d0453a" stroke-width="1.5"/>
<g text-anchor="middle" fill="#1d2a25">
<text x="75" y="44" font-weight="bold">发现差距</text><text x="75" y="64">有记录、已反馈</text>
<text x="229" y="44" font-weight="bold">改进计划</text><text x="229" y="64">目标、期限、支持</text>
<text x="388" y="44" font-weight="bold">到期评估</text><text x="388" y="64">对照计划逐项看</text>
<text x="547" y="44" font-weight="bold">达标</text><text x="547" y="64">恢复正常管理</text>
<text x="388" y="164" font-weight="bold">培训或调岗</text><text x="388" y="184">再给一次机会</text>
<text x="547" y="164" font-weight="bold">仍不能胜任</text><text x="547" y="184">依法解除、给补偿</text>
</g>
<line x1="142" y1="48" x2="160" y2="48" stroke="#1d2a25" stroke-width="2" marker-end="url(#m14b)"/>
<line x1="296" y1="48" x2="314" y2="48" stroke="#1d2a25" stroke-width="2" marker-end="url(#m14b)"/>
<line x1="460" y1="48" x2="480" y2="48" stroke="#1d2a25" stroke-width="2" marker-end="url(#m14b)"/>
<line x1="388" y1="78" x2="388" y2="136" stroke="#1d2a25" stroke-width="2" marker-end="url(#m14b)"/>
<line x1="460" y1="168" x2="480" y2="168" stroke="#1d2a25" stroke-width="2" marker-end="url(#m14b)"/>
<text x="396" y="112" fill="#d0453a">未达标</text>
<text x="310" y="222" text-anchor="middle" fill="#1d2a25">每一步都要书面记录，并让员工签收或留存送达证据</text>
</svg>

在中国，因绩效原因解除劳动合同要特别注意合法合规。按《劳动合同法》第四十条，员工**不能胜任工作，经过培训或者调整工作岗位，仍不能胜任**的，用人单位才可以解除，并且要提前 30 天书面通知，或者额外支付一个月工资；同时按工作年限支付经济补偿，一般是每满一年支付一个月工资，六个月以上不满一年的按一年算，不满六个月的支付半个月工资。考核排名末位并不等于“不能胜任”，最高人民法院的指导案例已明确这一点。所以平时的期望、反馈和记录，既是管理，也是证据。

“体面”同样重要：私下谈，讲清事实和依据，不羞辱人；给对方时间处理交接；对团队只说必要的信息，不议论离开的人。留下的人都在看你怎样对待离开的人。

### 自测

1. 只凭员工最近一次失误给出全年“较差”的评价，犯了哪种偏差？
2. 一位员工考核排在全部门最后一名，公司能否直接以此为由解除合同？
3. 一份好的绩效评语应包括哪几部分？

答案：1. 近因效应。2. 不能，排名末位不等于不能胜任，还要经过培训或调岗后仍不能胜任，并依法通知和支付经济补偿。3. 总体结论、有事实的主要成绩、用行为描述的改进点、下一阶段的期望和支持。""",
        "OKR 与 KPI": """## 指标全绿，公司却原地踏步

某电商公司的运营部，每个月的考核指标都完成得很好：上新数量、活动场次、客服响应时间，全部达标。可一年下来，复购率没涨，新品类也没做起来。老板问：“这一年我们到底往前走了多少？”

上一课讲了绩效管理，前提是有清楚的目标。这一课讲两种常用的目标工具：**KPI** 和 **OKR**。它们回答的问题不同。

## KPI：日常运营的体检表

**KPI**（关键绩效指标）衡量一项业务日常运转得好不好，比如：

- 客服：首次响应时间、一次解决率、满意度；
- 仓储：发货准时率、差错率；
- 财务：月结完成天数、应收账款周转天数。

KPI 像汽车仪表盘：转速、油量、水温在正常范围里，车就在正常运转。它通常长期存在，有明确的达标线，常和考核挂钩。它管的是“**保持好**”。

## OKR：要改变的那几件事

**OKR**（目标与关键结果）起源于英特尔，由格鲁夫（Andy Grove）推行，后来投资人杜尔（John Doerr）把它带到了谷歌，逐渐流行开来。它管的是“**往前走**”：这个季度最想推动的变化是什么。

- **O 目标**：定性、鼓舞人心、方向明确，一句话能记住。如“让老客户愿意一来再来”。
- **KR 关键结果**：可量化，说明怎样才算达成目标。每个目标配 **3 到 5 个**关键结果。

<svg viewBox="0 0 620 290" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<rect x="150" y="12" width="320" height="56" rx="8" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="2"/>
<text x="310" y="36" text-anchor="middle" fill="#2f8f5b" font-size="14" font-weight="bold">目标 O（定性、鼓舞人心）</text>
<text x="310" y="57" text-anchor="middle" fill="#1d2a25" font-size="14">让老客户愿意一来再来</text>
<g stroke="#1d2a25" stroke-width="1.5"><line x1="250" y1="68" x2="110" y2="96"/><line x1="310" y1="68" x2="310" y2="96"/><line x1="370" y1="68" x2="510" y2="96"/></g>
<rect x="15" y="96" width="190" height="70" rx="6" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="1.5"/>
<rect x="215" y="96" width="190" height="70" rx="6" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="1.5"/>
<rect x="415" y="96" width="190" height="70" rx="6" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="1.5"/>
<g text-anchor="middle" fill="#1d2a25">
<text x="110" y="118" font-weight="bold">KR1</text><text x="110" y="138">90 天复购率</text><text x="110" y="156">从 18% 提到 25%</text>
<text x="310" y="118" font-weight="bold">KR2</text><text x="310" y="138">会员月活跃人数</text><text x="310" y="156">从 4 万增到 6 万</text>
<text x="510" y="118" font-weight="bold">KR3</text><text x="510" y="138">退货率</text><text x="510" y="156">从 9% 降到 6%</text>
</g>
<g stroke="#1d2a25" stroke-width="1" stroke-dasharray="4 3"><line x1="110" y1="166" x2="110" y2="190"/><line x1="310" y1="166" x2="310" y2="190"/><line x1="510" y1="166" x2="510" y2="190"/></g>
<rect x="15" y="190" width="190" height="56" rx="6" fill="#eef1f0" stroke="#1d2a25"/>
<rect x="215" y="190" width="190" height="56" rx="6" fill="#eef1f0" stroke="#1d2a25"/>
<rect x="415" y="190" width="190" height="56" rx="6" fill="#eef1f0" stroke="#1d2a25"/>
<g text-anchor="middle" fill="#1d2a25">
<text x="110" y="212">做法：上线会员积分</text><text x="110" y="232">首单后 7 天回访</text>
<text x="310" y="212">做法：每周会员日</text><text x="310" y="232">个性化推荐</text>
<text x="510" y="212">做法：改尺码说明</text><text x="510" y="232">增加实拍图</text>
</g>
<text x="310" y="276" text-anchor="middle" fill="#1d2a25">关键结果是“结果”，不是任务；任务（做法）放在下一层，可以随时调整</text>
</svg>

几条写法要点：

- 关键结果写**结果**而不是**任务**。“上线会员积分系统”是任务，做完了复购率未必涨；“复购率从 18% 提到 25%”才是结果。
- 写清**起点和目标值**，便于季末计算完成度：`完成度 = (实际值 − 起点) ÷ (目标值 − 起点)`。例如退货率从 9% 降到 7%，完成度 = (7 − 9) ÷ (6 − 9) = 2 ÷ 3 ≈ 67%。
- 目标要有**挑战性**。谷歌的做法是：关键结果平均完成 60% 到 70% 就算不错；如果每次都 100% 完成，说明定得太保守。
- **数量少而精**：一个团队一个季度一到三个目标。

## 两者的区别与配合

| | KPI | OKR |
|---|---|---|
| 回答 | 日常运营正常吗 | 这季度要推动什么变化 |
| 周期 | 长期、持续 | 通常一季度 |
| 目标值 | 达标线，应当做到 | 有挑战，做到七成就不错 |
| 与奖金 | 常直接挂钩 | 一般不直接挂钩 |
| 数量 | 可以较多 | 很少，聚焦 |

为什么 OKR 一般不直接和奖金挂钩？因为一旦挂钩，人人都会把目标定低，以保证完成，“挑战”就没了。

两者可以配合：KPI 守住底线，OKR 推动变化。当某项 KPI 亮红灯、需要大改进时，它可以成为一个季度的 OKR；OKR 做成之后，新的水平又可以变成日常的 KPI。开头那家公司的问题，正是只有 KPI、没有 OKR，日常都正常，但没人负责“往前走”。

## 为你的团队写一组 OKR

1. 问团队：如果这个季度只能做成一件让局面明显变好的事，是什么？写成一句目标；
2. 问：到季末，凭什么判断它做成了？写出 3 到 5 个可量化的关键结果，标明起点和目标值；
3. 检查：每个关键结果都是结果而不是任务吗？全部达成，目标就算实现了吗？
4. 每周花 10 分钟更新进度和信心，季末打分、复盘。

下面的例题计算了一个售后团队的 OKR 完成度，并比较了 OKR 和 KPI。

### 自测

1. “本季度完成 3 次客户满意度调研”适合做关键结果吗？
2. 一个关键结果是“新客户数从 200 增加到 500”，实际做到 380，完成度是多少？
3. 为什么一般不把 OKR 的完成度直接和奖金挂钩？

答案：1. 不太合适，这是任务；应改成结果，如“满意度从 80% 提高到 88%”。2. (380 − 200) ÷ (500 − 200) = 180 ÷ 300 = 60%。3. 挂钩后人们会把目标定低以确保完成，OKR 就失去了挑战性。""",
        "指标设计": """## 墙上的大屏很好看

某公司前台挂着一块大屏：“累计注册用户突破 1000 万”“今日访问量 52 万”。数字一天比一天大，大家看着很振奋。可是财务报表显示，付费用户已经连续三个季度下降。

上一课讲了 KPI 和 OKR。可无论哪一种，都离不开指标。**指标选错了，团队越努力，可能离目标越远。**

## 先行指标与滞后指标

**滞后指标**是最终的结果，如季度收入、利润、客户流失率。它很重要，但等你看到时，事情已经发生了，来不及改。

**先行指标**是能提前预示结果、而且团队今天就能影响的数字。以一个销售团队为例：

<svg viewBox="0 0 620 200" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="m16a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="10" y="50" width="130" height="60" rx="8" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="2"/>
<rect x="166" y="50" width="130" height="60" rx="8" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="2"/>
<rect x="322" y="50" width="130" height="60" rx="8" fill="#fbe6cf" stroke="#d08a1d" stroke-width="2"/>
<rect x="478" y="50" width="132" height="60" rx="8" fill="#f6d6d2" stroke="#d0453a" stroke-width="2"/>
<g text-anchor="middle" fill="#1d2a25">
<text x="75" y="76" font-weight="bold">每周有效拜访</text><text x="75" y="96">本周就能改变</text>
<text x="231" y="76" font-weight="bold">合格商机数</text><text x="231" y="96">几周后见分晓</text>
<text x="387" y="76" font-weight="bold">签约金额</text><text x="387" y="96">一两个月后</text>
<text x="544" y="76" font-weight="bold">季度收入</text><text x="544" y="96">季末才知道</text>
</g>
<line x1="142" y1="80" x2="162" y2="80" stroke="#1d2a25" stroke-width="2" marker-end="url(#m16a)"/>
<line x1="298" y1="80" x2="318" y2="80" stroke="#1d2a25" stroke-width="2" marker-end="url(#m16a)"/>
<line x1="454" y1="80" x2="474" y2="80" stroke="#1d2a25" stroke-width="2" marker-end="url(#m16a)"/>
<line x1="10" y1="34" x2="606" y2="34" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#m16a)"/>
<text x="10" y="24" fill="#2f8f5b" font-weight="bold">先行：早看到、能影响</text>
<text x="606" y="24" text-anchor="end" fill="#d0453a" font-weight="bold">滞后：是结果、改不了</text>
<text x="310" y="146" text-anchor="middle" fill="#1d2a25">管理靠先行指标，评价看滞后指标</text>
<text x="310" y="170" text-anchor="middle" fill="#1d2a25">要定期检验：先行指标涨了，滞后指标真的跟着涨吗？</text>
</svg>

选先行指标时要验证它和结果真的有关系。如果拜访次数翻倍，签约金额却不动，说明拜访的质量或对象有问题，这个先行指标要换。

## 北极星指标

**北极星指标**是一个最能反映“用户得到了价值、公司也因此成长”的核心数字，让全公司朝同一方向用力。常被举的例子：住宿平台看“预订的间夜数”，而不是网站访问量；外卖平台看“完成的订单数”。

好的北极星指标有三个特点：反映用户真正得到的价值；能预示长期收入；各团队都能找到自己影响它的方式。

## 平衡计分卡：不只看财务

只看财务数字，容易为了短期利润牺牲长期能力。卡普兰和诺顿在 1992 年提出**平衡计分卡**，从四个维度看一个组织：

<svg viewBox="0 0 620 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="m16b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="190" y="12" width="240" height="56" rx="8" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="2"/>
<rect x="190" y="84" width="240" height="56" rx="8" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="2"/>
<rect x="190" y="156" width="240" height="56" rx="8" fill="#fbe6cf" stroke="#d08a1d" stroke-width="2"/>
<rect x="190" y="228" width="240" height="56" rx="8" fill="#f6d6d2" stroke="#d0453a" stroke-width="2"/>
<g text-anchor="middle" fill="#1d2a25">
<text x="310" y="36" font-size="15" font-weight="bold">财务</text><text x="310" y="56">收入增长、利润率、现金流</text>
<text x="310" y="108" font-size="15" font-weight="bold">客户</text><text x="310" y="128">满意度、复购率、市场份额</text>
<text x="310" y="180" font-size="15" font-weight="bold">内部流程</text><text x="310" y="200">交付周期、质量、效率</text>
<text x="310" y="252" font-size="15" font-weight="bold">学习与成长</text><text x="310" y="272">员工技能、系统、文化</text>
</g>
<line x1="450" y1="252" x2="450" y2="44" stroke="#1d2a25" stroke-width="2" marker-end="url(#m16b)"/>
<text x="462" y="140" fill="#1d2a25">底层支撑上层：</text>
<text x="462" y="160" fill="#1d2a25">人和系统 → 流程</text>
<text x="462" y="180" fill="#1d2a25">→ 客户 → 财务</text>
<text x="170" y="40" text-anchor="end" fill="#d0453a">滞后、看结果</text>
<text x="170" y="256" text-anchor="end" fill="#2f8f5b">先行、打基础</text>
</svg>

每个维度选两三个指标，就构成一张更平衡的计分卡。四个维度之间是因果关系：员工能力和系统好了，流程才会好；流程好了，客户才满意；客户满意，财务结果才可持续。

## 古德哈特定律：指标一旦成为目标就会失真

经济学家古德哈特的观察后来被概括为：**一个指标一旦被当成目标，它就不再是好的指标。**原因是人会想办法“做数字”，而不是做事情：

- 考核客服的通话时长，客服就匆匆挂电话，问题没解决，重复来电增加；
- 考核代码行数，程序员就写冗长的代码；
- 考核“结案率”，难办的案子就被一拖再拖，不予受理。

对策：

- **配一个制衡指标**：考核速度，同时考核质量，如通话时长配一次解决率；
- **定期更换或轮换**部分指标；
- **数字配合观察**：经常去一线看看，听听客户怎么说；
- 设计时先问自己：**如果我是员工，想钻空子，会怎么钻？**

## 虚荣指标

**虚荣指标**是看起来很好、却不能指导决策的数字，比如累计注册用户、累计下载量、页面浏览量。累计数只会涨不会跌，看不出最近是变好还是变坏。与之相对的是**可行动指标**：活跃用户、留存率、付费转化率，它们会涨也会跌，能告诉你该做什么。

判断方法：问“这个数字变了，我会做出什么不同的决定？”答不上来的，多半是虚荣指标。

## 评一张仪表盘

拿到一张团队仪表盘，可以逐项问：

1. 有没有一个最核心的指标？
2. 先行和滞后指标都有吗？
3. 有没有累计数之类的虚荣指标？
4. 每个被考核的指标，有没有制衡指标？
5. 每个指标有没有明确的负责人和目标值？

下面的例题评价了一个客服中心的指标体系。

### 自测

1. “本月新增合格商机数”和“本季度收入”，哪个是先行指标？
2. 用古德哈特定律解释：只考核医院的“平均住院天数”可能带来什么问题？
3. “公众号累计关注人数 50 万”为什么常被看作虚荣指标？

答案：1. 新增合格商机数是先行指标。2. 医院可能让病人过早出院，导致再次入院增加，应配上再入院率等制衡指标。3. 它只增不减，看不出近期是否变好，也无法指导决策；应看活跃读者数、阅读率等。""",
        "冲突与谈判": """## 两个部门，一笔预算

下半年的市场预算只剩 50 万元。华东区经理要拿去办一场行业展会，华南区经理要投到线上广告。两人在会上越吵越僵：“展会是我们最重要的获客渠道！”“线上才是趋势，你们那套早过时了！”总监夹在中间，只好说“回头再议”。

有人的地方就有冲突。冲突本身不是坏事，它常常暴露出真实的分歧；坏的是处理方式。前面讲过团队的震荡期和艰难对话，这一课讲管理者怎样处理冲突、怎样谈判。

## 五种处理冲突的方式

托马斯和基尔曼用两个维度描述人在冲突中的反应：多大程度上坚持**自己的**利益，多大程度上照顾**对方的**利益。由此分出五种方式：

<svg viewBox="0 0 620 320" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="m17a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<line x1="90" y1="270" x2="600" y2="270" stroke="#1d2a25" stroke-width="2" marker-end="url(#m17a)"/>
<line x1="90" y1="270" x2="90" y2="12" stroke="#1d2a25" stroke-width="2" marker-end="url(#m17a)"/>
<text x="345" y="296" text-anchor="middle" fill="#1d2a25" font-size="14">照顾对方的程度（低 → 高）</text>
<text x="50" y="140" text-anchor="middle" fill="#1d2a25" font-size="14" transform="rotate(-90 50 140)">坚持自己的程度（低 → 高）</text>
<rect x="105" y="24" width="160" height="58" rx="8" fill="#f6d6d2" stroke="#d0453a" stroke-width="2"/>
<rect x="420" y="24" width="160" height="58" rx="8" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="2"/>
<rect x="262" y="118" width="160" height="58" rx="8" fill="#fbe6cf" stroke="#d08a1d" stroke-width="2"/>
<rect x="105" y="200" width="160" height="58" rx="8" fill="#eef1f0" stroke="#1d2a25" stroke-width="2"/>
<rect x="420" y="200" width="160" height="58" rx="8" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="2"/>
<g text-anchor="middle" fill="#1d2a25">
<text x="185" y="48" font-size="15" font-weight="bold">竞争</text><text x="185" y="70">紧急、涉及原则</text>
<text x="500" y="48" font-size="15" font-weight="bold">合作</text><text x="500" y="70">双方利益都重要</text>
<text x="342" y="142" font-size="15" font-weight="bold">妥协</text><text x="342" y="164">势均力敌、时间紧</text>
<text x="185" y="224" font-size="15" font-weight="bold">回避</text><text x="185" y="246">小事、需要冷静</text>
<text x="500" y="224" font-size="15" font-weight="bold">迁就</text><text x="500" y="246">对方更在乎此事</text>
</g>
</svg>

- **竞争**：坚持己见，争个输赢。适合紧急情况或涉及安全、合规等原则问题。
- **合作**：一起找能同时满足双方的方案。最费时间，但适合重要、需要长期合作的事。
- **妥协**：各让一步，“一人一半”。快，但双方都只得到一部分。
- **回避**：先不处理。适合鸡毛蒜皮的小事，或者双方正在气头上。
- **迁就**：让对方得到想要的。适合这件事对对方更重要，或者自己确实错了。

没有哪种方式永远对。问题是很多人只会一两种：有人遇事就争，有人遇事就躲。新任管理者最常见的是“回避”，把该处理的冲突拖成了大问题。

## 立场与利益

费希尔和尤里在《谈判力》（Getting to Yes）中讲过一个故事：两个人抢一个橙子，最后切成两半，一人一半。结果一个人只要果汁，把皮扔了；另一个人只要果皮做蛋糕，把果肉扔了。如果问清楚各自**为什么**要橙子，两人都能得到全部想要的。

- **立场**是嘴上要的东西：“我要这 50 万元。”
- **利益**是背后的原因：“我需要下半年拿到 200 条合格的销售线索。”

立场往往对立，利益却可能兼容。回到开头：如果两位经理真正要的都是“销售线索”，就可以比较两种渠道过去每条线索的成本，或者把展会规模缩小、省下的钱先试投一部分线上广告，看哪种效果好。问利益的关键问题是：“**你为什么需要这个？如果得到了，会帮你解决什么？**”

## 原则式谈判与 BATNA

《谈判力》提出**原则式谈判**的四条原则：

1. **把人和问题分开**：对事强硬，对人温和；
2. **关注利益，而不是立场**；
3. **先多想几个方案，再做决定**，争取让双方都有收获；
4. **坚持使用客观标准**：市场价格、行业惯例、历史数据，而不是比谁嗓门大。

谈判中最重要的筹码是 **BATNA**：谈判达不成时，你的最佳替代方案。BATNA 越好，你越不必勉强接受一个差协议。例如你是采购，供应商报价 100 元/件：

<svg viewBox="0 0 620 200" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<rect x="220" y="80" width="140" height="24" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="1.5"/>
<line x1="40" y1="92" x2="590" y2="92" stroke="#1d2a25" stroke-width="2"/>
<g stroke="#1d2a25" stroke-width="2"><line x1="220" y1="80" x2="220" y2="104"/><line x1="300" y1="80" x2="300" y2="104"/><line x1="360" y1="80" x2="360" y2="104"/><line x1="460" y1="80" x2="460" y2="104"/></g>
<g text-anchor="middle" fill="#1d2a25">
<text x="220" y="124">88 元</text><text x="300" y="124">92 元</text><text x="360" y="124">95 元</text><text x="460" y="124">100 元</text>
</g>
<text x="220" y="62" text-anchor="middle" fill="#d08a1d">供应商的底线</text>
<text x="360" y="44" text-anchor="middle" fill="#3a7bd5">你的底线</text>
<text x="460" y="62" text-anchor="middle" fill="#d0453a">供应商开价</text>
<text x="300" y="150" text-anchor="middle" fill="#1d2a25">你的 BATNA：另一家报 92 元，但交期慢一周，折算约 95 元</text>
<text x="290" y="174" text-anchor="middle" fill="#2f8f5b" font-weight="bold">绿色区间 88～95 元：双方都能接受，协议在这里达成</text>
</svg>

你的 BATNA 是另一家供应商：报价 92 元，但交期慢一周，你估计折算下来相当于 95 元。所以超过 95 元你就该走开；低于 95 元，签这一家更划算。如果供应商的底线是 88 元，双方的可谈区间就在 88 到 95 元之间。谈判前做两件事：**弄清并改善自己的 BATNA**，比如多找一家供应商；**估计对方的 BATNA**，对方没有别的大客户时，他比你更着急。

## 演练一次资源争夺

找一位同事扮演对方，选一次真实的资源之争，如抢人、抢预算、抢上线时间。谈之前写下：双方的立场、各自的利益、你的 BATNA 和对方的 BATNA、至少三个可选方案、可以引用的客观标准。谈完复盘：哪个问题打开了局面？下面的例题就是两个部门争两名新工程师。

## 常见误区

- **把谈判当比赛**：一心要赢，对方下次不再和你合作；
- **太早让步**：没弄清对方的利益，就先把价格让下去；
- **不知道自己的底线**：谈着谈着就接受了比替代方案还差的条件；
- **私下各自找老板**：绕开对方告状，冲突从事情变成了人。

### 自测

1. 两个同事为周会时间争执，其中一人很在意，另一人觉得无所谓，宜用哪种方式？
2. “我要 3 个人”是立场还是利益？
3. 你的 BATNA 很差时，谈判前该做什么？

答案：1. 不在乎的一方可以迁就。2. 立场，背后的利益可能是“按期交付某个功能”。3. 尽量改善 BATNA，如找更多备选方案；同时不要暴露自己没有退路。""",
        "项目管理基础": """## “下个月办一场客户大会，你来负责”

市场部的小庞接到任务：一个半月后办一场 300 人的客户大会，预算 60 万元。她第一反应是打开表格列待办：订场地、请嘉宾、做物料……列了几十条，越列越慌，不知道哪件先做、要花多少钱、谁来做。

**项目**是在一定时间内、为了一个独特成果而做的一次性工作，比如办一场活动、上线一个系统、开一家新店、搬一次办公室。它不同于日常运营：每次都有新问题，有明确的开始和结束。这一阶段的几课讲怎样把事情做成，先从项目的基本工具讲起。

## 三重约束：范围、时间、成本

每个项目都受三样东西约束：

<svg viewBox="0 0 600 285" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<polygon points="300,30 120,220 480,220" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="2.5"/>
<text x="300" y="20" text-anchor="middle" fill="#1d2a25" font-size="15" font-weight="bold">范围（做多少、做到什么程度）</text>
<text x="110" y="244" text-anchor="middle" fill="#1d2a25" font-size="15" font-weight="bold">时间（工期）</text>
<text x="490" y="244" text-anchor="middle" fill="#1d2a25" font-size="15" font-weight="bold">成本（钱和人）</text>
<text x="300" y="160" text-anchor="middle" fill="#1d2a25" font-size="15" font-weight="bold">质量</text>
<text x="300" y="182" text-anchor="middle" fill="#1d2a25">夹在中间</text>
<text x="300" y="274" text-anchor="middle" fill="#2f8f5b">动一条边，其他边就要跟着动</text>
</svg>

三者互相牵制。老板要求“提前两周”，就要么砍掉部分内容（缩范围），要么加人加钱（增成本），否则被牺牲的往往是质量。项目经理的一项基本功，是在需求变化时把这笔账算给大家看：“加这个功能可以，需要多两周，或者多一个人。”

## 工作分解结构：把大目标拆成小工作

**工作分解结构**（WBS）把项目的全部工作，一层层拆成更小、可管理的部分。最底层叫**工作包**，要细到**能指定一个负责人、能估出时间和费用**。小庞的客户大会可以这样拆：

<svg viewBox="0 0 620 270" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<rect x="220" y="10" width="180" height="40" rx="6" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="2"/>
<text x="310" y="35" text-anchor="middle" fill="#1d2a25" font-size="14" font-weight="bold">300 人客户大会</text>
<line x1="80" y1="70" x2="540" y2="70" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="310" y1="50" x2="310" y2="70" stroke="#1d2a25" stroke-width="1.5"/>
<g stroke="#1d2a25" stroke-width="1.5"><line x1="80" y1="70" x2="80" y2="84"/><line x1="233" y1="70" x2="233" y2="84"/><line x1="387" y1="70" x2="387" y2="84"/><line x1="540" y1="70" x2="540" y2="84"/></g>
<rect x="15" y="84" width="130" height="36" rx="6" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="1.5"/>
<rect x="168" y="84" width="130" height="36" rx="6" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="1.5"/>
<rect x="322" y="84" width="130" height="36" rx="6" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="1.5"/>
<rect x="475" y="84" width="130" height="36" rx="6" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="1.5"/>
<g text-anchor="middle" fill="#1d2a25" font-weight="bold">
<text x="80" y="107">1 场地与后勤</text><text x="233" y="107">2 内容与嘉宾</text><text x="387" y="107">3 邀约与报名</text><text x="540" y="107">4 宣传与物料</text>
</g>
<g fill="#1d2a25">
<text x="22" y="150">1.1 选定并签场地</text><text x="22" y="174">1.2 餐饮和住宿</text><text x="22" y="198">1.3 舞台和音响</text><text x="22" y="222">1.4 现场人员排班</text>
<text x="175" y="150">2.1 定议程</text><text x="175" y="174">2.2 邀请嘉宾</text><text x="175" y="198">2.3 审讲稿和课件</text><text x="175" y="222">2.4 彩排</text>
<text x="329" y="150">3.1 客户名单</text><text x="329" y="174">3.2 发邀请函</text><text x="329" y="198">3.3 报名与确认</text><text x="329" y="222">3.4 签到系统</text>
<text x="482" y="150">4.1 设计主视觉</text><text x="482" y="174">4.2 印刷物料</text><text x="482" y="198">4.3 礼品采购</text><text x="482" y="222">4.4 会后传播</text>
</g>
<text x="310" y="258" text-anchor="middle" fill="#1d2a25">第三层是工作包：每一项都能指定负责人、估出时间和费用</text>
</svg>

两条原则：一是**按成果拆**，而不是按部门拆；二是**不重不漏**，所有工作加起来正好是整个项目，不在分解结构里的工作就不做。

## 里程碑

**里程碑**是项目中的关键时间点，标志一个重要成果完成，本身不占工期。它像路上的界碑，让人一眼看出项目走到哪了。小庞的项目可以设：

| 里程碑 | 日期 | 完成标志 |
|---|---|---|
| 场地签约 | 第 1 周末 | 合同盖章 |
| 议程和嘉宾确定 | 第 3 周末 | 议程定稿，嘉宾书面确认 |
| 报名达到 300 人 | 第 5 周末 | 确认名单 300 人 |
| 大会举行 | 第 6 周 | 当天顺利举行 |
| 项目收尾 | 第 7 周 | 结算完毕，复盘报告发出 |

## 干系人分析

**干系人**是会影响项目、或者被项目影响的人和部门：老板、财务、销售、嘉宾、客户、酒店、供应商……常用的方法是按两个维度给他们分类：**影响力**大小、对项目的**关心程度**高低。

- 影响力大、关心程度高（如分管副总）：**重点管理**，关键决定前先沟通；
- 影响力大、关心程度低（如财务总监）：**让其满意**，按时报预算，不给意外；
- 影响力小、关心程度高（如销售同事）：**及时告知**进展；
- 影响力小、关心程度低：**一般关注**。

很多项目不是败在技术上，而是败在某个关键人物“没人告诉过我”。

## 项目章程：一页纸讲清项目

项目启动时，写一份**项目章程**，请发起人（通常是上级）签字确认。内容包括：项目目的、要交付的成果、**不包括什么**、主要里程碑、预算、项目经理及其权限、主要干系人、已知的风险、成功标准。它的作用是让所有人从第一天起对“我们要做什么、不做什么”有同一个理解，以后有人想加需求时，也有据可依。

## 常见误区

- **不拆就开干**：边做边想，做到一半发现漏了大块工作；
- **范围悄悄膨胀**：今天加一点、明天加一点，时间和预算却没变；
- **只有截止日，没有里程碑**：最后一周才发现做不完；
- **忽视干系人**：财务、法务等到最后才知道，一句话就能让项目停下。

下面的例题为一家 40 人公司的办公室搬迁做了工作分解，并排出了里程碑。

### 自测

1. 项目的三重约束是哪三项？
2. 工作分解结构的最底层要细到什么程度？
3. 一位副总对项目有否决权，但平时不太过问。按干系人分析该怎样对待他？

答案：1. 范围、时间、成本。2. 细到能指定一个负责人、能估出时间和费用的工作包。3. 影响力大、关心程度低，要让其满意：定期简要汇报，关键决定前征求意见，不给意外。""",
        "进度与风险": """## 每件事都在做，项目还是延期了

上一课小庞做好了工作分解。接下来的问题是：这些工作谁先谁后？哪些可以同时做？最晚哪天要完成？哪件事一拖，整个项目就跟着拖？

## 甘特图：把计划画在时间轴上

**甘特图**用横条表示每项任务的起止时间，一眼就能看出谁先谁后、哪些并行。以开一家新门店为例，各项任务和先后关系是：

| 任务 | 工期 | 前置任务 |
|---|---|---|
| A 签租约 | 2 周 | 无 |
| B 装修 | 6 周 | A |
| C 招聘店员 | 4 周 | A |
| D 采购设备 | 3 周 | A |
| E 培训店员 | 2 周 | C |
| F 安装设备 | 1 周 | B、D |
| G 试营业 | 1 周 | E、F |

<svg viewBox="0 0 620 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<g stroke="#c8d0cc" stroke-width="1">
<line x1="130" y1="30" x2="130" y2="250"/><line x1="175" y1="30" x2="175" y2="250"/><line x1="220" y1="30" x2="220" y2="250"/><line x1="265" y1="30" x2="265" y2="250"/><line x1="310" y1="30" x2="310" y2="250"/><line x1="355" y1="30" x2="355" y2="250"/><line x1="400" y1="30" x2="400" y2="250"/><line x1="445" y1="30" x2="445" y2="250"/><line x1="490" y1="30" x2="490" y2="250"/><line x1="535" y1="30" x2="535" y2="250"/><line x1="580" y1="30" x2="580" y2="250"/>
</g>
<g text-anchor="middle" fill="#1d2a25">
<text x="130" y="22">0</text><text x="220" y="22">2</text><text x="310" y="22">4</text><text x="400" y="22">6</text><text x="490" y="22">8</text><text x="580" y="22">10 周</text>
</g>
<g fill="#1d2a25">
<text x="10" y="55">A 签租约</text><text x="10" y="85">B 装修</text><text x="10" y="115">C 招聘店员</text><text x="10" y="145">D 采购设备</text><text x="10" y="175">E 培训店员</text><text x="10" y="205">F 安装设备</text><text x="10" y="235">G 试营业</text>
</g>
<rect x="130" y="40" width="90" height="20" fill="#d0453a"/>
<rect x="220" y="70" width="270" height="20" fill="#d0453a"/>
<rect x="220" y="100" width="180" height="20" fill="#3a7bd5"/>
<rect x="220" y="130" width="135" height="20" fill="#3a7bd5"/>
<rect x="355" y="130" width="135" height="20" fill="none" stroke="#3a7bd5" stroke-dasharray="5 3"/>
<rect x="400" y="160" width="90" height="20" fill="#3a7bd5"/>
<rect x="490" y="160" width="45" height="20" fill="none" stroke="#3a7bd5" stroke-dasharray="5 3"/>
<rect x="490" y="190" width="45" height="20" fill="#d0453a"/>
<rect x="535" y="220" width="45" height="20" fill="#d0453a"/>
<rect x="130" y="266" width="24" height="14" fill="#d0453a"/><text x="160" y="278" fill="#1d2a25">关键路径（A→B→F→G）</text>
<rect x="330" y="266" width="24" height="14" fill="#3a7bd5"/><text x="360" y="278" fill="#1d2a25">非关键</text>
<rect x="430" y="266" width="24" height="14" fill="none" stroke="#3a7bd5" stroke-dasharray="5 3"/><text x="460" y="278" fill="#1d2a25">浮动时间</text>
</svg>

## 关键路径：最长的那条路决定工期

从开始到结束，任务之间有几条路径，把每条路径上的工期相加：

- A→B→F→G：2 + 6 + 1 + 1 = **10 周**
- A→D→F→G：2 + 3 + 1 + 1 = 7 周
- A→C→E→G：2 + 4 + 2 + 1 = 9 周

最长的一条叫**关键路径**，它决定了项目最短要多久：10 周。关键路径上的任务（A、B、F、G）晚一天，整个项目就晚一天。其他任务有**浮动时间**：采购设备 D 晚 3 周也不影响工期（7 周与 10 周之差），招聘和培训这条路有 1 周余地。

这告诉管理者两件事：**盯住关键路径**，每周首先检查关键任务的进度；**资源优先给关键任务**。想缩短工期，只能压缩关键路径上的任务，压缩采购设备毫无用处。关键路径还会变：如果招聘拖了 2 周，A→C→E→G 变成 11 周，它就成了新的关键路径。

## 三点估算：给不确定留余地

“装修要几周？”一个数字的答案往往偏乐观。**三点估算**请负责人给三个数：乐观时间 O、最可能时间 M、悲观时间 P，再按下式求期望工期：

`期望工期 = (O + 4×M + P) ÷ 6`

装修若乐观 5 周、最可能 6 周、悲观 13 周（如遇到消防审批反复），期望工期 = (5 + 4×6 + 13) ÷ 6 = 42 ÷ 6 = **7 周**，比“最可能”的 6 周多一周。整个项目的期望工期也随之变成 11 周。悲观的那一端往往拖得很长，所以期望值通常比“最可能”更长。这比拍脑袋报一个数可靠得多。

## 风险登记册

**风险**是可能发生、一旦发生会影响目标的不确定事件。把它们列进**风险登记册**，每一项估计**概率**和**影响**（各按 1 到 5 打分），两者相乘得到风险值，从高到低排序，优先处理排在前面的：

| 风险 | 概率 | 影响 | 风险值 | 应对 | 负责人 |
|---|---|---|---|---|---|
| 消防验收不过 | 3 | 5 | 15 | 请有经验的装修队，提前预审 | 老魏 |
| 招不满店员 | 3 | 3 | 9 | 同时用三个招聘渠道 | 小许 |
| 设备到货延迟 | 2 | 2 | 4 | 下单时约定违约条款 | 小许 |

<svg viewBox="0 0 600 270" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<rect x="120" y="20" width="140" height="70" fill="#fbe6cf" stroke="#1d2a25"/><rect x="260" y="20" width="140" height="70" fill="#f6d6d2" stroke="#1d2a25"/><rect x="400" y="20" width="140" height="70" fill="#f6d6d2" stroke="#1d2a25"/>
<rect x="120" y="90" width="140" height="70" fill="#e3f1e8" stroke="#1d2a25"/><rect x="260" y="90" width="140" height="70" fill="#fbe6cf" stroke="#1d2a25"/><rect x="400" y="90" width="140" height="70" fill="#f6d6d2" stroke="#1d2a25"/>
<rect x="120" y="160" width="140" height="70" fill="#e3f1e8" stroke="#1d2a25"/><rect x="260" y="160" width="140" height="70" fill="#e3f1e8" stroke="#1d2a25"/><rect x="400" y="160" width="140" height="70" fill="#fbe6cf" stroke="#1d2a25"/>
<g text-anchor="middle" fill="#1d2a25">
<text x="190" y="250">低</text><text x="330" y="250">中</text><text x="470" y="250">高</text>
<text x="96" y="60">高</text><text x="96" y="130">中</text><text x="96" y="200">低</text>
</g>
<text x="565" y="250" text-anchor="middle" fill="#1d2a25" font-weight="bold">影响</text>
<text x="60" y="130" text-anchor="middle" fill="#1d2a25" font-weight="bold">概率</text>
<circle cx="470" cy="125" r="8" fill="#d0453a"/><text x="470" y="149" text-anchor="middle" fill="#1d2a25">消防验收</text>
<circle cx="330" cy="125" r="8" fill="#d08a1d"/><text x="330" y="149" text-anchor="middle" fill="#1d2a25">招不满人</text>
<circle cx="190" cy="195" r="8" fill="#2f8f5b"/><text x="190" y="219" text-anchor="middle" fill="#1d2a25">设备延迟</text>
<text x="470" y="44" text-anchor="middle" fill="#d0453a">优先处理</text>
<text x="190" y="44" text-anchor="middle" fill="#d08a1d">留意</text>
</svg>

应对风险有四种基本做法：**规避**（改变计划，绕开风险）、**降低**（采取措施减小概率或影响）、**转移**（买保险、签违约条款）、**接受**（影响小的就留出预备金，发生了再处理）。风险登记册要每周或每两周更新一次，而不是写完就锁进抽屉。

## 常见误区

- **平均用力**：所有任务一样盯，关键路径上的拖了却没发现；
- **把乐观估计当承诺**：报最好的情况，结果次次延期；
- **风险只列不管**：没有应对措施、没有负责人。

下面的例题用四项任务算一条关键路径，并做一次三点估算。

### 自测

1. 上面的门店项目中，如果采购设备 D 延误 2 周，项目工期会变吗？
2. 某任务乐观 2 天、最可能 4 天、悲观 12 天，期望工期是多少？
3. 一项风险概率 4 分、影响 2 分，另一项概率 2 分、影响 5 分，哪项排在前面？

答案：1. 不会，D 有 3 周浮动，延误 2 周后 A→D→F→G 为 9 周，仍短于 10 周。2. (2 + 16 + 12) ÷ 6 = 5 天。3. 后一项，风险值 10 大于 8。""",
        "敏捷与看板": """## 半年做完，客户说“不是我要的”

某公司花了半年给销售部开发客户管理系统：先花两个月写完厚厚的需求文档，再开发三个月，测试一个月。上线那天，销售们发现很多功能根本用不上，最需要的手机端查询却没有。这时市场已经变了，需求文档里的一半内容也过时了。

上一课讲的关键路径适合目标清楚、步骤可预测的项目。当需求本身还不清楚、变化又快时，需要另一种做法：**敏捷**。

## 敏捷宣言

2001 年，十几位软件开发者聚在一起，写下了《敏捷软件开发宣言》，核心是四句话：

- **个体和互动**高于流程和工具；
- **可工作的软件**高于详尽的文档；
- **客户合作**高于合同谈判；
- **响应变化**高于遵循计划。

宣言特别说明：右边的东西也有价值，只是更重视左边。敏捷的核心思路是：**小步快跑，尽早交付，根据反馈调整**，而不是一次把所有东西想清楚再做。

## Scrum：最常用的敏捷框架

**Scrum** 把工作切成固定长度的**冲刺**（Sprint），通常 1 到 4 周，两周最常见。每个冲刺都交付一部分能用的成果。

<svg viewBox="0 0 620 290" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="m20a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="10" y="100" width="110" height="80" rx="6" fill="#eef1f0" stroke="#1d2a25" stroke-width="1.5"/>
<g fill="#1d2a25" text-anchor="middle"><text x="65" y="126" font-weight="bold">产品待办</text><text x="65" y="146">按价值排序的</text><text x="65" y="166">需求清单</text></g>
<rect x="150" y="100" width="100" height="80" rx="6" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="1.5"/>
<g fill="#1d2a25" text-anchor="middle"><text x="200" y="126" font-weight="bold">冲刺计划会</text><text x="200" y="146">选出本冲刺</text><text x="200" y="166">要做的条目</text></g>
<circle cx="345" cy="140" r="62" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="2"/>
<g fill="#1d2a25" text-anchor="middle"><text x="345" y="126" font-weight="bold">冲刺</text><text x="345" y="146">1～4 周</text><text x="345" y="166">开发、测试</text></g>
<path d="M330,74 C320,40 370,40 360,74" fill="none" stroke="#2f8f5b" stroke-width="2" marker-end="url(#m20a)"/>
<text x="345" y="30" text-anchor="middle" fill="#2f8f5b" font-weight="bold">每日站会 15 分钟</text>
<rect x="440" y="100" width="170" height="80" rx="6" fill="#fbe6cf" stroke="#d08a1d" stroke-width="1.5"/>
<g fill="#1d2a25" text-anchor="middle"><text x="525" y="126" font-weight="bold">可用的成果（增量）</text><text x="525" y="146">评审会：给用户看</text><text x="525" y="166">回顾会：怎样做更好</text></g>
<line x1="122" y1="140" x2="146" y2="140" stroke="#1d2a25" stroke-width="2" marker-end="url(#m20a)"/>
<line x1="252" y1="140" x2="280" y2="140" stroke="#1d2a25" stroke-width="2" marker-end="url(#m20a)"/>
<line x1="409" y1="140" x2="436" y2="140" stroke="#1d2a25" stroke-width="2" marker-end="url(#m20a)"/>
<path d="M525,182 C525,250 65,250 65,186" fill="none" stroke="#d0453a" stroke-width="2" stroke-dasharray="6 4" marker-end="url(#m20a)"/>
<text x="300" y="272" text-anchor="middle" fill="#d0453a">反馈回到产品待办，调整下一个冲刺</text>
</svg>

三个**角色**：

- **产品负责人**：决定做什么、先做什么，维护按价值排好序的**产品待办列表**；
- **Scrum 主管**（Scrum Master）：帮团队按规则运作，清除障碍，不是传统意义上的“上级”；
- **开发团队**：通常不到十人，自己决定怎样完成工作。

几个固定的**活动**：

- **冲刺计划会**：从待办列表顶部选出本冲刺能完成的条目；
- **每日站会**：每天 15 分钟，各人说昨天做了什么、今天做什么、遇到什么障碍。它不是向领导汇报，而是团队自己对齐；
- **冲刺评审会**：把做出来的东西给用户和干系人看，收集反馈；
- **回顾会**：团队反思工作方式，选一两项改进放进下一个冲刺。

规划冲刺时，看团队过去几个冲刺**实际**完成了多少（常用“故事点”估算工作量，平均完成量叫“速率”），而不是希望完成多少。下面的例题示范了怎样按速率规划一个两周冲刺。

## 看板：让工作流动起来

**看板**源于丰田的生产方式，在办公室里常见的是一块分列的板子，每张卡片是一项工作：

<svg viewBox="0 0 620 250" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<rect x="10" y="10" width="140" height="220" fill="#eef1f0" stroke="#1d2a25"/>
<rect x="160" y="10" width="140" height="220" fill="#e1ebf8" stroke="#1d2a25"/>
<rect x="310" y="10" width="140" height="220" fill="#fbe6cf" stroke="#1d2a25"/>
<rect x="460" y="10" width="150" height="220" fill="#e3f1e8" stroke="#1d2a25"/>
<g text-anchor="middle" fill="#1d2a25" font-weight="bold">
<text x="80" y="34">待办</text><text x="230" y="34">进行中（上限 3）</text><text x="380" y="34">测试（上限 2）</text><text x="535" y="34">完成</text>
</g>
<g fill="#ffffff" stroke="#1d2a25">
<rect x="22" y="48" width="116" height="32" rx="4"/><rect x="22" y="90" width="116" height="32" rx="4"/><rect x="22" y="132" width="116" height="32" rx="4"/>
<rect x="172" y="48" width="116" height="32" rx="4"/><rect x="172" y="90" width="116" height="32" rx="4"/><rect x="172" y="132" width="116" height="32" rx="4"/>
<rect x="322" y="48" width="116" height="32" rx="4"/><rect x="322" y="90" width="116" height="32" rx="4"/>
<rect x="474" y="48" width="122" height="32" rx="4"/><rect x="474" y="90" width="122" height="32" rx="4"/>
</g>
<g text-anchor="middle" fill="#1d2a25">
<text x="80" y="69">报表导出</text><text x="80" y="111">消息提醒</text><text x="80" y="153">权限设置</text>
<text x="230" y="69">手机端查询</text><text x="230" y="111">客户标签</text><text x="230" y="153">数据导入</text>
<text x="380" y="69">登录改版</text><text x="380" y="111">搜索优化</text>
<text x="535" y="69">客户列表</text><text x="535" y="111">联系记录</text>
</g>
<text x="230" y="200" text-anchor="middle" fill="#d0453a">已满 3 张：</text>
<text x="230" y="218" text-anchor="middle" fill="#d0453a">先完成，再开新的</text>
</svg>

看板的关键是**在制品上限**：每一列同时进行的工作不能超过规定的数量。“进行中”满了，就不能再开新任务，而要先帮忙把手上的推到下一列。道理很简单：同时开十件事，每件都做得慢；少开几件，每件都更快完成。看板没有固定的冲刺，工作持续流动，适合运维、客服工单、内容生产这类源源不断的工作。

## 瀑布还是敏捷

传统的**瀑布式**做法按阶段依次推进：需求、设计、开发、测试、上线，前一阶段完成才进入下一阶段。两者各有适用的场景：

| | 瀑布 | 敏捷 |
|---|---|---|
| 需求 | 清楚、稳定 | 不清楚、变化快 |
| 返工代价 | 很高（盖楼、造桥、上生产线） | 较低（软件、营销活动） |
| 典型例子 | 建厂房、办公室搬迁、合规项目 | 新产品、新功能、试验性业务 |

很多组织混合使用：整体里程碑按瀑布排，内部开发按冲刺做。

## 最小可行产品

**最小可行产品**（MVP）是用最少的投入做出一个能让真实用户使用的版本，用来检验最关键的假设：“用户真的需要这个吗？”比如想做企业团餐配送，先不急着开发应用，可以用一个在线表格接单、自己开车送一周，看有多少公司愿意下单、复购。MVP 的“最小”是为了**快速学习**，不是粗制滥造；它必须真的可用，否则得不到真实的反馈。

### 自测

1. 每日站会主要是给谁开的？
2. 看板的“进行中”一列设上限 3，已经有 3 张卡片，一位成员手上的事做完了，应该做什么？
3. 新建一座仓库更适合瀑布还是敏捷？为什么？

答案：1. 给团队自己开的，用于对齐进度和暴露障碍，不是向领导汇报。2. 不开新任务，先帮忙推进“进行中”或下游“测试”列里的工作。3. 瀑布，需求相对明确，施工返工的代价很高。""",
        "流程与质量": """## 报销为什么要三个星期

某公司员工抱怨报销太慢：交了单据，三个星期才到账。财务部的回应是：“我们每个人都在加班。”行政部提议上一套新的报销软件，让员工提交更方便。

先别急着买软件。把整个流程画出来，看看时间到底卡在哪里。

## 流程图与瓶颈

**流程图**把一件工作从开始到结束的每一步画出来：谁做、做什么、要多久、在哪里等待。画出来以后，问题常常一目了然：

<svg viewBox="0 0 620 230" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="m21a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="10" y="50" width="120" height="64" rx="8" fill="#eef1f0" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="165" y="50" width="120" height="64" rx="8" fill="#eef1f0" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="320" y="50" width="130" height="64" rx="8" fill="#f6d6d2" stroke="#d0453a" stroke-width="3"/>
<rect x="485" y="50" width="125" height="64" rx="8" fill="#eef1f0" stroke="#1d2a25" stroke-width="1.5"/>
<g text-anchor="middle" fill="#1d2a25">
<text x="70" y="76" font-weight="bold">员工提交</text><text x="70" y="98">每天约 60 单</text>
<text x="225" y="76" font-weight="bold">经理审批</text><text x="225" y="98">每天能批 100 单</text>
<text x="385" y="76" font-weight="bold">财务审核</text><text x="385" y="98">每天只能审 40 单</text>
<text x="547" y="76" font-weight="bold">出纳付款</text><text x="547" y="98">每天能付 150 单</text>
</g>
<line x1="132" y1="82" x2="161" y2="82" stroke="#1d2a25" stroke-width="2" marker-end="url(#m21a)"/>
<line x1="287" y1="82" x2="316" y2="82" stroke="#1d2a25" stroke-width="2" marker-end="url(#m21a)"/>
<line x1="452" y1="82" x2="481" y2="82" stroke="#1d2a25" stroke-width="2" marker-end="url(#m21a)"/>
<g fill="#d08a1d" stroke="#1d2a25"><rect x="328" y="18" width="16" height="22"/><rect x="348" y="18" width="16" height="22"/><rect x="368" y="18" width="16" height="22"/><rect x="388" y="18" width="16" height="22"/><rect x="408" y="18" width="16" height="22"/><rect x="428" y="18" width="16" height="22"/></g>
<text x="385" y="140" text-anchor="middle" fill="#d0453a" font-weight="bold">瓶颈：单据在这里越堆越多</text>
<text x="310" y="174" text-anchor="middle" fill="#1d2a25">整个流程每天最多处理 40 单，由最慢的一环决定</text>
<text x="310" y="198" text-anchor="middle" fill="#1d2a25">每天进来 60 单、出去 40 单，积压每天增加 20 单</text>
<text x="310" y="222" text-anchor="middle" fill="#1d2a25">让提交更方便、审批更快，都不能让钱更早到账</text>
</svg>

这就是**瓶颈**：流程中能力最低的那一环，它决定了整个流程的产出。高德拉特在《目标》一书中提出的**约束理论**，核心就是这一点：**在非瓶颈上的改进，不会增加整体产出**。改进的步骤是：

1. **找出瓶颈**：哪里在排队、在积压？
2. **用足瓶颈**：别让瓶颈闲着、做无用功。比如财务审核员把时间花在核对格式上，可以先让系统自动检查格式；
3. **其他环节配合瓶颈**：不必让上游做得更快，只会堆更多单据；
4. **给瓶颈扩容**：增加人手，或把小额报销改为抽查；
5. **瓶颈转移后，回到第一步**。

## 精益：消除七种浪费

**精益**思想源于丰田生产方式，大野耐一把不为客户创造价值的活动归为七种浪费。它们在办公室里同样存在：

| 浪费 | 工厂里 | 办公室里 |
|---|---|---|
| 过量生产 | 做了卖不掉的货 | 写了没人看的报表 |
| 等待 | 等料、等设备 | 等审批、等回复 |
| 搬运 | 物料来回搬 | 文件在部门间来回转 |
| 过度加工 | 超出要求的精度 | 一份通知改八遍格式 |
| 库存 | 积压的原料和成品 | 积压的单据和待办 |
| 动作 | 多余的弯腰、走动 | 在五个系统间找一份文件 |
| 缺陷 | 次品、返工 | 填错表被退回重填 |

## 持续改进：PDCA 与 DMAIC

改进不是一次性的。质量管理先驱戴明推广的 **PDCA 循环**，把改进变成循环往复的过程：

- **计划**（Plan）：找出问题，分析原因，定改进措施和目标；
- **执行**（Do）：小范围试行；
- **检查**（Check）：看数据，效果达到了吗？
- **处理**（Act）：有效就写进标准流程推广，无效就找原因，开始下一轮。

**六西格玛**是更重数据的方法，目标是把缺陷降到极低（每百万次机会 3.4 个缺陷）。它的改进步骤叫 **DMAIC**：界定（Define）、测量（Measure）、分析（Analyze）、改进（Improve）、控制（Control）。思路和 PDCA 一致，更强调用数据确认根本原因，并在改进后用控制手段防止反弹。

## 找根本原因：五个为什么与鱼骨图

出了问题，最省事的做法是找个人来怪。可大多数问题出在流程和系统上，换了人还会再犯。

**五个为什么**：连续追问“为什么”，直到找到可以改进的根源。以“客户收到了错发的货”为例：

1. 为什么发错？拣货员拿错了货。
2. 为什么拿错？两种型号的货放在相邻货位，外包装几乎一样。
3. 为什么外包装一样？供应商换了包装，没人通知仓库。
4. 为什么没人通知？采购和仓库之间没有变更通知的流程。
5. 为什么没有？以前从没出过事，没人想到。

根本原因是“缺少包装变更的通知流程”，而不是“拣货员粗心”。“五个”只是约数，追到能采取措施为止。

**鱼骨图**（石川馨提出）适合原因可能很多的时候，把原因按类别列在“鱼骨”上，避免只盯着一个方向：

<svg viewBox="0 0 620 260" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<line x1="30" y1="130" x2="470" y2="130" stroke="#1d2a25" stroke-width="3"/>
<rect x="470" y="104" width="140" height="52" rx="8" fill="#f6d6d2" stroke="#d0453a" stroke-width="2"/>
<text x="540" y="126" text-anchor="middle" fill="#1d2a25" font-weight="bold">问题：</text>
<text x="540" y="146" text-anchor="middle" fill="#1d2a25" font-weight="bold">发错货</text>
<g stroke="#1d2a25" stroke-width="2">
<line x1="80" y1="40" x2="130" y2="130"/><line x1="230" y1="40" x2="280" y2="130"/><line x1="380" y1="40" x2="430" y2="130"/>
<line x1="80" y1="220" x2="130" y2="130"/><line x1="230" y1="220" x2="280" y2="130"/><line x1="380" y1="220" x2="430" y2="130"/>
</g>
<g fill="#3a7bd5" font-weight="bold" text-anchor="middle">
<text x="80" y="30">人</text><text x="230" y="30">机（设备）</text><text x="380" y="30">料（物料）</text>
<text x="80" y="242">法（方法）</text><text x="230" y="242">环（环境）</text><text x="380" y="242">测（检查）</text>
</g>
<g fill="#1d2a25">
<text x="110" y="74">新人多</text><text x="260" y="74">扫码枪坏</text><text x="410" y="74">包装相似</text>
<text x="120" y="96">赶单</text><text x="270" y="96">系统卡顿</text><text x="420" y="96">货位相邻</text>
<text x="120" y="170">无变更通知</text><text x="270" y="170">光线暗</text><text x="420" y="170">不扫码复核</text>
<text x="110" y="192">无标准</text><text x="260" y="192">通道拥挤</text><text x="410" y="192">抽检少</text>
</g>
</svg>

## 分析一次事故

用上面的方法复盘一次你遇到的失误：画出相关流程，标出出错的那一步；用鱼骨图列出可能的原因；对最可能的原因追问五个为什么；定一项改进措施，用 PDCA 小范围试行，看数据是否改善。复盘要**对事不对人**，否则下次没人敢说出问题。

下面的例题分析一条包装线的瓶颈。

### 自测

1. 一个流程三道工序每小时分别能做 30、18、25 件，整个流程每小时最多产出多少？
2. “每份合同要五位领导签字，平均等了 6 天”属于哪种浪费？
3. 五个为什么的目的是什么？

答案：1. 18 件，由最慢的第二道工序决定。2. 等待（也有过度加工的成分）。3. 越过表面原因，找到可以通过改进流程或系统来消除的根本原因，而不是停在“某人粗心”。""",
        "用数据做决策": """## “我觉得”和“数据显示”

周会上，运营经理说：“上个月我们给门店员工加了培训，培训时间多的门店，销售额明显更高，所以应该全面加大培训。”财务经理问：“会不会是大门店本来就培训多、销售额也高？”会场一下安静了。

前面讲过期望值和决策陷阱。这一课讲怎样用数据把决定做得更可靠，以及数据最容易骗人的几个地方。

## 假设驱动：先想清楚要验证什么

用数据不是先把所有数据拉出来看，而是先提出**假设**，再找能检验它的数据：

1. 写下要做的决定：“要不要在所有门店推行新培训？”
2. 写下关键假设：“新培训能让门店销售额提高 5% 以上。”
3. 问：什么证据能证明它对，什么证据能证明它错？
4. 设计最便宜、最快的检验方法。

这样能避免在数据里漫无目的地翻找，最后只挑出支持自己想法的数字。

## 相关不等于因果

“培训多的门店销售额高”只说明两者**相关**，不能说明培训**导致**了销售额高。可能的其他解释：

- **第三个因素**：大门店客流多，既有条件安排培训，销售额也高；
- **因果倒置**：业绩好的门店店长更有余力安排培训；
- **巧合**：样本少时，偶然的规律很常见。

要判断因果，最可靠的方法是**对照实验**。

## 对照实验与样本量

**对照实验**（在互联网产品里常叫 A/B 测试）的做法：

- **随机分组**：把门店或用户随机分成两组，保证两组在其他方面平均来看差不多；
- **只改一个地方**：实验组用新培训，对照组照旧；
- **事先定好指标和时长**：看什么数字、看多久，开始前写下来；
- **比较两组的差别**。

<svg viewBox="0 0 620 230" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="m22a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="10" y="80" width="120" height="64" rx="8" fill="#eef1f0" stroke="#1d2a25" stroke-width="1.5"/>
<text x="70" y="106" text-anchor="middle" fill="#1d2a25" font-weight="bold">200 家门店</text>
<text x="70" y="128" text-anchor="middle" fill="#1d2a25">随机抽签分组</text>
<line x1="132" y1="100" x2="196" y2="54" stroke="#1d2a25" stroke-width="2" marker-end="url(#m22a)"/>
<line x1="132" y1="124" x2="196" y2="170" stroke="#1d2a25" stroke-width="2" marker-end="url(#m22a)"/>
<rect x="200" y="24" width="190" height="60" rx="8" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="2"/>
<text x="295" y="50" text-anchor="middle" fill="#1d2a25" font-weight="bold">实验组 100 家</text>
<text x="295" y="72" text-anchor="middle" fill="#1d2a25">新培训</text>
<rect x="200" y="140" width="190" height="60" rx="8" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="2"/>
<text x="295" y="166" text-anchor="middle" fill="#1d2a25" font-weight="bold">对照组 100 家</text>
<text x="295" y="188" text-anchor="middle" fill="#1d2a25">照旧</text>
<line x1="392" y1="54" x2="456" y2="100" stroke="#1d2a25" stroke-width="2" marker-end="url(#m22a)"/>
<line x1="392" y1="170" x2="456" y2="124" stroke="#1d2a25" stroke-width="2" marker-end="url(#m22a)"/>
<rect x="460" y="80" width="150" height="64" rx="8" fill="#fbe6cf" stroke="#d08a1d" stroke-width="2"/>
<text x="535" y="106" text-anchor="middle" fill="#1d2a25" font-weight="bold">8 周后比较</text>
<text x="535" y="128" text-anchor="middle" fill="#1d2a25">销售额的差别</text>
<text x="310" y="222" text-anchor="middle" fill="#1d2a25">随机分组让大店、小店平均分到两边，差别才能归因于培训</text>
</svg>

**样本量**很关键。数字本来就会随机波动，样本太小时，看到的差别可能纯属偶然。想看出的效果越小，需要的样本越大。一个粗略的感觉：如果购买转化率原本是 5%，想可靠地发现它提高到 5.5%，每组大约需要 3 万名用户；想发现提高到 7%，每组两千人左右就够了。所以开始前要估算样本量，并且**不要一看到“显著”就提前停止实验**，那样很容易把偶然当成规律。

## 别忘了基准率

**基准率**是某件事在整体中本来的发生比例。忽略它，人会严重高估证据的分量。例如：风控系统标记可疑订单，真正的欺诈订单只占 1%；系统能抓住 90% 的欺诈，但也会把 5% 的正常订单误标为可疑。一张订单被标记了，它是欺诈的可能性有多大？

用 10000 张订单算：欺诈 100 张，被标记 90 张；正常 9900 张，被误标 9900 × 5% = 495 张。被标记的共 585 张，其中真正欺诈的只有 90 张，约 **15%**。如果直接冻结所有被标记的订单，大部分被冻结的都是正常客户。

## 决策树与敏感性分析

第四课讲过用决策树算期望值。计算里的每个数字都是估计，**敏感性分析**就是逐个改变关键假设，看结论会不会变。例如一款新产品预计利润 100 万元（销量 10 万件，单价 50 元，单位成本 30 元，推广等固定费用 100 万元）。把每个假设上下调一调：

<svg viewBox="0 0 620 230" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<line x1="380" y1="20" x2="380" y2="184" stroke="#1d2a25" stroke-width="1.5" stroke-dasharray="4 3"/>
<text x="380" y="200" text-anchor="middle" fill="#1d2a25">基准利润 100 万元</text>
<rect x="213" y="30" width="167" height="26" fill="#d0453a"/><rect x="380" y="30" width="167" height="26" fill="#2f8f5b"/>
<rect x="247" y="70" width="133" height="26" fill="#d0453a"/><rect x="380" y="70" width="133" height="26" fill="#2f8f5b"/>
<rect x="280" y="110" width="100" height="26" fill="#d0453a"/><rect x="380" y="110" width="100" height="26" fill="#2f8f5b"/>
<rect x="347" y="150" width="33" height="26" fill="#d0453a"/><rect x="380" y="150" width="33" height="26" fill="#2f8f5b"/>
<g text-anchor="end" fill="#1d2a25">
<text x="150" y="48">单价 ±10%</text><text x="150" y="88">销量 ±20%</text><text x="150" y="128">单位成本 ±10%</text><text x="150" y="168">推广费 ±20%</text>
</g>
<g fill="#1d2a25">
<text x="207" y="48" text-anchor="end">50</text><text x="553" y="48">150</text>
<text x="241" y="88" text-anchor="end">60</text><text x="519" y="88">140</text>
<text x="274" y="128" text-anchor="end">70</text><text x="486" y="128">130</text>
<text x="341" y="168" text-anchor="end">90</text><text x="419" y="168">110</text>
</g>
<text x="310" y="224" text-anchor="middle" fill="#1d2a25">条越长，结论对这个假设越敏感，越值得花功夫去核实（单位：万元）</text>
</svg>

单价和销量对结果影响最大，推广费影响很小。所以与其争论推广费是 40 万还是 60 万，不如先做一次小规模试销，把单价和销量估准。

## 事前验尸

心理学家克莱因（Gary Klein）提出的**事前验尸法**：在决定之前，请大家想象“现在是一年以后，这个项目彻底失败了”，每人花几分钟独立写下失败的原因，再汇总讨论。和问“有什么风险？”相比，假定失败已经发生，人们更敢说出顾虑，也能想到平时想不到的原因。

## 为一项改动设计对照实验

选一项你想做的产品或流程改动，写下：假设是什么？实验组和对照组怎样随机分？只改哪一个地方？看哪个指标？多大样本、多长时间？结果怎样时上线、怎样时放弃？下面的例题分析了一个“按钮改色”实验的结论是否站得住。

### 自测

1. “用咖啡机的部门加班更多”能说明咖啡机导致加班吗？
2. 为什么对照实验要随机分组？
3. 在上面的风控例子中，如果系统误标正常订单的比例降到 1%，被标记订单中欺诈的比例大约是多少？

答案：1. 不能，可能是加班多的部门才买咖啡机，或者两者都由工作量大引起。2. 让其他因素在两组间平均分布，差别才能归因于所改的那一处。3. 误标 9900 × 1% = 99 张，欺诈占 90 ÷ (90 + 99) ≈ 48%。""",
        "战略是什么": """## 什么都想做，等于没有战略

一家区域连锁餐饮企业的年度会议上，老板宣布了“新战略”：开拓高端宴请、做外卖、做预制菜、进商超、开加盟，还要发展社区团购。台下的店长们面面相觑：人手就这么多，到底先做哪个？

前面几个阶段讲的是怎样管好自己、带好团队、把事情做成。从这一课开始，问题变成：**做哪些事？**

## 战略是取舍

战略学者波特在《什么是战略》（1996）一文中指出：效率提升、学习对手的最佳做法，很重要，但那是**运营效益**，大家都能学，最后谁也拉不开差距。**战略**的本质是**选择一个与众不同的定位，并为此做出取舍**：决定做什么，更要决定**不做什么**。

波特举的例子之一是美国西南航空：

| 做 | 不做 |
|---|---|
| 短途、点对点直飞 | 不做枢纽中转 |
| 只用一种机型 | 不配多种机型 |
| 飞机快速周转、高频班次 | 不提供餐食和指定座位（当时） |
| 低票价、准点 | 不做头等舱 |

每一项“不做”都让成本更低、周转更快，这些选择彼此配合，形成别人难以照搬的整体。想“既要又要”的对手，往往两头都做不好。

## 使命、愿景、价值观

战略之上，组织通常还有三样东西：

<svg viewBox="0 0 620 230" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<rect x="20" y="14" width="160" height="56" rx="8" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="2"/>
<rect x="20" y="84" width="160" height="56" rx="8" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="2"/>
<rect x="20" y="154" width="160" height="56" rx="8" fill="#fbe6cf" stroke="#d08a1d" stroke-width="2"/>
<g text-anchor="middle" fill="#1d2a25">
<text x="100" y="38" font-size="15" font-weight="bold">使命</text><text x="100" y="58">我们为什么存在</text>
<text x="100" y="108" font-size="15" font-weight="bold">愿景</text><text x="100" y="128">想成为什么样子</text>
<text x="100" y="178" font-size="15" font-weight="bold">价值观</text><text x="100" y="198">做事的底线和原则</text>
</g>
<g fill="#1d2a25">
<text x="200" y="38">例：让上班族每天都吃得上一顿放心的热饭</text>
<text x="200" y="58" fill="#2f8f5b">相对长期不变，回答“为谁、解决什么问题”</text>
<text x="200" y="108">例：五年内成为本省写字楼午餐的首选品牌</text>
<text x="200" y="128" fill="#3a7bd5">要具体到能想象出来的样子</text>
<text x="200" y="178">例：食材不过夜；对顾客说实话</text>
<text x="200" y="198" fill="#d08a1d">要落到行为，能用来做取舍</text>
</g>
</svg>

它们说明了方向和原则，但**不是战略本身**。战略回答的是：在这个方向上，面对眼前的局面，我们具体靠什么赢。

## 鲁梅尔特：好战略的内核

战略学者鲁梅尔特在《好战略，坏战略》（2011）中指出，很多所谓的战略只是一堆目标和口号：“成为行业领先者”“营收翻番”“客户至上”。他称之为**坏战略**，典型表现有：空洞的漂亮话、回避真正的难题、把目标当成战略。

**好战略**有一个由三部分组成的**内核**：

<svg viewBox="0 0 620 270" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="m23a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="10" y="14" width="190" height="200" rx="8" fill="#f6d6d2" stroke="#d0453a" stroke-width="2"/>
<rect x="215" y="14" width="190" height="200" rx="8" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="2"/>
<rect x="420" y="14" width="190" height="200" rx="8" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="2"/>
<line x1="202" y1="114" x2="211" y2="114" stroke="#1d2a25" stroke-width="2" marker-end="url(#m23a)"/>
<line x1="407" y1="114" x2="416" y2="114" stroke="#1d2a25" stroke-width="2" marker-end="url(#m23a)"/>
<g text-anchor="middle" fill="#1d2a25">
<text x="105" y="42" font-size="15" font-weight="bold">1 诊断</text><text x="105" y="64">关键难题是什么？</text>
<text x="310" y="42" font-size="15" font-weight="bold">2 指导方针</text><text x="310" y="64">我们选择怎样应对？</text>
<text x="515" y="42" font-size="15" font-weight="bold">3 连贯行动</text><text x="515" y="64">几件互相配合的事</text>
</g>
<g fill="#1d2a25">
<text x="22" y="102">门店多开在居民区，</text><text x="22" y="124">午餐时段客流少；</text><text x="22" y="146">外卖平台抽成高，</text><text x="22" y="168">堂食又被快餐挤压</text>
<text x="227" y="102">集中做写字楼工作日</text><text x="227" y="124">午餐，以团餐订购</text><text x="227" y="146">为主，不再拓展</text><text x="227" y="168">宴请和加盟</text>
<text x="432" y="102">关掉 5 家居民区店；</text><text x="432" y="124">建中央厨房；</text><text x="432" y="146">自建企业订餐小程序；</text><text x="432" y="168">菜单减到 30 道</text>
</g>
<text x="310" y="244" text-anchor="middle" fill="#1d2a25">诊断把复杂局面简化成一个可以应对的难题；方针指明方向并排除选项；</text>
<text x="310" y="264" text-anchor="middle" fill="#1d2a25">行动彼此配合、集中资源，而不是各自为政</text>
</svg>

- **诊断**：说清局面中最关键的难题。诊断错了，后面全错。
- **指导方针**：应对难题的总体思路。它同时**排除**了很多选项。
- **连贯行动**：落实方针的几件具体事，彼此配合、互相加强，资源集中投在这里。

## 常见误区

- **把目标当战略**：“营收翻番”是想要的结果，不是怎样赢的办法。
- **把预算汇总当战略**：每个部门各报一份计划，加在一起不等于战略。
- **只做加法**：每年都加新方向，从不砍掉什么，资源越摊越薄。
- **战略只在高层**：一线员工说不出公司“靠什么赢”，战略就只停在文件里。

## 评价一份公司战略

拿到一份战略文件，可以问五个问题：

1. 它说清了面对的**关键难题**吗？还是只有目标和口号？
2. 它说了**不做什么**吗？没有取舍的战略，多半是愿望清单。
3. 指导方针和难题对得上吗？
4. 行动之间**互相配合**吗？还是各部门各报一项凑在一起？
5. 资源（钱、人、管理层的注意力）真的**集中**在这几件事上了吗？

开头那家餐饮企业的“新战略”，五个问题几乎都答不上来。下面的例题用鲁梅尔特的内核评价了一家连锁药店的“五年战略”。

### 自测

1. 波特认为战略和运营效益的区别是什么？
2. “营收三年翻一番”是不是战略？
3. 鲁梅尔特的好战略内核由哪三部分组成？

答案：1. 运营效益是把同样的事做得更好，容易被模仿；战略是选择与众不同的定位并做出取舍。2. 不是，那是目标，没有说明面对什么难题、靠什么实现。3. 诊断、指导方针、连贯行动。""",
        "行业与竞争分析": """## 为什么有的行业很难赚钱

航空公司每年运送大量乘客，营收动辄几百亿元，利润率却常常很薄，遇上油价上涨或经济下行就整体亏损。有些行业规模不大，利润率却长期很高。同样努力经营，所处行业不同，赚钱的难度可能差很多。

上一课讲战略是取舍。做取舍之前，要先看清所在的“战场”：这个行业的利润从哪里来、被谁拿走了。

## 波特五力

战略学者波特在 1979 年提出：一个行业的平均盈利能力，取决于五种竞争力量。力量越强，利润越容易被挤压。以航空业为例：

<svg viewBox="0 0 620 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="m24a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="215" y="125" width="190" height="80" rx="8" fill="#f6d6d2" stroke="#d0453a" stroke-width="2.5"/>
<text x="310" y="150" text-anchor="middle" fill="#1d2a25" font-size="15" font-weight="bold">现有竞争者</text>
<text x="310" y="172" text-anchor="middle" fill="#1d2a25">航线重叠，价格战</text>
<text x="310" y="192" text-anchor="middle" fill="#1d2a25">固定成本高，空座就亏</text>
<rect x="215" y="10" width="190" height="64" rx="8" fill="#eef1f0" stroke="#1d2a25" stroke-width="1.5"/>
<text x="310" y="34" text-anchor="middle" fill="#1d2a25" font-size="15" font-weight="bold">新进入者</text>
<text x="310" y="56" text-anchor="middle" fill="#1d2a25">需航权、时刻、资金：中</text>
<rect x="215" y="256" width="190" height="64" rx="8" fill="#eef1f0" stroke="#1d2a25" stroke-width="1.5"/>
<text x="310" y="280" text-anchor="middle" fill="#1d2a25" font-size="15" font-weight="bold">替代品</text>
<text x="310" y="302" text-anchor="middle" fill="#1d2a25">高铁、视频会议：强</text>
<rect x="10" y="125" width="170" height="80" rx="8" fill="#eef1f0" stroke="#1d2a25" stroke-width="1.5"/>
<text x="95" y="150" text-anchor="middle" fill="#1d2a25" font-size="15" font-weight="bold">供应商</text>
<text x="95" y="172" text-anchor="middle" fill="#1d2a25">飞机制造商少，</text>
<text x="95" y="192" text-anchor="middle" fill="#1d2a25">机场、燃油：强</text>
<rect x="440" y="125" width="170" height="80" rx="8" fill="#eef1f0" stroke="#1d2a25" stroke-width="1.5"/>
<text x="525" y="150" text-anchor="middle" fill="#1d2a25" font-size="15" font-weight="bold">买方</text>
<text x="525" y="172" text-anchor="middle" fill="#1d2a25">比价网站一查便知，</text>
<text x="525" y="192" text-anchor="middle" fill="#1d2a25">对价格敏感：强</text>
<line x1="310" y1="76" x2="310" y2="121" stroke="#1d2a25" stroke-width="2" marker-end="url(#m24a)"/>
<line x1="310" y1="254" x2="310" y2="209" stroke="#1d2a25" stroke-width="2" marker-end="url(#m24a)"/>
<line x1="182" y1="165" x2="211" y2="165" stroke="#1d2a25" stroke-width="2" marker-end="url(#m24a)"/>
<line x1="438" y1="165" x2="409" y2="165" stroke="#1d2a25" stroke-width="2" marker-end="url(#m24a)"/>
</svg>

1. **现有竞争者之间的竞争**：对手多、产品同质、固定成本高、退出难时，竞争最激烈。
2. **新进入者的威胁**：进入门槛（资金、牌照、规模、品牌、渠道）越低，新玩家越容易进来分利润。
3. **替代品的威胁**：用别的方式满足同一需要。高铁对中短途航线就是替代品。
4. **供应商的议价能力**：供应商越集中、越难替换，越能抬价。大型客机主要只有两家制造商可选。
5. **买方的议价能力**：买方越集中、越容易比价和转换，越能压价。

五力分析的是**行业的平均**吸引力。航空业五力多数偏强，所以平均利润薄；但这不排除个别公司靠独特定位赚得比别人多，那是下一课要讲的竞争优势。

## 价值链：利润在哪个环节产生

波特还提出了**价值链**：把一家企业创造价值的活动拆开看，找出成本花在哪里、差异来自哪里。

<svg viewBox="0 0 620 250" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<rect x="10" y="14" width="520" height="30" fill="#e1ebf8" stroke="#1d2a25"/>
<rect x="10" y="44" width="520" height="30" fill="#e1ebf8" stroke="#1d2a25"/>
<rect x="10" y="74" width="520" height="30" fill="#e1ebf8" stroke="#1d2a25"/>
<rect x="10" y="104" width="520" height="30" fill="#e1ebf8" stroke="#1d2a25"/>
<g fill="#1d2a25"><text x="24" y="34">企业基础设施：管理、财务、法务</text><text x="24" y="64">人力资源管理</text><text x="24" y="94">技术开发</text><text x="24" y="124">采购</text></g>
<text x="440" y="64" text-anchor="middle" fill="#3a7bd5" font-weight="bold">支持活动</text>
<polygon points="10,134 530,134 610,184 530,234 10,234" fill="#e3f1e8" stroke="#1d2a25"/>
<g stroke="#1d2a25"><line x1="114" y1="134" x2="114" y2="234"/><line x1="218" y1="134" x2="218" y2="234"/><line x1="322" y1="134" x2="322" y2="234"/><line x1="426" y1="134" x2="426" y2="234"/></g>
<g text-anchor="middle" fill="#1d2a25">
<text x="62" y="178">进货物流</text><text x="62" y="198" font-size="12">收货、仓储</text>
<text x="166" y="178">生产运营</text><text x="166" y="198" font-size="12">加工、组装</text>
<text x="270" y="178">出货物流</text><text x="270" y="198" font-size="12">配送、订单</text>
<text x="374" y="178">市场营销</text><text x="374" y="198" font-size="12">定价、渠道</text>
<text x="478" y="178">服务</text><text x="478" y="198" font-size="12">安装、售后</text>
</g>
<text x="568" y="188" text-anchor="middle" fill="#2f8f5b" font-weight="bold">利润</text>
<text x="270" y="224" text-anchor="middle" fill="#2f8f5b" font-weight="bold">基本活动</text>
</svg>

用法：逐个环节问“这里的成本比对手高还是低？顾客愿意为这里多付钱吗？”比如一家家电企业发现，自己的生产成本和对手差不多，但售后上门速度快一倍，顾客愿意为此多付一些钱，那么差异就在“服务”这一环，应当继续加强。

## SWOT 的用法与局限

**SWOT** 把分析整理成四格：内部的**优势**（S）、**劣势**（W），外部的**机会**（O）、**威胁**（T）。它简单好用，适合会议上快速梳理。但要注意它的局限：

- **只是整理工具，不产生结论**：列出四格不等于有了战略，关键是下一步“用优势抓机会、补劣势防威胁”的具体选择；
- **容易变成罗列**：每格写十几条，主次不分；
- **容易一厢情愿**：“团队有激情”算不上优势，要和对手比、有证据才算。

更好的顺序是：先用五力看行业，用价值链看自己，再用 SWOT 汇总。

## 常见误区

- **把五力当打分游戏**：重要的不是每一力打几分，而是看清利润被谁拿走、为什么。
- **只看今天**：五力会变。新技术可能降低进入门槛，平台的崛起可能让买方更强。
- **混淆行业和公司**：行业不赚钱，不等于你不能赚钱；行业很赚钱，也不等于新进入者能分到一杯羹。

## 分析你所在的行业

用五力给自己的行业打分：每种力量强、中、弱，各写一两条依据。然后问：利润主要被哪一方拿走了？是上游供应商、下游大客户、同行价格战，还是替代品？未来三年哪种力量会变强？下面的例题用五力分析了在写字楼街区开一家咖啡店的前景。

### 自测

1. 一个行业只有三家供应商能提供核心零件，这影响五力中的哪一力？
2. 视频会议普及对商务航线来说属于哪一力？
3. SWOT 最主要的局限是什么？

答案：1. 供应商的议价能力，会偏强。2. 替代品的威胁。3. 它只是整理信息的工具，本身不产生取舍和结论，还容易变成主次不分、缺乏证据的罗列。""",
        "竞争优势": """## 同一条街，为什么有人一直赚钱

一条街上开着十几家餐馆，大多数两三年就换了招牌，只有两家一直红火：一家价格最低、出餐最快，附近工地和写字楼的人天天来；另一家贵一些，却以一道招牌菜出名，周末排长队。

上一课讲过，五力决定一个行业的**平均**利润。可同一个行业里，总有少数企业长期赚得比别人多。它们靠的是**竞争优势**：做得到别人做不到、或者做得比别人好得多的东西。

## 三种基本战略

波特提出，企业获得竞争优势有三种基本路线：

<svg viewBox="0 0 620 280" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<text x="250" y="24" text-anchor="middle" fill="#1d2a25" font-size="14" font-weight="bold">靠低成本取胜</text>
<text x="490" y="24" text-anchor="middle" fill="#1d2a25" font-size="14" font-weight="bold">靠与众不同取胜</text>
<text x="70" y="98" text-anchor="middle" fill="#1d2a25" font-size="14" font-weight="bold">面向广泛市场</text>
<text x="70" y="208" text-anchor="middle" fill="#1d2a25" font-size="14" font-weight="bold">面向细分市场</text>
<rect x="130" y="36" width="240" height="120" fill="#e1ebf8" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="370" y="36" width="240" height="120" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="130" y="156" width="480" height="100" fill="#fbe6cf" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="370" y1="156" x2="370" y2="256" stroke="#1d2a25" stroke-dasharray="5 4"/>
<g text-anchor="middle" fill="#1d2a25">
<text x="250" y="72" font-size="16" font-weight="bold">成本领先</text>
<text x="250" y="98">全行业成本最低，</text><text x="250" y="118">价格有底气</text>
<text x="490" y="72" font-size="16" font-weight="bold">差异化</text>
<text x="490" y="98">顾客认可的独特之处，</text><text x="490" y="118">愿意多付钱</text>
<text x="370" y="186" font-size="16" font-weight="bold">聚焦</text>
<text x="250" y="216">成本聚焦</text><text x="250" y="236">只做学生快餐，最便宜</text>
<text x="490" y="216">差异化聚焦</text><text x="490" y="236">只做潮汕牛肉火锅，最地道</text>
</g>
</svg>

- **成本领先**：靠规模、效率、简化做到全行业成本最低。不一定卖得最便宜，但同样的价格利润更厚，打价格战时也撑得住。
- **差异化**：在顾客在乎的地方与众不同，如品质、设计、服务、品牌，使顾客愿意多付钱。差异化的成本必须低于它带来的溢价。
- **聚焦**：只服务一个细分市场，在这个小范围里做到成本最低或最有特色。

波特提醒：什么都想要、哪条路都没走到底的企业，容易**“卡在中间”**：成本不如最便宜的，特色不如最有特色的。

## 资源基础观与 VRIO

另一种视角是从**内部**找优势：企业拥有哪些独特的资源和能力？巴尼（Jay Barney）提出用四个问题检验一项资源能否带来持续的优势，简称 **VRIO**：

<svg viewBox="0 0 620 240" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="m25a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<g fill="#e1ebf8" stroke="#3a7bd5" stroke-width="2">
<rect x="10" y="20" width="130" height="56" rx="8"/><rect x="166" y="20" width="130" height="56" rx="8"/><rect x="322" y="20" width="130" height="56" rx="8"/><rect x="478" y="20" width="132" height="56" rx="8"/>
</g>
<g text-anchor="middle" fill="#1d2a25">
<text x="75" y="44" font-weight="bold">V 有价值？</text><text x="75" y="64">能降成本或提溢价</text>
<text x="231" y="44" font-weight="bold">R 稀缺？</text><text x="231" y="64">对手大多没有</text>
<text x="387" y="44" font-weight="bold">I 难模仿？</text><text x="387" y="64">学起来又贵又慢</text>
<text x="544" y="44" font-weight="bold">O 组织到位？</text><text x="544" y="64">有制度用好它</text>
</g>
<g stroke="#2f8f5b" stroke-width="2"><line x1="142" y1="48" x2="162" y2="48" marker-end="url(#m25a)"/><line x1="298" y1="48" x2="318" y2="48" marker-end="url(#m25a)"/><line x1="454" y1="48" x2="474" y2="48" marker-end="url(#m25a)"/></g>
<g stroke="#d0453a" stroke-width="2"><line x1="75" y1="78" x2="75" y2="120" marker-end="url(#m25a)"/><line x1="231" y1="78" x2="231" y2="120" marker-end="url(#m25a)"/><line x1="387" y1="78" x2="387" y2="120" marker-end="url(#m25a)"/><line x1="544" y1="78" x2="544" y2="120" marker-end="url(#m25a)"/></g>
<text x="83" y="104" fill="#d0453a">否</text><text x="239" y="104" fill="#d0453a">否</text><text x="395" y="104" fill="#d0453a">否</text><text x="552" y="104" fill="#d0453a">否</text>
<g fill="#eef1f0" stroke="#1d2a25"><rect x="10" y="124" width="130" height="50" rx="6"/><rect x="166" y="124" width="130" height="50" rx="6"/><rect x="322" y="124" width="130" height="50" rx="6"/><rect x="478" y="124" width="132" height="50" rx="6"/></g>
<g text-anchor="middle" fill="#1d2a25">
<text x="75" y="146">竞争劣势</text><text x="75" y="164" font-size="12">不创造价值</text>
<text x="231" y="146">竞争均势</text><text x="231" y="164" font-size="12">人有我有</text>
<text x="387" y="146">暂时优势</text><text x="387" y="164" font-size="12">很快被学走</text>
<text x="544" y="146">优势用不出来</text><text x="544" y="164" font-size="12">白白浪费</text>
</g>
<rect x="160" y="196" width="300" height="34" rx="8" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="2"/>
<text x="310" y="218" text-anchor="middle" fill="#1d2a25" font-weight="bold">四个都是“是”：持续的竞争优势</text>
</svg>

能通过 VRIO 的，往往不是买得到的设备，而是**长期积累、彼此交织**的东西：口碑、独特的工艺、熟练的团队、与客户的长期关系、一套别人看得见却学不会的运营体系。

## 护城河

投资人常用**护城河**比喻能长期抵挡对手的优势。常见的有四种：

- **规模经济**：产量越大，单位成本越低。大型电商的仓储物流网络，新对手要投入巨资才能追上。
- **网络效应**：用的人越多，对每个用户越有价值。即时通讯软件，朋友都在上面，你很难换。
- **转换成本**：换一家要付出很高的代价。企业用了多年的财务软件，数据、流程、培训都绑在上面。
- **品牌**：顾客愿意为信任多付钱，或者省去比较的麻烦。

护城河会变浅。技术变化、政策调整、消费习惯改变，都可能让昨天的优势失效。

## 颠覆式创新

哈佛学者克里斯滕森在《创新者的窘境》（1997）中描述了一种让优秀大公司也失败的局面：

<svg viewBox="0 0 620 250" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<line x1="60" y1="210" x2="600" y2="210" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="60" y1="210" x2="60" y2="16" stroke="#1d2a25" stroke-width="1.5"/>
<text x="560" y="230" text-anchor="middle" fill="#1d2a25">时间</text>
<text x="36" y="110" text-anchor="middle" fill="#1d2a25" transform="rotate(-90 36 110)">产品性能</text>
<path d="M60,150 L600,110" fill="none" stroke="#1d2a25" stroke-width="2" stroke-dasharray="6 4"/>
<text x="72" y="132" fill="#1d2a25">主流顾客实际需要的水平</text>
<path d="M60,90 C200,70 400,40 600,24" fill="none" stroke="#3a7bd5" stroke-width="3"/>
<text x="72" y="106" fill="#3a7bd5">在位企业：不断改进，超出需要</text>
<path d="M200,205 C330,200 430,160 600,70" fill="none" stroke="#d0453a" stroke-width="3"/>
<text x="192" y="186" text-anchor="end" fill="#d0453a">颠覆者：低端起步，</text>
<text x="192" y="206" text-anchor="end" fill="#d0453a">“够用”而且便宜</text>
<circle cx="505" cy="118" r="6" fill="#d0453a"/>
<text x="600" y="170" text-anchor="end" fill="#1d2a25">够用了，主流顾客开始转向</text>
</svg>

颠覆者从低端或被忽视的市场起步，产品一开始性能差，但便宜、简单、方便。大公司看不上：利润薄，主流客户也不要。可是颠覆者进步很快，一旦“够用”，主流顾客就转了过去。克里斯滕森的经典例子是美国钢铁业：小型钢厂先做利润最低的钢筋，大钢厂乐得让出；小钢厂一步步往上做，最后进入了高端钢材市场。

对在位企业的启示是：不要只听现有大客户的意见，要认真看待那些“又差又便宜”的新对手。后面讲规模化与创新时还会谈到怎样组织新业务。

下面的例题用 VRIO 判断一家面包店的三项“优势”。

### 自测

1. 一家公司各方面都想做好，价格中等、品质中等，按波特的说法可能陷入什么处境？
2. 一家工厂购买了行业通用的先进设备，按 VRIO 通常属于哪种情况？
3. 外卖平台上商家越多，吸引的用户越多，用户越多又吸引更多商家，这是哪种护城河？

答案：1. 卡在中间，成本和特色都不突出。2. 设备有价值但不稀缺、可以买到，通常只带来竞争均势。3. 网络效应。""",
        "三张财务报表": """## 账上赚了钱，为什么发不出工资

小陶开了一家设计工作室。第一年年底，会计告诉他：“今年利润 34 万元。”他很高兴，可一看银行账户，只有 50 万元，而他和朋友当初投进来的就有 50 万元，还借了 20 万元。“赚的钱去哪了？”

要回答这个问题，需要看懂企业的**三张财务报表**。无论做哪个部门的管理者，看懂它们都能让你和老板、财务说同一种语言。

## 利润表：一段时间赚了多少

**利润表**反映一段时间（一个月、一个季度、一年）的经营成果：

`利润 = 收入 − 成本 − 费用`

收入按**做成生意**的时间记，而不是按收到钱的时间记。小陶这一年完成了 120 万元的设计项目，其中 30 万元客户还没付。成本费用：工资、房租等 80 万元，另外设备折旧 6 万元。**折旧**是把 30 万元的设备分 5 年摊进费用，每年 6 万元，这一年并没有真的付出这 6 万元现金。所以：

利润 = 120 − 80 − 6 = **34 万元**（为简化，不计税费和利息）。

## 资产负债表：某一天有什么、欠什么

**资产负债表**是某一时点的“家底快照”，永远满足：

`资产 = 负债 + 所有者权益`

- **资产**：企业拥有、能带来经济利益的东西，如现金、应收账款、存货、设备；
- **负债**：欠别人的，如银行借款、应付账款；
- **所有者权益**：属于股东的部分，包括股东投入的钱和历年留下来的利润。

## 现金流量表：钱从哪来、到哪去

**现金流量表**把一段时间的现金进出分成三类活动：

- **经营活动**：日常做生意收付的现金；
- **投资活动**：买卖设备、厂房，对外投资；
- **筹资活动**：股东投钱、借款、还款、分红。

## 三张表怎样连起来

<svg viewBox="0 0 620 310" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="m26a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="10" y="10" width="190" height="130" rx="8" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="2"/>
<text x="105" y="32" text-anchor="middle" fill="#1d2a25" font-size="14" font-weight="bold">利润表（全年）</text>
<g fill="#1d2a25"><text x="24" y="56">收入　　　　120</text><text x="24" y="78">工资房租等　−80</text><text x="24" y="100">折旧　　　　 −6</text><text x="24" y="126" font-weight="bold">利润　　　　 34</text></g>
<rect x="10" y="160" width="190" height="140" rx="8" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="2"/>
<text x="105" y="182" text-anchor="middle" fill="#1d2a25" font-size="14" font-weight="bold">现金流量表（全年）</text>
<g fill="#1d2a25"><text x="24" y="206">经营：90 − 80 ＝ ＋10</text><text x="24" y="228">投资：买设备　 −30</text><text x="24" y="250">筹资：50 ＋ 20 ＝ ＋70</text><text x="24" y="280" font-weight="bold">现金增加　　　 50</text></g>
<rect x="300" y="10" width="310" height="290" rx="8" fill="#fbe6cf" stroke="#d08a1d" stroke-width="2"/>
<text x="455" y="32" text-anchor="middle" fill="#1d2a25" font-size="14" font-weight="bold">资产负债表（年末）</text>
<g fill="#1d2a25">
<text x="314" y="60" font-weight="bold">资产</text>
<text x="314" y="84" fill="#3a7bd5" font-weight="bold">现金　　　50</text><text x="314" y="106">应收账款　30</text><text x="314" y="128">设备净值　24</text>
<text x="314" y="156" font-weight="bold">合计　　 104</text>
<text x="464" y="60" font-weight="bold">负债与权益</text>
<text x="464" y="84">银行借款　20</text><text x="464" y="106">股东投入　50</text><text x="464" y="128" fill="#2f8f5b" font-weight="bold">留存利润　34</text>
<text x="464" y="156" font-weight="bold">合计　　 104</text>
</g>
<line x1="455" y1="44" x2="455" y2="166" stroke="#1d2a25" stroke-width="1"/>
<text x="455" y="210" text-anchor="middle" fill="#1d2a25">单位：万元</text>
<text x="455" y="240" text-anchor="middle" fill="#1d2a25">利润 34 ≠ 现金增加 50：</text>
<text x="455" y="262" text-anchor="middle" fill="#1d2a25">差别来自借款、投资、</text>
<text x="455" y="284" text-anchor="middle" fill="#1d2a25">应收账款和折旧</text>
<line x1="202" y1="124" x2="296" y2="124" stroke="#2f8f5b" stroke-width="2.5" marker-end="url(#m26a)"/>
<text x="250" y="116" text-anchor="middle" fill="#2f8f5b">留存</text>
<path d="M202,276 C250,276 250,84 296,84" fill="none" stroke="#3a7bd5" stroke-width="2.5" marker-end="url(#m26a)"/>
<text x="232" y="196" text-anchor="middle" fill="#3a7bd5">期末现金</text>
</svg>

- 利润表的**利润**，留在企业里就进入资产负债表的**留存利润**；
- 现金流量表的**现金增加额**，等于资产负债表上现金的变化；
- 资产负债表两边相等：50 + 30 + 24 = 104，20 + 50 + 34 = 104。

## 利润不等于现金

回到小陶的疑问。经营活动只带来 10 万元现金，而利润是 34 万元，差的 24 万元在哪里？

- 30 万元收入还是**应收账款**，没收到钱：现金比利润少 30 万元；
- 6 万元折旧是费用，但没付现金：现金比利润多 6 万元。

34 − 30 + 6 = 10。银行里的 50 万元，主要是股东投入和借款带来的。如果客户一直拖着不付款，工作室账面赚钱，却可能付不出下个月的工资和房租。很多盈利的企业是因为**现金断了**才倒下的。所以管理者既要看利润，也要盯回款和现金流。

## 读一份上市公司年报

中国 A 股上市公司的年报可以在巨潮资讯网或证券交易所网站免费下载。第一次读，不必从头到尾：

1. 先读“**管理层讨论与分析**”，了解公司自己怎么说今年的经营；
2. 看**利润表**：收入和利润增长了多少？毛利是升还是降？
3. 看**现金流量表**：经营活动现金流和净利润差多少？如果长年利润很高、经营现金流却很少，要警惕；
4. 看**资产负债表**：应收账款和存货是不是比收入涨得还快？借款多不多？
5. 读**审计报告**：审计意见是不是“标准无保留意见”。

下面的例题是一家赊销的贸易公司，可以用同样的方法看它为什么“赚了钱却发不出工资”。

### 自测

1. 资产负债表的基本等式是什么？
2. 公司用 100 万元现金买了一台设备，属于现金流量表中的哪类活动？利润会立刻减少 100 万元吗？
3. 本月卖出 50 万元货物，全部赊销，本月利润和经营现金流哪个更大？

答案：1. 资产 = 负债 + 所有者权益。2. 投资活动；不会，设备的成本通过每年的折旧逐步计入费用。3. 利润更大，因为收入已经确认，现金却还没收到。""",
        "财务分析与预算": """## 收入涨了，老板却皱眉

一家连锁烘焙店今年收入增长了 20%，店长们以为老板会很满意。可老板翻着报表说：“毛利率掉了 5 个百分点，净利润反而少了。”

上一课学会了读三张表。这一课学几个最常用的**比率**，并学会算一件管理者经常要算的事：卖多少才能保本。

## 毛利率与净利率

- **毛利** = 收入 − 营业成本（直接做出产品或服务的成本，如原料、直接人工）
- **毛利率** = 毛利 ÷ 收入
- **净利率** = 净利润 ÷ 收入

例如收入 2000 万元，营业成本 1400 万元，毛利 600 万元，毛利率 30%；扣掉房租、管理、销售费用和税之后净利润 100 万元，净利率 5%。

毛利率反映产品本身赚不赚钱、有没有定价能力；净利率反映扣掉所有开支后还剩多少。开头的烘焙店，收入涨了，但为了冲量大打折扣，毛利率下降，结果“越卖越累”。

## 净资产收益率与杜邦分解

**净资产收益率**（ROE）= 净利润 ÷ 股东权益，衡量股东投入的每一元钱赚了多少。杜邦公司的财务人员早年把它拆成三个因素相乘：

<svg viewBox="0 0 620 230" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<rect x="210" y="10" width="200" height="56" rx="8" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="2"/>
<text x="310" y="34" text-anchor="middle" fill="#1d2a25" font-size="14" font-weight="bold">净资产收益率 20%</text>
<text x="310" y="56" text-anchor="middle" fill="#1d2a25">净利润 100 ÷ 股东权益 500</text>
<g stroke="#1d2a25" stroke-width="1.5"><line x1="260" y1="66" x2="110" y2="104"/><line x1="310" y1="66" x2="310" y2="104"/><line x1="360" y1="66" x2="510" y2="104"/></g>
<rect x="15" y="104" width="190" height="80" rx="8" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="2"/>
<rect x="215" y="104" width="190" height="80" rx="8" fill="#fbe6cf" stroke="#d08a1d" stroke-width="2"/>
<rect x="415" y="104" width="190" height="80" rx="8" fill="#f6d6d2" stroke="#d0453a" stroke-width="2"/>
<g text-anchor="middle" fill="#1d2a25">
<text x="110" y="128" font-weight="bold">净利率 5%</text><text x="110" y="150">100 ÷ 收入 2000</text><text x="110" y="172" fill="#3a7bd5">赚钱能力</text>
<text x="310" y="128" font-weight="bold">总资产周转率 2 次</text><text x="310" y="150">收入 2000 ÷ 资产 1000</text><text x="310" y="172" fill="#d08a1d">资产用得勤不勤</text>
<text x="510" y="128" font-weight="bold">权益乘数 2 倍</text><text x="510" y="150">资产 1000 ÷ 权益 500</text><text x="510" y="172" fill="#d0453a">借了多少钱</text>
</g>
<text x="210" y="148" text-anchor="middle" fill="#1d2a25" font-size="16" font-weight="bold">×</text>
<text x="410" y="148" text-anchor="middle" fill="#1d2a25" font-size="16" font-weight="bold">×</text>
<text x="310" y="214" text-anchor="middle" fill="#1d2a25">5% × 2 × 2 ＝ 20%（单位：万元）</text>
</svg>

`ROE = 净利率 × 总资产周转率 × 权益乘数`

拆开看才知道 ROE 高是怎么来的：奢侈品牌靠高净利率；超市净利率低，靠资产周转快；有的公司靠大量借款撑高权益乘数，这样的高 ROE 风险也大。

## 流动比率：短期还得上钱吗

**流动比率** = 流动资产 ÷ 流动负债。流动资产是一年内能变成现金的资产（现金、应收账款、存货），流动负债是一年内要还的债。流动资产 600 万元、流动负债 400 万元，流动比率 1.5。比率低于 1，说明一年内要还的钱多于能变现的资产，要当心资金链。但要看构成：如果流动资产里大部分是卖不动的存货，比率好看也没用。

## 盈亏平衡：卖多少才保本

把成本分成两类：

- **固定成本**：不随销量变化，如房租、固定工资、折旧；
- **变动成本**：每多卖一件就多一份，如原料、包装、提成。

每卖一件，售价减去单位变动成本，剩下的叫**单位边际贡献**，用来“填”固定成本的坑：

`盈亏平衡销量 = 固定成本 ÷ 单位边际贡献`

例：一个周末培训班，每月固定成本（场地、讲师底薪、宣传）48000 元，学费每人 800 元，每人的教材、餐饮等变动成本 200 元。单位边际贡献 = 800 − 200 = 600 元，盈亏平衡人数 = 48000 ÷ 600 = **80 人**。招到 100 人时，利润 = 100 × 600 − 48000 = 12000 元。

<svg viewBox="0 0 600 270" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<line x1="70" y1="220" x2="580" y2="220" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="70" y1="220" x2="70" y2="30" stroke="#1d2a25" stroke-width="1.5"/>
<g text-anchor="middle" fill="#1d2a25"><text x="70" y="238">0</text><text x="250" y="238">40</text><text x="430" y="238">80</text><text x="520" y="238">100 人</text></g>
<g text-anchor="end" fill="#1d2a25"><text x="62" y="224">0</text><text x="62" y="128">4.8</text><text x="62" y="64">8 万</text></g>
<line x1="70" y1="124" x2="520" y2="124" stroke="#d08a1d" stroke-width="2" stroke-dasharray="6 4"/>
<line x1="70" y1="124" x2="520" y2="84" stroke="#d0453a" stroke-width="3"/>
<line x1="70" y1="220" x2="520" y2="60" stroke="#2f8f5b" stroke-width="3"/>
<line x1="430" y1="92" x2="430" y2="220" stroke="#1d2a25" stroke-dasharray="3 3"/>
<circle cx="430" cy="92" r="6" fill="#1d2a25"/>
<text x="420" y="78" text-anchor="end" fill="#1d2a25" font-weight="bold">盈亏平衡：80 人</text>
<text x="110" y="144" fill="#d08a1d">固定成本 4.8 万元</text>
<text x="528" y="88" fill="#d0453a">总成本</text>
<text x="528" y="64" fill="#2f8f5b">收入</text>
<text x="300" y="262" text-anchor="middle" fill="#1d2a25">80 人以下，收入线在总成本线下方，亏损；80 人以上开始盈利</text>
</svg>

常见的错误是用售价去除固定成本（48000 ÷ 800 = 60 人），忘了每个学员还有变动成本。

## 净现值：未来的钱要打折

今天的 1 万元比一年后的 1 万元值钱，因为今天的钱可以拿去投资或还债。评估一项投资时，把未来每年的现金流按一个**折现率**（通常用资金成本）折算成今天的价值，再减去初始投资，就是**净现值**（NPV）：

`NPV = 第1年现金流 ÷ (1+r) + 第2年现金流 ÷ (1+r)^2 + … − 初始投资`

例：投 100 万元买一台设备，以后 3 年每年带来 40 万元现金，折现率 10%：40 ÷ 1.1 + 40 ÷ 1.21 + 40 ÷ 1.331 ≈ 36.36 + 33.06 + 30.05 = 99.47 万元，NPV ≈ −0.53 万元。虽然 3 年共收回 120 万元，比投入多，但考虑了时间价值后并不划算。NPV 大于 0 的项目才创造价值。

## 预算：计划的数字版

**预算**是把下一年的计划写成数字：预计收入多少、各项成本费用多少、需要多少现金。做预算的好处，是逼着大家把计划想具体。执行中每月做**差异分析**：实际和预算差多少，为什么差？是销量不够、价格降了，还是成本超了？预算不是为了“花完”，而是为了及早发现偏差、调整行动。

下面的例题算的是一家咖啡店的盈亏平衡点。

### 自测

1. 收入 500 万元、营业成本 350 万元，毛利率是多少？
2. 一家公司 ROE 很高，主要来自很高的权益乘数，说明什么？
3. 一款产品售价 60 元，单位变动成本 36 元，每月固定成本 12000 元，每月卖多少件保本？

答案：1. (500 − 350) ÷ 500 = 30%。2. 主要靠大量借债撑起来，财务风险较高。3. 12000 ÷ (60 − 36) = 500 件。""",
        "单位经济模型": """## 用户越多，亏得越多

一款在线健身课程上线一年，付费用户从零涨到 5 万，投资人很兴奋。可财务一算：每拉来一个付费用户要花 200 元广告费，而用户平均只付几个月就不续了，算下来每个用户都在亏钱。用户越多，亏得越多。

上一课从整个企业看盈亏，这一课换一个更细的角度：**一个客户**能不能赚钱。这叫**单位经济模型**。如果一个客户都赚不了钱，规模越大亏得越多。

## 获客成本与客户终身价值

**获客成本**（CAC）：平均获得一个付费客户要花的钱。

`获客成本 = 一段时间的获客总花费 ÷ 这段时间新增的付费客户数`

总花费包括广告、推广、销售人员的提成和工资等。例如一个月投放 100 万元，新增 5000 个付费用户，获客成本 200 元。

**客户终身价值**（LTV）：一个客户在整个“生命周期”里给公司带来的毛利。对订阅业务，常用近似公式：

`客户终身价值 ≈ 每期毛利 × 平均留存期数`

如果每个月流失的用户比例（月流失率）大致稳定，**平均留存期数 ≈ 1 ÷ 月流失率**。

算一下这款健身课程：月费 40 元，毛利率 75%，每月毛利 30 元；月流失率 8%，平均留存 1 ÷ 8% = 12.5 个月；终身价值 ≈ 30 × 12.5 = **375 元**。

注意要用**毛利**而不是收入：收入里还有服务器、内容制作、支付手续费等成本。

## 终身价值与获客成本之比

`终身价值 ÷ 获客成本 = 375 ÷ 200 ≈ 1.9`

业内常说这个比值**大于 3** 比较健康：一个客户带来的毛利，除了收回获客成本，还要覆盖研发、管理等其他开支，并留下利润。但 3 只是经验值，不是定律：毛利已经扣除了大部分成本的业务，低一些也可能赚钱；回收很慢、资金紧的公司，即使比值高也可能撑不到回本。

## 回收期

**回收期**：赚回一个客户的获客成本需要几个月。

`回收期 = 获客成本 ÷ 每月毛利 = 200 ÷ 30 ≈ 6.7 个月`

<svg viewBox="0 0 600 260" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<line x1="70" y1="210" x2="580" y2="210" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="70" y1="210" x2="70" y2="20" stroke="#1d2a25" stroke-width="1.5"/>
<g text-anchor="middle" fill="#1d2a25"><text x="70" y="228">0</text><text x="190" y="228">3</text><text x="310" y="228">6</text><text x="430" y="228">9</text><text x="550" y="228">12 月</text></g>
<g text-anchor="end" fill="#1d2a25"><text x="62" y="214">0</text><text x="62" y="134">200</text><text x="62" y="54">400 元</text></g>
<line x1="70" y1="130" x2="570" y2="130" stroke="#d0453a" stroke-width="2.5" stroke-dasharray="7 4"/>
<text x="120" y="122" fill="#d0453a">获客成本 200 元</text>
<line x1="70" y1="210" x2="550" y2="66" stroke="#2f8f5b" stroke-width="3"/>
<text x="420" y="82" text-anchor="end" fill="#2f8f5b">累计毛利：每月 30 元</text>
<circle cx="337" cy="130" r="6" fill="#1d2a25"/>
<line x1="337" y1="130" x2="337" y2="210" stroke="#1d2a25" stroke-dasharray="3 3"/>
<text x="345" y="160" fill="#1d2a25" font-weight="bold">约 6.7 个月回本</text>
<text x="310" y="252" text-anchor="middle" fill="#1d2a25">回本之前，每多拉一个用户，公司就先多垫一笔钱</text>
</svg>

回收期越短，公司越不怕快速扩张；回收期长，就要准备足够的现金。而且这个计算假设用户一直留着，实际上有人没到回本就走了。

## 留存曲线比平均数更可靠

“月流失率 8%”是一个平均数，真实情况要看**留存曲线**：把同一个月加入的用户算作一组（称为一个**同期群**），看他们在之后每个月还剩多少比例。

<svg viewBox="0 0 600 260" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<line x1="70" y1="210" x2="580" y2="210" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="70" y1="210" x2="70" y2="20" stroke="#1d2a25" stroke-width="1.5"/>
<g text-anchor="middle" fill="#1d2a25"><text x="70" y="228">0</text><text x="190" y="228">3</text><text x="310" y="228">6</text><text x="430" y="228">9</text><text x="550" y="228">12 月</text></g>
<g text-anchor="end" fill="#1d2a25"><text x="62" y="214">0</text><text x="62" y="120">50%</text><text x="62" y="34">100%</text></g>
<path d="M70,30 C110,110 150,140 220,150 C300,158 420,160 550,162" fill="none" stroke="#2f8f5b" stroke-width="3"/>
<path d="M70,30 C120,100 170,150 250,180 C340,205 450,208 550,209" fill="none" stroke="#d0453a" stroke-width="3"/>
<text x="560" y="150" text-anchor="end" fill="#2f8f5b">变平：留下的人是真用户</text>
<text x="560" y="196" text-anchor="end" fill="#d0453a">一路下滑到接近零</text>
<text x="310" y="252" text-anchor="middle" fill="#1d2a25">两组开头都流失很快，要看曲线最终会不会变平</text>
</svg>

曲线开头下降快、后来变平，说明有一批人真正离不开产品，长期价值可观；一路滑向零，说明产品留不住人，再多投放也是往漏水的桶里倒水。

## 用模型找改进方向

单位经济模型能告诉你改哪里最有用。对健身课程来说：

- **降低流失**：月流失率从 8% 降到 5%，平均留存从 12.5 个月变成 20 个月，终身价值从 375 元升到 600 元，比值升到 3；
- **提高毛利**：比如推出年卡、降低内容制作成本；
- **降低获客成本**：发展口碑推荐，减少对付费广告的依赖。

还要**分渠道、分月份**计算：不同渠道来的用户，获客成本和留存往往差别很大。整体平均数好看，可能掩盖了某个渠道在大笔亏钱。下面的例题算了一款订阅软件的终身价值、比值和回收期。

### 自测

1. 某产品每月毛利 20 元，月流失率 10%，客户终身价值约多少？
2. 获客成本 300 元，每月毛利 25 元，回收期多少个月？
3. 为什么只看“平均月流失率”不够？

答案：1. 平均留存 1 ÷ 10% = 10 个月，终身价值约 20 × 10 = 200 元。2. 300 ÷ 25 = 12 个月。3. 平均数掩盖了不同渠道、不同时期用户的差别，也看不出留存曲线最终会不会变平。""",
        "组织设计": """## 人多了，事情反而慢了

一家做智能家居的公司，三年从 30 人长到 200 人。创业时什么事吼一嗓子就办了，现在一个新产品要过研发、采购、生产、销售四个部门，每个部门都说“这不归我们管”。老板感叹：“人多了，事情反而慢了。”

前面讲的战略回答“做什么”，**组织设计**回答“怎样分工、谁向谁负责、谁来决定”。结构没设计好，再好的战略也落不了地。

## 四种常见结构

<svg viewBox="0 0 620 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<rect x="5" y="5" width="300" height="155" rx="8" fill="#f4f6f5" stroke="#1d2a25"/>
<rect x="315" y="5" width="300" height="155" rx="8" fill="#f4f6f5" stroke="#1d2a25"/>
<rect x="5" y="170" width="300" height="155" rx="8" fill="#f4f6f5" stroke="#1d2a25"/>
<rect x="315" y="170" width="300" height="155" rx="8" fill="#f4f6f5" stroke="#1d2a25"/>
<g font-weight="bold" fill="#1d2a25" font-size="14"><text x="16" y="26">职能型</text><text x="326" y="26">事业部型</text><text x="16" y="191">矩阵型</text><text x="326" y="191">网络型</text></g>
<rect x="125" y="34" width="60" height="26" fill="#e3f1e8" stroke="#2f8f5b"/><text x="155" y="52" text-anchor="middle" fill="#1d2a25">总经理</text>
<g stroke="#1d2a25"><line x1="155" y1="60" x2="155" y2="72"/><line x1="50" y1="72" x2="260" y2="72"/><line x1="50" y1="72" x2="50" y2="82"/><line x1="120" y1="72" x2="120" y2="82"/><line x1="190" y1="72" x2="190" y2="82"/><line x1="260" y1="72" x2="260" y2="82"/></g>
<g fill="#e1ebf8" stroke="#3a7bd5"><rect x="22" y="82" width="56" height="26"/><rect x="92" y="82" width="56" height="26"/><rect x="162" y="82" width="56" height="26"/><rect x="232" y="82" width="56" height="26"/></g>
<g text-anchor="middle" fill="#1d2a25"><text x="50" y="100">研发</text><text x="120" y="100">生产</text><text x="190" y="100">销售</text><text x="260" y="100">财务</text></g>
<text x="155" y="132" text-anchor="middle" fill="#2f8f5b">专业深、效率高</text><text x="155" y="150" text-anchor="middle" fill="#d0453a">跨部门协调慢</text>
<rect x="435" y="34" width="60" height="26" fill="#e3f1e8" stroke="#2f8f5b"/><text x="465" y="52" text-anchor="middle" fill="#1d2a25">总部</text>
<g stroke="#1d2a25"><line x1="465" y1="60" x2="465" y2="72"/><line x1="380" y1="72" x2="550" y2="72"/><line x1="380" y1="72" x2="380" y2="82"/><line x1="465" y1="72" x2="465" y2="82"/><line x1="550" y1="72" x2="550" y2="82"/></g>
<g fill="#fbe6cf" stroke="#d08a1d"><rect x="340" y="82" width="80" height="26"/><rect x="425" y="82" width="80" height="26"/><rect x="510" y="82" width="80" height="26"/></g>
<g text-anchor="middle" fill="#1d2a25"><text x="380" y="100">家电事业部</text><text x="465" y="100">照明事业部</text><text x="550" y="100">海外事业部</text></g>
<text x="465" y="132" text-anchor="middle" fill="#2f8f5b">各自对市场和利润负责</text><text x="465" y="150" text-anchor="middle" fill="#d0453a">资源重复、各自为政</text>
<g fill="#e1ebf8" stroke="#3a7bd5"><rect x="80" y="200" width="56" height="24"/><rect x="146" y="200" width="56" height="24"/><rect x="212" y="200" width="56" height="24"/></g>
<g text-anchor="middle" fill="#1d2a25"><text x="108" y="217">研发</text><text x="174" y="217">生产</text><text x="240" y="217">销售</text></g>
<g fill="#fbe6cf" stroke="#d08a1d"><rect x="16" y="234" width="58" height="24"/><rect x="16" y="264" width="58" height="24"/></g>
<g text-anchor="middle" fill="#1d2a25"><text x="45" y="251">项目甲</text><text x="45" y="281">项目乙</text></g>
<g stroke="#3a7bd5" stroke-width="1.5"><line x1="108" y1="224" x2="108" y2="292"/><line x1="174" y1="224" x2="174" y2="292"/><line x1="240" y1="224" x2="240" y2="292"/></g>
<g stroke="#d08a1d" stroke-width="1.5"><line x1="74" y1="246" x2="270" y2="246"/><line x1="74" y1="276" x2="270" y2="276"/></g>
<g fill="#1d2a25"><circle cx="108" cy="246" r="4"/><circle cx="174" cy="246" r="4"/><circle cx="240" cy="246" r="4"/><circle cx="108" cy="276" r="4"/><circle cx="174" cy="276" r="4"/><circle cx="240" cy="276" r="4"/></g>
<text x="155" y="314" text-anchor="middle" fill="#1d2a25">每人两位上级：协调好，易扯皮</text>
<circle cx="465" cy="248" r="30" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="2"/><text x="465" y="245" text-anchor="middle" fill="#1d2a25">核心</text><text x="465" y="262" text-anchor="middle" fill="#1d2a25">团队</text>
<g fill="#eef1f0" stroke="#1d2a25"><rect x="345" y="200" width="70" height="24" rx="4"/><rect x="515" y="200" width="70" height="24" rx="4"/><rect x="345" y="272" width="70" height="24" rx="4"/><rect x="515" y="272" width="70" height="24" rx="4"/></g>
<g text-anchor="middle" fill="#1d2a25"><text x="380" y="217">代工厂</text><text x="550" y="217">设计公司</text><text x="380" y="289">物流商</text><text x="550" y="289">电商代运营</text></g>
<g stroke="#1d2a25" stroke-dasharray="4 3"><line x1="415" y1="216" x2="440" y2="232"/><line x1="515" y1="216" x2="490" y2="232"/><line x1="415" y1="280" x2="440" y2="264"/><line x1="515" y1="280" x2="490" y2="264"/></g>
<text x="465" y="314" text-anchor="middle" fill="#1d2a25">轻、灵活；依赖伙伴、难控质量</text>
</svg>

- **职能型**：按专业分部门，研发、生产、销售、财务。专业能力强、规模效率高，适合单一产品、规模不大的公司；缺点是部门墙厚，跨部门的事慢，只有总经理一个人对整体结果负责。
- **事业部型**：按产品、地区或客户群分成几个事业部，每个事业部有自己的研发、生产、销售，对利润负责。适合多业务、多市场的大公司；缺点是资源重复，事业部之间可能争抢。
- **矩阵型**：职能和项目（或产品）两条线交叉，一个人既向职能经理汇报，也向项目经理汇报。资源共享、协调好，但“两个老板”容易扯皮，需要很强的沟通规则。
- **网络型**：公司只保留核心能力（如品牌、设计），其余环节外包给合作伙伴。轻、灵活，但依赖伙伴，质量和交期较难控制。

## 管理幅度与层级

**管理幅度**是一位管理者直接带多少人。幅度和层级此消彼长。假设有 128 名一线员工：

- 每位管理者带 4 人：需要 32 名一线主管、8 名经理、2 名总监、1 名总经理，**四层**管理、43 名管理者；
- 每位管理者带 8 人：需要 16 名主管、2 名总监、1 名总经理，**三层**、19 名管理者。

层级多，信息上传下达慢、失真多，管理成本高；幅度太宽，管理者又顾不过来。合适的幅度取决于工作性质：工作标准化、下属能力强、管理者不兼做业务时，可以带十几人甚至更多；工作复杂多变、下属是新手时，五六人就够了。

## 集权与分权

**集权**是决定权集中在高层，**分权**是把决定权下放给一线。集权的好处是统一、可控，适合需要严格一致的事，如财务审批、品牌标准、安全规范；分权的好处是快、贴近客户，适合各地情况差异大、需要快速反应的事，如门店的促销和排班。多数公司是混合的：几条红线集中管，其余尽量下放。前面讲的委派和授权，就是分权在个人层面的做法。

## 康威定律与“结构跟随战略”

程序员康威在 1960 年代末观察到：**一个组织设计出来的系统，会照搬这个组织的沟通结构**。三个团队做一个编译器，往往做出“三段式”的编译器。推而广之：如果客户服务分散在三个互不沟通的部门，客户就会感到要被转来转去三次。所以设计组织时，要先想清楚你希望交付给客户的“产品”是什么样子。

历史学家钱德勒研究美国大企业的发展后提出：**结构跟随战略**。企业从单一产品走向多元化、从本地走向全国时，结构也随之从职能型转向事业部型。战略变了，结构不跟着变，战略就会被旧结构拖住。

## 为一家 200 人的公司画组织图

开头那家智能家居公司仍以一条产品线为主，职能型结构更合适，关键是加上跨部门的协调机制：

<svg viewBox="0 0 620 230" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<rect x="250" y="12" width="120" height="40" rx="6" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="2"/>
<text x="310" y="37" text-anchor="middle" fill="#1d2a25" font-weight="bold">总经理（1）</text>
<g stroke="#1d2a25" stroke-width="1.5"><line x1="310" y1="52" x2="310" y2="70"/><line x1="80" y1="70" x2="540" y2="70"/><line x1="80" y1="70" x2="80" y2="86"/><line x1="233" y1="70" x2="233" y2="86"/><line x1="387" y1="70" x2="387" y2="86"/><line x1="540" y1="70" x2="540" y2="86"/></g>
<g fill="#e1ebf8" stroke="#3a7bd5" stroke-width="1.5"><rect x="15" y="86" width="130" height="62" rx="6"/><rect x="168" y="86" width="130" height="62" rx="6"/><rect x="322" y="86" width="130" height="62" rx="6"/><rect x="475" y="86" width="130" height="62" rx="6"/></g>
<g text-anchor="middle" fill="#1d2a25">
<text x="80" y="110" font-weight="bold">研发中心（72）</text><text x="80" y="132">硬件、软件、测试</text>
<text x="233" y="110" font-weight="bold">供应链（60）</text><text x="233" y="132">采购、生产、品质</text>
<text x="387" y="110" font-weight="bold">营销中心（48）</text><text x="387" y="132">销售、市场、客服</text>
<text x="540" y="110" font-weight="bold">职能部（19）</text><text x="540" y="132">财务、人事、行政</text>
</g>
<rect x="15" y="168" width="437" height="40" rx="6" fill="#fbe6cf" stroke="#d08a1d" stroke-width="1.5" stroke-dasharray="6 4"/>
<text x="233" y="193" text-anchor="middle" fill="#1d2a25">跨部门产品小组：每款新品一名产品经理，拉通研发、供应链、营销</text>
<text x="540" y="193" text-anchor="middle" fill="#1d2a25">括号内为人数</text>
</svg>

画组织图时检查：每个人是否只有一个明确的直接上级（矩阵除外，但要写清规则）？每位管理者的幅度是否合适？对客户最重要的流程，是否有人对全程负责？

### 自测

1. 一家公司同时经营餐饮、地产、物流三项差别很大的业务，宜采用哪种结构？
2. 有 64 名一线员工，管理幅度为 8，需要几层管理、多少名管理者？
3. 康威定律对组织设计有什么提示？

答案：1. 事业部型，各业务独立对市场和利润负责。2. 64 ÷ 8 = 8 名主管，8 ÷ 8 = 1 名总经理，共两层、9 名管理者。3. 组织的沟通结构会映射到它交付的产品和服务上，应先想清楚希望客户得到什么，再据此设计结构。""",
        "组织文化": """## 墙上写的和实际做的

一家公司的价值观里写着“客户第一”。可是销售部的奖金只看签单额，售后投诉再多也不扣分；有位客服为了帮客户解决问题，超出了规定的通话时长，月底还被扣了绩效。没过多久，大家都明白了：这里真正的规矩是“签单第一”。

上一课讲组织的结构，它是看得见的骨架。**组织文化**是看不见的那部分：大家默认的“我们这里就是这样做事的”。

## 沙因的三个层次

组织心理学家沙因（Edgar Schein）把文化分为三个层次，像一座冰山：

<svg viewBox="0 0 620 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<rect x="0" y="96" width="620" height="204" fill="#e1ebf8"/>
<line x1="0" y1="96" x2="620" y2="96" stroke="#3a7bd5" stroke-width="2"/>
<text x="600" y="90" text-anchor="end" fill="#3a7bd5">水面</text>
<polygon points="250,20 330,20 380,96 200,96" fill="#ffffff" stroke="#1d2a25" stroke-width="2"/>
<polygon points="200,96 380,96 430,180 150,180" fill="#f4f6f5" stroke="#1d2a25" stroke-width="2"/>
<polygon points="150,180 430,180 490,280 90,280" fill="#eef1f0" stroke="#1d2a25" stroke-width="2"/>
<g text-anchor="middle" fill="#1d2a25">
<text x="290" y="56" font-weight="bold">人工制品</text><text x="290" y="78" font-size="12">看得见</text>
<text x="290" y="134" font-weight="bold">宣称的价值观</text><text x="290" y="156" font-size="12">说出来的</text>
<text x="290" y="226" font-weight="bold">基本假设</text><text x="290" y="248" font-size="12">默认的、意识不到的</text>
</g>
<g fill="#1d2a25">
<text x="400" y="40">办公室布局、着装、口号、</text><text x="400" y="60">会议方式、对外的故事</text>
<text x="446" y="130">墙上和手册里写的</text><text x="446" y="150">使命、价值观、原则</text>
<text x="500" y="226">“出了错就会</text><text x="500" y="246">被追究”</text>
<text x="10" y="226">真正驱动</text><text x="10" y="246">行为的信念</text>
</g>
</svg>

- **人工制品**：看得见、听得到的东西，如办公室是开放的还是隔间、大家穿什么、开会谁先发言、流传的故事。容易观察，但不容易解读：开放式办公不一定代表开放的文化。
- **宣称的价值观**：组织公开说的原则，如“客户第一”“鼓励创新”。它可能是真的，也可能只是愿望。
- **基本假设**：大家默认、甚至意识不到的信念，如“老板说的才算”“少做少错”“出了错一定会被追究”。这一层才真正决定人们怎样做事。

诊断文化的关键，是看第二层和第三层是否一致。如果宣称的是“鼓励创新”，基本假设却是“失败会被惩罚”，人们会听从后者。

## 文化靠行为与奖惩塑造，而不是口号

沙因指出，领导者塑造文化最有力的方式，是他们日复一日的行为：

- **关注什么、过问什么**：老板每次开会先问回款，大家就知道回款最重要；
- **出事时怎样反应**：项目失败后是追究个人，还是一起复盘；
- **奖励和提拔谁**：提拔的是业绩好但踩着同事上的人，还是既出业绩又帮助别人的人；
- **招谁、辞退谁**：容忍一个业绩好但品行差的人，比一百次讲话都更能说明真实的价值观；
- **钱和时间花在哪里**。

所以想改变文化，先改**领导者的行为**和**奖惩制度**。开头那家公司，与其再贴一遍“客户第一”，不如把客户满意度和复购纳入销售奖金，并公开表扬那位为客户超时的客服。

## 竞争价值框架

奎因和卡梅伦等人提出的**竞争价值框架**，用两个维度把组织文化分为四类，便于比较和讨论：

<svg viewBox="0 0 640 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<rect x="100" y="30" width="220" height="120" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="320" y="30" width="220" height="120" fill="#fbe6cf" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="100" y="150" width="220" height="120" fill="#e1ebf8" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="320" y="150" width="220" height="120" fill="#f6d6d2" stroke="#1d2a25" stroke-width="1.5"/>
<g text-anchor="middle" fill="#1d2a25">
<text x="210" y="62" font-size="15" font-weight="bold">团队型</text><text x="210" y="88">像大家庭：合作、培养、</text><text x="210" y="108">参与，重视人的发展</text>
<text x="430" y="62" font-size="15" font-weight="bold">创新型</text><text x="430" y="88">像创业公司：试验、</text><text x="430" y="108">冒险、快速变化</text>
<text x="210" y="182" font-size="15" font-weight="bold">层级型</text><text x="210" y="208">像精密机器：规则、</text><text x="210" y="228">流程、稳定、可控</text>
<text x="430" y="182" font-size="15" font-weight="bold">市场型</text><text x="430" y="208">像竞技场：结果导向、</text><text x="430" y="228">竞争、达成目标</text>
</g>
<text x="320" y="20" text-anchor="middle" fill="#1d2a25" font-weight="bold">灵活、自主</text>
<text x="320" y="290" text-anchor="middle" fill="#1d2a25" font-weight="bold">稳定、控制</text>
<text x="52" y="146" text-anchor="middle" fill="#1d2a25" font-weight="bold">关注内部</text>
<text x="52" y="166" text-anchor="middle" fill="#1d2a25" font-size="12">与整合</text>
<text x="588" y="146" text-anchor="middle" fill="#1d2a25" font-weight="bold">关注外部</text>
<text x="588" y="166" text-anchor="middle" fill="#1d2a25" font-size="12">与差异化</text>
</svg>

四种文化没有好坏之分，关键是和战略匹配：银行的后台运营需要层级型的严谨，新业务团队需要创新型的试错空间，销售团队往往偏市场型。大多数组织是几种的混合，问题常出在“想要的”和“实际的”差距太大，或者不同部门的文化互相冲突。

## 诊断一个组织的文化

可以从这些问题入手，答案要找**具体的事例**，而不是听口号：

1. 新员工入职第一个月，老员工会悄悄提醒他什么？
2. 最近一次项目失败后，发生了什么？
3. 过去一年被提拔的是哪些人，他们有什么共同点？
4. 会上谁敢反对老板？反对之后怎样了？
5. 公司把钱和时间花在哪里，和宣称的价值观一致吗？

把答案放进沙因的三个层次，找出真正的基本假设；再对照竞争价值框架，看现状离战略需要的文化有多远。下面的例题诊断了一家“鼓励创新”却没人提新点子的公司。

### 自测

1. “公司在墙上写着‘开放透明’”属于沙因的哪个层次？
2. 想让团队真正重视质量，最有力的做法是什么？
3. 一个重视规则、流程和稳定的组织，在竞争价值框架中属于哪一类？

答案：1. 宣称的价值观（墙上的标语本身是人工制品）。2. 改变领导者的关注点和奖惩，如质量出问题时认真追查流程、把质量纳入考核和晋升标准。3. 层级型。""",
        "变革管理": """## 系统上线了，大家还在用表格

一家有二十多年历史的机械厂，花了几百万元上线一套生产管理系统，想把排产、领料、报工都搬到线上。三个月后去车间一看：系统里的数据是统计员下班前补录的，班组长们照旧用纸质表格和微信群派活。

技术问题已经解决了，人的问题还没有。前面讲过结构和文化，这一课讲怎样推动它们改变：**变革管理**。

## 勒温：解冻、变革、再冻结

心理学家勒温把变革比作改变一块冰的形状：

1. **解冻**：让人们意识到现状必须改变，松动旧习惯。比如公开“每月因排产混乱造成的延误交货和返工成本”。
2. **变革**：引入新的做法，提供培训和支持，人们在尝试中学习。
3. **再冻结**：把新做法固定下来，写进制度、考核和日常习惯，防止退回老样子。

这家机械厂的问题，是跳过了“解冻”，又没有“再冻结”：班组长不明白为什么要改，用不用系统也没有任何区别。

## 科特的八步法

哈佛学者科特（John Kotter）研究了许多企业的变革后，提出领导变革的八个步骤：

<svg viewBox="0 0 620 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<g stroke="#1d2a25" stroke-width="1.2">
<rect x="10" y="262" width="140" height="32" fill="#e1ebf8"/>
<rect x="76" y="230" width="140" height="32" fill="#e1ebf8"/>
<rect x="142" y="198" width="140" height="32" fill="#e1ebf8"/>
<rect x="208" y="166" width="140" height="32" fill="#fbe6cf"/>
<rect x="274" y="134" width="140" height="32" fill="#fbe6cf"/>
<rect x="340" y="102" width="140" height="32" fill="#fbe6cf"/>
<rect x="406" y="70" width="140" height="32" fill="#e3f1e8"/>
<rect x="472" y="38" width="140" height="32" fill="#e3f1e8"/>
</g>
<g fill="#1d2a25" text-anchor="middle">
<text x="80" y="283">1 建立紧迫感</text>
<text x="146" y="251">2 组建推动团队</text>
<text x="212" y="219">3 形成愿景和战略</text>
<text x="278" y="187">4 沟通愿景</text>
<text x="344" y="155">5 授权行动、清障碍</text>
<text x="410" y="123">6 创造短期胜利</text>
<text x="476" y="91">7 巩固成果、继续推进</text>
<text x="542" y="59">8 融入文化和制度</text>
</g>
<text x="20" y="200" fill="#3a7bd5" font-weight="bold">营造氛围：1～3</text>
<text x="20" y="110" fill="#d08a1d" font-weight="bold">发动和授权：4～6</text>
<text x="20" y="40" fill="#2f8f5b" font-weight="bold">落地和固化：7～8</text>
</svg>

结合机械厂，重新推进可以这样做：

1. **建立紧迫感**：用数据和客户的声音说明不改的代价，例如去年因排产混乱延误交货 37 次，丢了一个大客户；
2. **组建推动团队**：不只是信息部，要请生产副总牵头，加上两位有威望的车间主任；
3. **形成愿景**：一句话说清改完的样子，“任何人在手机上 10 秒查到任何一张订单在哪道工序”；
4. **沟通愿景**：反复讲，用各种场合讲，领导者自己先用系统；
5. **授权行动、清除障碍**：简化录入界面，给车间配平板电脑，取消与系统重复的纸质报表；
6. **创造短期胜利**：先在一个车间试点，两个月内把订单查询时间从半天缩短到几分钟，并公开表扬试点班组；
7. **巩固成果、继续推进**：把试点经验推广到其他车间，不要过早宣布成功；
8. **融入文化和制度**：报工以系统数据为准，纳入班组考核，新人培训直接教系统。

**短期胜利**特别重要：变革往往要一两年才见到整体效果，几个月内拿不出看得见的成果，怀疑的声音就会占上风。

## ADKAR：从个人的角度看变革

科特的八步是从组织的角度。咨询公司 Prosci 的创始人希亚特提出的 **ADKAR 模型**，从**每个人**的角度看变革要经过的五步：

<svg viewBox="0 0 620 160" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="m31a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<g fill="#e1ebf8" stroke="#3a7bd5" stroke-width="2">
<rect x="8" y="16" width="106" height="96" rx="8"/><rect x="130" y="16" width="106" height="96" rx="8"/><rect x="252" y="16" width="106" height="96" rx="8"/><rect x="374" y="16" width="106" height="96" rx="8"/><rect x="496" y="16" width="116" height="96" rx="8"/>
</g>
<g stroke="#1d2a25" stroke-width="2"><line x1="115" y1="64" x2="128" y2="64" marker-end="url(#m31a)"/><line x1="237" y1="64" x2="250" y2="64" marker-end="url(#m31a)"/><line x1="359" y1="64" x2="372" y2="64" marker-end="url(#m31a)"/><line x1="481" y1="64" x2="494" y2="64" marker-end="url(#m31a)"/></g>
<g text-anchor="middle" fill="#1d2a25">
<text x="61" y="42" font-size="15" font-weight="bold">A 认知</text><text x="61" y="68">知道为什么</text><text x="61" y="88">要改</text>
<text x="183" y="42" font-size="15" font-weight="bold">D 意愿</text><text x="183" y="68">自己愿意</text><text x="183" y="88">参与和支持</text>
<text x="305" y="42" font-size="15" font-weight="bold">K 知识</text><text x="305" y="68">知道该</text><text x="305" y="88">怎么做</text>
<text x="427" y="42" font-size="15" font-weight="bold">A 能力</text><text x="427" y="68">实际做得到、</text><text x="427" y="88">做得熟</text>
<text x="554" y="42" font-size="15" font-weight="bold">R 巩固</text><text x="554" y="68">有奖励和机制</text><text x="554" y="88">让它持续</text>
</g>
<text x="310" y="142" text-anchor="middle" fill="#1d2a25">找出一个人卡在哪一步：没有意愿时，再多的培训也没用</text>
</svg>

它的用处是诊断：一位班组长不用系统，是不知道为什么要改（认知）、知道但不愿意（意愿）、愿意但不会用（知识）、会用但车间没网络（能力），还是用了也没区别（巩固）？对症才能下药。

## 人们为什么抵制变革

抵制往往不是因为人们“落后”或“不配合”，而是有真实的原因：

- **害怕失去**：权力、地位、收入，或者多年积累的经验突然不值钱了。老班组长靠记忆排产是他的本事，系统上线后这本事没用了；
- **不确定**：不知道变化后自己会怎样；
- **不信任**：以前几次“改革”都虎头蛇尾；
- **确实有道理的反对**：新系统真的不合车间实际。

对策是把抵制者当作信息来源：听他们说，让他们参与设计；对受损的人给出新的角色，如请老班组长当系统的“排产顾问”；对不合理的地方及时修改。

下面的例题用八步法分析一家连锁超市推行数字化订货系统的失败和重来。

### 自测

1. 勒温模型的“再冻结”指什么？
2. 科特八步法中，为什么“短期胜利”很重要？
3. 一位员工明白为什么要改、也愿意改，但培训后仍不会操作新系统，按 ADKAR 卡在哪一步？

答案：1. 把新做法固定到制度、考核和习惯中，防止退回老样子。2. 它用看得见的成果证明变革有效，鼓舞支持者、减少怀疑，维持变革的势头。3. 卡在知识或能力上，需要更有针对性的培训、练习和现场辅导。""",
        "危机领导": """## 周五晚上十点的电话

（以下为虚构情境。）某在线教育平台的技术负责人周五晚上十点打来电话：安全团队发现，一个旧的数据接口可能被人利用，约 5 万名用户的手机号和姓名可能已经泄露，具体范围还在查。有高管建议：“先别声张，查清楚再说，免得引起恐慌。”

这就是**危机**：突然发生、威胁到人身安全、组织声誉或生存，又必须在信息不全、时间紧迫的情况下做决定。平时的管理靠计划和流程，危机时考验的是领导者。

## 危机的阶段

<svg viewBox="0 0 620 230" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="m32a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<g stroke="#1d2a25" stroke-width="1.5">
<rect x="10" y="20" width="135" height="70" rx="8" fill="#fbe6cf"/>
<rect x="165" y="20" width="135" height="70" rx="8" fill="#f6d6d2"/>
<rect x="320" y="20" width="135" height="70" rx="8" fill="#e1ebf8"/>
<rect x="475" y="20" width="135" height="70" rx="8" fill="#e3f1e8"/>
</g>
<g stroke="#1d2a25" stroke-width="2"><line x1="147" y1="55" x2="161" y2="55" marker-end="url(#m32a)"/><line x1="302" y1="55" x2="316" y2="55" marker-end="url(#m32a)"/><line x1="457" y1="55" x2="471" y2="55" marker-end="url(#m32a)"/></g>
<g text-anchor="middle" fill="#1d2a25">
<text x="77" y="46" font-weight="bold">1 预警期</text><text x="77" y="70">苗头、投诉、隐患</text>
<text x="232" y="46" font-weight="bold">2 爆发期</text><text x="232" y="70">事件发生、扩散</text>
<text x="387" y="46" font-weight="bold">3 处置期</text><text x="387" y="70">控制、调查、沟通</text>
<text x="542" y="46" font-weight="bold">4 恢复与学习</text><text x="542" y="70">修复、复盘、改进</text>
</g>
<rect x="10" y="120" width="600" height="96" rx="8" fill="#f4f6f5" stroke="#1d2a25"/>
<text x="310" y="144" text-anchor="middle" fill="#1d2a25" font-weight="bold">处理顺序</text>
<g text-anchor="middle">
<text x="110" y="176" fill="#d0453a" font-size="16" font-weight="bold">先保人</text><text x="110" y="200" fill="#1d2a25">人身安全、用户权益</text>
<text x="310" y="176" fill="#d08a1d" font-size="16" font-weight="bold">再止损</text><text x="310" y="200" fill="#1d2a25">阻断扩散、控制范围</text>
<text x="510" y="176" fill="#2f8f5b" font-size="16" font-weight="bold">后修复</text><text x="510" y="200" fill="#1d2a25">查原因、补偿、重建信任</text>
</g>
<g stroke="#1d2a25" stroke-width="2"><line x1="180" y1="172" x2="240" y2="172" marker-end="url(#m32a)"/><line x1="380" y1="172" x2="440" y2="172" marker-end="url(#m32a)"/></g>
</svg>

很多危机在**预警期**就有苗头：反复出现的同类投诉、被搁置的安全隐患报告。最好的危机管理，是认真对待这些信号，让危机不发生。

一旦爆发，处理顺序是：**先保人，再止损，后修复**。先保护受影响的人：顾客、员工、公众；再阻止事态扩大；最后才是查清原因、恢复业务和声誉。顺序颠倒，先想着“怎样不影响股价”“怎样不被追责”，往往会让局面更糟。

## 指挥体系

危机中最怕的是乱：几位高管各自下指令，不同部门对外说法不一。要立即建立临时的**指挥体系**：

<svg viewBox="0 0 620 200" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<rect x="220" y="10" width="180" height="50" rx="8" fill="#f6d6d2" stroke="#d0453a" stroke-width="2"/>
<text x="310" y="32" text-anchor="middle" fill="#1d2a25" font-weight="bold">总指挥（一人）</text>
<text x="310" y="50" text-anchor="middle" fill="#1d2a25">最终拍板、统一调度</text>
<g stroke="#1d2a25" stroke-width="1.5"><line x1="310" y1="60" x2="310" y2="80"/><line x1="80" y1="80" x2="540" y2="80"/><line x1="80" y1="80" x2="80" y2="96"/><line x1="233" y1="80" x2="233" y2="96"/><line x1="387" y1="80" x2="387" y2="96"/><line x1="540" y1="80" x2="540" y2="96"/></g>
<g fill="#e1ebf8" stroke="#3a7bd5" stroke-width="1.5"><rect x="15" y="96" width="130" height="74" rx="6"/><rect x="168" y="96" width="130" height="74" rx="6"/><rect x="322" y="96" width="130" height="74" rx="6"/><rect x="475" y="96" width="130" height="74" rx="6"/></g>
<g text-anchor="middle" fill="#1d2a25">
<text x="80" y="120" font-weight="bold">处置组</text><text x="80" y="142">堵漏洞、查范围</text><text x="80" y="160">保护用户</text>
<text x="233" y="120" font-weight="bold">沟通组</text><text x="233" y="142">唯一对外发言人</text><text x="233" y="160">用户、媒体、员工</text>
<text x="387" y="120" font-weight="bold">法务与合规</text><text x="387" y="142">依法报告监管</text><text x="387" y="160">保存证据</text>
<text x="540" y="120" font-weight="bold">记录与后勤</text><text x="540" y="142">时间线、决定</text><text x="540" y="160">人手、客服扩容</text>
</g>
<text x="310" y="192" text-anchor="middle" fill="#1d2a25">固定节奏碰头（如每 2 小时一次），每次更新：已知、未知、下一步</text>
</svg>

要点是：**一个人拍板**，避免多头指挥；**一个声音对外**，所有对外信息经沟通组统一发出；**写下时间线**，每个决定、每次通报都有记录。

## 危机沟通：快、真实、担责

- **快**：在信息不全时就要先发声。沉默会被理解为隐瞒，空白会被谣言填满。可以说“我们已知道什么、还不知道什么、正在做什么、下次何时更新”。
- **真实**：只说确认过的事实，不猜测、不淡化。今天说“影响很小”，明天查出很大，信任就彻底没了。
- **担责**：先关心受影响的人，真诚道歉，不推给“临时工”或“第三方”。
- **告诉人们该怎么做**：受影响的人最需要知道的，是自己现在该采取什么行动。

## 案例：1982 年强生泰诺事件

1982 年秋，美国芝加哥地区有 7 人在服用泰诺（Tylenol）强效胶囊后死亡，调查发现有人在药店货架上的胶囊里投放了氰化物。投毒不是强生公司的生产问题，而且只发生在芝加哥地区，但强生做了几件事：

- 立即提醒公众停止服用泰诺胶囊；
- 在全美召回约 3100 万瓶，损失约 1 亿美元；
- 主动配合媒体和警方，公开信息；
- 推出带多重密封的防篡改包装，后来成为行业通行做法。

泰诺的市场份额一度大幅下跌，但在一年左右基本恢复。这个案例常被用作危机领导的范例：在不确定时，把公众安全放在利润之前，反而保住了长期的信任。

## 起草一份声明

回到开头的虚构情境，一份初步声明可以包括：

1. **发生了什么**（已确认的事实）：“我们于 X 月 X 日晚发现，一个旧数据接口存在安全漏洞，部分用户的姓名和手机号可能已被他人获取。”
2. **还不知道什么**：“目前正在核查受影响的具体范围，初步估计约 5 万名用户。”
3. **已经做了什么**：“已于当晚关闭该接口，并依法向主管部门报告。”
4. **用户该怎么做**：“请警惕冒充我们客服的电话和短信，我们不会索要验证码或要求转账。”
5. **道歉和承担**：“这是我们的责任，我们向受影响的用户诚恳道歉。”
6. **联系方式和下次更新时间**：“专线电话 XXX，我们将在 24 小时内通报进展。”

下面的例题是另一个虚构情境：一家乳品公司接到消费者腹泻报告时该怎样处理。

### 自测

1. 危机处理的优先顺序是什么？
2. 为什么危机中要指定唯一的对外发言人？
3. 信息还不完整时，危机声明可以怎样写？

答案：1. 先保人，再止损，后修复。2. 避免说法不一、互相矛盾，保证对外信息准确一致，减少混乱和猜疑。3. 分开说清已知的事实、尚不清楚的部分、已采取的措施、对方该怎么做，以及下次更新的时间。""",
        "伦理与合规": """## “就这一次，没人会知道”

月底最后一天，质检主管老宋发现一批出口零件的尺寸有轻微偏差，超出客户标准，但不太影响使用。重新加工要三天，交期就赶不上了，按合同要赔违约金。生产经理说：“就这一次，偏差这么小，客户测不出来，签了放行吧。”

管理者常常碰到这类没有标准答案、又必须当场决定的事。这一课讲怎样思考伦理问题，以及组织怎样防止“就这一次”变成习惯。

## 三种伦理视角

哲学上有三种主要的思考角度，分别问不同的问题：

<svg viewBox="0 0 620 250" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<rect x="10" y="14" width="190" height="220" rx="8" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="2"/>
<rect x="215" y="14" width="190" height="220" rx="8" fill="#fbe6cf" stroke="#d08a1d" stroke-width="2"/>
<rect x="420" y="14" width="190" height="220" rx="8" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="2"/>
<g text-anchor="middle" fill="#1d2a25">
<text x="105" y="40" font-size="15" font-weight="bold">后果论</text><text x="105" y="62">哪个选择对所有</text><text x="105" y="80">相关的人结果最好？</text>
<text x="310" y="40" font-size="15" font-weight="bold">义务论</text><text x="310" y="62">有没有违背应尽的</text><text x="310" y="80">义务和规则？</text>
<text x="515" y="40" font-size="15" font-weight="bold">美德论</text><text x="515" y="62">一个正直的人</text><text x="515" y="80">会怎么做？</text>
</g>
<g fill="#1d2a25">
<text x="22" y="118">放行：省了违约金，</text><text x="22" y="138">但客户装上偏差件，</text><text x="22" y="158">一旦出问题损失</text><text x="22" y="178">更大，信任全毁</text>
<text x="227" y="118">合同和质检标准是</text><text x="227" y="138">对客户的承诺；</text><text x="227" y="158">签字放行等于</text><text x="227" y="178">作假</text>
<text x="432" y="118">如果这件事明天</text><text x="432" y="138">登上报纸，或者</text><text x="432" y="158">讲给自己的孩子听，</text><text x="432" y="178">我能坦然吗？</text>
</g>
<text x="310" y="222" text-anchor="middle" fill="#2f8f5b" font-weight="bold">三个角度都指向：不放行，主动告诉客户实情、商量交期</text>
</svg>

- **后果论**：看结果，选择对所有相关的人总体结果最好的做法。要注意把长期后果和不在场的人也算进去。
- **义务论**：看规则和义务，有些事无论结果如何都不能做，比如撒谎、违背承诺。
- **美德论**：看品格，问“一个诚实、公正的人会怎么做？”一个实用的检验：**如果这件事被公开报道，你能坦然面对吗？**

三个角度指向一致时，答案往往很清楚；指向不一致时，才是真正的两难，需要多听意见、权衡、并把理由记录下来。

## 利益冲突

**利益冲突**是指个人利益可能影响你为公司做出的判断。例如：采购经理的亲戚开了一家供应商；招聘经理面试朋友的孩子；员工在外兼职，客户是公司的竞争对手。

利益冲突本身不一定是错，**隐瞒**才是。处理原则：

- **主动申报**：一旦存在，书面告诉上级或合规部门；
- **回避**：不参与相关的决定；
- **留痕**：决定过程有记录，经得起事后检查。

## 舞弊三角

犯罪学家克雷西研究了大量侵占公款的案例，总结出**舞弊三角**：舞弊通常需要三个条件同时存在。

<svg viewBox="0 0 600 260" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<polygon points="300,40 110,220 490,220" fill="#f6d6d2" stroke="#d0453a" stroke-width="2.5"/>
<text x="300" y="150" text-anchor="middle" fill="#d0453a" font-size="16" font-weight="bold">舞弊</text>
<text x="300" y="26" text-anchor="middle" fill="#1d2a25" font-weight="bold">压力：指标完不成、欠债、怕丢工作</text>
<text x="20" y="246" fill="#1d2a25" font-weight="bold">机会：没人复核、一人包办</text>
<text x="590" y="246" text-anchor="end" fill="#1d2a25" font-weight="bold">自我合理化：“大家都这样”</text>
<text x="300" y="190" text-anchor="middle" fill="#1d2a25">三者同时存在时最容易发生</text>
</svg>

- **压力**：业绩指标完不成、个人欠债、怕被裁；
- **机会**：内部控制有漏洞，比如一个人既能下单又能付款、没人复核；
- **自我合理化**：“大家都这样”“公司亏待了我”“下个月就补回来”。

管理者最能控制的是**机会**：关键岗位职责分离、定期轮岗、审批留痕、对账抽查。也要留意**压力**：把指标定得高不可攀、只看结果不问手段，等于在逼人造假。

## 保护举报人

很多舞弊是被内部员工发现的。要让人敢说，就需要：多个举报渠道，包括匿名渠道；举报由独立于被举报人的部门调查；对举报人的身份保密；**明确禁止打击报复**，对报复者严肃处理。如果举报人因为说出真相被边缘化，下一个人就会选择沉默。

## 案例：安然事件

安然公司曾是美国最大的能源交易公司之一，被媒体评为“最具创新精神的公司”。它利用会计手法提前确认未来的利润，又通过大量由内部高管控制的“特殊目的实体”把债务挪出报表，粉饰业绩。首席财务官本人在其中获利，存在严重的利益冲突。2001 年，一位副总裁写信向董事长提出警告；同年年底，安然申请破产，大量员工的退休储蓄随公司股票化为乌有。为它审计的安达信会计师事务所也因此解体。次年，美国通过《萨班斯-奥克斯利法案》，加强了对上市公司财务报告和内部控制的要求。

用舞弊三角看：压力来自维持股价和高增长的预期；机会来自复杂的结构和失效的审计监督；合理化是“这些都是合规的会计创新”。

## 分析一个两难处境

遇到两难时，可以按这几步：

1. 弄清事实：到底发生了什么？涉及哪些规则和法律？
2. 列出受影响的人：客户、同事、公司、公众、你自己；
3. 用三种视角各看一遍；
4. 想出至少三个选择，而不是“做或不做”。老宋的选择还有：如实告知客户、请客户决定是否让步接收；部分发货；加班返工并协商延期；
5. 做出决定，并想好怎样向别人解释你的理由。

下面的例题分析了一位销售经理面对“返点”要求时该怎么办。

### 自测

1. 舞弊三角包括哪三个要素？管理者最容易控制的是哪个？
2. 采购主管发现新入围的供应商是他表哥的公司，他应该怎么做？
3. “这件事如果登上新闻，我能坦然面对吗？”属于哪种伦理视角的检验？

答案：1. 压力、机会、自我合理化；最容易控制的是机会，如职责分离、复核和审计。2. 主动书面申报，并回避与这家供应商有关的评审和决定。3. 美德论。""",
        "公司治理": """## 谁来管管理层

一家上市公司的总经理连续几年拿着丰厚的奖金，公司利润也年年增长。直到有一天，审计发现：公司的大笔资金被借给了大股东控制的另一家企业，迟迟没有归还；为了让利润好看，研发和设备维护一砍再砍。小股东们这才发现，自己的钱一直交给别人在管，却没人替他们看着。

前面几课讲的是管理者怎样做好事情。**公司治理**回答的是更上一层的问题：**谁来监督和激励管理者，确保公司为它的所有者、并在合法合规的前提下经营？**

## 股东、董事会、管理层

<svg viewBox="0 0 620 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="m34a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="200" y="12" width="220" height="56" rx="8" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="2"/>
<text x="310" y="36" text-anchor="middle" fill="#1d2a25" font-size="15" font-weight="bold">股东会</text>
<text x="310" y="56" text-anchor="middle" fill="#1d2a25">选董事、批重大事项、分红</text>
<rect x="200" y="112" width="220" height="70" rx="8" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="2"/>
<text x="310" y="136" text-anchor="middle" fill="#1d2a25" font-size="15" font-weight="bold">董事会</text>
<text x="310" y="156" text-anchor="middle" fill="#1d2a25">定战略、选聘和考核高管</text>
<text x="310" y="174" text-anchor="middle" fill="#1d2a25">监督风险和财务</text>
<rect x="200" y="226" width="220" height="56" rx="8" fill="#fbe6cf" stroke="#d08a1d" stroke-width="2"/>
<text x="310" y="250" text-anchor="middle" fill="#1d2a25" font-size="15" font-weight="bold">管理层</text>
<text x="310" y="270" text-anchor="middle" fill="#1d2a25">执行战略、日常经营</text>
<line x1="290" y1="70" x2="290" y2="108" stroke="#1d2a25" stroke-width="2" marker-end="url(#m34a)"/>
<line x1="330" y1="108" x2="330" y2="72" stroke="#2f8f5b" stroke-width="2" marker-end="url(#m34a)"/>
<line x1="290" y1="184" x2="290" y2="222" stroke="#1d2a25" stroke-width="2" marker-end="url(#m34a)"/>
<line x1="330" y1="222" x2="330" y2="186" stroke="#2f8f5b" stroke-width="2" marker-end="url(#m34a)"/>
<text x="282" y="94" text-anchor="end" fill="#1d2a25">选举</text><text x="338" y="94" fill="#2f8f5b">负责、报告</text>
<text x="282" y="208" text-anchor="end" fill="#1d2a25">聘任、授权</text><text x="338" y="208" fill="#2f8f5b">负责、报告</text>
<rect x="450" y="104" width="160" height="86" rx="8" fill="#f4f6f5" stroke="#1d2a25"/>
<text x="530" y="126" text-anchor="middle" fill="#1d2a25" font-weight="bold">董事会专门委员会</text>
<text x="530" y="148" text-anchor="middle" fill="#1d2a25">审计委员会</text><text x="530" y="166" text-anchor="middle" fill="#1d2a25">薪酬、提名委员会</text>
<line x1="422" y1="147" x2="448" y2="147" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="10" y="104" width="160" height="86" rx="8" fill="#f4f6f5" stroke="#1d2a25"/>
<text x="90" y="126" text-anchor="middle" fill="#1d2a25" font-weight="bold">外部监督</text>
<text x="90" y="148" text-anchor="middle" fill="#1d2a25">会计师事务所审计</text><text x="90" y="166" text-anchor="middle" fill="#1d2a25">监管、媒体、市场</text>
</svg>

- **股东**是公司的所有者，通过股东会选举董事、决定重大事项，如增资、合并、修改章程、分红。
- **董事会**受股东委托，决定公司的战略方向，选聘、考核和激励高管，监督财务与风险。
- **管理层**由董事会聘任，负责执行战略和日常经营。

在中国，公司传统上还设有监事会负责监督。2023 年修订的《公司法》允许公司在董事会中设立由董事组成的审计委员会，行使监事会的职权，可以不再设监事会。

## 代理问题与激励设计

股东把公司交给管理层经营，就产生了**代理问题**：管理者（代理人）的利益和股东（委托人）的利益不完全一致，而且管理者掌握的信息比股东多。常见的表现：追求规模和排场而不是回报；为了任期内的业绩牺牲长期投资；回避有风险但值得做的事。

在中国，还有一类同样重要的代理问题：**控股股东与中小股东**之间。大股东可能通过关联交易、占用资金、违规担保，把上市公司的利益转移给自己。

激励设计的思路，是让管理者的利益尽量和长期股东价值绑在一起：

- **长期激励**：股票或期权分几年逐步兑现，而不是一次给足；
- **多维考核**：利润之外，看现金流、资本回报、客户、安全、合规；
- **追回条款**：业绩事后被证明是造假或虚高的，已发的奖金要退回；
- **持股要求**：高管在任期内和离任后一段时间内要持有一定数量的公司股票。

任何单一指标的激励都可能被钻空子，所以需要激励、监督、信息披露多种机制配合。

## 独立董事与审计委员会

**独立董事**不在公司任职，与公司和大股东没有重大利害关系，能比较客观地发表意见，尤其是保护中小股东。按中国证监会的规定，上市公司董事会成员中至少三分之一应为独立董事。

**审计委员会**是董事会下最重要的专门委员会之一，监督财务报告、内部控制和外部审计，在上市公司中要求以独立董事为主，并由会计专业人士担任召集人。独立董事能否起作用，关键在于他们是否真的独立、是否拿到充分的信息、是否敢说“不”。

## 股东至上，还是兼顾利益相关者

经济学家弗里德曼在 1970 年写道：企业的社会责任就是在遵守规则的前提下增加利润。这是**股东至上**观点的代表：管理者对股东负责，其他目标交给法律和政府。

另一种观点认为，企业还应对员工、客户、供应商、社区和环境负责，这些**利益相关者**的利益长期看也关系到企业自身。2019 年，美国商业圆桌会议的一百多位大公司首席执行官联合发表声明，表示企业应为所有利益相关者服务。批评者则认为，“对所有人负责”可能变成“对谁都不负责”，让管理层更难被考核。

## ESG 及其争议

**ESG** 指环境（Environmental）、社会（Social）和治理（Governance）。投资者用它来评价企业在碳排放、员工权益、供应链、董事会结构等方面的表现，中国的上市公司也越来越多地发布 ESG 或可持续发展报告。

争议主要在于：不同评级机构对同一家公司的 ESG 评分常常差异很大；有的企业说得多做得少，被批评为“漂绿”；ESG 投资能否带来更好的回报，研究结论并不一致。务实的态度是：把与本企业长期经营密切相关的几项议题做实，如化工企业的安全和排放、平台企业的数据保护，而不是追求报告好看。

下面的例题分析了一位只看当年利润拿奖金的总经理，以及董事会该怎样改进。

### 自测

1. 选聘和考核总经理是谁的职责？
2. 大股东让上市公司以远低于市价的价格把一块地卖给自己的另一家公司，属于哪类代理问题？
3. 为什么长期激励要分几年兑现？

答案：1. 董事会。2. 控股股东与中小股东之间的代理问题，即大股东通过关联交易侵占上市公司利益。3. 让管理者关注长期价值，减少为任期内的短期业绩牺牲未来的行为。""",
        "高层领导者的工作": """## 越到高层，越不知道该忙什么

老冯从销售总监升为一家 800 人公司的总经理。头半年，他每天从早忙到晚：审合同、批报销、听各部门汇报、陪客户吃饭。可年底回头看，公司没有新的增长点，两位得力的副总相继离职，他自己也说不清这一年到底做成了什么。

第一课讲过，管理者是通过他人完成任务。到了最高层，这句话要再往上推一层：**通过管理者完成任务**。高层领导者的工作，和中层有本质的不同。

## 高层的四件核心工作

<svg viewBox="0 0 620 280" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<circle cx="310" cy="140" r="58" fill="#f4f6f5" stroke="#1d2a25" stroke-width="2"/>
<text x="310" y="136" text-anchor="middle" fill="#1d2a25" font-weight="bold">高层领导者</text>
<text x="310" y="156" text-anchor="middle" fill="#1d2a25">只有他能做的事</text>
<rect x="20" y="20" width="220" height="80" rx="8" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="2"/>
<rect x="380" y="20" width="220" height="80" rx="8" fill="#e1ebf8" stroke="#3a7bd5" stroke-width="2"/>
<rect x="20" y="180" width="220" height="80" rx="8" fill="#fbe6cf" stroke="#d08a1d" stroke-width="2"/>
<rect x="380" y="180" width="220" height="80" rx="8" fill="#f6d6d2" stroke="#d0453a" stroke-width="2"/>
<g text-anchor="middle" fill="#1d2a25">
<text x="130" y="46" font-size="15" font-weight="bold">定方向</text><text x="130" y="68">战略、取舍、</text><text x="130" y="88">讲清“为什么”</text>
<text x="490" y="46" font-size="15" font-weight="bold">配置资源</text><text x="490" y="68">钱、人、注意力</text><text x="490" y="88">投向哪里</text>
<text x="130" y="206" font-size="15" font-weight="bold">选人</text><text x="130" y="228">关键岗位用谁、</text><text x="130" y="248">换谁</text>
<text x="490" y="206" font-size="15" font-weight="bold">塑造文化</text><text x="490" y="228">奖励什么、容忍什么、</text><text x="490" y="248">以身作则</text>
</g>
<g stroke="#1d2a25" stroke-width="1.5"><line x1="240" y1="90" x2="266" y2="104"/><line x1="380" y1="90" x2="354" y2="104"/><line x1="240" y1="190" x2="266" y2="176"/><line x1="380" y1="190" x2="354" y2="176"/></g>
</svg>

- **定方向**：决定公司做什么、不做什么，并让所有人明白为什么。这是前面战略课的内容。
- **配置资源**：钱、人、时间往哪里投。一个公司真正的战略，体现在它的预算和人员安排里，而不是 PPT 里。
- **选人**：关键岗位用谁，是高层最有杠杆的决定。一位好的事业部总经理能带好几百人，一个错误的任命可能拖累整块业务好几年。
- **塑造文化**：上一阶段讲过，文化是由领导者的行为和奖惩塑造的。高层的一举一动，都被全公司放大解读。

这四件事别人替代不了。而审合同、批报销、处理具体的客户问题，大多应该交给下面的人。

## 管理管理者

带一个团队，你直接看得到每个人的工作；带一群管理者，你看到的是他们**带出来的团队**。几个转变：

- **看系统，不看个案**：一个部门反复出同类问题，要问的是这位负责人的计划、用人和流程，而不是亲自去救火；
- **给目标和边界，不给步骤**：讲清结果、预算、红线，方法让他们定；
- **培养他们带人**：评价一位经理，不只看业绩，也看他的团队留不留得住人、有没有培养出接班人；
- **不越级指挥**：可以越级了解情况，但不越级下命令，否则中层的权威就被架空了。

## 建设高管团队

很多公司的“高管团队”其实只是几位分管领导的集合：周会上轮流汇报各自的部门，互不过问，遇到跨部门的事就推到总经理那里。真正的高管团队要共同对**公司整体**负责：

- **人数少而精**：通常不超过七八人，人多了很难真正讨论；
- **讨论公司级的问题**：会议时间主要用于战略、资源取舍、关键人事，而不是逐个部门汇报；
- **敢于争论、决定后一致**：会上充分表达不同意见，散会后对外一个声音；
- **共同的目标和考核**：部分奖金和公司整体结果挂钩，避免各扫门前雪。

## 分配自己的注意力

高层最稀缺的资源是**自己的注意力**。哈佛学者波特和诺瑞亚跟踪记录了 27 位大公司首席执行官的时间，发现他们平均每周工作 60 多个小时，大部分时间在开会，而且时间很容易被他人的议程占满。值得做的是**主动设计**自己的一周，再定期检查实际时间是否用在了四件核心工作上：

<svg viewBox="0 0 620 250" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<g text-anchor="middle" fill="#1d2a25" font-weight="bold"><text x="125" y="22">周一</text><text x="225" y="22">周二</text><text x="325" y="22">周三</text><text x="425" y="22">周四</text><text x="525" y="22">周五</text></g>
<g fill="#1d2a25"><text x="10" y="64">上午</text><text x="10" y="144">下午</text></g>
<g stroke="#ffffff" stroke-width="2">
<rect x="80" y="32" width="90" height="70" fill="#e3f1e8"/><rect x="180" y="32" width="90" height="70" fill="#fbe6cf"/><rect x="280" y="32" width="90" height="70" fill="#e3f1e8"/><rect x="380" y="32" width="90" height="70" fill="#f6d6d2"/><rect x="480" y="32" width="90" height="70" fill="#e1ebf8"/>
<rect x="80" y="112" width="90" height="70" fill="#e1ebf8"/><rect x="180" y="112" width="90" height="70" fill="#eef1f0"/><rect x="280" y="112" width="90" height="70" fill="#fbe6cf"/><rect x="380" y="112" width="90" height="70" fill="#eef1f0"/><rect x="480" y="112" width="90" height="70" fill="#f4f6f5"/>
</g>
<g text-anchor="middle" fill="#1d2a25">
<text x="125" y="62">高管团队会</text><text x="125" y="82">战略议题</text>
<text x="225" y="62">一对一</text><text x="225" y="82">直接下属</text>
<text x="325" y="62">独立思考</text><text x="325" y="82">不排会议</text>
<text x="425" y="62">一线走访</text><text x="425" y="82">门店、车间</text>
<text x="525" y="62">资源与预算</text><text x="525" y="82">投资评审</text>
<text x="125" y="142">经营数据</text><text x="125" y="162">月度回顾</text>
<text x="225" y="142">重要客户</text><text x="225" y="162">与合作伙伴</text>
<text x="325" y="142">人才盘点</text><text x="325" y="162">关键岗位面试</text>
<text x="425" y="142">对外：政府、</text><text x="425" y="162">行业、媒体</text>
<text x="525" y="142">机动时间</text><text x="525" y="162">处理意外</text>
</g>
<g fill="#1d2a25">
<rect x="80" y="200" width="14" height="14" fill="#e3f1e8" stroke="#1d2a25"/><text x="100" y="212">定方向</text>
<rect x="160" y="200" width="14" height="14" fill="#e1ebf8" stroke="#1d2a25"/><text x="180" y="212">配置资源</text>
<rect x="254" y="200" width="14" height="14" fill="#fbe6cf" stroke="#1d2a25"/><text x="274" y="212">选人与带人</text>
<rect x="350" y="200" width="14" height="14" fill="#f6d6d2" stroke="#1d2a25"/><text x="370" y="212">文化与一线</text>
<rect x="450" y="200" width="14" height="14" fill="#eef1f0" stroke="#1d2a25"/><text x="470" y="212">外部关系</text>
</g>
<text x="310" y="240" text-anchor="middle" fill="#1d2a25">示意：一位总经理的一周骨架，每天另留零碎时间处理邮件和审批</text>
</svg>

留出**独立思考**的整块时间和**一线走访**的时间尤其重要：坐在办公室里听汇报，听到的往往是被层层过滤过的信息。每个季度对照日历做一次统计：四件核心工作各占多少时间？

## 与董事会共事

总经理对董事会负责。和董事会的关系，好的状态是“既不隐瞒，也不讨好”：

- **不制造意外**：坏消息第一时间告诉董事长，不要让董事会从媒体上知道；
- **把董事会当资源**：在重大战略、并购、关键人事上，主动听取董事的意见和经验；
- **会议材料提前、聚焦**：讲清需要董事会决定的事项、可选方案和风险，而不是堆砌经营细节；
- **分清职责**：董事会定方向、做监督，管理层负责执行，双方都不越位。

下面的例题分析了一位每周工作 60 小时、却三年没有新业务的总经理。

### 自测

1. 高层领导者的四件核心工作是什么？
2. 为什么总经理不宜越级直接给基层员工下命令？
3. 一位总经理每周 70% 的时间在审批具体事项，可能带来什么后果？

答案：1. 定方向、配置资源、选人、塑造文化。2. 会架空中层管理者的权威，造成多头指挥，也让中层不再承担责任。3. 方向、选人和文化等只有他能做的事被挤掉；下属习惯事事请示，组织越来越依赖他一个人。""",
        "资本配置与增长": """## 账上有钱，该怎么花

一家做包装材料的公司经营了十几年，每年能产生约 2 亿元的自由现金流。董事会上意见纷纷：销售副总想扩建产线，战略部想收购一家做环保材料的公司，财务总监主张先还掉高息贷款，几位股东则希望多分红。

钱怎么花，是高层最重要的决定之一。上一课讲过，配置资源是高层的核心工作；这一课专门讲**资本配置**：公司的钱投到哪里，才能创造最大的长期价值。

## 钱的五种去向

<svg viewBox="0 0 620 260" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="m36a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="10" y="90" width="150" height="70" rx="8" fill="#e3f1e8" stroke="#2f8f5b" stroke-width="2"/>
<text x="85" y="118" text-anchor="middle" fill="#1d2a25" font-weight="bold">经营产生的现金</text>
<text x="85" y="140" text-anchor="middle" fill="#1d2a25">（加上借款、融资）</text>
<g stroke="#1d2a25" stroke-width="1.8">
<line x1="162" y1="125" x2="296" y2="34" marker-end="url(#m36a)"/>
<line x1="162" y1="125" x2="296" y2="80" marker-end="url(#m36a)"/>
<line x1="162" y1="125" x2="296" y2="126" marker-end="url(#m36a)"/>
<line x1="162" y1="125" x2="296" y2="172" marker-end="url(#m36a)"/>
<line x1="162" y1="125" x2="296" y2="218" marker-end="url(#m36a)"/>
</g>
<g stroke="#1d2a25" stroke-width="1.2">
<rect x="300" y="16" width="310" height="36" rx="6" fill="#e1ebf8"/>
<rect x="300" y="62" width="310" height="36" rx="6" fill="#e1ebf8"/>
<rect x="300" y="108" width="310" height="36" rx="6" fill="#fbe6cf"/>
<rect x="300" y="154" width="310" height="36" rx="6" fill="#fbe6cf"/>
<rect x="300" y="200" width="310" height="36" rx="6" fill="#fbe6cf"/>
</g>
<g fill="#1d2a25">
<text x="312" y="39">1 再投资现有业务：扩产、研发、开店</text>
<text x="312" y="85">2 并购：买下别的公司或业务</text>
<text x="312" y="131">3 分红：现金还给股东</text>
<text x="312" y="177">4 回购股票：另一种还钱给股东的方式</text>
<text x="312" y="223">5 偿还债务：降低负债和利息</text>
</g>
<text x="310" y="254" text-anchor="middle" fill="#1d2a25">前两种是“投出去”，后三种是“还回去”：找不到好项目时，还给股东也是负责任的选择</text>
</svg>

哪种最好？取决于一个问题：**这笔钱投出去，回报能不能超过它的成本？**

## 投入资本回报率要高于资本成本

公司用的钱不是免费的。借款要付利息，股东的钱也有机会成本：股东本可以拿去投资别处。把债务和股权的成本加权平均，就是公司的**资本成本**，通常用百分比表示。

**投入资本回报率**（ROIC）= 税后营业利润 ÷ 投入资本。衡量一项业务每投入 1 元钱，每年赚回多少。

`经济利润 = (投入资本回报率 − 资本成本) × 投入资本`

例：资本成本 9%。扩建一条产线投入 5000 万元，预计每年税后营业利润 750 万元，回报率 15%，每年创造经济利润 (15% − 9%) × 5000 = 300 万元。收购一家公司花 2 亿元，对方每年税后营业利润 1200 万元，回报率只有 6%，每年的经济利润是 (6% − 9%) × 20000 = −600 万元。收购后利润总额是增加了，但这笔钱放在别处本可以赚得更多，**利润增长不等于创造价值**。

## 并购为什么常常不达预期

多项研究发现，相当比例的并购没有为收购方的股东创造价值。常见原因：

- **出价过高**：竞购时热情高涨，为“协同效应”付了太多溢价；
- **协同效应高估**：计划中的节省成本、交叉销售迟迟实现不了；
- **整合失败**：两套系统、两种文化、两批管理者，关键人才流失，客户被对手挖走；
- **为规模而买**：管理层追求“做大”，而不是回报。

所以评一桩并购，要问：战略上为什么必须买，而不是自己做？价格是否给自己留了安全边际？整合计划是否具体到前 100 天谁负责什么？关键人员留得住吗？

## 波士顿矩阵

多业务公司还要决定资金在各业务之间怎样分配。波士顿咨询公司在 1970 年前后提出的**波士顿矩阵**，按市场增长率和相对市场份额把业务分成四类：

<svg viewBox="0 0 620 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="m36b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="100" y="20" width="240" height="110" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="340" y="20" width="240" height="110" fill="#fbe6cf" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="100" y="130" width="240" height="110" fill="#e1ebf8" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="340" y="130" width="240" height="110" fill="#eef1f0" stroke="#1d2a25" stroke-width="1.5"/>
<g text-anchor="middle" fill="#1d2a25">
<text x="220" y="56" font-size="15" font-weight="bold">明星</text><text x="220" y="80">增长快、份额高</text><text x="220" y="100">继续投入，保住领先</text>
<text x="460" y="56" font-size="15" font-weight="bold">问号</text><text x="460" y="80">增长快、份额低</text><text x="460" y="100">选几个重注，其余放弃</text>
<text x="220" y="166" font-size="15" font-weight="bold">现金牛</text><text x="220" y="190">增长慢、份额高</text><text x="220" y="210">少投入，多产出现金</text>
<text x="460" y="166" font-size="15" font-weight="bold">瘦狗</text><text x="460" y="190">增长慢、份额低</text><text x="460" y="210">收缩、出售或关闭</text>
</g>
<text x="340" y="262" text-anchor="middle" fill="#1d2a25">相对市场份额（左高右低）</text>
<text x="60" y="130" text-anchor="middle" fill="#1d2a25" transform="rotate(-90 60 130)">市场增长率（上高下低）</text>
<path d="M130,152 L130,112" fill="none" stroke="#2f8f5b" stroke-width="2" stroke-dasharray="5 3" marker-end="url(#m36b)"/>
<path d="M300,152 C330,130 350,118 380,110" fill="none" stroke="#2f8f5b" stroke-width="2" stroke-dasharray="5 3" marker-end="url(#m36b)"/>
<text x="340" y="288" text-anchor="middle" fill="#2f8f5b">虚线：现金牛产生的现金，投向明星和有希望的问号</text>
</svg>

矩阵的价值在于提醒：不同业务的角色不同，不能“一碗水端平”地分钱。它的局限是太简化：市场份额高不一定赚钱，“瘦狗”也可能是稳定盈利的利基业务。用的时候还要结合每项业务的投入资本回报率。

## 评一桩并购

找一桩你感兴趣的公开并购案，查一查：收购价是多少？对方每年的利润是多少？算一算收购方的回报率，与资本成本相比如何？收购方当时承诺了哪些协同效应，几年后实现了吗？下面的例题比较了扩建产线和收购同行两个方案。

### 自测

1. 资金的五种去向是什么？
2. 资本成本 10%，一项投资回报率 8%，它让公司利润增加了，为什么仍不该做？
3. 一项业务所在市场增长很慢，但它是行业老大，属于波士顿矩阵中的哪一类？

答案：1. 再投资现有业务、并购、分红、回购股票、偿还债务。2. 回报率低于资本成本，这笔钱放在别处能赚得更多，它在毁灭价值。3. 现金牛。""",
        "规模化与创新": """## 长大的烦恼，和变老的烦恼

一家公司在 30 人时，老板认识每一个人，什么事一句话就定了；到 300 人时，老板管不过来，大家抱怨“什么都要等老板拍板”；好不容易放权给各事业部，又冒出各自为政、重复建设；总部收紧，加上审批和流程，一线又抱怨“盖章比干活还多”。

与此同时，主业越做越成熟，增长越来越慢。公司既要管好一个越来越大的组织，又要在主业变老之前找到新的增长。这一课讲这两个难题。

## 格雷纳模型：每个阶段都有自己的危机

哈佛学者格雷纳（Larry Greiner）在 1972 年提出：组织的成长是一段段**平稳发展**和一次次**危机**交替的过程。每个阶段的成功做法，长到一定规模就会引发下一次危机：

<svg viewBox="0 0 620 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="m37a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<line x1="50" y1="275" x2="606" y2="275" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#m37a)"/>
<line x1="50" y1="275" x2="50" y2="14" stroke="#1d2a25" stroke-width="1.5" marker-end="url(#m37a)"/>
<text x="600" y="293" text-anchor="end" fill="#1d2a25">组织年龄</text>
<text x="30" y="150" text-anchor="middle" fill="#1d2a25" transform="rotate(-90 30 150)">组织规模</text>
<g stroke="#2f8f5b" stroke-width="3">
<line x1="60" y1="240" x2="170" y2="240"/><line x1="170" y1="195" x2="280" y2="195"/><line x1="280" y1="150" x2="390" y2="150"/><line x1="390" y1="105" x2="500" y2="105"/><line x1="500" y1="60" x2="600" y2="60"/>
</g>
<g stroke="#d0453a" stroke-width="3"><polyline points="170,240 164,228 176,218 164,208 170,195" fill="none"/><polyline points="280,195 274,183 286,173 274,163 280,150" fill="none"/><polyline points="390,150 384,138 396,128 384,118 390,105" fill="none"/><polyline points="500,105 494,93 506,83 494,73 500,60" fill="none"/></g>
<g text-anchor="middle" fill="#1d2a25">
<text x="112" y="214" font-weight="bold">1 创造力</text><text x="112" y="230" font-size="12">创业者亲力亲为</text>
<text x="222" y="169" font-weight="bold">2 指令</text><text x="222" y="185" font-size="12">集中、规范管理</text>
<text x="332" y="124" font-weight="bold">3 授权</text><text x="332" y="140" font-size="12">分权、事业部</text>
<text x="442" y="79" font-weight="bold">4 协调</text><text x="442" y="95" font-size="12">总部制度和流程</text>
<text x="550" y="34" font-weight="bold">5 协作</text><text x="550" y="50" font-size="12">跨部门团队</text>
</g>
<g text-anchor="end" fill="#d0453a">
<text x="166" y="258">领导危机</text><text x="276" y="213">自主危机</text><text x="386" y="168">控制危机</text><text x="496" y="123">官僚危机</text>
</g>
</svg>

1. **创造力阶段**：创业者靠产品和激情，非正式沟通。人多了，创始人管不过来，出现**领导危机**，需要专业的管理。
2. **指令阶段**：集中指挥，建立职能部门和规章。一线越来越想自己做主，出现**自主危机**。
3. **授权阶段**：分权给事业部和地区经理，反应变快。各自为政，总部失去掌控，出现**控制危机**。
4. **协调阶段**：总部用规划、预算、流程把各部分协调起来。流程越来越多，出现**官僚危机**。
5. **协作阶段**：靠跨部门团队、矩阵和共同的文化来协同，减少繁文缛节。

它的启示是：今天的危机往往是昨天成功做法的副作用。识别自己处在哪个阶段，就能预见下一次危机，提前调整结构和管理方式，而不是怪罪员工。

## 双元组织：既要守住主业，又要探索新路

主业需要的是**利用**：提高效率、控制成本、精益求精、少出错；新业务需要的是**探索**：试验、快速失败、容忍不确定。两者的考核、流程、节奏甚至文化都是冲突的。把新业务放在主业部门里，它常常被主业的标准和预算挤死：“这点收入不够塞牙缝”。

奥赖利和塔什曼提出**双元组织**：

- 新业务设为**独立的单元**，有自己的团队、流程和考核标准，不用主业的利润率衡量它；
- 由**最高层直接负责**，保护它不被主业的利益冲突吞掉；
- 同时让它**共享**主业有价值的资源，如客户、品牌、渠道、技术；
- 分阶段投入：达到预定的里程碑，再追加资源。

## 第二曲线

管理思想家汉迪（Charles Handy）用“S 曲线”描述一项业务的生命：起步慢、快速增长、成熟、衰退。关键在于：**第二曲线必须在第一曲线到顶之前开始**。那时主业还在赚钱，有资源支持新业务；等主业明显下滑才动手，往往钱和时间都不够了。

<svg viewBox="0 0 600 260" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<line x1="50" y1="230" x2="590" y2="230" stroke="#1d2a25" stroke-width="1.5"/>
<line x1="50" y1="230" x2="50" y2="14" stroke="#1d2a25" stroke-width="1.5"/>
<text x="585" y="250" text-anchor="end" fill="#1d2a25">时间</text>
<text x="30" y="122" text-anchor="middle" fill="#1d2a25" transform="rotate(-90 30 122)">业绩</text>
<path d="M60,215 C150,212 190,90 290,70 C350,60 420,90 520,160" fill="none" stroke="#3a7bd5" stroke-width="3"/>
<path d="M230,222 C320,220 370,120 450,70 C490,46 540,34 590,28" fill="none" stroke="#2f8f5b" stroke-width="3"/>
<text x="140" y="120" text-anchor="middle" fill="#3a7bd5" font-weight="bold">第一曲线：主业</text>
<text x="520" y="22" text-anchor="end" fill="#2f8f5b" font-weight="bold">第二曲线：新业务</text>
<line x1="230" y1="222" x2="230" y2="100" stroke="#1d2a25" stroke-dasharray="4 3"/>
<text x="238" y="150" fill="#1d2a25">在主业到顶前起步</text>
<text x="520" y="186" text-anchor="end" fill="#d0453a">主业下滑才动手，往往来不及</text>
</svg>

一个常被引用的对比是两家胶片巨头。数码相机兴起后，胶卷需求急剧萎缩。柯达在 2012 年申请破产保护；富士胶片则把多年积累的化学、涂层和材料技术，转用到医疗影像、药品、化妆品和高性能材料上，找到了新的增长。两家公司面对的是同一场技术变化，差别在于是否及早、坚决地走上第二曲线。

## 平台、生态与内部创业

找第二曲线有几种常见方式：

- **平台与生态**：不只自己卖产品，而是搭一个连接多方的平台，让开发者、商家、服务商在上面一起创造价值，如应用商店、电商平台、开放的硬件生态。平台的价值来自网络效应，但需要先解决“先有鸡还是先有蛋”的冷启动问题，还要平衡各方利益。
- **内部创业**：让员工以小团队方式提出并孵化新业务，公司提供资金、资源和一定的股权激励。腾讯的微信最初就是公司内部一个小团队做出来的，当时腾讯已经有了 QQ。内部创业的难点是：允许新业务和老业务竞争，甚至“革自己的命”。
- **并购和投资**：买入或投资有新能力的公司，上一课讲过它的风险。

## 分析一家公司怎样找到第二曲线

选一家你熟悉的公司，回答：它的第一曲线是什么，现在处在 S 曲线的哪一段？它试过哪些新业务，成功或失败的原因是什么？新业务是怎样组织的：放在主业里，还是独立单元？谁在保护它、用什么标准衡量它？下面的例题讨论了一家胶卷冲印企业怎样组织线上照片书业务。

### 自测

1. 按格雷纳模型，授权阶段之后容易出现什么危机？
2. 为什么新业务不宜用主业的利润率来考核？
3. 第二曲线为什么要在第一曲线到顶之前开始？

答案：1. 控制危机，各单元各自为政，总部失去掌控。2. 新业务处在探索期，规模小、不确定性高，用成熟业务的标准衡量，它会在长大之前就被砍掉。3. 那时主业还能提供资金和资源，等主业下滑再开始，资源和时间往往都不够了。""",
        "继任与人才梯队": """## 最能干的人，不一定是接班人

一家制造企业的生产总监要退休了。老板几乎没犹豫，就提拔了业绩最好的车间主任老魏。可老魏上任后很吃力：他习惯了亲自盯生产线，不会和财务、销售打交道，也没精力带下面的车间主任。一年后，两个车间的产量都掉了。

前面讲过招聘、培养和绩效。这一课把它们串起来：组织怎样**提前**准备好下一批领导者。

## 领导力管道：每升一级都要换一种工作方式

查兰、德罗特和诺埃尔在《领导梯队》一书中提出**领导力管道**模型：从管理自己到领导整个企业，要经过几次关键的转变。每次转变，都要改变三样东西：**技能**、**时间分配**和**工作理念**（认为什么工作是重要的）。

<svg viewBox="0 0 620 290" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<g stroke="#1d2a25" stroke-width="1.2">
<rect x="10" y="240" width="150" height="34" fill="#eef1f0"/>
<rect x="85" y="204" width="150" height="34" fill="#e1ebf8"/>
<rect x="160" y="168" width="150" height="34" fill="#e1ebf8"/>
<rect x="235" y="132" width="150" height="34" fill="#fbe6cf"/>
<rect x="310" y="96" width="150" height="34" fill="#fbe6cf"/>
<rect x="385" y="60" width="150" height="34" fill="#e3f1e8"/>
<rect x="460" y="24" width="150" height="34" fill="#e3f1e8"/>
</g>
<g text-anchor="middle" fill="#1d2a25">
<text x="85" y="262">管理自己</text>
<text x="160" y="226">管理他人</text>
<text x="235" y="190">管理管理者</text>
<text x="310" y="154">管理一个职能</text>
<text x="385" y="118">事业部总经理</text>
<text x="460" y="82">集团高管</text>
<text x="535" y="46">企业首席执行官</text>
</g>
<g fill="#1d2a25">
<text x="10" y="40" font-weight="bold">每一次转变：</text>
<text x="10" y="62">技能：从做事到带人，</text>
<text x="10" y="80">再到定方向、配资源</text>
<text x="10" y="104">时间：留给团队和</text>
<text x="10" y="122">跨部门的越来越多</text>
<text x="10" y="146">理念：从“我做成”</text>
<text x="10" y="164">到“别人做成”</text>
</g>
</svg>

老魏的问题是：从“管理他人”（车间主任）跳到“管理一个职能”（生产总监），中间还跳过了“管理管理者”这一级要学的东西。他的技能和理念还停留在原来的位置。所以选拔时不能只看现在做得好不好，还要看**能不能完成下一次转变**。

## 九宫格人才盘点

**九宫格**是最常用的人才盘点工具，用两个维度给人员定位：横轴是**绩效**（现在做得怎样），纵轴是**潜力**（能否胜任更高、更复杂的岗位）。

<svg viewBox="0 0 620 320" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<g stroke="#1d2a25" stroke-width="1.2">
<rect x="100" y="16" width="160" height="80" fill="#fbe6cf"/><rect x="260" y="16" width="160" height="80" fill="#e3f1e8"/><rect x="420" y="16" width="160" height="80" fill="#c9e6d4"/>
<rect x="100" y="96" width="160" height="80" fill="#f6d6d2"/><rect x="260" y="96" width="160" height="80" fill="#eef1f0"/><rect x="420" y="96" width="160" height="80" fill="#e3f1e8"/>
<rect x="100" y="176" width="160" height="80" fill="#f6d6d2"/><rect x="260" y="176" width="160" height="80" fill="#eef1f0"/><rect x="420" y="176" width="160" height="80" fill="#e1ebf8"/>
</g>
<g text-anchor="middle" fill="#1d2a25">
<text x="180" y="50" font-weight="bold">潜力待发挥</text><text x="180" y="72">找原因、换岗位</text>
<text x="340" y="50" font-weight="bold">成长之星</text><text x="340" y="72">加挑战、重点培养</text>
<text x="500" y="50" font-weight="bold">明星</text><text x="500" y="72">继任首选、加速发展</text>
<text x="180" y="130" font-weight="bold">需观察</text><text x="180" y="152">明确期望、辅导</text>
<text x="340" y="130" font-weight="bold">中坚力量</text><text x="340" y="152">保持投入、稳定发展</text>
<text x="500" y="130" font-weight="bold">高绩效骨干</text><text x="500" y="152">扩大职责、留住</text>
<text x="180" y="210" font-weight="bold">需改进</text><text x="180" y="232">改进计划或调整</text>
<text x="340" y="210" font-weight="bold">稳定贡献者</text><text x="340" y="232">认可、保持</text>
<text x="500" y="210" font-weight="bold">专家</text><text x="500" y="232">走专业路线、留住</text>
</g>
<g text-anchor="middle" fill="#1d2a25"><text x="180" y="276">低</text><text x="340" y="276">中</text><text x="500" y="276">高</text><text x="76" y="60">高</text><text x="76" y="140">中</text><text x="76" y="220">低</text></g>
<text x="340" y="300" text-anchor="middle" fill="#1d2a25" font-weight="bold">绩效（现在做得怎样）</text>
<text x="40" y="136" text-anchor="middle" fill="#1d2a25" font-weight="bold" transform="rotate(-90 40 136)">潜力（能否胜任更高岗位）</text>
</svg>

判断潜力比判断绩效难，常看几个信号：学得快不快、能否在陌生和模糊的情况下做事、能否带动他人、是否**愿意**承担更大的职责。最后一条常被忽略：业绩最好、潜力也高的人，如果自己只想做技术，就应当为他铺一条专业发展的路，而不是硬推上管理岗。

盘点的做法：由几位管理者一起开**校准会**，逐个讨论，每个判断都要举出具体事例，避免一个人说了算；会后为每人定下发展行动，并保密。

## 继任计划

**继任计划**是为关键岗位提前准备接班人。步骤：

1. 找出关键岗位：一旦空缺，会严重影响经营的岗位，不只是高管，也包括关键技术和客户岗位；
2. 写清这些岗位未来需要的能力；
3. 每个岗位找出两到三名候选人，分为“现在就能接”“一两年后能接”“三到五年后能接”；
4. 为候选人安排针对性的发展：轮岗、挑战性项目、导师、教练；
5. 每年至少更新一次。

**高管教练**是常用的发展手段：由外部教练与高管进行一系列一对一的谈话，帮他看清盲区、改变具体行为。多项汇总研究显示，教练对目标达成和工作表现有正面作用，但效果取决于教练的水平和被教练者自己是否真想改变。

## 多元与包容：证据怎么说

很多公司把多元化当作人才梯队的目标之一。研究给出的图景比口号复杂：一些研究发现，背景多样的团队在复杂问题上讨论更充分、更少忽略信息；但如果缺乏**包容**，即不同背景的人不敢发言、不被倾听，多元反而可能带来更多冲突。咨询公司报告中“高管多元的公司更赚钱”的数据，多是相关关系，不能证明因果。务实的做法是：扩大候选人来源、用结构化的标准评人，减少“只提拔像自己的人”的偏见，同时营造敢说话的环境。

## 创始人交接的难题

民营企业的创始人交班，常见几个难题：创始人放不下，交了权又频频回来过问，接班人被架空；元老们只认创始人，不服新人；接班人缺少威信，前几个决定就被质疑；股权、董事会和管理层的权责不清。缓解的办法是：提早多年规划，给接班人在一个业务单元独立证明自己的机会；交接期写清双方的权责边界；创始人转向董事会或特定领域，并公开支持接班人的决定；借助董事会和外部顾问推进。

## 为团队做一次人才盘点

把团队成员放进九宫格，每人写一两个事实依据；标出你的岗位和团队关键岗位的继任候选人；为每人写一项下季度的发展行动。下面的例题用九宫格为一位部门经理安排了接班人选。

### 自测

1. 为什么不能简单地把业绩最好的人提拔为接班人？
2. 绩效高、潜力低的员工在九宫格中通常怎样安排？
3. 继任计划为什么要为一个岗位准备多名候选人？

答案：1. 绩效说明现在做得好，能否胜任下一级还取决于潜力和意愿，而高一级岗位所需的技能、时间分配和工作理念都不同。2. 视为专家或高绩效骨干，认可并留住，可走专业路线，不必硬推上管理岗。3. 候选人可能离职、发展不如预期，或在不同时间才能胜任，多名候选人才能保证随时有人可接。""",
        "前沿与开放问题": """## 管理的知识，有多少是真的

管理书籍和课程里有大量“法则”和“模型”，很多讲得头头是道。可是，它们有多少经过了认真的检验？这门课最后一课，看几个正在变化、尚无定论的问题，并学一种态度：**用证据检验管理主张**。

## 远程与混合办公：研究怎么说

疫情之后，远程和混合办公成了长期话题。几项被广泛引用的研究：

- 斯坦福经济学家布鲁姆等人 2010 年代在携程的呼叫中心做了随机对照实验：在家办公的员工业绩提高了约 13%，离职率大约减半。不过这是呼叫中心，工作容易独立完成和计量。
- 同一团队后来又在携程做了更大规模的实验，对象是工程师、市场和财务人员，每周在家两天：两年里绩效评价和晋升与全天到岗的员工没有明显差别，离职率下降约三分之一。
- 也有研究发现，完全远程时，新人得到的指导和反馈更少，协作和创新可能受影响。

所以，“远程一定降低效率”和“远程一定提高效率”都不对。结果取决于**工作性质**（独立的还是高度协作的）、**员工阶段**（新人还是老手）、**远程程度**（完全远程还是混合）以及**管理方式**（是否按结果管理、是否有固定的协作时间）。

## 人工智能怎样改变管理工作

生成式人工智能正在进入日常工作。一项针对五千多名客服人员的研究发现，使用 AI 助手后平均每小时解决的问题多了约 14%，新手和能力较弱的员工提升最大，资深员工提升很小。另一项针对咨询顾问的实验发现：在 AI 擅长的任务上，用 AI 的顾问做得又快又好；在超出 AI 能力边界的任务上，用 AI 的顾问反而更容易得出错误结论。

对管理者，这意味着几件事：

<svg viewBox="0 0 620 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="m39a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<rect x="100" y="16" width="240" height="110" fill="#e1ebf8" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="340" y="16" width="240" height="110" fill="#f6d6d2" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="100" y="126" width="240" height="110" fill="#e3f1e8" stroke="#1d2a25" stroke-width="1.5"/>
<rect x="340" y="126" width="240" height="110" fill="#fbe6cf" stroke="#1d2a25" stroke-width="1.5"/>
<g text-anchor="middle" fill="#1d2a25">
<text x="220" y="50" font-weight="bold">AI 出数据，人来沟通</text><text x="220" y="74">绩效数据汇总、员工问答</text><text x="220" y="96">反馈谈话仍由人来做</text>
<text x="460" y="50" font-weight="bold">主要靠人</text><text x="460" y="74">激励、冲突、文化、</text><text x="460" y="96">伦理判断、危机决策</text>
<text x="220" y="160" font-weight="bold">AI 可以多做</text><text x="220" y="184">报表、排班、会议纪要、</text><text x="220" y="206">简历初筛（要防偏见）</text>
<text x="460" y="160" font-weight="bold">AI 辅助，人把关</text><text x="460" y="184">市场分析、方案初稿、</text><text x="460" y="206">要核实事实和逻辑</text>
</g>
<line x1="100" y1="236" x2="596" y2="236" stroke="#1d2a25" stroke-width="2" marker-end="url(#m39a)"/>
<line x1="100" y1="236" x2="100" y2="10" stroke="#1d2a25" stroke-width="2" marker-end="url(#m39a)"/>
<text x="340" y="258" text-anchor="middle" fill="#1d2a25">任务越需要判断、越没有固定规则 →</text>
<text x="60" y="126" text-anchor="middle" fill="#1d2a25" transform="rotate(-90 60 126)">越需要人际信任 →</text>
<text x="340" y="286" text-anchor="middle" fill="#1d2a25">一个思考框架，不是研究结论：边界会随技术进步移动</text>
</svg>

- **重新设计工作**，而不只是“给每人发一个账号”：哪些任务交给 AI，哪些由人把关；
- **新人的培养方式要变**：过去新人靠做基础工作学本事，基础工作被 AI 做了，就要设计新的练习和带教；
- **判断力更值钱**：知道 AI 什么时候可信、什么时候不可信，本身成了一项关键能力；
- **组织可能更扁平**：信息汇总和传递的工作减少，中间层级的作用在变化。但这些变化有多大、多快，现在还没有定论。

## 循证管理：哪些流行说法证据薄弱

**循证管理**借鉴循证医学的思路，主张管理决定要综合四类证据：

<svg viewBox="0 0 620 230" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">
<defs><marker id="m39b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d2a25"/></marker></defs>
<g stroke-width="2">
<rect x="10" y="14" width="190" height="56" rx="8" fill="#e1ebf8" stroke="#3a7bd5"/>
<rect x="10" y="150" width="190" height="56" rx="8" fill="#fbe6cf" stroke="#d08a1d"/>
<rect x="420" y="14" width="190" height="56" rx="8" fill="#e3f1e8" stroke="#2f8f5b"/>
<rect x="420" y="150" width="190" height="56" rx="8" fill="#f6d6d2" stroke="#d0453a"/>
<rect x="240" y="84" width="140" height="52" rx="26" fill="#f4f6f5" stroke="#1d2a25"/>
</g>
<g text-anchor="middle" fill="#1d2a25">
<text x="105" y="38" font-weight="bold">科学研究</text><text x="105" y="58">多项研究的汇总结论</text>
<text x="105" y="174" font-weight="bold">本组织的数据</text><text x="105" y="194">自己的记录和试点</text>
<text x="515" y="38" font-weight="bold">专业经验</text><text x="515" y="58">有经验者的判断</text>
<text x="515" y="174" font-weight="bold">利益相关者</text><text x="515" y="194">员工、客户的关切</text>
<text x="310" y="115" font-weight="bold">管理决定</text>
</g>
<g stroke="#1d2a25" stroke-width="1.8"><line x1="202" y1="56" x2="248" y2="88" marker-end="url(#m39b)"/><line x1="202" y1="164" x2="248" y2="132" marker-end="url(#m39b)"/><line x1="418" y1="56" x2="372" y2="88" marker-end="url(#m39b)"/><line x1="418" y1="164" x2="372" y2="132" marker-end="url(#m39b)"/></g>
<text x="310" y="226" text-anchor="middle" fill="#1d2a25">每类证据都要问：可靠吗？适用于我们的情况吗？</text>
</svg>

用这个标准看，一些流行的说法证据比听上去薄弱：

- **用性格类型测试（如 MBTI）选人**：同一个人隔一段时间重测，类型常常变；也没有证据表明它能预测工作表现。前面讲过，结构化面试和工作样本更可靠。
- **“沟通中 55% 靠肢体语言、38% 靠语调、只有 7% 靠内容”**：这来自对少量单个词语表达好恶的实验，原研究者本人也说不能推广到一般的沟通。
- **代际标签**：“九〇后、〇〇后都怎样怎样”。同一代人内部的差异，通常远大于代际之间的平均差异。
- 本课前面也提醒过：马斯洛的需要层次并非严格的阶梯，70-20-10 的比例只是经验说法。

这不是说这些想法毫无用处，而是要知道它们的证据有多强，别把一个启发当成定律。听到一个管理主张时，可以问：证据来自哪里？是相关还是因果？样本是谁？有没有反面的研究？在我们这里试过吗？

## 写下你自己的领导原则

学完这门课，最后一项练习是写下你自己的**领导原则**：五到七条，每条一句话，并写上“这意味着我会做什么、不做什么”。例如：

- **坏消息要早听到**：我会在每次一对一时问“有什么让你担心的？”，听到坏消息先说谢谢；
- **结果靠团队**：我每周用于辅导下属的时间不少于四小时，不替他们做本该他们做的事；
- **说到做到**：答应团队的事写进待办，做不到提前说明原因。

写好后给一位信任的同事看，半年后对照自己的日历和行为检查一遍：哪些做到了，哪些只是写在纸上。原则也可以修改，因为你自己也在成长。

下面的例题用循证管理的思路，评价了两位高管对远程办公的争论。

### 自测

1. 携程的呼叫中心实验发现了什么？能否直接推出“所有岗位都应完全远程”？
2. 循证管理要综合哪四类证据？
3. 为什么不宜用性格类型测试作为招聘依据？

答案：1. 在家办公的员工业绩提高约 13%，离职率约减半；不能直接推广，因为呼叫中心工作独立、易计量，其他岗位和完全远程的效果可能不同。2. 科学研究、本组织的数据、专业经验、利益相关者的关切。3. 测试结果重测时不稳定，也缺乏能预测工作表现的证据。""",
    },
}
