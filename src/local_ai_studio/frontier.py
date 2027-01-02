# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-aa82846e-f005999f
"""前沿助手五件套：AI 芯片设计 / AI 量子计算 / AI 脑机接口 /
AI 自动驾驶 / AI 新材料。

诚实标注为助手类：生成架构方案、代码骨架、流程与安全清单，
不冒充流片、量子硬件、医疗设备、道路自动驾驶或材料合成。
"""
import re

# --------------------------------------------------------------- AI 芯片设计助手
def chip_design(text):
    text = str(text or "").strip()
    if not text:
        raise ValueError("请描述芯片需求，例如：一个8位加法器，"
                         "带进位，时钟100MHz")
    bits_m = re.search(r"(\d+)\s*(?:位|bit)", text, re.I)
    bits = int(bits_m.group(1)) if bits_m else 8
    freq_m = re.search(r"(\d+(?:\.\d+)?)\s*(MHz|GHz)", text, re.I)
    freq = f"{freq_m.group(1)}{freq_m.group(2)}" if freq_m else "未指定"
    kind = ("加法器" if "加法" in text else
            "乘法器" if "乘法" in text else
            "计数器" if "计数" in text else
            "状态机" if "状态机" in text or "控制" in text else
            "通用逻辑模块")
    if kind == "加法器":
        body = (f"  assign {{cout, sum}} = a + b + cin;")
        ports = (f"  input  wire [{bits-1}:0] a, b,\n"
                 f"  input  wire cin,\n"
                 f"  output wire [{bits-1}:0] sum,\n"
                 f"  output wire cout")
    elif kind == "计数器":
        body = ("  always @(posedge clk or negedge rst_n)\n"
                "    if (!rst_n) count <= 0;\n"
                "    else if (en) count <= count + 1;")
        ports = (f"  input  wire clk, rst_n, en,\n"
                 f"  output reg  [{bits-1}:0] count")
    else:
        body = ("  always @(posedge clk or negedge rst_n)\n"
                "    if (!rst_n) dout <= 0;\n"
                "    else dout <= din;")
        ports = (f"  input  wire clk, rst_n,\n"
                 f"  input  wire [{bits-1}:0] din,\n"
                 f"  output reg  [{bits-1}:0] dout")
    verilog = (f"// Local AI Studio 生成 · {kind}骨架（助手类，"
               f"非流片设计）\n"
               f"module top #(\n  parameter WIDTH = {bits}\n) (\n"
               f"{ports}\n);\n{body}\nendmodule\n")
    flow = ["规格：接口/时序/功耗/面积目标先写清",
            "RTL：Verilog/SystemVerilog 写设计，lint 检查",
            "仿真：testbench 覆盖边界与随机向量",
            "综合：Yosys（开源）或厂商工具，看时序报告",
            "验证：形式验证/覆盖率，时钟域跨越检查",
            "后端：布局布线、DRC/LVS（需 PDK 与 EDA 授权）",
            "流片：MPW 拼车或厂商服务，成本与周期单独评估"]
    return {"kind": kind, "bits": bits, "freq": freq,
            "verilog": verilog, "flow": flow}


def format_chip(report, lang="zh-CN", saved=""):
    out = [f"芯片设计助手｜{report['kind']}｜{report['bits']} 位｜"
           f"目标频率 {report['freq']}",
           "\n## Verilog 骨架\n```verilog\n" + report["verilog"] + "```",
           "\n## 设计流程"]
    out += [f"{i}. {s}" for i, s in enumerate(report["flow"], 1)]
    if saved:
        out.append(f"\n代码已保存：{saved}")
    out.append("\n说明：助手类工具，生成 RTL 骨架与流程清单；"
               "流片需 PDK、EDA 授权与专业验证，不冒充流片/可投产设计。")
    return "\n".join(out)


# --------------------------------------------------------------- AI 量子计算助手
def quantum(text):
    text = str(text or "").strip()
    if not text:
        raise ValueError("请描述量子任务，例如：2量子比特贝尔态，"
                         "或用Grover搜索")
    qubits_m = re.search(r"(\d+)\s*(?:个)?量子比特|(\d+)\s*qubit",
                         text, re.I)
    qubits = int(qubits_m.group(1) or qubits_m.group(2)) \
        if qubits_m else 2
    qubits = min(max(qubits, 1), 20)
    algo = ("Grover 搜索" if "grover" in text.lower() or "搜索" in text
            else "贝尔态纠缠" if "贝尔" in text or "纠缠" in text
            else "量子傅里叶变换" if "傅里叶" in text or "qft" in
            text.lower() else "叠加态演示")
    if algo == "贝尔态纠缠":
        circuit = ("qc.h(0)\nqc.cx(0, 1)\nqc.measure([0, 1], [0, 1])")
    elif algo == "Grover 搜索":
        circuit = ("qc.h(range(n))\n"
                   "# Oracle: 标记目标态（按问题改写）\n"
                   "qc.cz(0, 1)\n"
                   "# Diffusion\nqc.h(range(n)); qc.x(range(n))\n"
                   "qc.cz(0, 1); qc.x(range(n)); qc.h(range(n))\n"
                   "qc.measure(range(n), range(n))")
    elif algo == "量子傅里叶变换":
        circuit = ("from qiskit.circuit.library import QFT\n"
                   "qc.append(QFT(n), range(n))\n"
                   "qc.measure(range(n), range(n))")
    else:
        circuit = ("qc.h(range(n))\nqc.measure(range(n), range(n))")
    code = f"""# Local AI Studio 生成 · Qiskit 骨架（助手类，本地模拟器运行）
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

n = {qubits}
qc = QuantumCircuit(n, n)
{circuit}
result = AerSimulator().run(qc, shots=1024).result()
print(result.get_counts())
"""
    notes = ["先用 AerSimulator 本地模拟，验证概率分布",
             "真机运行需云量子平台账号，排队与噪声都要算",
             "量子比特数增加，模拟内存指数增长（20 比特已很吃力）",
             "纠错仍是研究前沿，演示电路不等于实用加速"]
    return {"qubits": qubits, "algo": algo, "code": code,
            "notes": notes}


