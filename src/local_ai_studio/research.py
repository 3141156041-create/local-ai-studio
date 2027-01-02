# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-aa82846e-f005999f
"""科研助手五件套：AI 专利检索 / AI 论文助手 / AI 实验设计 /
AI 3D建模 / AI机器人编程。

诚实标注为助手类：专利检索生成检索式与查新清单（不联网冒充
检索结果）；3D 建模生成 OpenSCAD/Blender 脚本（不是文生网格
大模型）；机器人编程生成代码骨架与安全清单，上机前须仿真验证。
"""
import itertools
import math
import re
from collections import Counter

from .office import lines, sentences

# --------------------------------------------------------------- AI 专利检索助手
_IPC_HINTS = [
    ("G06F", ("软件", "算法", "数据", "计算", "系统", "平台")),
    ("G06N", ("神经网络", "机器学习", "人工智能", "模型训练")),
    ("H04L", ("通信", "网络", "传输", "协议")),
    ("A61B", ("医疗", "诊断", "手术", "检测仪")),
    ("B25J", ("机器人", "机械臂", "抓取")),
    ("F03D", ("风力", "风机", "叶片")),
    ("H01M", ("电池", "电极", "储能")),
    ("C08L", ("材料", "聚合物", "复合")),
    ("E04B", ("建筑", "墙体", "结构")),
    ("B60W", ("车辆", "驾驶", "汽车")),
]


def patent_search(text):
    text = str(text or "").strip()
    if not text:
        raise ValueError("请描述发明点，例如：一种带自清洁功能的"
                         "太阳能路灯，解决积灰导致发电效率下降")
    keywords = [w for w in re.findall(r"[\u4e00-\u9fff]{2,6}", text)
                if w not in ("一种", "用于", "解决", "功能", "装置",
                             "方法", "系统", "可以", "通过")]
    keywords = list(dict.fromkeys(keywords))[:8]
    ipc = [code for code, keys in _IPC_HINTS
           if any(k in text for k in keys)] or ["（按领域在 IPC 表核对）"]
    core = keywords[:4]
    queries = [
        " AND ".join(core[:3]),
        " OR ".join(f"({k} OR {k}装置 OR {k}方法)" for k in core[:3]),
        f"TI=({' OR '.join(core[:2])}) AND AB=({' OR '.join(core[2:4])})",
    ]
    databases = [
        ("Google Patents", "https://patents.google.com/"),
        ("Espacenet（欧洲）", "https://worldwide.espacenet.com/"),
        ("国家知识产权局", "https://pss-system.cponline.cnipa.gov.cn/"),
        ("WIPO PatentScope", "https://patentscope.wipo.int/"),
    ]
    checklist = [
        "新颖性：逐条对比最接近的 3 篇现有技术，列区别特征",
        "创造性：区别特征是否带来预料不到的技术效果",
        "实用性：能否制造/使用并产生积极效果",
        "公开充分：说明书是否让本领域人员能实现",
        "权利要求：独立权利要求只写必要技术特征，从属逐层限定",
        "查同族与法律状态：是否已授权、失效、进入中国",
    ]
    claim = (f"1. 一种{core[0] if core else '装置'}，其特征在于，"
             "包括【部件A】、【部件B】；所述【部件A】与【部件B】"
             "连接，用于【解决的技术问题】。\n"
             "2. 根据权利要求1所述的装置，其特征在于，"
             "所述【部件A】还包括【进一步限定】。")
    return {"keywords": keywords, "ipc": ipc, "queries": queries,
            "databases": databases, "checklist": checklist,
            "claim_skeleton": claim}


def format_patent(report, lang="zh-CN"):
    out = ["专利检索助手（生成检索策略，不联网冒充结果）", "",
           "核心关键词：" + "、".join(report["keywords"]),
           "建议 IPC 分类：" + "、".join(report["ipc"]),
           "\n## 检索式（复制到专利库）"]
    out += [f"{i}. {q}" for i, q in enumerate(report["queries"], 1)]
    out.append("\n## 免费专利库")
    out += [f"- {name}：{url}" for name, url in report["databases"]]
    out.append("\n## 查新清单")
    out += [f"- [ ] {c}" for c in report["checklist"]]
    out.append("\n## 权利要求骨架\n" + report["claim_skeleton"])
    out.append("\n说明：助手类工具，检索结果与可专利性以专利库"
               "原文和代理师意见为准。")
    return "\n".join(out)


# --------------------------------------------------------------- AI 论文助手
_PAPER_SECTIONS = [
    ("摘要", r"摘要|abstract"),
    ("引言", r"引言|绪论|introduction"),
    ("相关工作", r"相关工作|文献综述|related work"),
    ("方法", r"方法|模型|算法|method"),
    ("实验", r"实验|结果|experiment|result"),
    ("讨论", r"讨论|分析|discussion"),
    ("结论", r"结论|总结|conclusion"),
    ("参考文献", r"参考文献|references"),
]


