"""以本地 Noto Sans SC 可变字体生成两页 A4 简历，体验链接与网页共用项目数据。"""
from io import BytesIO
from pathlib import Path
import json
import os

import qrcode
from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont as PdfFont
from reportlab.pdfgen.canvas import Canvas

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://xiaobing1103.github.io/liuli-resume-web/"
GITHUB = "https://github.com/xiaobing1103"
PROFILE = json.loads((ROOT / "src/profile.json").read_text("utf-8"))
PROJECTS = {p["id"]: p for p in json.loads((ROOT / "src/projects.json").read_text("utf-8"))}
FONT = Path(os.getenv("RESUME_FONT", "C:/Windows/Fonts/NotoSansSC-VF.ttf"))
WIDTH, HEIGHT = A4
LEFT, RIGHT = 39, WIDTH - 39
NAVY, INK, MUTED, TEAL, RULE = "#122c40", "#213b4e", "#486072", "#00736a", "#bed3dd"


def register_fonts():
    font = TTFont(FONT)
    glyphs = Path(__file__).read_text("utf-8") + "".join(p["title"] for p in PROJECTS.values())
    small = subset.Subsetter()
    small.populate(text=glyphs + PROFILE["contact"] + "".join(map(chr, range(32, 127))))
    small.subset(font)
    for weight in (400, 600, 750):
        face = instantiateVariableFont(font, {"wght": weight})
        name = f"NotoSansSC-{weight}"
        for record in face["name"].names:
            if record.nameID == 6:
                record.string = name.encode(record.getEncoding())
        buffer = BytesIO()
        face.save(buffer)
        buffer.seek(0)
        pdfmetrics.registerFont(PdfFont(str(weight), buffer))


def link(x, y, width, url, height=15):
    pdf.linkURL(url, (x, HEIGHT - y - 3, x + width, HEIGHT - y - 3 + height), relative=0, thickness=0)


def text(x, y, content, size=10.3, weight=400, color=INK, *, right=False, limit=RIGHT, url=None):
    font = str(weight)
    width = pdfmetrics.stringWidth(content, font, size)
    if right:
        x -= width
    if x < LEFT - .05 or x + width > limit + .05:
        raise ValueError(f"文字超出栏宽 {x+width:.1f} > {limit:.1f}，请缩短行文 {content}")
    pdf.setFillColor(HexColor(color))
    pdf.setFont(font, size)
    pdf.drawString(x, HEIGHT - y, content)
    if url:
        link(x, y, width, url, size + 5)
    return x + width


def line(y, x=LEFT, end=RIGHT, color=RULE, thickness=.55):
    pdf.setStrokeColor(HexColor(color))
    pdf.setLineWidth(thickness)
    pdf.line(x, HEIGHT - y, end, HEIGHT - y)


def external(right, y, title, url):
    end = text(right - 12, y, title, 9, 600, TEAL, right=True)
    pdf.setStrokeColor(HexColor(TEAL))
    pdf.setLineWidth(.85)
    x, top = end + 6, HEIGHT - y + 5.8
    pdf.line(x, top - 5.6, x + 5.6, top)
    pdf.line(x + .7, top, x + 5.6, top)
    pdf.line(x + 5.6, top, x + 5.6, top - 4.9)
    length = pdfmetrics.stringWidth(title, "600", 9) + 12
    link(right - length, y, length, url)


def section(y, title):
    pdf.setFillColor(HexColor(TEAL))
    pdf.rect(LEFT, HEIGHT - y - .6, 2.7, 12.5, fill=1, stroke=0)
    end = text(LEFT + 11, y, title, 13.6, 750, NAVY)
    line(y - 4, end + 14)


def bullet(y, content, size=10.3):
    pdf.setFillColor(HexColor(TEAL))
    pdf.circle(LEFT + 3, HEIGHT - y + size * .34, 1.32, fill=1, stroke=0)
    text(LEFT + 14, y, content, size)


def footer(n):
    line(789)
    text(LEFT, 809, "在线作品集", 8.8, 600, TEAL)
    end = text(93, 809, SITE.removeprefix("https://"), 9, 400, MUTED)
    link(LEFT, 809, end - LEFT + 5, SITE)
    text(RIGHT - 27, 809, f"0{n}", 10, 750, TEAL, right=True)
    text(RIGHT, 809, "/  02", 9.2, 400, MUTED, right=True)
    pdf.showPage()


def heading(key, y, title, tech, compact=False):
    url = SITE + "projects/" + key + "/"
    end = text(LEFT, y, title, 11.4 if compact else 14, 750, NAVY, url=url, limit=RIGHT - 135)
    external(RIGHT, y - .4, "查看案例", url)
    if compact:
        text(end + 13, y - .2, tech, 9.1, 400, MUTED, limit=RIGHT - 58)
    else:
        text(LEFT, y + 17, tech, 9.5, 600, TEAL)
    if key in ("lumenwilds", "english"):
        demo = next(item["url"] for item in PROJECTS[key]["links"] if item.get("primary"))
        external(RIGHT - 66, y - .4, "在线试玩" if key == "lumenwilds" else "在线体验", demo)