def format_quantum(report, lang="zh-CN", saved=""):
    out = [f"量子计算助手｜{report['algo']}｜{report['qubits']} 量子比特",
           "\n## Qiskit 代码\n```python\n" + report["code"] + "```",
           "\n## 说明"]
    out += [f"- {n}" for n in report["notes"]]
    if saved:
        out.append(f"\n代码已保存：{saved}")
    out.append("\n说明：助手类工具，生成模拟器代码骨架；"
               "不连接量子硬件，不承诺量子加速。")
    return "\n".join(out)


# --------------------------------------------------------------- AI 脑机接口助手
def bci(text):
    text = str(text or "").strip()
    if not text:
        raise ValueError("请描述脑机任务，例如：用EEG专注度控制"
                         "小车，8通道")
    channels_m = re.search(r"(\d+)\s*通道", text)
    channels = int(channels_m.group(1)) if channels_m else 8
    task = ("专注度估计" if "专注" in text else
            "运动想象分类" if "运动想象" in text or "想象" in text else
            "情绪识别" if "情绪" in text else "EEG 信号处理")
    code = f"""# Local AI Studio 生成 · EEG 处理骨架（助手类，非医疗设备）
import numpy as np
from scipy.signal import butter, filtfilt, welch

FS = 250          # 采样率 Hz，按你的设备改
CH = {channels}           # 通道数

def bandpass(x, lo=1.0, hi=40.0):
    b, a = butter(4, [lo/(FS/2), hi/(FS/2)], btype='band')
    return filtfilt(b, a, x, axis=-1)

def band_power(x, lo, hi):
    f, pxx = welch(x, FS, nperseg=FS*2)
    mask = (f >= lo) & (f <= hi)
    return pxx[..., mask].mean(axis=-1)

def features(epoch):  # epoch: (CH, samples)
    x = bandpass(epoch)
    theta = band_power(x, 4, 8)
    alpha = band_power(x, 8, 13)
    beta = band_power(x, 13, 30)
    return np.concatenate([theta, alpha, beta])

# 下一步：采集带标签数据 -> 划分训练/测试 -> LDA/SVM 分类
# 专注度粗估：beta / (theta + alpha)，须按个人基线校准
"""
    safety = ["只用非侵入式干电极/湿电极，禁止自制侵入式装置",
              "设备须电气隔离，市电供电时不贴电极",
              "结果是概率估计，不能作医疗诊断",
              "数据属敏感生理数据，本地保存、明示同意",
              "控制外设时加人工急停与超时自动停"]
    return {"channels": channels, "task": task, "code": code,
            "safety": safety}


def format_bci(report, lang="zh-CN", saved=""):
    out = [f"脑机接口助手｜{report['task']}｜{report['channels']} 通道",
           "\n## EEG 处理代码\n```python\n" + report["code"] + "```",
           "\n## 安全与伦理清单"]
    out += [f"- [ ] {s}" for s in report["safety"]]
    if saved:
        out.append(f"\n代码已保存：{saved}")
    out.append("\n说明：助手类工具，生成信号处理骨架；"
               "不是医疗设备，不做诊断结论。")
    return "\n".join(out)


