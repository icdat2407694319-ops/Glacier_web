from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

# 图片基础路径
IMAGE_BASE_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'images')

# 冰川分类数据
classification_data = {
    "morphology": [
        {
            "id": "continental",
            "name": "大陆冰川/冰盖",
            "description": "面积>5万平方公里，如南极和格陵兰冰盖，不受地形限制，呈盾形，从中心向四周流动。",
            "images": ["大陆冰川1北羌塘无人区.png", "大陆冰川2南极冰盖.png"]
        },
        {
            "id": "mountain",
            "name": "山岳冰川",
            "description": "分布于高山地区，受地形约束",
            "subtypes": [
                {
                    "name": "冰斗冰川",
                    "description": "位于雪线附近的围椅状洼地（冰斗），冰舌短小。",
                    "images": ["冰斗冰川1蒙大拿州.png", "冰斗冰川2阿拉斯加.png"]
                },
                {
                    "name": "山谷冰川",
                    "description": "沿山谷流动，呈长条形。",
                    "images": ["山谷冰川1霍伦塔尔冰川.png", "山谷冰川2瑞典拉普兰.png"]
                },
                {
                    "name": "悬冰川",
                    "description": "贴附于陡坡上的短小冰川，是中国数量最多的冰川类型。",
                    "images": ["悬冰川1北极斯瓦尔巴群岛.png", "悬冰川2舒克桑山.png"]
                },
                {
                    "name": "山麓冰川",
                    "description": "山谷冰川流出山口后在山麓扩展。",
                    "images": ["山麓冰川1阿尔泰山.png", "山麓冰川2夏慕尼梅尔冰川.png"]
                }
            ],
            "images": ["山岳冰川1南迦巴瓦峰.png", "山岳冰川2贡嘎山.png"]
        },
        {
            "id": "ice_shelf",
            "name": "冰架",
            "description": "漂浮在海上的大块冰体",
            "images": ["冰架1罗斯冰架.png", "冰架2布伦特冰架.png"]
        }
    ],
    "temperature": [
        {
            "id": "warm",
            "name": "海洋性冰川（暖冰川）",
            "description": "发育于降水充沛的海洋性气候区（年降水2000-3000mm），温度接近压力熔点，液态水贯穿整个冰体，运动速度快（约100m/年，最快500m/年），侵蚀力强，易形成典型冰川地貌。",
            "images": ["暖冰川1米堆冰川.png", "暖冰川2海螺沟冰川.png"]
        },
        {
            "id": "cold",
            "name": "大陆性冰川（冷冰川）",
            "description": "发育于干冷的大陆性气候区（年降水<1000mm），冰体温度低（-5~-10℃），活动层薄（0.5~1m），运动缓慢（30~50m/年）。",
            "images": ["冷冰川1帕米尔高原.png", "冷冰川2四零冰川.png"]
        }
    ]
}

# 冰川地貌数据
landform_data = {
    "erosion": [
        {
            "id": "cirque",
            "name": "冰斗",
            "description": "三面陡壁环绕的围椅状洼地，冰斗底部常积水成冰斗湖。是冰川源头的标志，形成于雪线附近。",
            "images": ["冰蚀地貌1冰斗-加瓦尔尼.png"]
        },
        {
            "id": "horn",
            "name": "角峰",
            "description": "由三个以上冰斗包围形成的金字塔形山峰",
            "images": ["冰蚀地貌2角峰-祥格拉.png"]
        },
        {
            "id": "arete",
            "name": "刃脊",
            "description": "相邻冰斗间的刀刃状山脊",
            "images": ["冰蚀地貌3刀脊-布加布.png"]
        },
        {
            "id": "u_valley",
            "name": "U形谷",
            "description": "冰川刨蚀形成的宽阔谷地，横剖面呈'U'形（区别于河流的V形谷），谷壁陡峭，谷底平坦。挪威的松恩峡湾是被海水淹没的U形谷。",
            "images": ["冰蚀地貌4U形谷-白马雪山.png"]
        }
    ],
    "moraine": [
        {
            "id": "terminal_moraine",
            "name": "终碛垄",
            "description": "冰川末端堆积的弧形垄岗，标志冰川最大范围。如阿尔卑斯山区的终碛垄。",
            "images": ["冰碛地貌1终碛垄-仁龙巴冰川.png"]
        },
        {
            "id": "moraine_hills",
            "name": "冰碛丘陵",
            "description": "冰川消融后留下的不规则起伏地形，由冰碛物堆积而成。",
            "images": ["冰碛地貌2冰碛丘陵-昌来都.png"]
        }
    ],
    "surface": [
        {
            "id": "ice_tower",
            "name": "冰塔林",
            "description": "冰川表面的塔状冰体，在海洋性冰川区常见，如珠峰的绒布冰川。",
            "images": ["冰面地貌1冰塔林-中山峰.png"]
        },
        {
            "id": "crevasse",
            "name": "冰裂隙",
            "description": "冰川表面的裂缝，由冰体运动和应力变化形成，深可达数十米。",
            "images": ["冰面地貌2冰裂隙-门登霍尔冰川.png"]
        }
    ]
}