def profile():
    text(LEFT, 65, "刘立", 32, 750, NAVY)
    pdf.setFillColor(HexColor("#00a594"))
    pdf.circle(109, HEIGHT - 62, 3, fill=1, stroke=0)
    pdf.setStrokeColor(HexColor(RULE))
    pdf.line(126, HEIGHT - 43, 126, HEIGHT - 65)
    text(142, 62.5, "高级前端开发工程师", 17, 600, NAVY)
    text(LEFT, 91, "广州", 10.5, 600)
    text(66, 91, "·", 10.5, 600, TEAL)
    text(76.5, 91, "已离职", 10.5)
    pdf.setStrokeColor(HexColor(RULE))
    pdf.line(120, HEIGHT - 82, 120, HEIGHT - 92)
    text(133.5, 91, "github.com/xiaobing1103", 10.4, 600, TEAL, url=GITHUB)
    pdf.line(277, HEIGHT - 82, 277, HEIGHT - 92)
    text(290, 91, f"联系方式 {PROFILE['contact']}", 10.4, 600, TEAL, limit=470)
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=0)
    qr.add_data(SITE)
    qr.make(fit=True)
    grid = qr.get_matrix()
    cell = 68 / len(grid)
    pdf.setFillColor(HexColor(NAVY))
    for row, cells in enumerate(grid):
        for col, dark in enumerate(cells):
            if dark:
                pdf.rect(LEFT + 447 + col * cell, HEIGHT - 28 - (row + 1) * cell,
                         cell + .025, cell + .025, stroke=0, fill=1)
    text(497.5, 113, "在线作品集", 9, 600, TEAL)
    link(486, 114, 68, SITE, 91)
    text(LEFT, 118, "2019 年起从事前端开发，交付企业后台、移动应用和电商项目。", 10.6)
    text(LEFT, 136, "主导过 AI 对话应用的跨端迁移，近期在 React 和 Vue 项目中推进名片预览组件复用。", 10.6)
    line(154, color=NAVY, thickness=1.5)
    section(181, "工作经历")
    jobs = [
        ("2025.11 - 2027.01.31", "广州天码汇科有限公司", "高级前端开发工程师"),
        ("2023.10 - 2025.11", "中山市域方科技有限公司", "高级前端开发工程师"),
        ("2023.02 - 2023.06", "广州红帆科技有限公司", "中级前端开发工程师（短期项目）"),
        ("2020.12 - 2022.11", "和合信诺大数据有限公司", "中级前端开发工程师"),
        ("2019.03 - 2020.11", "长沙神漫文化有限公司", "初级前端开发工程师"),
    ]
    for i, (dates, company, role) in enumerate(jobs):
        y = 208 + i * 25.6
        if i:
            line(y - 15.5)
        text(LEFT, y, dates, 10, 400, MUTED, limit=155)
        text(159, y, company, 10.6, 600, NAVY)
        text(RIGHT, y, role, 10.1, right=True)
    section(346, "教育与语言")
    text(LEFT, 365.5, "湖南网络工程职业学院", 10.6, 600, NAVY)
    text(159, 365.5, "专科", 10.1)
    text(RIGHT, 365.5, "日语水平相当于 N2", 10.1, right=True)
    text(LEFT, 384.5, "深圳大学", 10.6, 600, NAVY)
    text(159, 384.5, "视觉传达设计 · 本科", 10.1)
    section(407, "技术能力")
    skills = [
        ("前端与架构", "TypeScript、React、Vue 2 / 3、Angular、qiankun、Vite、Webpack"),
        ("跨端与图形", "Expo、React Native、uni-app、Electron、Three.js、WebGL 2、Canvas、Konva、Liquid"),
        ("测试与交付", "Playwright、Docker、Jenkins、Nginx"),
        ("服务与数据", "Node.js、Spring Boot、MySQL、SQLite、Python"),
    ]
    for i, (label, terms) in enumerate(skills):
        y = 432 + i * 20.5
        text(LEFT, y, label, 10.1, 600, TEAL)
        text(121, y, terms, 10.1)
    section(530, "近期项目")
    recent = [
        ("preview", "TekMark 名片模板预览组件库", "React  /  Vue 3  /  npm",
         "将团队模板与成员自定义内容按字段合并，区分缺失值、空值和旧字段，让各端按同一规则展示名片。",
         "将预览组件发布到公司 npm 仓库，React 端直接引入，Vue 3 后台用 createRoot 挂载。"),
        ("personal", "TekMark 个人名片端", "Expo  /  React Native  /  Playwright",
         "区分登录状态与入团进度，保留待处理邀请，让用户完成邮箱校验或多因素认证后能继续加入团队。",
         "用 Playwright 测试 Web 端登录后发现邀请、拒绝邀请、验证中断后恢复等场景。"),
        ("shopify", "TekMark Shopify 商城", "Shopify  /  Liquid  /  Canvas",
         "用 Liquid 和 JSON 模板组合商品区块，让运营人员按商品类型配置普通款和定制款的详情页。",
         "把名片定制画布与购买表单分开，保留商品规格和库存状态，确保用户编辑后可继续加购。"),
    ]
    for i, (key, title, tech, first, second) in enumerate(recent):
        y = 559 + 81 * i
        if i:
            line(y - 21)
        heading(key, y, title, tech, True)
        bullet(y + 19, first, 9.9)
        bullet(y + 36.9, second, 9.9)
    footer(1)


