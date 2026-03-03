SUBJECT_SEED_DATA = [
    {
        "slug": "math",
        "name_zh": "数学",
        "theme_color": "#14B8A6",
        "figures": [
            ("牛顿", "微积分共创者", "把连续变化写进可计算的公式。", "portraits/math-newton.jpg"),
            ("莱布尼茨", "微积分共创者", "用符号系统让求导与积分更高效。", "portraits/math-leibniz.jpg"),
            ("高斯", "线性代数奠基代表", "把复杂结构压缩成优雅定理。", "portraits/math-gauss.jpg"),
            ("拉普拉斯", "概率论与数理统计先驱", "把不确定性转成可推断的分布。", "portraits/math-laplace.jpg"),
        ],
    },
    {
        "slug": "physics",
        "name_zh": "物理",
        "theme_color": "#F97316",
        "figures": [
            ("伽利略", "经典力学先驱", "让实验成为验证物理规律的核心。", "portraits/physics-galileo.jpg"),
            ("牛顿", "经典力学奠基者", "从苹果到行星，一条定律贯通。", "portraits/physics-newton.jpg"),
            ("麦克斯韦", "电磁学大成者", "把电与磁统一成优雅方程组。", "portraits/physics-maxwell.jpg"),
            ("薛定谔", "波动力学创始人", "用波函数刻画微观世界。", "portraits/physics-schrodinger.jpg"),
        ],
    },
    {
        "slug": "cs",
        "name_zh": "计算机",
        "theme_color": "#0EA5E9",
        "figures": [
            ("丹尼斯·里奇", "C 语言之父", "用简洁而强大的语言影响系统编程。", "portraits/cs-ritchie.jpg"),
            ("Donald Knuth", "算法大师", "代码既要正确，也要优雅。", "portraits/cs-knuth.jpg"),
            ("冯·诺依曼", "现代计算机体系先驱", "程序与数据共享存储结构。", "portraits/cs-vonneumann.jpg"),
            ("林纳斯·托瓦兹", "Linux 之父", "开放协作让系统工程持续进化。", "portraits/cs-linus.jpg"),
            ("温特·瑟夫", "互联网先驱", "推动 TCP/IP 让网络互联成为现实。", "portraits/cs-vintcerf.jpg"),
        ],
    },
    {
        "slug": "ee",
        "name_zh": "电子信息",
        "theme_color": "#8B5CF6",
        "figures": [
            ("基尔霍夫", "电路定律提出者", "用节点与回路定律读懂电路。", "portraits/ee-kirchhoff.jpg"),
            ("肖克利", "晶体管先驱", "半导体器件开启电子时代。", "portraits/ee-shockley.jpg"),
            ("傅里叶", "谐波分析奠基人", "把复杂信号拆成频域语言。", "portraits/ee-fourier.jpg"),
            ("香农", "信息论之父", "用比特定义通信系统极限。", "portraits/ee-shannon.jpg"),
        ],
    },
    {
        "slug": "chemistry",
        "name_zh": "化学",
        "theme_color": "#10B981",
        "figures": [
            ("门捷列夫", "元素周期表发现者", "把元素排成可预言的秩序。", "portraits/chem-mendeleev.jpg"),
            ("凯库勒", "有机化学关键奠基者", "提出苯环结构，重塑有机化学。", "portraits/chem-kekule.jpg"),
            ("吉布斯", "化学热力学奠基人", "用自由能连接平衡与反应方向。", "portraits/chem-gibbs.jpg"),
        ],
    },
    {
        "slug": "economics",
        "name_zh": "经济学",
        "theme_color": "#EAB308",
        "figures": [
            ("亚当·斯密", "古典经济学之父", "观察市场与分工的长期规律。", "portraits/econ-smith.jpg"),
            ("凯恩斯", "现代宏观经济学缔造者", "逆周期思维应对宏观波动。", "portraits/econ-keynes.jpg"),
        ],
    },
    {
        "slug": "literature",
        "name_zh": "文学",
        "theme_color": "#DC2626",
        "figures": [
            ("苏轼", "中国文学大家", "以豪放与旷达拓展诗文边界。", "portraits/lit-sushi.jpg"),
            ("屈原", "中国文学源头代表", "以楚辞传统塑造抒情高峰。", "portraits/lit-quyuan.jpg"),
            ("莎士比亚", "戏剧大师", "把复杂人性放上舞台。", "portraits/lit-shakespeare.jpg"),
        ],
    },
]