# 自然灾害数据
disaster_data = [
    {
        "id": "glof",
        "name": "冰湖溃决洪水（GLOF）",
        "description": "冰川阻塞湖或冰碛湖突然溃决释放大量水体，形成灾难性洪水。",
        "types": [
            "冰坝湖溃决（占全球事件2/3）：由冰川形成的天然堤坝破裂",
            "冰碛湖溃决：由冰碛物形成的堤坝溃决，主要有溢流型和管涌型两种机制"
        ],
        "triggers": ["冰崩/雪崩（50.1%）", "埋藏冰融化（23.1%）", "强降水（18.5%）", "地震等"],
        "hazards": "流速快（可达10m/s）、洪峰流量大（如不丹Luggye Tsho溃决洪峰2500m³/s）、携带大量泥沙形成泥石流，冲毁下游村镇、道路和水利设施。全球约1500万人受威胁。",
        "cases": [
            {
                "year": "2013",
                "location": "西藏嘉黎县然则然错",
                "description": "溃决损失2.7亿元"
            },
            {
                "year": "2021",
                "location": "印度查莫利冰崩引发溃决",
                "description": "62死142失踪"
            }
        ]
    },
    {
        "id": "ice_avalanche",
        "name": "冰川崩塌（冰崩）",
        "description": "冰川的一部分突然脱离母体，快速下滑或坠落的现象。",
        "hazards": [
            "直接掩埋：如2025年瑞士阿尔卑斯伯奇冰川崩塌，掩埋布拉滕村90%区域",
            "引发次生灾害：雪崩、泥石流、堰塞湖、洪水等",
            "破坏基础设施和生态环境"
        ],
        "cases": [
            {
                "year": "2016",
                "location": "西藏阿汝冰崩",
                "description": "形成巨大堰塞湖"
            },
            {
                "year": "2018",
                "location": "藏东南冰崩",
                "description": "多次堵江，威胁雅鲁藏布江下游安全"
            }
        ]
    },
    {
        "id": "debris_flow",
        "name": "冰川泥石流",
        "description": "冰川融水携带冰碛物形成的特殊泥石流，常由冰湖溃决或冰崩触发。",
        "characteristics": "规模大、突发性强、物质组成复杂（含冰、泥、石），流动速度快，破坏性极强。",
        "cases": [
            {
                "year": "2017-2018",
                "location": "雅鲁藏布江色东普沟",
                "description": "7次冰川泥石流堵江事件"
            },
            {
                "year": "2018",
                "location": "叶尔羌河克亚吉尔冰川洪水",
                "description": "形成大型堰塞湖，威胁阿尔塔什水利枢纽"
            }
        ]
    },
    {
        "id": "other",
        "name": "其他冰川灾害",
        "description": "包括雪崩、冰川跃动、冰面裂缝危险等",
        "types": [
            "雪崩：积雪从陡坡突然滑落，常由冰崩触发，危害山区交通和居民点",
            "冰川跃动：冰川短期内（数周至数月）快速前进（可达每年数公里），破坏沿途设施",
            "冰面裂缝危险：徒步者坠入冰裂隙的事故，如阿拉斯加和喜马拉雅山区常见"
        ]
    },
    {
        "id": "climate_change",
        "name": "气候变化加剧冰川灾害风险",
        "description": "全球变暖加速冰川消融，冰湖数量和面积增加",
        "facts": [
            "西藏地区气温升高幅度（1.0~1.5℃）是全球平均的近2倍",
            "预计2050年西藏气温将升高2.3~2.7℃，降水增加3%~33%",
            "冰川灾害频率和强度将进一步提升"
        ]
    }
]

