"""Study planning that needs no model: what to learn first and why, and a day-by-day
timetable that joins each lesson to the experiments, worked examples and making projects
that go with it."""

from __future__ import annotations

import re

from . import courses, laws, lesson_examples

# What each course rests on: (course, how many of its stages are needed; None = all of it).
PREREQ: dict[str, list[tuple[str, int | None]]] = {
    "科学基础": [], "思维与表达": [], "外语": [], "心理与人际": [], "身体与健康": [], "理财与法律常识": [], "历史与文明": [], "艺术与审美": [],
    "数学": [("科学基础", 2)],
    "物理": [("数学", 3)],
    "化学": [("科学基础", 3), ("数学", 2)],
    "算法与编程": [("数学", 2)],
    "工程与创造": [("物理", 2)],
    "电子技术": [("物理", 4)],
    "计算机原理": [("算法与编程", 2)],
    "电脑硬件": [("计算机原理", 4), ("电子技术", 3)],
    "人工智能": [("数学", 7), ("算法与编程", 3)],
    "机器人": [("物理", 2), ("电子技术", 2), ("算法与编程", 2), ("工程与创造", 2)],
    "汽车工程": [("物理", 4), ("化学", 3), ("电子技术", 2)],
    "智能手机原理": [("电子技术", 3), ("计算机原理", 2)],
    "外骨骼与可穿戴机器人": [("机器人", 3), ("身体与健康", 1)],
    "哲学与逻辑": [("思维与表达", 1)],
    "写作与文学": [("思维与表达", 2)],
    "演讲与谈判": [("思维与表达", 2), ("心理与人际", 2)],
    "经济学": [("数学", 3)],
    "法律基础": [("理财与法律常识", None)],
    "生物与医学基础": [("化学", 3), ("身体与健康", 1)],
    "地理与环境": [("科学基础", 2)],
    "领导与管理": [("心理与人际", None), ("经济学", 3)],
}

# One recommended order for everything; every course comes after what it rests on.
MASTER = ["科学基础", "思维与表达", "数学", "算法与编程", "物理", "身体与健康", "化学", "心理与人际", "工程与创造", "电子技术", "计算机原理",
          "写作与文学", "人工智能", "电脑硬件", "机器人", "汽车工程", "智能手机原理", "外骨骼与可穿戴机器人", "理财与法律常识", "经济学",
          "演讲与谈判", "哲学与逻辑", "历史与文明", "生物与医学基础", "地理与环境", "法律基础", "艺术与审美", "领导与管理", "外语"]

WHY = {
    "科学基础": "一切的起点：怎样提问、怎样用数字和图表说话。没有它，后面的公式只是符号。",
    "思维与表达": "把事情想清楚、说明白，是学任何东西和向别人请教的前提，所以和科学基础同时开始。",
    "数学": "物理、编程、人工智能、经济学的共同语言。学到函数就能开始物理，学到线性代数才能学人工智能。",
    "算法与编程": "让计算机替你算和试。之后的人工智能、机器人、计算机原理都要亲手写程序。",
    "物理": "力、能量、电、光是所有机器的道理。工程、电子、汽车、机器人都从这里出发。",
    "身体与健康": "每天学四小时要靠身体撑着；它也是外骨骼和医学课的基础。内容不依赖别的课，早点学。",
    "化学": "电池、材料、芯片制造、药物都是化学。需要一点原子的知识和比例计算。",
    "心理与人际": "了解自己的注意力和情绪，学习才能长期坚持；也是演讲、管理的基础。",
    "工程与创造": "把物理变成能做出来的东西：测量、画图、材料、加工。从这门课起每个阶段都要动手做一件实物。",
    "电子技术": "从电路到晶体管到数字电路。手机、电脑、机器人、汽车的“神经”都是它。要先学完物理的电与磁。",
    "计算机原理": "从 0 和 1 一直讲到处理器、操作系统和网络。先会一点编程再学，才知道硬件在为什么服务。",
    "写作与文学": "把想法写清楚是一切专业工作的出口；读文学让你理解人。需要先有思维与表达的基础。",
    "人工智能": "需要线性代数、概率、微积分和编程全部到位，所以排在数学后段和编程之后。",
    "电脑硬件": "内存、显卡、主板、电源怎样配合。建立在计算机原理和电子技术之上。",
    "机器人": "机械、电子、控制、编程的汇合点，所以要等这几门都起步之后。",
    "汽车工程": "力学、热与化学（发动机、电池）、电子三者的综合应用。",
    "智能手机原理": "把芯片、屏幕、电池、无线通信装进一块板子，是电子技术和计算机原理的综合应用。",
    "外骨骼与可穿戴机器人": "机器人技术加上人体的运动规律，是这条线上最综合的一门。",
    "理财与法律常识": "管钱和守法是独立生活的底线，内容不依赖别的课，随时可以学。",
    "经济学": "理解价格、企业和国家怎样运转。要会读函数图像和做简单的代数。",
    "演讲与谈判": "在把话说明白的基础上，学习当众表达和与人达成协议。",
    "哲学与逻辑": "把论证的方法学到严格的程度，并认识人类最根本的那些问题。",
    "历史与文明": "知道今天的世界是怎样来的。不依赖别的课，适合和理工课穿插着学，换换脑子。",
    "生物与医学基础": "细胞、遗传、人体和药物。需要化学的基础。",
    "地理与环境": "地球怎样运转、人怎样分布、气候为什么变。只需要科学基础。",
    "法律基础": "在法律常识之上，系统地学习法律怎样思考和论证。",
    "艺术与审美": "学会看、学会听，并且自己动手画和做设计。不依赖别的课，适合穿插。",
    "领导与管理": "带人做事需要懂人（心理与人际）也需要懂钱（经济学），所以排在后面。",
    "外语": "语言靠每天一点点积累，不要等别的课学完：从第一天起每天抽出半小时，和主线并行。",
}