def paper_assistant(text):
    text = str(text or "").strip()
    if len(text) < 100:
        raise ValueError("请粘贴论文草稿/提纲（或填文本文件路径）")
    present = [name for name, pat in _PAPER_SECTIONS
               if re.search(pat, text, re.I)]
    missing = [name for name, _ in _PAPER_SECTIONS if name not in present]
    cites = sorted({int(n) for n in re.findall(r"\[(\d{1,3})\]", text)})
    refs = sorted({int(n) for n in
                   re.findall(r"(?m)^\s*\[(\d{1,3})\]", text)})
    figures = len(re.findall(r"图\s*\d|figure\s*\d", text, re.I))
    tables = len(re.findall(r"表\s*\d|table\s*\d", text, re.I))
    abstract_m = re.search(r"摘要\s*[:：]?\s*(.{50,600}?)(?:\n\n|关键词)",
                           text, re.S)
    abstract_len = len(abstract_m.group(1)) if abstract_m else 0
    issues = []
    if abstract_len and not 200 <= abstract_len <= 500:
        issues.append(f"摘要 {abstract_len} 字，建议 200-500 字："
                      "问题/方法/结果/意义各一句")
    if cites and not refs:
        issues.append("正文有引用标记但无参考文献条目")
    missing_refs = [n for n in cites if refs and n not in refs]
    if missing_refs:
        issues.append(f"引用 {missing_refs} 在参考文献中不存在")
    if not re.search(r"\d+(?:\.\d+)?\s*%", text):
        issues.append("全文无量化结果，实验部分补指标与对比基线")
    score = max(0, 100 - 10 * len(missing) - 8 * len(issues))
    outline = ["题目（方法+对象+效果）", "摘要", "引言：背景→缺口→贡献",
               "相关工作：按流派分组+指出不足", "方法：总览图+模块+公式",
               "实验：数据集/基线/消融/案例", "讨论：局限与威胁",
               "结论", "参考文献"]
    return {"score": score, "present": present, "missing": missing,
            "cites": cites, "refs": refs, "figures": figures,
            "tables": tables, "abstract_len": abstract_len,
            "issues": issues, "outline": outline, "chars": len(text)}


def format_paper(report, lang="zh-CN"):
    out = [f"论文助手：结构完整度 {report['score']}/100"
           f"（{report['chars']} 字，图 {report['figures']} / "
           f"表 {report['tables']}）",
           "已有章节：" + ("、".join(report["present"]) or "无")]
    if report["missing"]:
        out.append("缺失章节：" + "、".join(report["missing"]))
    out += [f"⚠ {i}" for i in report["issues"]]
    out.append("\n## 推荐提纲")
    out += [f"{i}. {o}" for i, o in enumerate(report["outline"], 1)]
    out.append("\n说明：助手类工具，做结构/引用/量化检查；"
               "有本地大模型时叠加逐段润色，不代写造假数据。")
    return "\n".join(out)


# --------------------------------------------------------------- AI 实验设计助手
def experiment_design(text):
    text = str(text or "").strip()
    if not text:
        raise ValueError("请描述研究问题，例如：比较两种肥料对小麦"
                         "产量的影响，温度和浇水量也想看看")
    factors = []
    for name, keys in [("处理组/对照组", ("比较", "对比", "两种", "不同")),
                       ("温度", ("温度",)), ("浓度", ("浓度",)),
                       ("时间", ("时间", "时长")), ("剂量", ("剂量", "用量")),
                       ("浇水量", ("浇水", "水分")), ("光照", ("光照",)),
                       ("pH值", ("ph", "酸碱"))]:
        if any(k in text.lower() for k in keys):
            factors.append(name)
    if not factors:
        factors = ["处理组/对照组"]
    levels = 2
    runs = list(itertools.product(["低", "高"], repeat=len(factors)))
    if len(runs) > 32:
        runs = runs[:32]
    effect = 0.5
    m = re.search(r"效应量?\s*[:：]?\s*(\d+(?:\.\d+)?)", text)
    if m:
        effect = float(m.group(1))
    # 两样本 t 检验近似：n ≈ 16 / d^2（α=0.05, power=0.8）
    n_per_group = max(5, math.ceil(16 / max(effect, 0.1) ** 2))
    protocol = [
        "预注册：先写假设、主要指标、分析方法，再收集数据",
        "随机化：样本随机分组，记录随机种子",
        "盲法：测量者不知道分组（能盲则盲）",
        "对照：设阴性对照与阳性对照，排除批次效应",
        "重复：每组至少 3 次独立重复，技术重复不算生物重复",
        "记录：原始数据只读保存，处理脚本版本化",
        "统计：先看分布再选检验，报告效应量与置信区间，不只报 p 值",
        "伦理/安全：涉及人/动物/危险品先过伦理与安全审查",
    ]
    return {"question": text[:120], "factors": factors,
            "runs": runs, "effect": effect,
            "n_per_group": n_per_group, "protocol": protocol}


