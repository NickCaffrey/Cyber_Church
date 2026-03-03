SUBJECT_SEED_DATA = [
    {
        "slug": "math",
        "name_zh": "数学",
        "theme_color": "#14B8A6",
        "figures": [
            ("欧几里得", "几何学奠基者", "以定义与公理搭建理性世界。", "portraits/math-euclid.jpg"),
            ("牛顿", "微积分共创者", "让变化可被计算与预测。", "portraits/math-newton.jpg"),
            ("高斯", "数学王子", "把复杂问题压缩成优雅结论。", "portraits/math-gauss.jpg"),
        ],
    },
    {
        "slug": "physics",
        "name_zh": "物理",
        "theme_color": "#F97316",
        "figures": [
            ("伽利略", "近代科学先驱", "让实验成为真理的裁判。", "portraits/physics-galileo.jpg"),
            ("牛顿", "经典力学奠基者", "从苹果到行星，一条定律贯通。", "portraits/physics-newton.jpg"),
            ("爱因斯坦", "相对论开创者", "时空并非舞台，而是主角。", "portraits/physics-einstein.jpg"),
        ],
    },
    {
        "slug": "chemistry",
        "name_zh": "化学",
        "theme_color": "#10B981",
        "figures": [
            ("拉瓦锡", "近代化学之父", "定量分析让化学告别炼金术。", "portraits/chem-lavoisier.jpg"),
            ("门捷列夫", "元素周期律提出者", "把元素排列成可预言的秩序。", "portraits/chem-mendeleev.jpg"),
            ("居里夫人", "放射性研究先驱", "在未知领域持续发光。", "portraits/chem-curie.jpg"),
        ],
    },
    {
        "slug": "cs",
        "name_zh": "计算机",
        "theme_color": "#0EA5E9",
        "figures": [
            ("图灵", "计算理论奠基者", "把思考形式化为算法。", "portraits/cs-turing.jpg"),
            ("冯·诺依曼", "现代计算机体系先驱", "程序与数据共处一体。", "portraits/cs-vonneumann.jpg"),
            ("Donald Knuth", "算法艺术家", "代码应同时追求正确与优雅。", "portraits/cs-knuth.jpg"),
        ],
    },
    {
        "slug": "economics",
        "name_zh": "经济学",
        "theme_color": "#EAB308",
        "figures": [
            ("亚当·斯密", "古典经济学代表", "观察市场与分工的长期规律。", "portraits/econ-smith.jpg"),
            ("凯恩斯", "宏观经济学关键人物", "危机时刻需要逆周期思维。", "portraits/econ-keynes.jpg"),
            ("弗里德曼", "货币学派代表", "把政策效果放回数据里检验。", "portraits/econ-friedman.jpg"),
        ],
    },
    {
        "slug": "literature",
        "name_zh": "文学",
        "theme_color": "#DC2626",
        "figures": [
            ("荷马", "史诗传统代表", "讲述人类命运的原型叙事。", "portraits/lit-homer.jpg"),
            ("莎士比亚", "戏剧巨匠", "把复杂人性放上舞台。", "portraits/lit-shakespeare.jpg"),
            ("曹雪芹", "章回小说高峰", "在细节中写尽社会与人心。", "portraits/lit-caoxueqin.jpg"),
        ],
    },
]


ORACLE_LINES = {
    "math": [
        "证明会先困住你，再成就你。",
        "先把定义写清，答案会自己浮现。",
        "每一步都成立，终点自然成立。",
    ],
    "physics": [
        "先画受力图，再谈世界真相。",
        "别怕单位检查，它是最后的守门员。",
        "边界条件写对了，题目就松口了。",
    ],
    "chemistry": [
        "配平不是机械活，是守恒的仪式。",
        "结构决定性质，性质决定命运。",
        "先看反应条件，再下结论。",
    ],
    "cs": [
        "先跑通最小样例，再追求极致性能。",
        "边界情况是算法真正的考场。",
        "调试不是失败，是把未知变已知。",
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
        "slug": "physics-node",
        "label": "节点：物理学",
        "subject_slugs": ["physics"],
    },
    {
        "slug": "chemistry-node",
        "label": "节点：化学",
        "subject_slugs": ["chemistry"],
    },
    {
        "slug": "cs-node",
        "label": "节点：计算机",
        "subject_slugs": ["cs"],
    },
    {
        "slug": "math-stat",
        "label": "节点：数学与统计",
        "subject_slugs": ["math"],
    },
    {
        "slug": "humanities-social",
        "label": "节点：人文与社科",
        "subject_slugs": ["literature"],
    },
    {
        "slug": "econ-management",
        "label": "节点：经济与管理",
        "subject_slugs": ["economics"],
    },
]


CATEGORY_FLOAT_LINES = {
    "physics-node": [
        "受力分析视野开阔 +1",
        "边界条件写对了 +1",
        "单位检查通过",
        "临场推导稳定",
        "睡眠剥夺抗性 +1",
    ],
    "chemistry-node": [
        "配平速度 +1",
        "反应路径已锁定",
        "滴定终点命中",
        "结构式稳定",
        "记忆链路加固",
    ],
    "cs-node": [
        "BUG 退散",
        "编译 0 Error",
        "时间复杂度下降",
        "边界条件已覆盖",
        "发际线稳固 +1",
    ],
    "math-stat": [
        "泰勒展开精度 +1",
        "矩阵秩未降",
        "洛必达豁免",
        "临时记忆扩容",
        "证明链路完整",
    ],
    "humanities-social": [
        "文本细读命中率 +1",
        "论证结构稳定",
        "关键词召回 +1",
        "阅读耐性 +1",
        "引用素材已就位",
    ],
    "econ-management": [
        "模型参数收敛 +1",
        "图表解释力 +1",
        "边际分析清晰",
        "政策题手感 +1",
        "宏观叙事稳定",
    ],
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