SUBJECT_MENU = [
    {"slug": "math", "label": "数学"},
    {"slug": "physics", "label": "物理"},
    {"slug": "cs", "label": "计算机"},
    {"slug": "ee", "label": "电子信息"},
    {"slug": "chemistry", "label": "化学"},
    {"slug": "economics", "label": "经济学"},
    {"slug": "literature", "label": "文学"},
]


ORACLE_LINES = {
    "math": [
        "先把定义写清，答案会自己浮现。",
        "每一步都成立，终点自然成立。",
        "把导数和积分当作两把钥匙。",
    ],
    "physics": [
        "先画受力图，再谈世界真相。",
        "边界条件写对了，题目就松口了。",
        "单位检查永远是最后的守门员。",
    ],
    "cs": [
        "先跑通最小样例，再追求极致性能。",
        "边界情况是算法真正的考场。",
        "调试不是失败，是把未知变已知。",
    ],
    "ee": [
        "先到时域看结构，再去频域看本质。",
        "电路先列 KCL/KVL，再谈技巧。",
        "通信题先找信道，再找编码策略。",
    ],
    "chemistry": [
        "结构决定性质，性质决定命运。",
        "先看反应条件，再下结论。",
        "热力学判方向，动力学定速度。",
    ],
    "economics": [
        "先分清短期冲击与长期趋势。",
        "模型是地图，不是地形本身。",
        "每个结论都问一句：代价由谁承担？",
    ],
    "literature": [
        "先抓意象，再读情感脉络。",
        "人物选择里，藏着作者立场。",
        "文本细节是最可靠的证词。",
    ],
}


CATEGORY_NODES = [
    {
        "slug": "math-stat",
        "subject_slug": "math",
        "label": "高等数学 / 微积分",
        "figure_names": ["牛顿", "莱布尼茨"],
    },
    {
        "slug": "math-linear-algebra",
        "subject_slug": "math",
        "label": "线性代数",
        "figure_names": ["高斯"],
    },
    {
        "slug": "math-prob-stat",
        "subject_slug": "math",
        "label": "概率论与数理统计",
        "figure_names": ["拉普拉斯"],
    },
    {
        "slug": "physics-node",
        "subject_slug": "physics",
        "label": "大学物理（力学与热学）",
        "figure_names": ["伽利略", "牛顿"],
    },
    {
        "slug": "physics-electromagnetism",
        "subject_slug": "physics",
        "label": "电磁场与电磁波",
        "figure_names": ["麦克斯韦"],
    },
    {
        "slug": "physics-quantum",
        "subject_slug": "physics",
        "label": "量子力学",
        "figure_names": ["薛定谔"],
    },
    {
        "slug": "cs-node",
        "subject_slug": "cs",
        "label": "程序设计基础（C 语言等）",
        "figure_names": ["丹尼斯·里奇"],
    },
    {
        "slug": "cs-algorithm",
        "subject_slug": "cs",
        "label": "数据结构与算法",
        "figure_names": ["Donald Knuth"],
    },
    {
        "slug": "cs-architecture",
        "subject_slug": "cs",
        "label": "计算机组成原理",
        "figure_names": ["冯·诺依曼"],
    },
    {
        "slug": "cs-os",
        "subject_slug": "cs",
        "label": "操作系统",
        "figure_names": ["林纳斯·托瓦兹"],
    },
    {
        "slug": "cs-network",
        "subject_slug": "cs",
        "label": "计算机网络",
        "figure_names": ["温特·瑟夫"],
    },
    {
        "slug": "ee-node",
        "subject_slug": "ee",
        "label": "电路分析基础",
        "figure_names": ["基尔霍夫"],
    },
    {
        "slug": "ee-analog-digital",
        "subject_slug": "ee",
        "label": "模拟与数字电子技术",
        "figure_names": ["肖克利"],
    },
    {
        "slug": "ee-signal-system",
        "subject_slug": "ee",
        "label": "信号与系统",
        "figure_names": ["傅里叶"],
    },
    {
        "slug": "ee-communication",
        "subject_slug": "ee",
        "label": "通信原理",
        "figure_names": ["香农"],
    },
    {
        "slug": "chemistry-node",
        "subject_slug": "chemistry",
        "label": "无机化学",
        "figure_names": ["门捷列夫"],
    },
    {
        "slug": "chemistry-organic",
        "subject_slug": "chemistry",
        "label": "有机化学",
        "figure_names": ["凯库勒"],
    },
    {
        "slug": "chemistry-physical",
        "subject_slug": "chemistry",
        "label": "物理化学",
        "figure_names": ["吉布斯"],
    },
    {
        "slug": "econ-management",
        "subject_slug": "economics",
        "label": "微观经济学",
        "figure_names": ["亚当·斯密"],
    },
    {
        "slug": "econ-macro",
        "subject_slug": "economics",
        "label": "宏观经济学",
        "figure_names": ["凯恩斯"],
    },
    {
        "slug": "humanities-social",
        "subject_slug": "literature",
        "label": "中国文学史",
        "figure_names": ["苏轼", "屈原"],
    },
    {
        "slug": "literature-foreign",
        "subject_slug": "literature",
        "label": "外国文学史",
        "figure_names": ["莎士比亚"],
    },
]