TRACKS = [
    ("打好地基", "不知道从哪里开始就选这个：科学方法、数学、编程、物理、表达，后面所有方向都要用。", ["科学基础", "思维与表达", "数学", "算法与编程", "物理"]),
    ("人工智能", "从零学到能看懂并动手搭建大模型应用。", ["科学基础", "数学", "算法与编程", "人工智能"]),
    ("计算机与芯片", "从晶体管、逻辑门、处理器到整机硬件，弄懂一台计算机的每一层。", ["科学基础", "数学", "物理", "算法与编程", "电子技术", "计算机原理", "电脑硬件"]),
    ("机器人与外骨骼", "机械、电子、控制、编程和人体运动，学到能设计一台机器人和助力外骨骼。", ["科学基础", "数学", "物理", "算法与编程", "工程与创造", "电子技术", "身体与健康", "机器人", "外骨骼与可穿戴机器人"]),
    ("汽车与电池", "力学、化学、电子，学到能看懂并设计一辆电动汽车的主要系统。", ["科学基础", "数学", "物理", "化学", "工程与创造", "电子技术", "汽车工程"]),
    ("手机与电子产品", "从电路到芯片到无线通信，弄懂一部手机。", ["科学基础", "数学", "物理", "算法与编程", "电子技术", "计算机原理", "智能手机原理"]),
    ("航空航天", "火箭、卫星、飞机用到的力学、热学、材料和控制；这条线没有单独的课程，靠物理、工程课加整机实验来学。", ["科学基础", "数学", "物理", "化学", "工程与创造", "电子技术"]),
    ("表达与人文", "把话说清、把文章写好，读懂历史、哲学和艺术。", ["思维与表达", "心理与人际", "写作与文学", "演讲与谈判", "哲学与逻辑", "历史与文明", "艺术与审美"]),
    ("社会与管理", "钱、法律、经济和组织怎样运转，学到能带团队、做决策。", ["科学基础", "数学", "理财与法律常识", "心理与人际", "思维与表达", "经济学", "法律基础", "地理与环境", "领导与管理"]),
    ("身体与医学", "认识自己的身体，并系统地了解生物学和现代医学。", ["科学基础", "数学", "身体与健康", "化学", "生物与医学基础"]),
    ("全部课程", "二十九门课按先后顺序全部学完：理工、人文、社会、身体各方面都到位。", list(MASTER)),
]

