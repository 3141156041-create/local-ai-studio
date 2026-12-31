"""生成图标 PNG/ICO 与界面预览截图（服务器渲染，简约风格与窗口一致）。"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
FONT_B = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"


def font(size, bold=False):
    return ImageFont.truetype(FONT_B if bold else FONT, size)


def icon(size=512):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for y in range(size):  # 对角渐变近似
        t = y / size
        d.line([(0, y), (size, y)],
               fill=(int(56 + (37 - 56) * t), int(189 + (99 - 189) * t),
                     int(248 + (235 - 248) * t), 255))
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        [0, 0, size, size], radius=int(size * 0.226), fill=255)
    img.putalpha(mask)
    d = ImageDraw.Draw(img)
    s = size / 1024
    d.polygon([(400 * s, 330 * s), (700 * s, 512 * s), (400 * s, 694 * s)],
              fill=(255, 255, 255, 255))
    d.ellipse([(760 - 46) * s, (300 - 46) * s, (760 + 46) * s,
               (300 + 46) * s], fill=(255, 255, 255, 255))
    d.ellipse([(290 - 34) * s, (760 - 34) * s, (290 + 34) * s,
               (760 + 34) * s], fill=(255, 255, 255, 255))
    return img


def rr(d, box, r, **kw):
    d.rounded_rectangle(box, radius=r, **kw)


def sidebar(d, active="发现"):
    d.rectangle([0, 0, 228, 780], fill=(245, 245, 247))
    d.line([(228, 0), (228, 780)], fill=(229, 229, 231))
    ico = icon(62)
    # 由调用方贴图标
    d.text((92, 28), "本地AI工具箱", font=font(16, True), fill=(29, 29, 31))
    d.text((92, 54), "全部在本机运行", font=font(11), fill=(110, 110, 115))
    nav = ["发现", "创作", "视频剪辑", "图像", "音频", "效率办公",
           "记忆进化", "我的电脑"]
    y = 104
    for n in nav:
        if n == active:
            rr(d, [14, y - 6, 214, y + 30], 8, fill=(232, 232, 237))
        d.text((26, y), n, font=font(16, n == active), fill=(29, 29, 31))
        y += 44
    d.text((22, 700), "RTX 4060 · 8GB · RAM 40GB", font=font(12),
           fill=(110, 110, 115))
    d.text((22, 724), "进化等级 Lv.3 熟练", font=font(12),
           fill=(110, 110, 115))
    return ico


def card(d, x, y, name, desc, status, color):
    rr(d, [x, y, x + 330, y + 128], 14, outline=(229, 229, 231), width=1,
       fill=(255, 255, 255))
    d.text((x + 18, y + 16), name, font=font(19, True), fill=(29, 29, 31))
    d.text((x + 18, y + 50), desc, font=font(14), fill=(110, 110, 115))
    rr(d, [x + 18, y + 88, x + 18 + 14 * len(status) + 18, y + 114], 13,
       fill=(232, 232, 237))
    d.text((x + 28, y + 92), status, font=font(13), fill=color)
    rr(d, [x + 258, y + 86, x + 312, y + 116], 15, fill=(232, 232, 237))
    d.text((x + 272, y + 91), "打开", font=font(14, True), fill=(0, 113, 227))


def discover():
    img = Image.new("RGB", (1180, 780), (255, 255, 255))
    d = ImageDraw.Draw(img)
    ico = sidebar(d)
    img.paste(ico, (18, 20), ico)
    d.text((272, 34), "发现", font=font(32, True), fill=(29, 29, 31))
    d.text((272, 78), "为你推荐 · 已按本机硬件与已装模型适配",
           font=font(15), fill=(110, 110, 115))
    rr(d, [272, 112, 1136, 154], 10, fill=(245, 245, 247),
       outline=(229, 229, 231))
    d.text((288, 122), "搜索工具…", font=font(15), fill=(150, 150, 155))
    cards = [("AI漫剧", "故事→分镜→竖屏成片", "可用", (36, 138, 61)),
             ("AI生成视频", "本地文生视频", "需安装引擎", (178, 94, 9)),
             ("视频裁剪", "剪掉片头片尾、截片段", "可用", (36, 138, 61)),
             ("AI写作", "文案文章一键成稿", "可用", (36, 138, 61)),
             ("AI绘画", "本地文生图", "需安装引擎", (178, 94, 9)),
             ("提示词优化", "越用越准，记住你的风格", "可用", (36, 138, 61)),
             ("AI字幕", "口播稿生成SRT字幕", "可用", (36, 138, 61)),
             ("AI配音", "文案转语音旁白", "可用", (36, 138, 61)),
             ("文档问答", "本地知识库问答", "可用", (36, 138, 61))]
    for i, c in enumerate(cards):
        card(d, 272 + (i % 2) * 446, 178 + (i // 2) * 146, *c) \
            if i % 2 == 0 else card(d, 272 + 446, 178 + (i // 2) * 146, *c)
    img.save(ROOT / "screenshots" / "discover.png")


def evolve_page():
    img = Image.new("RGB", (1180, 780), (255, 255, 255))
    d = ImageDraw.Draw(img)
    ico = sidebar(d, active="记忆进化")
    img.paste(ico, (18, 20), ico)
    d.text((272, 34), "记忆进化", font=font(32, True), fill=(29, 29, 31))
    d.text((272, 78), "Lv.3 熟练 · 记忆、知识和反馈只存在本机，越用越懂你",
           font=font(15), fill=(110, 110, 115))
    stats = [("记忆", "12"), ("知识库", "48"), ("反馈", "26"),
             ("经验规则", "5")]
    for i, (k, v) in enumerate(stats):
        x = 272 + i * 170
        rr(d, [x, 120, x + 150, 205], 12, outline=(229, 229, 231))
        d.text((x + 18, 134), v, font=font(30, True), fill=(29, 29, 31))
        d.text((x + 18, 172), k, font=font(14), fill=(110, 110, 115))
    d.text((272, 240), "记忆", font=font(20, True), fill=(29, 29, 31))
    mems = ["· 我做AI漫剧，喜欢热血风格，竖屏9:16",
            "· 文案要短句、有钩子，不要套话",
            "· 主角叫陆野，废土题材"]
    for i, m in enumerate(mems):
        d.text((272, 282 + i * 34), m, font=font(16), fill=(80, 80, 85))
    rr(d, [272, 400, 980, 444], 10, outline=(229, 229, 231))
    d.text((288, 411), "记住我的偏好，例如：我喜欢…", font=font(15),
           fill=(150, 150, 155))
    rr(d, [996, 400, 1060, 444], 22, fill=(0, 113, 227))
    d.text((1018, 409), "+", font=font(20, True), fill=(255, 255, 255))
    d.text((272, 490), "知识库", font=font(20, True), fill=(29, 29, 31))
    rr(d, [272, 532, 1060, 640], 10, outline=(229, 229, 231))
    d.text((288, 546), "粘贴文档/笔记内容，自动入库，回答时自动引用…",
           font=font(15), fill=(150, 150, 155))
    img.save(ROOT / "screenshots" / "evolve.png")


def comic_page():
    img = Image.new("RGB", (1180, 780), (255, 255, 255))
    d = ImageDraw.Draw(img)
    ico = sidebar(d, active="创作")
    img.paste(ico, (18, 20), ico)
    d.text((272, 34), "‹ 返回", font=font(15, True), fill=(0, 113, 227))
    d.text((272, 70), "AI漫剧", font=font(32, True), fill=(29, 29, 31))
    d.text((272, 114), "故事→分集分镜→画面提示词→竖屏成片 · 模型 qwen2.5:7b",
           font=font(15), fill=(110, 110, 115))
    rr(d, [272, 150, 1136, 250], 10, outline=(229, 229, 231))
    d.text((288, 166), "少年守了十年废丹房，炉底镇着一位魔尊…",
           font=font(16), fill=(29, 29, 31))
    rr(d, [272, 266, 356, 306], 20, fill=(0, 113, 227))
    d.text((296, 275), "运行", font=font(15, True), fill=(255, 255, 255))
    rr(d, [368, 266, 488, 306], 20, fill=(232, 232, 237))
    d.text((388, 275), "优化提示词", font=font(15, True), fill=(0, 113, 227))
    rr(d, [272, 330, 1136, 700], 12, fill=(245, 245, 247))
    lines = ["第1格 | 少年站在废丹房门口，月光冷清 | 旁白：十年了",
             "第2格 | 炉底传来低沉声音 | 魔尊：小子，你终于来了",
             "第3格 | 少年握紧扫帚后退 | 陆野：谁在说话？！",
             "",
             "—— 已解析 10 格分镜，字幕已保存。",
             "出图后用「图片成片」合成竖屏漫剧。"]
    for i, line in enumerate(lines):
        d.text((292, 352 + i * 40), line, font=font(16), fill=(29, 29, 31))
    img.save(ROOT / "screenshots" / "comic-drama.png")


if __name__ == "__main__":
    ico = icon(512)
    ico.save(ROOT / "assets" / "icon.png")
    ico.save(ROOT / "assets" / "icon.ico",
             sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64),
                    (128, 128), (256, 256)])
    discover()
    evolve_page()
    comic_page()
    print("assets + screenshots done")