def format_experiment(report, lang="zh-CN"):
    out = [f"实验设计助手｜{report['question']}", "",
           "识别因素：" + "、".join(report["factors"]),
           f"建议每组样本量：约 {report['n_per_group']}（效应量 "
           f"d={report['effect']}，α=0.05，功效 0.8 近似估算）",
           f"\n## 析因设计表（{len(report['runs'])} 组）",
           "组别｜" + "｜".join(report["factors"])]
    for i, run in enumerate(report["runs"], 1):
        out.append(f"{i}｜" + "｜".join(run))
    out.append("\n## 实验规范清单")
    out += [f"- [ ] {p}" for p in report["protocol"]]
    out.append("\n说明：助手类工具，样本量为近似公式；正式实验"
               "请用 G*Power 等工具复核并过伦理审查。")
    return "\n".join(out)


# --------------------------------------------------------------- AI 3D建模助手
def model3d(text):
    text = str(text or "").strip()
    if not text:
        raise ValueError("请描述物体，例如：一个长80宽50高30的盒子，"
                         "顶部有圆柱凸起，中间打孔")
    dims = [float(x) for x in re.findall(
        r"(?:长|宽|高|直径|半径)?\s*(\d+(?:\.\d+)?)\s*(?:mm|毫米|cm)?",
        text)][:4]
    length, width, height = (dims + [80, 50, 30])[:3]
    shape = ("sphere" if "球" in text else
             "cylinder" if "圆柱" in text and "盒" not in text else "box")
    hole = "孔" in text or "洞" in text
    boss = "凸起" in text or "柱" in text
    scad_lines = ["// Local AI Studio 生成 · OpenSCAD 参数化模型",
                  f"length={length:g}; width={width:g}; "
                  f"height={height:g};", "$fn=64;", ""]
    if shape == "sphere":
        scad_lines.append(f"sphere(r={length / 2:g});")
    elif shape == "cylinder":
        scad_lines.append(f"cylinder(h={height:g}, r={length / 2:g});")
    else:
        body = f"cube([length, width, height], center=true);"
        if hole or boss:
            scad_lines.append("difference() {")
            scad_lines.append("  union() {")
            scad_lines.append(f"    {body}")
            if boss:
                scad_lines.append(
                    f"    translate([0,0,height/2]) "
                    f"cylinder(h=10, r={min(length, width) / 4:g});")
            scad_lines.append("  }")
            if hole:
                scad_lines.append(
                    f"  cylinder(h=height+30, "
                    f"r={min(length, width) / 8:g}, center=true);")
            scad_lines.append("}")
        else:
            scad_lines.append(body)
    scad = "\n".join(scad_lines) + "\n"
    blender = (
        "# Local AI Studio 生成 · Blender Python\n"
        "import bpy\n"
        "bpy.ops.object.select_all(action='SELECT')\n"
        "bpy.ops.object.delete()\n"
        f"bpy.ops.mesh.primitive_cube_add(size=1, location=(0,0,{height/20:g}))\n"
        "obj = bpy.context.active_object\n"
        f"obj.dimensions = ({length/10:g}, {width/10:g}, {height/10:g})\n"
        "# 导出 STL: bpy.ops.export_mesh.stl(filepath='model.stl')\n")
    return {"shape": shape, "dims": [length, width, height],
            "hole": hole, "boss": boss, "scad": scad,
            "blender": blender}


def format_model3d(report, lang="zh-CN", saved=""):
    out = [f"3D建模助手｜形状 {report['shape']}｜尺寸 "
           f"{report['dims'][0]:g}×{report['dims'][1]:g}×"
           f"{report['dims'][2]:g}"
           + ("｜带孔" if report["hole"] else "")
           + ("｜带凸起" if report["boss"] else ""),
           "\n## OpenSCAD 脚本\n```scad\n" + report["scad"] + "```",
           "\n## Blender 脚本\n```python\n" + report["blender"] + "```"]
    if saved:
        out.append(f"脚本已保存：{saved}")
    out.append("\n说明：助手类工具，生成参数化建模脚本；用 OpenSCAD/"
               "Blender 打开即可渲染导出 STL，不是文生网格大模型。")
    return "\n".join(out)