# Which experiments go with a lesson: keywords looked for in the lesson's title and points,
# optionally only within some courses.
LAB_LINKS: dict[str, tuple[list[str], list[str] | None]] = {
    "projectile": (["抛体", "平抛", "斜抛"], None), "pendulum": (["单摆", "简谐", "振动与波", "机械振动"], None), "orbit": (["轨道", "开普勒", "万有引力"], None),
    "collide": (["碰撞", "动量守恒"], ["物理", "科学基础", "工程与创造", "汽车工程"]), "lever": (["杠杆", "力矩"], None), "resonance": (["共振", "受迫振动"], None),
    "rocket": (["火箭", "反冲"], None), "lift": (["升力", "伯努利", "机翼"], None), "beam": (["梁", "应力", "挠度", "桁架", "承重", "力与结构", "强度"], ["工程与创造", "汽车工程", "机器人", "外骨骼与可穿戴机器人"]),
    "gas": (["理想气体", "气体"], ["物理", "化学", "科学基础"]), "engine": (["热机", "卡诺", "热力学第二", "热力学定律"], None), "planets": (["重力加速度", "万有引力", "天体"], None),
    "circuit": (["串联", "并联", "欧姆", "基尔霍夫", "短路", "电路"], ["物理", "电子技术", "工程与创造", "科学基础"]), "rc": (["电容", "时间常数", "滤波"], ["物理", "电子技术", "智能手机原理"]),
    "led": (["发光二极管", "LED", "二极管", "限流"], ["电子技术", "工程与创造", "物理"]), "mosfet": (["MOSFET", "场效应", "晶体管"], None), "sampling": (["采样", "混叠", "奈奎斯特", "模数"], ["电子技术", "智能手机原理", "计算机原理", "机器人"]),
    "lorentz": (["洛伦兹", "带电粒子", "磁场"], ["物理"]), "lens": (["透镜", "成像", "镜头"], None), "fringe": (["干涉", "双缝", "衍射"], None), "snell": (["折射", "全反射", "光纤"], None),
    "beats": (["拍频", "波的叠加", "声波", "声音", "驻波", "机械波"], ["物理", "艺术与审美", "智能手机原理"]), "decay": (["半衰期", "放射", "衰变", "原子核"], None), "photo": (["光电效应", "光子", "波粒"], None), "relativity": (["相对论", "时间膨胀"], None),
    "formula": (["函数", "图像"], ["数学", "科学基础"]), "balance": (["配平", "化学方程式", "质量守恒", "化学反应"], ["化学", "科学基础"]), "titration": (["滴定", "酸碱", "pH"], None),
    "rate": (["反应速率", "阿伦尼乌斯", "活化能", "催化"], None), "quadratic": (["二次函数", "一元二次", "二次方程"], None), "circle": (["三角函数", "单位圆", "弧度", "正弦"], ["数学", "物理"]),
    "derivative": (["导数", "微分"], ["数学", "物理", "人工智能"]), "dice": (["概率", "大数定律", "正态分布", "中心极限", "随机变量"], ["数学", "人工智能", "科学基础", "经济学", "生物与医学基础"]),
    "regression": (["回归", "最小二乘", "拟合", "相关系数"], ["数学", "人工智能", "经济学", "科学基础", "生物与医学基础"]), "logic": (["逻辑门", "布尔", "真值表", "命题逻辑"], None), "adder": (["加法器", "补码", "二进制", "溢出"], None),
    "cpu": (["指令", "汇编", "数据通路", "冯·诺依曼", "流水线"], ["计算机原理", "电脑硬件", "算法与编程", "智能手机原理"]), "sort": (["排序", "复杂度"], ["算法与编程", "计算机原理"]), "amdahl": (["多核", "并行", "阿姆达尔"], None),
    "gd": (["梯度下降", "学习率", "优化器", "损失函数", "反向传播"], None), "neuron": (["感知机", "神经元", "逻辑回归", "线性分类", "神经网络"], ["人工智能", "机器人"]),
    "softmax": (["softmax", "温度", "下一个词", "语言模型", "采样策略", "生成"], ["人工智能"]), "pid": (["PID", "反馈", "闭环"], ["机器人", "外骨骼与可穿戴机器人", "汽车工程", "工程与创造", "电子技术"]),
    "gears": (["齿轮", "减速", "传动"], ["机器人", "汽车工程", "工程与创造", "外骨骼与可穿戴机器人"]), "solar": (["太阳能", "光伏"], None), "vehicle": (["行驶阻力", "风阻", "滚动阻力", "空气阻力", "空气动力"], ["汽车工程", "物理"]),
    "pack": (["电池包", "电芯", "电池组", "动力电池", "串并联"], None), "arm": (["运动学", "机械臂"], None), "elbow": (["关节力矩", "肌肉", "生物力学", "人怎样运动"], None), "heart": (["心率", "有氧"], None),
    "drug": (["药物", "药代", "半衰期"], ["生物与医学基础", "身体与健康"]), "population": (["种群", "逻辑斯蒂", "生态系统", "人口模型", "人口"], ["生物与医学基础", "地理与环境", "数学"]),
    "money": (["复利", "利率", "通货膨胀", "储蓄"], ["理财与法律常识", "经济学", "数学"]), "sandbox": (["机械能", "能量守恒", "弹性碰撞"], ["物理", "科学基础"]), "gravity": (["万有引力", "行星运动", "天体"], None),
    "ev": (["电动汽车", "三电", "电驱", "整车"], ["汽车工程"]), "drone": (["无人机", "多旋翼", "四旋翼", "飞行器"], None), "phone": (["手机的全貌", "整机", "续航", "散热", "屏幕"], ["智能手机原理"]),
    "pc": (["装机", "整机", "电源", "散热", "瓶颈", "显卡", "主板"], ["电脑硬件"]), "launch": (["火箭", "入轨", "航天"], None), "satellite": (["卫星", "遥感"], None), "aircraft": (["飞机", "航空"], None),
    "exosuit": (["外骨骼"], ["外骨骼与可穿戴机器人"]), "humanoid": (["平衡", "双足", "步态", "人形", "行走"], ["机器人", "外骨骼与可穿戴机器人"]), "printer": (["3D 打印", "增材", "打印"], ["工程与创造", "机器人", "外骨骼与可穿戴机器人"]),
    "solarsys": (["储能", "离网", "可再生", "光伏", "能源"], ["地理与环境", "工程与创造", "物理"]), "chip": (["芯片", "制程", "良率", "光刻", "晶圆", "集成电路"], None), "charge": (["充电", "快充", "锂离子", "电池"], ["智能手机原理", "汽车工程", "化学", "电子技术"]),
    "llm": (["大模型", "量化", "上下文", "推理", "部署", "显存"], ["人工智能", "电脑硬件"]),
}