def experience():
    text(LEFT, 62, "项目经历", 24.5, 750, NAVY)
    text(RIGHT, 58, "刘立    /    高级前端开发工程师", 10.2, 600, MUTED, right=True)
    line(82, color=NAVY, thickness=1)
    cases = [
        ("ai", "边界 AI 多端应用", "React  /  TypeScript  /  Zustand  /  SSE  /  WebSocket",
         "主导 Android 原生应用向多端迁移的前端方案，参与 Web、iOS 和微信小程序交付。",
         "将模型调用、会话状态与界面交互分开，各端复用对话逻辑，分别适配输入区和长消息展示。",
         "将 SSE 和 WebSocket 的增量消息转为统一事件，在会话层逐段合并同一条回答。",
         "收到完成或异常信号后，结束当前回复并重新启用输入框。"),
        ("cmb", "招商银行金融合规平台", "Angular  /  Vue  /  qiankun  /  ng-zorro",
         "参与监督检查、监管评价和违规积分模块开发，为多个业务表单封装机构树组件。",
         "用户可按机构代码搜索和展开下级节点，选择范围由当前账号的权限决定。",
         "维护微前端基座与子应用之间的消息传递，协调全局弹窗和登录失效处理。",
         "参与将合规培训迁移到 Vue H5，适配移动端机构选择、视频学习和进度记录。"),
        ("pdm", "惠生 BOM 与船舶 PDM", "Vue 3  /  Canvas  /  Konva",
         "开发电缆线拉放册模块，将船体坐标换算为画布坐标，绘制设备与电缆走向。",
         "设备和线路共用原点、方向和比例规则，用电缆起止点和已知设备位置核对绘制结果。",
         "参与旧后台从 Vue 2 到 Vue 3 的迁移，把表格查询、分页和请求状态提取为 Hooks。",
         "用 JSON 配置结构相似的表单，各页面保留特有的业务规则和交互。"),
        ("lumenwilds", "萤境 · Lumenwilds", "个人项目    /    Three.js  /  TypeScript  /  WebGL 2  /  WebSocket",
         "开发斜俯视 3D 动作游戏，实现蓄力贯射、举盾反击等 7 种武器机制，设计 28 个专属技能与 8 张地图。",
         "按相机朝向换算移动方向，统一键鼠与触屏瞄准。通过独立工作台调整施法距离、范围和冷却。",
         "战斗按 60 Hz 固定步长推进，用空间网格筛选碰撞对象，按渲染耗时动态调整分辨率。",
         "清场时冻结机关与残留攻击，避免选择奖励时掉血。用固定随机种子验证 7 名角色均可通过全部 8 关。"),
        ("english", "英语备考网", "个人项目    /    React  /  TypeScript  /  Node.js  /  SQLite",
         "独立开发并部署在线备考网站。服务端保存试卷快照与截止时间，刷新后校准倒计时并恢复作答。",
         "自动保存和交卷按顺序执行，以版本号拒绝其他页面的过期写入，保留当前输入供用户核对。",
         "根据单词熟悉程度调整复习间隔，每日先安排到期词汇，再补充新词。",
         "导入题库和词书时先预览并校验数据，再通过事务写入，避免只保存部分记录。"),
        ("wqsf", "万企商服通", "个人项目    /    uni-app  /  Vue  /  Spring Boot  /  MySQL",
         "开发客户 H5、管理后台和服务端接口，支持报单、审核、补件与归档。",
         "审核退回后，系统根据单据状态恢复补件入口，客户可在原单上补交资料并保留历史记录。",
         "维护 OpenAPI 接口定义，按角色核对附件预览、批量打包和 Excel 导出的权限范围。",
         "分别以客户和运营人员的身份验证网页版的操作流程，完成多角色验收与部署联调。"),
    ]
    for i, (key, title, tech, *lines) in enumerate(cases):
        y = 107 + 116 * i
        if i:
            line(y - 19)
        heading(key, y, title, tech)
        for j, (dy, content) in enumerate(zip((34, 49, 66.5, 81.5), lines)):
            if j % 2 == 0:
                bullet(y + dy, content)
            else:
                text(LEFT + 14, y + dy, content)
    footer(2)


if __name__ == "__main__":
    register_fonts()
    output = ROOT / "public/resume.pdf"
    pdf = Canvas(str(output), pagesize=A4, pageCompression=1)
    pdf.setTitle("刘立 | 高级前端开发工程师")
    pdf.setAuthor("刘立")
    pdf.setCreator("刘立")
    pdf.setSubject("前端开发工作经历及项目案例")
    profile()
    experience()
    pdf.save()
    print(f"已生成两页简历 {output}")
