"""计算机科学与技术专业培养方案课程数据。

数据来源：西北农林科技大学信息工程学院《信息学院本科培养方案》（2024 版）
计算机科学与技术专业（专业代码 080901）教学计划表。

term 编号规则：1-1=1、1-2=2、2-1=3、2-2=4、3-1=5、3-2=6、4-1=7、4-2=8。

说明：
- 只收录培养方案中给出课程代码的课程；新生研讨课、社会实践、创新创业实践、
  美育实践、劳动教育、通识选修等无代码课程未收录。
- 培养方案未明确列出先修关系，prereqs 按课程知识依赖设定。
- difficulty 为 1-5 的主观难度估计，用于学习负担提示。
"""

from __future__ import annotations

CURRICULUM: list[dict] = [
    # ---------- 通识必修：思想政治 ----------
    {"code": "1180012", "name": "思想道德与法治", "credits": 2.5, "term": 1, "category": "通识必修", "difficulty": 1, "tags": (), "prereqs": ()},
    {"code": "1181003", "name": "中国近现代史纲要", "credits": 2.5, "term": 2, "category": "通识必修", "difficulty": 1, "tags": (), "prereqs": ("1180012",)},
    {"code": "2181003", "name": "马克思主义基本原理", "credits": 2.5, "term": 3, "category": "通识必修", "difficulty": 1, "tags": (), "prereqs": ("1181003",)},
    {"code": "3181007", "name": "毛泽东思想和中国特色社会主义理论体系概论", "credits": 2.5, "term": 4, "category": "通识必修", "difficulty": 1, "tags": (), "prereqs": ("2181003",)},
    {"code": "3181008", "name": "习近平新时代中国特色社会主义思想概论", "credits": 3.0, "term": 5, "category": "通识必修", "difficulty": 1, "tags": (), "prereqs": ("3181007",)},
    {"code": "1181004", "name": "形势与政策", "credits": 2.0, "term": 1, "category": "通识必修", "difficulty": 1, "tags": (), "prereqs": ()},

    # ---------- 通识必修：外语 ----------
    {"code": "1191037", "name": "大学英语Ⅰ", "credits": 1.5, "term": 1, "category": "通识必修", "difficulty": 2, "tags": (), "prereqs": ()},
    {"code": "1191038", "name": "大学英语Ⅱ", "credits": 1.5, "term": 2, "category": "通识必修", "difficulty": 2, "tags": (), "prereqs": ("1191037",)},
    {"code": "2191069", "name": "大学英语Ⅲ", "credits": 1.5, "term": 3, "category": "通识必修", "difficulty": 2, "tags": (), "prereqs": ("1191038",)},
    {"code": "2191070", "name": "大学英语Ⅳ", "credits": 1.5, "term": 4, "category": "通识必修", "difficulty": 2, "tags": (), "prereqs": ("2191069",)},

    # ---------- 通识必修：自然科学 ----------
    {"code": "1151200", "name": "高等数学甲Ⅰ(上)", "credits": 5.5, "term": 1, "category": "通识必修", "difficulty": 4, "tags": ("数学", "学科基础"), "prereqs": ()},
    {"code": "1151211", "name": "高等数学甲Ⅰ(下)", "credits": 5.5, "term": 2, "category": "通识必修", "difficulty": 4, "tags": ("数学", "学科基础"), "prereqs": ("1151200",)},
    {"code": "2151208", "name": "线性代数Ⅰ", "credits": 2.5, "term": 2, "category": "通识必修", "difficulty": 3, "tags": ("数学", "学科基础"), "prereqs": ()},
    {"code": "2151223", "name": "概率论与数理统计", "credits": 4.0, "term": 3, "category": "通识必修", "difficulty": 3, "tags": ("数学", "学科基础"), "prereqs": ("1151211",)},
    {"code": "2151103", "name": "大学物理乙", "credits": 4.0, "term": 2, "category": "通识必修", "difficulty": 3, "tags": ("学科基础",), "prereqs": ("1151200",)},
    {"code": "2151108", "name": "大学物理实验乙", "credits": 1.0, "term": 3, "category": "通识必修", "difficulty": 2, "tags": (), "prereqs": ("2151103",)},
    {"code": "3153004", "name": "离散数学", "credits": 3.0, "term": 3, "category": "通识必修", "difficulty": 4, "tags": ("数学", "学科基础", "算法"), "prereqs": ("2151208",)},

    # ---------- 通识必修：军事体育 / 心理职业安全 ----------
    {"code": "1301002", "name": "军事理论", "credits": 2.0, "term": 1, "category": "通识必修", "difficulty": 1, "tags": (), "prereqs": ()},
    {"code": "1241001", "name": "体育Ⅰ", "credits": 1.0, "term": 1, "category": "通识必修", "difficulty": 1, "tags": (), "prereqs": ()},
    {"code": "1241002", "name": "体育Ⅱ", "credits": 1.0, "term": 2, "category": "通识必修", "difficulty": 1, "tags": (), "prereqs": ("1241001",)},
    {"code": "2241001", "name": "体育Ⅲ", "credits": 1.0, "term": 3, "category": "通识必修", "difficulty": 1, "tags": (), "prereqs": ("1241002",)},
    {"code": "2241002", "name": "体育Ⅳ", "credits": 1.0, "term": 4, "category": "通识必修", "difficulty": 1, "tags": (), "prereqs": ("2241001",)},
    {"code": "1306001", "name": "大学生心理健康与发展", "credits": 1.0, "term": 1, "category": "通识必修", "difficulty": 1, "tags": (), "prereqs": ()},
    {"code": "1306005", "name": "生涯规划与职业发展", "credits": 1.0, "term": 3, "category": "通识必修", "difficulty": 1, "tags": (), "prereqs": ()},
    {"code": "1300072", "name": "国家安全教育", "credits": 1.0, "term": 2, "category": "通识必修", "difficulty": 1, "tags": (), "prereqs": ()},

    # ---------- 学科专业基础 ----------
    {"code": "1091102", "name": "C语言程序设计", "credits": 3.5, "term": 1, "category": "学科基础", "difficulty": 2, "tags": ("算法", "编程", "工程"), "prereqs": ()},
    {"code": "1092502", "name": "数字逻辑与数字系统", "credits": 2.5, "term": 1, "category": "学科基础", "difficulty": 3, "tags": ("工程", "硬件"), "prereqs": ()},
    {"code": "1093100", "name": "面向对象程序设计", "credits": 2.5, "term": 2, "category": "学科基础", "difficulty": 2, "tags": ("编程", "工程"), "prereqs": ("1091102",)},
    {"code": "2093117", "name": "数据结构", "credits": 3.0, "term": 3, "category": "学科基础", "difficulty": 3, "tags": ("算法", "编程", "学科基础"), "prereqs": ("1093100",)},
    {"code": "2093118", "name": "数据结构实验", "credits": 0.5, "term": 3, "category": "学科基础", "difficulty": 2, "tags": ("算法", "编程"), "prereqs": ()},
    {"code": "2093119", "name": "计算机系统导论", "credits": 2.0, "term": 3, "category": "学科基础", "difficulty": 2, "tags": ("工程", "学科基础"), "prereqs": ("1091102",)},
    {"code": "2093120", "name": "计算机系统导论实验", "credits": 1.0, "term": 3, "category": "学科基础", "difficulty": 2, "tags": ("工程",), "prereqs": ()},
    {"code": "2093225", "name": "数据库原理与应用", "credits": 2.5, "term": 4, "category": "学科基础", "difficulty": 3, "tags": ("数据库", "工程"), "prereqs": ("2093117",)},

    # ---------- 专业核心 ----------
    {"code": "3093119", "name": "计算机网络", "credits": 2.5, "term": 5, "category": "专业核心", "difficulty": 3, "tags": ("网络", "工程"), "prereqs": ("2093517",)},
    {"code": "3093120", "name": "计算机网络实验", "credits": 0.5, "term": 5, "category": "专业核心", "difficulty": 2, "tags": ("网络",), "prereqs": ()},
    {"code": "3093509", "name": "计算机组成原理", "credits": 2.5, "term": 5, "category": "专业核心", "difficulty": 4, "tags": ("工程", "硬件", "学科基础"), "prereqs": ("1092502", "2093119")},
    {"code": "3093510", "name": "计算机组成原理实验", "credits": 0.5, "term": 5, "category": "专业核心", "difficulty": 3, "tags": ("工程", "硬件"), "prereqs": ()},
    {"code": "2093517", "name": "操作系统", "credits": 2.5, "term": 4, "category": "专业核心", "difficulty": 4, "tags": ("工程", "学科基础"), "prereqs": ("2093117",)},
    {"code": "2093518", "name": "操作系统实验", "credits": 0.5, "term": 4, "category": "专业核心", "difficulty": 3, "tags": ("工程",), "prereqs": ()},
    {"code": "2094530", "name": "电路与模拟电子技术", "credits": 2.5, "term": 4, "category": "专业核心", "difficulty": 4, "tags": ("硬件", "工程"), "prereqs": ("2151103",)},
    {"code": "3092315", "name": "算法设计与分析", "credits": 2.5, "term": 4, "category": "专业核心", "difficulty": 4, "tags": ("算法", "编程", "科研"), "prereqs": ("2093117", "3153004")},
    {"code": "3094101", "name": "工程伦理", "credits": 1.0, "term": 7, "category": "专业核心", "difficulty": 1, "tags": (), "prereqs": ()},
    {"code": "3094320", "name": "编译原理", "credits": 2.5, "term": 6, "category": "专业核心", "difficulty": 5, "tags": ("算法", "工程", "编程"), "prereqs": ("2093117", "3153004")},
    {"code": "3094313", "name": "软件工程", "credits": 2.0, "term": 5, "category": "专业核心", "difficulty": 2, "tags": ("工程", "编程"), "prereqs": ("1093100",)},

    # ---------- 专业选修：限选模块 ----------
    {"code": "2093112", "name": "数值分析", "credits": 2.5, "term": 3, "category": "专业选修", "difficulty": 3, "tags": ("数学", "算法"), "prereqs": ("1151211", "2151208")},
    {"code": "2094525", "name": "机器学习", "credits": 2.5, "term": 4, "category": "专业选修", "difficulty": 3, "tags": ("机器学习", "人工智能", "算法"), "prereqs": ("2151223", "2093117")},
    {"code": "3094125", "name": "计算机科学与技术发展前沿", "credits": 2.5, "term": 5, "category": "专业选修", "difficulty": 1, "tags": ("科研",), "prereqs": ()},
    {"code": "3094151", "name": "大模型原理与应用", "credits": 2.5, "term": 6, "category": "专业选修", "difficulty": 3, "tags": ("机器学习", "人工智能", "算法"), "prereqs": ("2094525",)},

    # ---------- 专业选修：图形图像方向 ----------
    {"code": "3093108", "name": "计算机图形学", "credits": 2.5, "term": 5, "category": "专业选修", "difficulty": 4, "tags": ("机器学习", "算法"), "prereqs": ("2151208", "2093117")},
    {"code": "3093109", "name": "计算机视觉", "credits": 2.5, "term": 6, "category": "专业选修", "difficulty": 4, "tags": ("机器学习", "人工智能"), "prereqs": ("2094525",)},
    {"code": "3093114", "name": "虚拟现实技术", "credits": 2.5, "term": 6, "category": "专业选修", "difficulty": 3, "tags": ("工程", "机器学习"), "prereqs": ("3093108",)},
    {"code": "3093115", "name": "数字图像处理", "credits": 2.5, "term": 4, "category": "专业选修", "difficulty": 3, "tags": ("机器学习", "算法"), "prereqs": ("2151208",)},

    # ---------- 专业选修：硬件开发方向 ----------
    {"code": "3094152", "name": "智能嵌入式系统设计", "credits": 2.5, "term": 6, "category": "专业选修", "difficulty": 4, "tags": ("硬件", "工程"), "prereqs": ("3094255",)},
    {"code": "2094258", "name": "数字信号处理", "credits": 2.5, "term": 4, "category": "专业选修", "difficulty": 4, "tags": ("硬件", "数学"), "prereqs": ("1151211",)},
    {"code": "3094255", "name": "计算机硬件编程", "credits": 2.5, "term": 5, "category": "专业选修", "difficulty": 3, "tags": ("硬件", "工程", "编程"), "prereqs": ("1092502",)},
    {"code": "3094600", "name": "机器人基础", "credits": 2.5, "term": 6, "category": "专业选修", "difficulty": 3, "tags": ("硬件", "工程"), "prereqs": ("3094255",)},

    # ---------- 专业选修：软件开发方向 ----------
    {"code": "2093515", "name": "移动软件开发", "credits": 2.5, "term": 6, "category": "专业选修", "difficulty": 3, "tags": ("工程", "编程", "后端"), "prereqs": ("1093100", "2093225")},
    {"code": "2094104", "name": "全栈式软件开发基础", "credits": 2.5, "term": 4, "category": "专业选修", "difficulty": 3, "tags": ("工程", "编程", "后端", "数据库"), "prereqs": ("1093100",)},
    {"code": "3094153", "name": "软件体系结构与设计模式", "credits": 2.5, "term": 5, "category": "专业选修", "difficulty": 3, "tags": ("工程", "编程"), "prereqs": ("1093100",)},
    {"code": "3094154", "name": "全栈式软件开发进阶", "credits": 2.5, "term": 6, "category": "专业选修", "difficulty": 4, "tags": ("工程", "编程", "后端"), "prereqs": ("2094104",)},

    # ---------- 综合实践 ----------
    {"code": "1085002", "name": "工程训练乙", "credits": 2.0, "term": 3, "category": "综合实践", "difficulty": 2, "tags": ("工程", "硬件"), "prereqs": ()},
    {"code": "1095002", "name": "Linux实践", "credits": 1.0, "term": 1, "category": "综合实践", "difficulty": 2, "tags": ("工程", "编程"), "prereqs": ()},
    {"code": "1185008", "name": "思政课实践", "credits": 2.0, "term": 4, "category": "综合实践", "difficulty": 1, "tags": (), "prereqs": ("1180012",)},
    {"code": "1305103", "name": "军事技能训练", "credits": 2.0, "term": 1, "category": "综合实践", "difficulty": 1, "tags": (), "prereqs": ()},
    {"code": "2095108", "name": "面向对象程序设计实践", "credits": 2.0, "term": 2, "category": "综合实践", "difficulty": 2, "tags": ("编程", "工程"), "prereqs": ()},
    {"code": "2095110", "name": "数据结构综合实践", "credits": 2.0, "term": 3, "category": "综合实践", "difficulty": 3, "tags": ("算法", "编程"), "prereqs": ()},
    {"code": "2095204", "name": "数据库综合实践", "credits": 2.0, "term": 4, "category": "综合实践", "difficulty": 3, "tags": ("数据库", "工程"), "prereqs": ()},
    {"code": "3095205", "name": "计算机网络综合实践", "credits": 1.0, "term": 5, "category": "综合实践", "difficulty": 3, "tags": ("网络", "工程"), "prereqs": ()},
    {"code": "3095312", "name": "软件开发综合实践", "credits": 6.0, "term": 6, "category": "综合实践", "difficulty": 4, "tags": ("工程", "编程", "后端"), "prereqs": ("3094313", "2094104")},
    {"code": "3095317", "name": "计算机系统能力综合实践", "credits": 2.0, "term": 5, "category": "综合实践", "difficulty": 4, "tags": ("工程", "硬件"), "prereqs": ()},
    {"code": "4095006", "name": "毕业设计", "credits": 6.0, "term": 8, "category": "综合实践", "difficulty": 5, "tags": ("科研", "工程"), "prereqs": ()},
]