EXTRA_LABS = {("物理", "动量与碰撞"): ["rocket"], ("物理", "万有引力"): ["launch"], ("地理与环境", "能源"): ["solar", "solarsys"], ("工程与创造", "从想法到成品"): ["printer"],
              ("物理", "圆周运动"): ["orbit"], ("物理", "动能与势能"): ["sandbox"], ("物理", "温度与热量"): ["gas"], ("物理", "电荷与电场"): ["lorentz"], ("数学", "指数与对数"): ["money", "decay"],
              ("数学", "积分"): ["formula"], ("数学", "抽样与估计"): ["dice"], ("人工智能", "评估指标"): ["neuron"], ("电子技术", "直流与交流"): ["sampling"],
              ("科学基础", "科学方法"): ["pendulum"], ("科学基础", "相关与因果"): ["regression"], ("科学基础", "数量级与科学记数法"): ["planets"], ("科学基础", "速度、速率与变化率"): ["projectile", "formula"],
              ("科学基础", "比例、百分比与增长"): ["money"], ("科学基础", "读图与读数据"): ["formula", "regression"], ("科学基础", "不确定性"): ["dice"], ("科学基础", "物质与原子"): ["balance", "decay"],
              ("科学基础", "能量"): ["sandbox"], ("科学基础", "力与运动"): ["collide", "lever"], ("科学基础", "生命"): ["population"], ("科学基础", "地球与宇宙"): ["orbit", "gravity"], ("科学基础", "信息与计算"): ["adder", "logic"],
              ("算法与编程", "计算机怎样执行程序"): ["cpu"], ("算法与编程", "判断"): ["logic"], ("算法与编程", "时间与空间复杂度"): ["sort"], ("算法与编程", "并发"): ["amdahl"], ("算法与编程", "变量与数据类型"): ["adder"],
              ("工程与创造", "测量与误差"): ["dice"], ("工程与创造", "力、力矩与平衡"): ["lever"], ("工程与创造", "机构与传动"): ["gears"], ("工程与创造", "电源与电池"): ["pack"], ("工程与创造", "电机与驱动"): ["gears"],
              ("工程与创造", "完成一个作品"): ["printer", "drone"], ("物理", "广义相对论"): ["gravity", "relativity"]}

EXTRA_EXAMPLES = {("物理", "牛顿三定律"): ["牛顿第二定律"], ("物理", "重力与摩擦力"): ["滑动摩擦定律", "胡克定律"], ("物理", "位移、速度、加速度"): ["匀变速直线运动公式"],
                  ("物理", "转动"): ["角动量守恒定律", "杠杆原理"], ("物理", "机械波"): ["波速公式", "简谐振动周期"], ("物理", "磁场"): ["洛伦兹力"], ("物理", "光的粒子性"): ["光电效应方程"],
                  ("物理", "原子核"): ["放射性衰变规律"], ("物理", "热力学第二定律与熵"): ["卡诺效率"], ("物理", "干涉与衍射"): ["双缝干涉条纹间距"], ("数学", "一元二次方程"): ["一元二次方程求根公式"],
                  ("科学基础", "力与运动"): ["牛顿第二定律"], ("科学基础", "能量"): ["动能定理"], ("科学基础", "比例、百分比与增长"): ["复利与现值", "72 法则"]}

# Where a course's practice problems come from when a lesson has none of its own.
COURSE_FIELDS = {"物理": ["力学", "热学", "电磁学", "光与波", "近代物理"], "数学": ["数学"], "化学": ["化学"], "科学基础": ["力学", "数学"], "算法与编程": ["信息与计算"],
                 "计算机原理": ["信息与计算", "电子电路"], "电脑硬件": ["信息与计算", "电子电路"], "电子技术": ["电子电路", "电磁学"], "人工智能": ["机器学习与人工智能", "数学"],
                 "机器人": ["机器人与车辆", "控制与工程"], "汽车工程": ["机器人与车辆", "控制与工程"], "工程与创造": ["流体与材料", "控制与工程", "力学"], "智能手机原理": ["电子电路"],
                 "外骨骼与可穿戴机器人": ["生物力学与人体", "控制与工程"], "身体与健康": ["生物力学与人体", "生物"], "理财与法律常识": ["经济与决策"], "经济学": ["经济与决策"],
                 "生物与医学基础": ["生物"], "地理与环境": ["地球与天文"]}
STAGE_FIELDS = {"物理": ["力学", "力学", "热学", "电磁学", "光与波", "近代物理", "近代物理"]}

