<div align="center">

<img src="docs/banner.jpg" width="100%" alt="deadpan-comedy-ad-studio · 通用冷幽默反转 AI 喜剧广告短片全流程 Skill">

# deadpan-comedy-ad-studio

**适用于任意品类、任意 AI 工具栈的冷幽默反转喜剧广告短片全流程 Agent Skill。**

《梦境牌 · 奇迹生发液》只是它的 **参考样片 #1**——本 Skill 真正沉淀的是一套**可复用、可迁移、零硬编码**的导演与工程体系：<br>
让**任何 AI Agent** 一读就知道：**要拍什么四幕结构 → 缺哪 10 类资产槽位 → 能用哪些工具替代 → 怎么省 78% 重抽成本修 bug → 怎么 0 成本本地收尾交付。**

![Agent Skill](https://img.shields.io/badge/Agent-Skill-c9a35a?style=for-the-badge)
&nbsp;
![版本](https://img.shields.io/badge/版本-1.1.0-2b2b2b?style=for-the-badge)
&nbsp;
![适用工具](https://img.shields.io/badge/工具链-Kolbo%20·%20Veo%20·%20Seedance%20·%20Kling-4a5a63?style=for-the-badge)
&nbsp;
[![MIT](https://img.shields.io/badge/许可-MIT-4a7c59?style=for-the-badge)](LICENSE)

**简体中文** | [English](README.en.md)

[10 资产槽位清单](#开拍前需要准备哪些资产与素材10-槽位清单) · [工具链解耦适配](#工具链解耦适配表换任何-ai-都能跑) · [6 大品类复刻蓝图](#6-大品类跨行业复刻蓝图) · [五阶段架构](#五阶段工程架构) · [参考样片 #1](#参考样片-1--梦境牌奇迹生发液) · [快速开始](#快速开始)

</div>

---

## 开拍前需要准备哪些资产与素材？（10 槽位清单）

无论你想卖**眼霜、去渍喷雾、降噪耳机、定型喷雾还是枕头**，任何 AI Agent 开工前只需按下面 10 个视觉槽位 + 音频/字幕准备齐素材即可开拍（详细规范见 [universal-asset-and-tooling-blueprint.md](references/universal-asset-and-tooling-blueprint.md)）：

| 类别 | 槽位 Token | 数量 | 作用与硬性规范 |
| :--- | :--- | :---: | :--- |
| **角色** | `@CHAR_A_BEFORE` | 1 | **带核心痛点的权威角色**（脱发/黑眼圈/污渍/乱发等），中性灰底多角度设定图（`2K`, `16:9`） |
| **角色** | `@CHAR_A_AFTER` | 1 | **基于 `@CHAR_A_BEFORE` 图生图编辑派生**（严禁重新文生图！锁死骨相与制服，只做夸张逆袭焕新） |
| **角色** | `@CHAR_B_FOIL` | 1 | 一本正经的副手/新人/捧哏，负责推进剧情与 Act IV 石化掉东西 |
| **角色** | `@CHAR_C_CATALYST` | 1 | 无辜当事人/嫌疑人/路人，把产品离谱副作用当日常 |
| **场景** | `@LOC_PRESSURE` | 1 | 高压严肃**空镜**（审讯室/急诊室/金库/风洞/营房），冷暗光，**严禁带人** |
| **场景** | `@LOC_PAYOFF` | 1 | 暖金广告感**空镜**（阳光百叶窗办公室/奢华光厅），与前段强反差，**严禁带人** |
| **道具** | `@PROP_HERO_PRODUCT` | 1 | 主推商品主图（`2K`，中文/外文标签逐字肉眼核对无错字），**Act III 前严禁露面！** |
| **道具** | `@PROP_ABSURD_1` | 1 | Act II 荒诞副作用物证 1（写实质感，绝不做廉价卡通特效） |
| **道具** | `@PROP_ABSURD_2` | 1 | Act II 荒诞副作用物证 2（比道具 1 更离谱，层层加码） |
| **道具** | `@PROP_EASTER_EGG` | 1 | Act IV 悄悄摆在 `@CHAR_A_AFTER` 手边的同款副作用彩蛋物证 |

**配套非视觉素材**：
- **视频原声规范**：生成视频时**严禁自带 AI BGM**，仅留干声对白 + 原生拟音；
- **可选配乐**：严肃悬疑底乐 / 反转音效 / Act IV 圣光彩蛋曲（也支持留空干声，交由创作者在剪映 / ChatCut / Premiere 自配）；
- **字幕文件**：基于实拍音频逐字听写，挂在 `s1` / `s2` / `s3` / `s4` 命名锚点上（模板见 `templates/subtitles.generic.json`）；
- **本地依赖（`0` 成本）**：Python `3.10+`、`Pillow`、`ffmpeg` / `ffprobe`（含 `libass`）。

---

## 工具链解耦适配表（换任何 AI 都能跑）

| 生产环节 | 方案 A · Kolbo AI 一站式 | 方案 B · Google Flow / Gemini | 方案 C · Seedance / Kling / Hailuo | 方案 D · 本地 / 剪辑软件 |
| :--- | :--- | :--- | :--- | :--- |
| **角色 / 道具设定图** | `gpt-image-2.6-flare` (`2K`) | Nano Banana 2 / 3 | 任意支持清晰文字的 `2K` 文生图 | 实拍产品图 / 摄影图 |
| **前后状态编辑（`BEFORE → AFTER`）** | `gpt-image-2.6-flare/edit` | Nano Banana Edit | GPT Image Edit / Flux Kontext | Photoshop / ComfyUI |
| **空镜场景母图** | `mirage-film-2` | Nano Banana（强调 empty） | 任意写实文生图 | 真实空镜照片 |
| **多镜对白视频生成** | `happy-wan-elements`（原生对白） | Veo 3.1 / Omni Flash | Seedance 2.5 / Kling / Hailuo（无语音模型补 TTS+口型） | — |
| **3–4 秒外科级单镜补拍** | `happy-wan-elements` (`4s`) | Veo 3.1 单镜重抽 | 单镜图生/多参考生成 | — |
| **L-cut / 光流慢推 / 字幕 / 包装** | 可选 Kolbo Review 审片 | — | — | **本仓库自带 Python + FFmpeg + Pillow**（可选 ChatCut / 剪映 / Premiere / DaVinci 接力） |

---

## 6 大品类跨行业复刻蓝图

| 品类 | 高压场景 `@LOC_PRESSURE` | `@CHAR_A_BEFORE → AFTER` | 递进荒诞道具 (`1` / `2` / `EGG`) | Act III 反转台词方向 |
| :--- | :--- | :--- | :--- | :--- |
| **生发液** *（参考样片 #1）* | 冷暗审讯室 | 秃顶严厉队长 → 年轻飘逸长发 | 长毛手机 / 长毛保温杯 / 长毛搪瓷杯 | “案子结了！好友加上，链接发我！” |
| **去黑眼圈眼霜** | 急诊 ICU 隔离室 | 熊猫眼熬夜主任 → 发光电眼男神 | 眼睛发光的熊猫玩偶 / 泛白光黑咖啡杯 / 亮瞎手术灯 | “准你出院！先把链接发我！” |
| **强力去渍喷雾** | 博物馆失窃金库 | 咖啡渍风衣探长 → 亮白无瑕风衣 | 被擦没的文身 / 变空白的护照页 / 隐形洁净马克杯 | “误报！顺便问问能去红油不？” |
| **主动降噪耳机** | 拆弹指挥地堡 | 被吵疯吼叫队长 → 禅定飘逸大师 | 张嘴无声的尖叫鸡 / 震动无声的铜闹钟 / 静音玩具狗 | “解除警报！出门前先借我戴五秒！” |
| **强力定型发胶** | 航空风洞实验室 | 被吹乱的工程师 → 纹丝不动大背头 | 钢化尖刺画笔 / 飓风中笔直蒲公英 / 吹不倒铅笔 | “测试通过！你到底按了几泵？” |
| **云朵零压枕头** | 严格军事营房内务 | 落枕黑脸教官 → 舒展容光焕发 | 裹丝绸的软砖头 / 软塌水泥哑铃 / 牛角包头盔 | “解散！不说出填充物谁也别出院！” |

---

## 五阶段工程架构

<p align="center">
  <img src="docs/architecture.svg" width="100%" alt="deadpan-comedy-ad-studio 通用五阶段工程架构与四道硬闸门">
</p>

---

## 参考样片 #1 · 《梦境牌 · 奇迹生发液》

以下 6 帧取自使用本方法论实拍的 `74.92s` / `1280×720` 参考样片（**`Kolbo AI happy-wan-elements` + 本地 FFmpeg `0 积分`包装**，总实耗 **`1,384 credits`**，其中 2 次 4 秒外科级补拍仅花 `128 cr`，比整场重抽节省约 `78%`；片尾署名 `Created with kolbo.ai`）：

<p align="center">
  <a href="docs/frames/01_interrogation.jpg"><img width="49%" src="docs/frames/01_interrogation.jpg" alt="00:03 审讯室冷峻开场与逐字中英双语字幕"></a>
  <a href="docs/frames/02_hairy_phone.jpg"><img width="49%" src="docs/frames/02_hairy_phone.jpg" alt="00:27 荒诞长毛手机物证"></a>
  <br><sub>00:03　ACT I · 严肃开场（@LOC_PRESSURE + @CHAR_A_BEFORE）　　／　　00:27　ACT II · 荒诞物证（@PROP_ABSURD_1）</sub>
</p>

<p align="center">
  <a href="docs/frames/03_door_lock.jpg"><img width="49%" src="docs/frames/03_door_lock.jpg" alt="00:45 4秒外科级补拍修复门内外逻辑"></a>
  <a href="docs/frames/04_add_friend.jpg"><img width="49%" src="docs/frames/04_add_friend.jpg" alt="00:51 反转亮出主推商品与加好友要求"></a>
  <br><sub>00:45　ACT III · 4s 补拍修复（门内外调度闭环）　　／　　00:51　ACT III · 反转揭晓（@PROP_HERO_PRODUCT）</sub>
</p>

<p align="center">
  <a href="docs/frames/05_glow_up.jpg"><img width="49%" src="docs/frames/05_glow_up.jpg" alt="01:01 暖金逆光长发年轻化张队"></a>
  <a href="docs/frames/06_deadpan_end.jpg"><img width="49%" src="docs/frames/06_deadpan_end.jpg" alt="01:10 彩蛋道具与右下角克制轻落版"></a>
  <br><sub>01:01　ACT IV · 逆光焕新（@LOC_PAYOFF + @CHAR_A_AFTER）　　／　　01:10　结尾彩蛋与轻落版（@PROP_EASTER_EGG）</sub>
</p>

---

## 快速开始

### 1. 安装 Skill

```bash
# Antigravity / 通用 .agents 工作区
git clone https://github.com/cdlimengjing/deadpan-comedy-ad-studio.git .agents/skills/deadpan-comedy-ad-studio

# 或 Claude Code 全局目录
git clone https://github.com/cdlimengjing/deadpan-comedy-ad-studio.git ~/.claude/skills/deadpan-comedy-ad-studio
```

### 2. 复制通用空白模板，替换成你的任意品牌与素材

```bash
cp templates/project.generic.json my_project/project.json
cp templates/subtitles.generic.json my_project/subtitles.generic.json

# 依赖：Python 3.10+, pip install pillow, ffmpeg/ffprobe (含 libass)
python scripts/assemble_comedy_ad.py --manifest my_project/project.json
```

运行后自动输出三份母带 + 4 份独立字幕文件：
- **`*_packaged_<H>p.mp4`**：硬烧中英双语 ASS 字幕 + 右上纯文字水印 + 右下轻落版 + `2s` 黑屏署名落版
- **`*_clean_softsub_<H>p.mp4`**：干净母带 + 内嵌可切换 `简体中文` / `English` 双软字幕轨（`mov_text`）
- **`*_clean_<H>p.mp4`**：纯干净母带（便于进 ChatCut / 剪映 / Premiere / DaVinci 二次配乐精剪）

---

## 仓库目录结构

```text
deadpan-comedy-ad-studio/
├── SKILL.md                                           # 通用 10 资产清单、工具矩阵与 6 步工作流
├── README.md / README.en.md                           # 中英文说明
├── docs/                                              # 主视觉、通用架构图与参考样片 #1 静态帧
├── references/
│   ├── universal-asset-and-tooling-blueprint.md       # 10 槽位规范、6 大品类蓝图与工具链适配表
│   ├── four-act-comedy-script-formula.md              # 通用四幕冷幽默公式与平台合规规则
│   ├── kolbo-dna-and-elements-sop.md                  # Kolbo AI 后端实操 SOP（选配参考）
│   ├── surgical-repair-and-lcut-playbook.md           # 4s 外科级补拍与 0 成本 L-cut 光流慢推
│   ├── bilingual-subtitles-and-audio-ducking.md       # 原音逐字双语字幕、ASS 排版与侧链闪避
│   └── pitfalls-and-qa-gates.md                       # 10 个真实踩坑复盘与 4 道交付硬闸门
├── scripts/
│   ├── assemble_comedy_ad.py                          # manifest 驱动通用合成脚本
│   ├── build_subtitles.py                             # 锚点相对时间轴双语字幕生成器
│   └── package_video.py                               # 跨平台水印与 2s 黑屏署名包装器
└── templates/
    ├── project.generic.json                           # 通用空白项目模板（任意品类）
    ├── subtitles.generic.json                         # 通用四幕双语字幕骨架
    ├── project.example.json                           # 参考样片 #1 实测清单
    └── subtitles.example.json                         # 参考样片 #1 实测 18 句字幕
```

## 致谢与合规声明

- 本仓库**不含任何原始视频文件、受版权保护的音频/配乐或个人密钥**。
- 参考样片 #1《梦境牌 · 奇迹生发液》基于 **[kolbo.ai](https://kolbo.ai)** 创作；若你选用 Kolbo 后端生成作品，请在片尾保留 `Created with kolbo.ai` 标识。

## License

[MIT License](LICENSE) © 2026 李梦境AIGC (`cdlimengjing`)
