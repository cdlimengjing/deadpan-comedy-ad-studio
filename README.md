<div align="center">

<img src="docs/banner.jpg" width="100%" alt="deadpan-comedy-ad-studio · 冷幽默反转 AI 喜剧广告短片全流程 Skill">

# deadpan-comedy-ad-studio

**拍一支一本正经胡说八道、笑点卡到毫秒的 AI 喜剧广告短片。**

沉淀自 75 秒实拍样片《梦境牌 · 奇迹生发液》（**Kolbo AI `happy-wan-elements` + 本地 FFmpeg/Pillow `0 积分`包装**）。<br>
完整覆盖：**四幕冷幽默反转剧本 → Visual DNA 跨镜锁脸 → 4 秒外科级补拍 → 0 积分电影 L-cut 光流慢推 → 原音逐字中英双语字幕 → 克制轻落版与 2 秒黑屏署名**。<br>
任何 Agent 装上即可复现，脚本零硬编码路径，跨平台可用。

![Agent Skill](https://img.shields.io/badge/Agent-Skill-c9a35a?style=for-the-badge)
&nbsp;
![版本](https://img.shields.io/badge/版本-1.0.0-2b2b2b?style=for-the-badge)
&nbsp;
![实测成本](https://img.shields.io/badge/实拍实耗-1%2C384%20credits-4a5a63?style=for-the-badge)
&nbsp;
[![MIT](https://img.shields.io/badge/许可-MIT-4a7c59?style=for-the-badge)](LICENSE)

**简体中文** | [English](README.en.md)

[实拍样片画廊](#实拍样片画廊--梦境牌奇迹生发液) · [它解决什么痛点](#它帮你堵住哪-6-个翻车点) · [全链路架构](#一张图看懂五阶段工程架构) · [真实积分拆解](#真实积分拆解实测账单) · [快速开始](#快速开始)

</div>

---

## 实拍样片画廊 · 《梦境牌 · 奇迹生发液》

以下画面全部取自 `74.92s` / `1280×720` **真实成片**（`Created with kolbo.ai`），完整展示冷峻审讯 → 荒诞物证 → 反锁加好友反转 → 逆光长发圣光彩蛋与克制右下轻落版。

<p align="center">
  <a href="docs/frames/01_interrogation.jpg"><img width="49%" src="docs/frames/01_interrogation.jpg" alt="00:03 审讯室冷峻开场与逐字中英双语字幕"></a>
  <a href="docs/frames/02_hairy_phone.jpg"><img width="49%" src="docs/frames/02_hairy_phone.jpg" alt="00:27 荒诞长毛手机物证"></a>
  <br><sub>00:03　ACT I · 严肃审讯验真（原音逐字双语字幕）　　　／　　　00:27　ACT II · 荒诞物证加码（长毛手机）</sub>
</p>

<p align="center">
  <a href="docs/frames/03_door_lock.jpg"><img width="49%" src="docs/frames/03_door_lock.jpg" alt="00:45 4秒外科级补拍：阿强留在门内，门窗可见小王离开"></a>
  <a href="docs/frames/04_add_friend.jpg"><img width="49%" src="docs/frames/04_add_friend.jpg" alt="00:51 反转亮出梦境牌生发液与加好友链接"></a>
  <br><sub>00:45　ACT III · 4s 补拍修复（门内反锁逻辑闭环）　　　／　　　00:51　ACT III · 绝杀反转（中文瓶标原字清晰）</sub>
</p>

<p align="center">
  <a href="docs/frames/05_glow_up.jpg"><img width="49%" src="docs/frames/05_glow_up.jpg" alt="01:01 逆光百叶窗长发年轻化张队慢动作甩头"></a>
  <a href="docs/frames/06_deadpan_end.jpg"><img width="49%" src="docs/frames/06_deadpan_end.jpg" alt="01:10 结尾长毛搪瓷杯与右下角克制轻落版"></a>
  <br><sub>01:01　ACT IV · 秃顶→长发逆光圣光彩蛋　　　／　　　01:10　结尾实拍轻落版（无遮挡 · 零违和）</sub>
</p>

---

## 它帮你堵住哪 6 个翻车点

| 常见翻车点 | 本 Skill 的实测工程解法 |
| :--- | :--- |
| 开场音乐/表演就想逗人笑，观众提前走戏 | **四幕冷幽默公式**：前两幕按刑侦正剧拍足压迫感，绝不泄梗，反转才有核弹级反差 |
| 中间 3 秒穿模或关门把错的人关在门外 | **4 秒外科级补拍**（`64 cr` 替代 `288 cr` 整场重抽，**省 78% 积分**），配合静音窗 `0.03s` 三角交叉淡化无痕拼接 |
| 模型提前剧透商品，硬剪又切断台词 | **0 积分电影 L-cut + 光流慢推**：移除剧透画面，完整保留台词，用 `minterpolate` 慢动作 + `7%` 匀速慢推消除定格僵帧 |
| 用初稿写字幕导致台词与画面严重对不上 | **原音逐字核对铁律 + 锚点相对时间轴**：所有字幕挂在 `s1` / `s2` / `s3_p2` / `s3_p4` / `s4` 锚点上，改剪永不跑轴 |
| 喜剧结尾硬切 5 秒黑金广告屏，瞬间破功 | **实拍画面右下角轻落版 + 2s 纯黑极简水印卡**（`Created with kolbo.ai`），冷幽默气质拉满 |
| 换台电脑/环境就报错（字体、Windows 路径、代理） | 3 个脚本全部参数化、跨平台字体兜底，内置 Windows `@kolbo/mcp` 代理配置与 `libass` 转义避坑指南 |

---

## 一张图看懂五阶段工程架构

<p align="center">
  <img src="docs/architecture.svg" width="100%" alt="deadpan-comedy-ad-studio 五阶段工程架构与四道硬闸门">
</p>

---

## 真实积分拆解（实测账单）

以《梦境牌 · 奇迹生发液》（`16:9` / `720p` / `74.92s` 成片）为例：

| 环节 | 模型 / 工具 | 单价 | 实耗积分 |
| :--- | :--- | :--- | ---: |
| 角色母图（4 个 Visual DNA，含 1 版废弃重做） | `gpt-image-2.6-flare` / `edit` | `10` / `14 cr` | `58 cr` |
| 空镜场景母图（2 个，严禁带人） | `mirage-film-2` | `3 cr` | `6 cr` |
| 品牌与荒诞道具（4 个，含中文金字瓶标） | `gpt-image-2.6-flare` | `10 cr` | `40 cr` |
| 4 幕正片（`18s` × 4，原生对白与拟音） | `happy-wan-elements`（`720p`） | `288 cr` / 幕 | `1,152 cr` |
| Scene 03 外科级补拍（防穿模 `4s` + 门内反锁 `4s`） | `happy-wan-elements`（`720p`） | `64 cr` / 镜 | `128 cr` |
| L-cut、光流慢推、字幕、混音、水印与片尾包装 | 本地 FFmpeg + Pillow | `0 cr` | **`0 cr`** |
| **合计** | | | **`1,384 cr`** |

---

## 仓库目录结构

```text
deadpan-comedy-ad-studio/
├── SKILL.md                                        # Agent 核心入口（6 步标准工作流与铁律）
├── README.md / README.en.md                        # 中英文画廊说明
├── docs/
│   ├── banner.jpg                                  # 3 分屏电影感主视觉
│   ├── architecture.svg                            # 五阶段流程与四道硬闸门架构图
│   └── frames/                                     # 6 张真实成片实拍帧
├── references/
│   ├── four-act-comedy-script-formula.md           # 四幕冷幽默反转公式与平台合规词替换
│   ├── kolbo-dna-and-elements-sop.md               # Visual DNA 锁脸、Locked Intro 契约与代理/超时恢复
│   ├── surgical-repair-and-lcut-playbook.md        # 4s 外科级补拍、空间调度锁死与 L-cut 光流慢推
│   ├── bilingual-subtitles-and-audio-ducking.md    # 原音逐字双语字幕、ASS 排版、软字幕与侧链闪避
│   └── pitfalls-and-qa-gates.md                    # 10 个真实踩坑复盘与 4 道交付硬闸门
├── scripts/
│   ├── assemble_comedy_ad.py                       # manifest 驱动的一键合成与多版交付脚本
│   ├── build_subtitles.py                          # 锚点相对时间轴中英双语 SRT / ASS 生成器
│   └── package_video.py                            # 跨平台右上纯文字水印 + 2s 黑屏署名包装器
└── templates/
    ├── project.example.json                        # 完整项目清单模板
    └── subtitles.example.json                      # 18 句相对锚点双语字幕模板
```

---

## 快速开始

### 1. 安装到 Agent Skill 目录

```bash
# Antigravity / 通用 .agents 工作区
git clone https://github.com/cdlimengjing/deadpan-comedy-ad-studio.git .agents/skills/deadpan-comedy-ad-studio

# 或 Claude Code 全局目录
git clone https://github.com/cdlimengjing/deadpan-comedy-ad-studio.git ~/.claude/skills/deadpan-comedy-ad-studio
```

### 2. 本地环境依赖（0 积分后制管线）

- Python `3.10+` & `pip install pillow`
- 系统 `PATH` 可用的 `ffmpeg` / `ffprobe`（含 `libass`）

### 3. 一键合成三版母带

```bash
cp templates/project.example.json my_project/project.json
cp templates/subtitles.example.json my_project/subtitles.example.json

python scripts/assemble_comedy_ad.py --manifest my_project/project.json
```

执行后自动在 `outputs/` 产出三份成片 + 4 份独立字幕文件：
- **`*_packaged_720p.mp4`**：硬烧电影感中英双语字幕 + 右上角半透明水印 + 右下轻落版 + `2s` 纯黑屏 `Created with kolbo.ai` 落版
- **`*_clean_softsub_720p.mp4`**：干净母带 + 内嵌可切换 `简体中文` / `English` 双软字幕轨（`mov_text`）
- **`*_clean_720p.mp4`**：纯干净母带（无字幕/无水印/无片尾，便于进 ChatCut / 剪映 / Premiere 二次精剪）

---

## 致谢与合规声明

- 本仓库**不含任何原始视频文件、受版权保护的音频/配乐或个人密钥**，仅包含原创 Skill 方法论、通用 Python 工具脚本、JSON 模板与 6 张原创样片静态帧。
- 实拍样片《梦境牌 · 奇迹生发液》基于 **[kolbo.ai](https://kolbo.ai)** 创作；使用本 Skill 配合 Kolbo 生成的作品请在片尾保留 `Created with kolbo.ai` 标识。

## License

[MIT License](LICENSE) © 2026 李梦境AIGC (`cdlimengjing`)