# Three things to make in each course: (finished by the end of which stage, what to make).
CREATE = {
    "科学基础": [(1, "设计并做一个公平的小实验（例如：哪种纸飞机飞得最远），只改变一个条件，重复五次，记录数据"), (2, "把上面实验的数据画成图，算出平均值，写一页结论，说明你有多大把握"), (4, "为自己定一份四周的学习方法实验：用间隔复习和自测，记录效果并总结")],
    "数学": [(3, "用函数给一件身边的事建模（话费套餐、打车费、存钱计划），画出图像并找出最划算的方案"), (5, "收集一组真实数据（家里一个月每天的步数或气温），算均值和标准差，画直方图，写出发现"), (8, "写一份“数学工具箱”：用微积分和线性代数各解决一个你关心的实际问题，写清每一步")],
    "物理": [(2, "用手机拍下一个抛出的球，逐帧量出位置，算出重力加速度，并和 9.8 比较误差"), (4, "用电池、导线、小灯泡搭一个你自己设计的电路（例如两地都能开关的楼道灯），画出电路图"), (7, "选一样你想造的东西，写一份三页的“物理可行性分析”：受哪些力、要多少能量、哪里最容易坏")],
    "化学": [(3, "用厨房里的东西做三个安全的小实验（紫甘蓝指示剂、小苏打与醋、盐的结晶），写出化学方程式"), (4, "测量并画出一个反应的快慢随温度的变化（泡腾片在不同水温里溶解的时间）"), (6, "写一份“一块锂电池里的化学”：正负极材料、充放电反应、为什么会老化和起火")],
    "算法与编程": [(1, "写出你的第一个有用的小程序：一个能记账并算出每周花销的命令行工具"), (4, "自己实现三种排序并计时比较，画出“数据量—时间”曲线"), (7, "做一个完整的小项目并发布：例如单词记忆程序或家庭账本，要有保存、查询和测试")],
    "工程与创造": [(2, "用纸板和胶做一座跨度 30 厘米的桥，测出它能承重多少，改进一次再测"), (4, "做一个用电池驱动的小装置（风扇、小车或自动浇花），画出结构图和电路图"), (6, "从想法到成品：选一件自己要用的东西，写需求、画图、做原型、测试、改进，写成一份完整的设计报告")],
    "电子技术": [(2, "在面包板上搭出分压、限流点灯和电容充放电三个电路，用万用表量出数值并和计算对比"), (4, "做一个音频小放大器或光控夜灯，画原理图，记录调试过程"), (6, "用单片机做一个完整的小产品（温湿度计、计时器或遥控小车），有原理图、程序和外壳")],
    "计算机原理": [(2, "只用与非门，在纸上或仿真软件里搭出一个 4 位加法器，并验证 16 组输入"), (4, "为实验室里的小计算机写三个程序：求和、求最大值、乘法，并数一数各用了多少步"), (8, "写一份“从按下回车到看到网页”的全过程说明，涵盖硬件、操作系统和网络的每一层")],
    "电脑硬件": [(3, "按给定预算配三套电脑（办公、游戏、跑模型），列出每个部件为什么这样选，并在实验室里验证"), (5, "拆开一台旧电脑或旧手机（断电后），认出每个部件，拍照标注它们的作用和连接方式"), (7, "写一份当前最高端处理器或显卡的技术解读：工艺、架构、功耗、散热各用了什么办法")],
    "人工智能": [(4, "不用任何机器学习库，自己写出线性回归和逻辑回归，在一组真实数据上训练并画出损失曲线"), (6, "从头实现一个很小的语言模型（字符级），训练它续写一种你喜欢的文本"), (8, "做一个完整的 AI 应用：检索你自己的笔记来回答问题，评估它答对了多少，并写出改进记录")],
    "机器人": [(2, "做一辆两轮小车，能走直线和按指定角度转弯，量出误差"), (4, "给小车加上传感器，让它沿线走或避开障碍，调出一组稳定的控制参数并记录调参过程"), (6, "设计并做出一台能完成一件具体任务的机器人（搬一个物体到指定位置），写出完整的设计与测试报告")],
    "汽车工程": [(2, "算出一辆你熟悉的车在 60、100、120 公里时速下需要的功率，并在实验室里验证"), (4, "用纸板或 3D 打印做一个悬架或转向机构的模型，演示它怎样工作"), (6, "写一份你自己的电动小车的设计书：电池、电机、车架、制动怎么选，为什么，并说明上路要满足的法规")],
    "智能手机原理": [(3, "量出自己手机的屏幕尺寸和分辨率，算像素密度；记录一天的耗电，估算各部分各占多少"), (5, "用手机的传感器做一个小实验（加速度计测电梯加速度，或用定位记录一段路线并分析误差）"), (7, "写一份“我的手机拆解报告”：每个主要芯片是什么、做什么，或为一部理想的手机写一份规格书并在实验室里验证")],
    "外骨骼与可穿戴机器人": [(2, "用手机慢动作拍下自己走路，量出髋、膝、踝的角度随时间的变化并画成图"), (4, "做一个带弹簧或皮筋的被动助力装置（例如帮助抬起前臂），量出它省了多少力"), (6, "写一份单关节助力外骨骼的设计书：电机、减速器、电池、传感器、控制方法和安全措施，并在实验室里验证")],
    "外语": [(2, "录一段一分钟的自我介绍，隔一周重录，对比发音和流利度"), (3, "用目标语言写十篇日记，请 AI 逐句批改，并整理出自己最常犯的五类错误"), (5, "用目标语言完成一件真实的事：读完一本简易读物、看完一部剧并写观后感，或和母语者聊二十分钟")],
    "思维与表达": [(1, "把自己最近的一个决定写成“问题—选项—证据—结论”四段，并找出其中一个可能的思维陷阱"), (2, "把一件复杂的事向一个外行讲明白，录音三分钟，回听后改一遍再录"), (3, "为一个真实的选择做一张决策表：列出选项、标准、权重和最坏情况，写下决定和复盘时间")],
    "心理与人际": [(1, "连续两周记录每天的情绪和它的起因，找出三个规律"), (2, "选一段你想改善的关系，练习一次“先复述对方的话再回应”的谈话，记下效果"), (3, "为一次即将到来的合作写一份分工与沟通约定，并在合作结束后复盘")],
    "身体与健康": [(2, "记录一周吃的每一餐，对照餐盘法找出最该改的三处，并执行两周"), (3, "为自己写一份四周的运动计划（有氧加力量），照着做并记录心率和感受"), (4, "学会并实际演练一次心肺复苏的步骤，写一份家庭急救卡贴在显眼处")],
    "理财与法律常识": [(1, "记一个月的账，做出自己的收支表，定出下个月的预算"), (2, "算一算：按不同的利率和年限，每月存一笔钱最后有多少；写下自己的应急金和长期储蓄方案"), (3, "找一份自己签过的合同或用户协议，逐条读懂，标出对自己不利的条款")],
    "历史与文明": [(2, "给自己的家族做一张三代人的年表，并把它放进同时期的大事里"), (5, "选一件历史事件，找两种不同立场的记述，写一篇一千字的比较"), (7, "写一篇三千字、带注释的小论文，回答一个你自己提出的历史问题")],
    "哲学与逻辑": [(2, "从新闻评论里找出五个论证，写出前提和结论，并判断是否有效"), (5, "就“机器会不会思考”写一篇一千字的短文：陈述两种立场，为其中一种辩护并回应最强的反驳"), (7, "写一篇三千字的哲学论文：重构一个经典论证，提出你的反驳，再设想对方怎样回应")],
    "艺术与审美": [(2, "每天画一张十分钟的速写，连续三十天，把第一张和最后一张放在一起比较"), (5, "选一首你喜欢的曲子和一幅画，各写五百字，说清它为什么打动你，用上学过的术语"), (7, "完成一组六件的个人作品（画、摄影或设计均可），并写一段创作说明")],
    "写作与文学": [(2, "把一件你懂的事写成一千字的说明文，给一个外行读，按对方的疑问改三遍"), (4, "写一篇两千字的个人叙事和一篇一千五百字的议论文，各自至少改两稿"), (7, "规划并写完一部作品的前一万字（小说、非虚构均可），附上全书大纲")],
    "演讲与谈判": [(2, "准备并录下一场五分钟的演讲，看回放，按“结构、声音、体态”各找出一处改进后重录"), (5, "找一个伙伴做一次完整的谈判模拟（例如二手物品买卖），事先写好底线和备选方案，事后对照"), (7, "完成一场二十分钟的公开演讲，并主持一次三方以上的谈判或调解模拟")],
    "经济学": [(2, "选一种你常买的商品，记录一个月的价格，用供求图解释它的变化"), (5, "读一份最新的央行或统计部门公告，用学过的模型写一页解读"), (7, "选一篇工作论文，写一页评述：它问了什么、用了什么数据和方法、结论可不可信")],
    "法律基础": [(1, "选一条民法典的条文，拆出它的构成要件和法律效果；再读一份公开的判决书，写出争议焦点"), (4, "就一个虚构的纠纷写一份法律分析：事实、适用的规则、论证、结论"), (7, "选一个尚无定论的新问题（如 AI 生成内容的权利归属），写一份正反两方的论证摘要")],
    "生物与医学基础": [(2, "画出自己家族某个性状（如耳垂、卷舌）的遗传图谱，并判断它的遗传方式"), (5, "找一则健康新闻，追到它引用的研究，判断证据等级，写出它夸大了什么"), (7, "精读一篇你感兴趣领域的论文摘要，用自己的话写出它的问题、方法、结果和局限")],
    "地理与环境": [(3, "记录一个月的本地天气，对照天气图，解释其中三次明显的变化"), (5, "调查自己家一年的用水用电，算出人均碳排放，提出三条可行的减排办法"), (7, "用公开的卫星图或地图数据，做一份你所在城市某个变化（绿地、建成区）的小研究")],
    "领导与管理": [(2, "记录自己一周的时间去向，砍掉两件不重要的事；主持一次有议程、有结论的会"), (5, "为一个真实或设想的小项目写一份计划：目标、里程碑、风险、预算，并算出它的单位经济模型"), (7, "写下你自己的五条领导原则，每条配一个你亲身经历或研究过的案例")],
}