# --------------------------------------------------------------- AI 自动驾驶助手
def autonomous_driving(text):
    text = str(text or "").strip()
    if not text:
        raise ValueError("请描述场景，例如：园区低速无人车，"
                         "激光雷达+摄像头，时速20公里")
    sensors = [s for s, keys in [
        ("激光雷达", ("激光雷达", "lidar")),
        ("摄像头", ("摄像头", "视觉", "相机")),
        ("毫米波雷达", ("毫米波", "雷达")),
        ("GNSS/RTK 定位", ("定位", "gps", "rtk", "北斗")),
        ("IMU", ("imu", "惯导"))] if any(k in text.lower()
                                         for k in keys)]
    speed_m = re.search(r"(\d+)\s*(?:公里|km/h)", text)
    speed = int(speed_m.group(1)) if speed_m else None
    architecture = [
        "感知：目标检测/跟踪/车道线，多传感器融合",
        "定位：GNSS+IMU+地图匹配，失效时降级停车",
        "预测：周围交通参与者轨迹预测",
        "规划：全局路径 + 局部避障，限速与安全距离硬约束",
        "控制：横向转向 + 纵向加减速，执行器冗余",
        "安全监控：看门狗、急停、远程接管、黑匣子日志",
    ]
    checklist = ["先仿真（CARLA 等）跑通场景库，再封闭场地测试",
                 "安全员全程在车，急停按钮物理可达",
                 "感知失效/定位丢失/通信中断都有降级策略",
                 "上路须取得测试牌照并遵守当地法规",
                 "数据记录完整，事故可追溯"]
    return {"sensors": sensors or ["（未识别，按场景补充）"],
            "speed": speed, "architecture": architecture,
            "checklist": checklist}


def format_driving(report, lang="zh-CN"):
    out = ["自动驾驶助手｜系统方案骨架",
           "传感器：" + "、".join(report["sensors"])
           + (f"｜目标时速 {report['speed']} km/h"
              if report["speed"] else ""),
           "\n## 系统架构"]
    out += [f"{i}. {a}" for i, a in enumerate(report["architecture"], 1)]
    out.append("\n## 安全清单")
    out += [f"- [ ] {c}" for c in report["checklist"]]
    out.append("\n说明：助手类工具，只给架构与安全清单；"
               "不是可上路的自动驾驶系统，测试须合规牌照与安全员。")
    return "\n".join(out)


# --------------------------------------------------------------- AI 新材料助手
_ELEMENTS = ("Li", "Na", "K", "Mg", "Ca", "Al", "Si", "Ti", "V", "Cr",
             "Mn", "Fe", "Co", "Ni", "Cu", "Zn", "Ga", "Ge", "Mo",
             "Sn", "W", "Pb", "C", "N", "O", "S", "P", "B", "F", "Cl")


def new_materials(text):
    text = str(text or "").strip()
    if not text:
        raise ValueError("请描述材料目标，例如：找一种轻质高强合金，"
                         "含铝镁，耐腐蚀")
    found = [e for e in _ELEMENTS
             if re.search(rf"\b{e}\b|{e}\d", text)]
    cn_map = {"铝": "Al", "镁": "Mg", "钛": "Ti", "铁": "Fe", "铜": "Cu",
              "镍": "Ni", "锂": "Li", "硅": "Si", "碳": "C", "锌": "Zn",
              "锰": "Mn", "钴": "Co"}
    for cn, sym in cn_map.items():
        if cn in text and sym not in found:
            found.append(sym)
    goals = [g for g, keys in [
        ("轻质", ("轻",)), ("高强", ("高强", "强度")),
        ("耐腐蚀", ("耐腐蚀", "防锈")), ("导电", ("导电",)),
        ("导热", ("导热", "散热")), ("储能", ("电池", "储能", "电极")),
        ("催化", ("催化",)), ("耐高温", ("耐高温", "高温"))]
        if any(k in text for k in keys)]
    matrix = []
    base = found or ["Al", "Mg"]
    for ratio in ("9:1", "8:2", "7:3"):
        matrix.append(f"{base[0]}-{base[1] if len(base) > 1 else 'X'} "
                      f"配比 {ratio}，熔炼→均匀化→轧制/时效")
    plan = ["文献调研：相图与已有体系，避开已知失效配比",
            "计算筛选：CALPHAD/DFT 估算相稳定性（需软件与数据库）",
            "小批制备：克级熔炼/烧结，记录工艺参数",
            "表征：XRD 物相、SEM 形貌、EDS 成分",
            "性能测试：拉伸/硬度/腐蚀/电化学，按目标选",
            "迭代：结果回填配比矩阵，贝叶斯优化下一批"]
    safety = ["粉末金属防火防爆，惰性气氛操作",
              "高温熔炼穿防护，废料按危废处理",
              "新化合物先查毒性数据表（SDS）再上手"]
    return {"elements": found, "goals": goals or ["（未识别目标）"],
            "matrix": matrix, "plan": plan, "safety": safety}


def format_materials(report, lang="zh-CN"):
    out = ["新材料助手｜研发方案骨架",
           "涉及元素：" + ("、".join(report["elements"]) or "未识别"),
           "性能目标：" + "、".join(report["goals"]),
           "\n## 配比矩阵（示例，须查相图修正）"]
    out += [f"- {m}" for m in report["matrix"]]
    out.append("\n## 研发流程")
    out += [f"{i}. {p}" for i, p in enumerate(report["plan"], 1)]
    out.append("\n## 安全清单")
    out += [f"- [ ] {s}" for s in report["safety"]]
    out.append("\n说明：助手类工具，给研发流程与筛选框架；"
               "配比为示例，合成前须查相图、SDS 并做小试。")
    return "\n".join(out)