# --------------------------------------------------------------- AI 机器人编程助手
def robot_code(text):
    text = str(text or "").strip()
    if not text:
        raise ValueError("请描述机器人任务，例如：Arduino 小车，"
                         "超声波避障，两个直流电机")
    platform = ("ROS2" if "ros" in text.lower() else
                "MicroPython" if "micropython" in text.lower() or
                "esp32" in text.lower() else "Arduino")
    sensors = [s for s, keys in [
        ("超声波 HC-SR04", ("超声波", "避障", "测距")),
        ("红外循迹", ("循迹", "红外")),
        ("摄像头", ("摄像头", "视觉", "识别")),
        ("IMU 姿态", ("姿态", "陀螺", "imu")),
        ("编码器", ("编码器", "里程"))] if any(k in text.lower()
                                               for k in keys)]
    actuators = [a for a, keys in [
        ("直流电机×2", ("电机", "小车", "轮")),
        ("舵机", ("舵机", "机械臂", "云台")),
        ("步进电机", ("步进",))] if any(k in text for k in keys)]
    if platform == "Arduino":
        code = """// Local AI Studio 生成 · Arduino 避障小车骨架
const int TRIG=9, ECHO=10, IN1=4, IN2=5, IN3=6, IN4=7, ENA=3, ENB=11;
long distanceCm(){
  digitalWrite(TRIG,LOW); delayMicroseconds(2);
  digitalWrite(TRIG,HIGH); delayMicroseconds(10);
  digitalWrite(TRIG,LOW);
  return pulseIn(ECHO,HIGH,30000)/58;
}
void drive(int l,int r){
  digitalWrite(IN1,l>0); digitalWrite(IN2,l<0);
  digitalWrite(IN3,r>0); digitalWrite(IN4,r<0);
  analogWrite(ENA,abs(l)); analogWrite(ENB,abs(r));
}
void setup(){
  pinMode(TRIG,OUTPUT); pinMode(ECHO,INPUT);
  for(int p:{IN1,IN2,IN3,IN4}) pinMode(p,OUTPUT);
  Serial.begin(9600);
}
void loop(){
  long d=distanceCm();
  if(d>0 && d<25){ drive(-150,-150); delay(300); drive(150,-150); delay(350); }
  else drive(170,170);
  delay(50);
}
"""
    elif platform == "ROS2":
        code = """# Local AI Studio 生成 · ROS2 避障节点骨架
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist

class Avoid(Node):
    def __init__(self):
        super().__init__('avoid')
        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.create_subscription(LaserScan, '/scan', self.cb, 10)
    def cb(self, msg):
        front = min(msg.ranges[len(msg.ranges)//2-10:
                               len(msg.ranges)//2+10] or [9])
        cmd = Twist()
        if front < 0.35:
            cmd.angular.z = 0.8
        else:
            cmd.linear.x = 0.25
        self.pub.publish(cmd)

rclpy.init(); rclpy.spin(Avoid())
"""
    else:
        code = """# Local AI Studio 生成 · MicroPython (ESP32) 骨架
from machine import Pin, PWM
import time
trig = Pin(5, Pin.OUT); echo = Pin(18, Pin.IN)
def distance_cm():
    trig.off(); time.sleep_us(2); trig.on(); time.sleep_us(10)
    trig.off()
    t = time.ticks_us()
    while echo.value() == 0: pass
    start = time.ticks_us()
    while echo.value() == 1: pass
    return time.ticks_diff(time.ticks_us(), start) / 58
while True:
    print(distance_cm(), 'cm'); time.sleep(0.2)
"""
    safety = ["上电前核对电压/极性，电机电源与逻辑电源分开",
              "先架空轮子/限速测试，再落地运行",
              "加急停：按键或遥控一键停机",
              "传感器失效时默认停车，不全速直行",
              "锂电池用保护板，充电不离人"]
    return {"platform": platform, "sensors": sensors or ["（未识别，"
            "按任务补充）"], "actuators": actuators or ["（未识别）"],
            "code": code, "safety": safety}


def format_robot(report, lang="zh-CN", saved=""):
    out = [f"机器人编程助手｜平台 {report['platform']}",
           "传感器：" + "、".join(report["sensors"]),
           "执行器：" + "、".join(report["actuators"]),
           "\n## 代码骨架\n```\n" + report["code"] + "```",
           "\n## 安全清单"]
    out += [f"- [ ] {s}" for s in report["safety"]]
    if saved:
        out.append(f"\n代码已保存：{saved}")
    out.append("\n说明：助手类工具，生成代码骨架；接线与引脚按你的"
               "板子核对，先仿真/架空测试再上机。")
    return "\n".join(out)