def _text(lesson: str, points: str) -> str:
    return (lesson + "；" + points).lower()


def labs_for(course: str, lesson: str, points: str, limit: int = 3) -> list[str]:
    text = _text(lesson, points)
    hits = []
    for lab, (words, only) in LAB_LINKS.items():
        if only and course not in only:
            continue
        score = sum(w.lower() in text for w in words) * 2 + sum(w.lower() in lesson.lower() for w in words) * 3
        if score:
            hits.append((score, lab))
    found = [lab for _, lab in sorted(hits, key=lambda h: -h[0])]
    return list(dict.fromkeys(EXTRA_LABS.get((course, lesson), []) + found))[:limit]


_GENERIC = {"定律", "公式", "方程", "基础", "入门", "应用", "原理", "概念", "方法", "常见", "简单", "计算", "关系", "基本", "问题", "模型", "系统", "分析", "结构", "运动", "函数", "定理",
            "速度", "能量", "时间", "电压", "电流", "功率", "效率", "数量", "变化", "大小", "数据", "信息", "网络", "电路", "参数", "条件", "性质", "转换", "表示", "能力", "次数", "作用", "特性", "设计", "估算"}
_FILLER = ("的", "与", "和", "、", "（", "）", " ")
_EXAMPLES: dict | None = None