_MATH_FLOAT = [
    "泰勒展开精度 +1",
    "矩阵秩未降",
    "洛必达豁免",
    "临时记忆扩容",
    "证明链路完整",
]
_PHYSICS_FLOAT = [
    "受力分析视野开阔 +1",
    "边界条件写对了 +1",
    "单位检查通过",
    "临场推导稳定",
    "睡眠剥夺抗性 +1",
]
_CS_FLOAT = [
    "BUG 退散",
    "编译 0 Error",
    "时间复杂度下降",
    "边界条件已覆盖",
    "发际线稳固 +1",
]
_EE_FLOAT = [
    "KCL/KVL 贯通 +1",
    "频域视野开启",
    "采样定理稳定命中",
    "调制识别成功",
    "信号链路噪声下降",
]
_CHEM_FLOAT = [
    "配平速度 +1",
    "反应路径已锁定",
    "滴定终点命中",
    "结构式稳定",
    "记忆链路加固",
]
_ECON_FLOAT = [
    "模型参数收敛 +1",
    "图表解释力 +1",
    "边际分析清晰",
    "政策题手感 +1",
    "宏观叙事稳定",
]
_LIT_FLOAT = [
    "文本细读命中率 +1",
    "论证结构稳定",
    "关键词召回 +1",
    "阅读耐性 +1",
    "引用素材已就位",
]


CATEGORY_FLOAT_LINES = {
    "math-stat": _MATH_FLOAT,
    "math-linear-algebra": _MATH_FLOAT,
    "math-prob-stat": _MATH_FLOAT,
    "physics-node": _PHYSICS_FLOAT,
    "physics-electromagnetism": _PHYSICS_FLOAT,
    "physics-quantum": _PHYSICS_FLOAT,
    "cs-node": _CS_FLOAT,
    "cs-algorithm": _CS_FLOAT,
    "cs-architecture": _CS_FLOAT,
    "cs-os": _CS_FLOAT,
    "cs-network": _CS_FLOAT,
    "ee-node": _EE_FLOAT,
    "ee-analog-digital": _EE_FLOAT,
    "ee-signal-system": _EE_FLOAT,
    "ee-communication": _EE_FLOAT,
    "chemistry-node": _CHEM_FLOAT,
    "chemistry-organic": _CHEM_FLOAT,
    "chemistry-physical": _CHEM_FLOAT,
    "econ-management": _ECON_FLOAT,
    "econ-macro": _ECON_FLOAT,
    "humanities-social": _LIT_FLOAT,
    "literature-foreign": _LIT_FLOAT,
    "default": [
        "睡眠剥夺抗性 +1",
        "发际线稳固",
        "临时记忆扩容",
    ],
}


DEFAULT_SENSITIVE_WORDS = [
    "考试作弊",
    "代考",
    "买答案",
    "辱骂",
    "仇恨",
    "色情",
    "暴力",
]