# 中国著名冰川数据
chinese_glaciers_data = {
    "overview": {
        "total": 69000,
        "area": 46000,
        "volume": 4200,
        "distribution": "主要分布于西藏（冰川面积2.8万平方公里）、新疆、青海、甘肃、四川和云南6省区",
        "types": [
            {"name": "海洋性冰川", "percentage": 22, "region": "东南部"},
            {"name": "亚大陆性冰川", "percentage": 46, "region": "东北部"},
            {"name": "极大陆性冰川", "percentage": 32, "region": "西部"}
        ]
    },
    "glaciers": [
        {
            "id": "rongbu",
            "name": "绒布冰川",
            "region": "西藏珠峰北坡",
            "description": "中国最大复式山谷冰川，由西、中、东三支组成。冰塔林发育，冰面有明暗裂缝，景色壮观。海拔5300m处建有中国海拔最高的珠峰冰川观测站。",
            "images": ["绒布冰川（西藏珠峰北坡）.png"]
        },
        {
            "id": "midui",
            "name": "米堆冰川",
            "region": "西藏林芝",
            "description": "世界上海拔最低的冰川之一，冰舌从5500m延伸至2400m。独特的'冰川森林'景观：冰舌末端深入森林，形成罕见的'倒挂冰川'。被评为中国最美冰川之一。",
            "images": ["米堆冰川（西藏林芝）.png"]
        },
        {
            "id": "tuomuer",
            "name": "托木尔冰川",
            "region": "新疆",
            "description": "中国最大的现代冰川，面积2746平方公里，储量3500亿立方米。比祁连山和珠峰冰川储量总和还大，有'冰川之父'美誉。发育有大量冰裂隙、冰塔林和冰湖。",
            "images": ["托木尔冰川.png"]
        },
        {
            "id": "hailuogou",
            "name": "海螺沟冰川",
            "region": "四川甘孜",
            "description": "全球海拔最低（2850m）、面积最大的现代海洋性山谷冰川。有高达1080m的大冰瀑布，是'中国第一彩色冰川'。距成都仅300km，是著名旅游胜地。",
            "images": ["海螺沟冰川（四川甘孜）.png"]
        },
        {
            "id": "mingyong",
            "name": "明永冰川",
            "region": "云南迪庆",
            "description": "横断山脉最长的山谷冰川，长约11km。冰舌末端海拔仅2600m，是低纬度地区罕见的现代冰川。",
            "images": ["明永冰川（云南迪庆）.png"]
        },
        {
            "id": "toumingmengke",
            "name": "透明梦柯冰川",
            "region": "甘肃肃北",
            "description": "祁连山最大的山谷冰川，面积约21.9平方公里。有'中国西北冰川之王'美誉，冰面有冰谷、冰瀑布和冰裂缝。发育有冰湖和冰碛地貌，景观多变。",
            "images": ["透明梦柯冰川.png"]
        },
        {
            "id": "qiyi",
            "name": "七一冰川",
            "region": "甘肃嘉峪关",
            "description": "典型的大陆性冰川，距嘉峪关市区110km。是旅游开发较早的冰川，设有观景台。",
            "images": ["七一冰川.png"]
        }
    ],
    "regions": [
        {
            "name": "青藏高原冰川群",
            "description": "中国冰川总数约6.9万条，总面积4.6万平方公里，冰储量约4200立方千米，占亚洲冰川40%",
            "images": ["青藏高原冰川群1.png", "青藏高原冰川群2.png"]
        },
        {
            "name": "喜马拉雅山脉冰川",
            "description": "包括绒布冰川、米堆冰川等著名冰川",
            "images": ["喜马拉雅山脉冰川1.png", "喜马拉雅山脉冰川2.png"]
        }
    ]
}

@app.route('/api/classification', methods=['GET'])
def get_classification():
    return jsonify(classification_data)

@app.route('/api/landform', methods=['GET'])
def get_landform():
    return jsonify(landform_data)

@app.route('/api/disasters', methods=['GET'])
def get_disasters():
    return jsonify(disaster_data)

@app.route('/api/chinese-glaciers', methods=['GET'])
def get_chinese_glaciers():
    return jsonify(chinese_glaciers_data)

@app.route('/api/images/<category>/<path:filename>')
def get_image(category, filename):
    """提供图片文件"""
    image_path = os.path.join(IMAGE_BASE_PATH, category, filename)
    if os.path.exists(image_path):
        return send_from_directory(os.path.dirname(image_path), os.path.basename(filename))
    return jsonify({"error": "Image not found"}), 404

@app.route('/api/images/<path:filename>')
def get_image_direct(filename):
    """直接提供图片文件（用于中国著名冰川）"""
    image_path = os.path.join(IMAGE_BASE_PATH, 'Chinese_famous-glaciers', filename)
    if os.path.exists(image_path):
        return send_from_directory(os.path.dirname(image_path), os.path.basename(filename))
    return jsonify({"error": "Image not found"}), 404

@app.route('/')
def index():
    return jsonify({"message": "Glacier Science API"})

if __name__ == '__main__':
    app.run(debug=True, port=5000)