def _examples() -> dict:
    """Entries that have a worked example: name -> (field, search tokens)."""
    global _EXAMPLES
    if _EXAMPLES is None:
        _EXAMPLES = {}
        for row in laws.as_dicts():
            if not row.get("example"):
                continue
            core = re.sub(r"（.*?）", "", row["name"])
            tokens = [core] + [p for p in re.split(r"[与和、]", core) if len(p) >= 3]
            _EXAMPLES[row["name"]] = (row["field"], [t.lower() for t in tokens])
    return _EXAMPLES


def _common(a: str, b: str, least: int) -> int:
    """Length of the longest stretch of `a` (at least `least` characters) that also occurs in `b`."""
    for n in range(min(len(a), 8), least - 1, -1):
        for i in range(len(a) - n + 1):
            piece = a[i:i + n]
            if piece in b and piece not in _GENERIC and not any(g in piece for g in _FILLER):
                return n
    return 0


def examples_for(course: str, lesson: str, points: str, limit: int = 3, stage: int = 0) -> list[str]:
    """Worked examples that belong with a lesson: the entry's name shares a term with what the lesson covers."""
    fields = COURSE_FIELDS.get(course)
    if not fields:
        return []
    if stage and course in STAGE_FIELDS:
        fields = STAGE_FIELDS[course][stage - 1:stage] or fields
    text, title = _text(lesson, points), lesson.lower()
    hits = []
    for name, (field, tokens) in _examples().items():
        own = field in fields
        if not own and field != "数学":
            continue
        core = tokens[0]
        score = 3 * sum(len(t) for t in tokens if t in text)        # the entry is named in the lesson
        if own:
            score += 2 * _common(core, text, 4) + 3 * _common(core, title, 3)
        if score >= 6:
            hits.append((score, name))
    known = _examples()
    first = [n for n in EXTRA_EXAMPLES.get((course, lesson), []) if n in known]
    return list(dict.fromkeys(first + [n for _, n in sorted(hits, key=lambda h: -h[0])]))[:limit]


def closure(names: list[str]) -> list[str]:
    """The courses with everything they rest on added, in the recommended order."""
    want = set()

    def add(c: str) -> None:
        if c in want or c not in courses.COURSES:
            return
        want.add(c)
        for pre, _ in PREREQ.get(c, []):
            add(pre)

    for c in names:
        add(c)
    return [c for c in MASTER if c in want]


def links() -> dict:
    """For every lesson: the experiments and worked examples that go with it."""
    out = {}
    for course, stages in courses.COURSES.items():
        out[course] = {}
        for stage, (_, _, lessons) in enumerate(stages, 1):
            for lesson, points in lessons:
                item = {}
                labs = labs_for(course, lesson, points)
                ex = examples_for(course, lesson, points, 3, stage)
                if labs:
                    item["labs"] = labs
                if ex:
                    item["laws"] = ex
                if item:
                    out[course][lesson] = item
    return out


def overview() -> dict:
    return {"tracks": [{"name": n, "about": a, "courses": closure(c)} for n, a, c in TRACKS],
            "needs": {c: [{"course": p, "stages": k, "of": len(courses.COURSES[p])} for p, k in pre] for c, pre in PREREQ.items()},
            "why": WHY, "order": MASTER, "links": links(),
            "create": {c: [{"stage": s, "text": t} for s, t in items] for c, items in CREATE.items()}}


def _stage_of(course: str) -> list[int]:
    """Stage index of each lesson of the course, in order."""
    return [i for i, (_, _, lessons) in enumerate(courses.COURSES[course]) for _ in lessons]


def plan(track: str, hours: float = 4, start: int = 1, count: int = 7) -> dict:
    """A timetable for the track: the order of courses with reasons, and what to do on each day."""
    by_name = {n: c for n, _, c in TRACKS}
    names = closure(by_name.get(track) or by_name["打好地基"])
    hours = max(1.0, min(10.0, float(hours)))
    minutes = int(round(hours * 60))
    per_day = max(1, round(minutes * 0.42 / 50))
    flat = {c: [(s + 1, courses.COURSES[c][s][0], lesson, points) for s, (_, _, ls) in enumerate(courses.COURSES[c]) for lesson, points in ls] for c in names}
    stage_idx = {c: _stage_of(c) for c in names}
    done = {c: 0 for c in names}

    def stages_done(c: str) -> int:
        n = done[c]
        if n >= len(flat[c]):
            return len(courses.COURSES[c])
        return stage_idx[c][n]           # stages fully finished = index of the stage the next lesson is in

    def ready(c: str) -> bool:
        return all(p not in done or stages_done(p) >= (k if k is not None else len(courses.COURSES[p])) for p, k in PREREQ.get(c, []))

    days, active, span = [], [], {}
    lab_history: list[str] = []
    waiting: list[str] = []
    opened: set[str] = set()

    def open_fields(progress: dict) -> list[str]:
        out = []
        for c, n in progress.items():
            if c in STAGE_FIELDS:
                out += STAGE_FIELDS[c][:stages_done(c)]
            elif c in COURSE_FIELDS and c != "科学基础" and n * 2 >= len(flat[c]):   # the first course only uses problems tied to its own lessons
                out += COURSE_FIELDS[c][:1] if n < len(flat[c]) else COURSE_FIELDS[c]
        return out
    seen_examples: set[str] = set()
    prev: list[dict] = []
    while any(done[c] < len(flat[c]) for c in names):
        active = [c for c in active if done[c] < len(flat[c])]
        for c in names:                                   # keep two courses going at once where possible
            if len(active) >= 2:
                break
            if c not in active and done[c] < len(flat[c]) and ready(c):
                active.append(c)
        if not active:                                    # cannot happen while MASTER is a valid order
            active = [next(c for c in names if done[c] < len(flat[c]))]
        today, n_day = [], len(days) + 1
        for i in range(per_day):
            c = active[i % len(active)]
            if done[c] >= len(flat[c]):
                c = next((a for a in active if done[a] < len(flat[a])), None)
                if c is None:
                    break
            stage, stage_title, lesson, points = flat[c][done[c]]
            done[c] += 1
            span.setdefault(c, [n_day, n_day])[1] = n_day
            last_of_stage = done[c] >= len(flat[c]) or stage_idx[c][done[c]] != stage - 1
            today.append({"course": c, "stage": stage, "stage_title": stage_title, "lesson": lesson, "points": points,
                          "labs": labs_for(c, lesson, points), "laws": examples_for(c, lesson, points, 3, stage), "stage_ends": last_of_stage,
                          "example": lesson_examples.get(c, lesson)})
        labs = list(dict.fromkeys(l for t in today for l in t["labs"]))[:2]
        review_lab = False
        if not labs and lab_history:                      # no experiment of its own today: go back to the one seen longest ago
            labs, review_lab = [lab_history.pop(0)], True
        for l in labs:
            if l in lab_history:
                lab_history.remove(l)
            lab_history.append(l)
        ex = [e for e in dict.fromkeys(e for t in today for e in t["laws"]) if e not in seen_examples][:3]
        for t in today:                                   # what today's lessons unlock but there is no room for waits its turn
            for e in examples_for(t["course"], t["lesson"], t["points"], 6, t["stage"]):
                if e not in seen_examples and e not in ex and e not in waiting:
                    waiting.append(e)
        for f in open_fields(done):                       # a finished part of a course opens the rest of its field for practice
            if f not in opened:
                opened.add(f)
                waiting += [n for n, (field, _) in _examples().items() if field == f and n not in seen_examples and n not in ex and n not in waiting]
        waiting[:] = [e for e in waiting if e not in ex and e not in seen_examples]
        while len(ex) < 2 and waiting:                    # top up with problems from earlier lessons, never from ones not yet taught
            ex.append(waiting.pop(0))
        seen_examples.update(ex)
        main = today[0]
        projects = CREATE.get(main["course"], [])
        make = next(({"course": main["course"], "text": text, "by_stage": s, "due": any(t["course"] == main["course"] and t["stage"] == s and t["stage_ends"] for t in today)}
                     for s, text in projects if s >= main["stage"]), None)
        days.append({"day": n_day, "lessons": today, "review": [{"course": t["course"], "lesson": t["lesson"]} for t in prev],
                     "labs": labs, "review_lab": review_lab, "examples": ex, "make": make})
        prev = today
    share = {"review": 0.06, "lessons": 0.42, "lab": 0.17, "practice": 0.17, "make": 0.18}
    mins = {k: int(round(minutes * v / 5) * 5) for k, v in share.items()}
    mins["lessons"] += minutes - sum(mins.values())
    total = len(days)
    start = max(1, min(int(start), total))
    return {"track": track if track in by_name else "打好地基", "hours": hours, "per_day": per_day, "total_days": total, "minutes": mins,
            "courses": [{"course": c, "why": WHY[c], "lessons": len(flat[c]), "from_day": span[c][0], "to_day": span[c][1],
                         "needs": [{"course": p, "stages": k} for p, k in PREREQ.get(c, [])]} for c in names],
            "days": days[start - 1:start - 1 + max(1, min(int(count), 31))]}
