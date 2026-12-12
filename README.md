# Minecraft Server Playbook

**Minecraft 模组战争服务器开发手册**

从设计玩家交易、阵营和科技树，到制作机甲、排查联机故障和优化服务器，本手册用 **12 篇教程** 介绍如何借助 AI 开发模组战争服。每篇都配有一个可单独使用的 Skill、四段提示词和一个能在本地运行的示例。

[上手指南](START.md) · [跨系统联调示例](INTEGRATION.md) · [测试记录模板](templates/acceptance.md)

## 目录

| 专题 | 主要内容 | 配套资料 |
| --- | --- | --- |
| [01 服务器经济](.agents/skills/mc-economy/references/guide.md) | 商品定价、货币发行与回收、玩家交易、银行与拍卖 | [Skill](.agents/skills/mc-economy/SKILL.md) · [提示词](.agents/skills/mc-economy/references/prompts.md) · [示例](.agents/skills/mc-economy/scripts/demo.py) |
| [02 阵营战争](.agents/skills/mc-factions/references/guide.md) | 成员权限、领地管理、据点计分与奖励 | [Skill](.agents/skills/mc-factions/SKILL.md) · [提示词](.agents/skills/mc-factions/references/prompts.md) · [示例](.agents/skills/mc-factions/scripts/demo.py) |
| [03 科技与工业](.agents/skills/mc-industry/references/guide.md) | 研究分支、配方依赖、设备供能与生产流程 | [Skill](.agents/skills/mc-industry/SKILL.md) · [提示词](.agents/skills/mc-industry/references/prompts.md) · [示例](.agents/skills/mc-industry/scripts/demo.py) |
| [04 机甲制作](.agents/skills/mc-mech/references/guide.md) | 外形设计、骨骼绑定、动作与驾驶视角 | [Skill](.agents/skills/mc-mech/SKILL.md) · [提示词](.agents/skills/mc-mech/references/prompts.md) · [示例](.agents/skills/mc-mech/scripts/demo.py) |
| [05 大型载具](.agents/skills/mc-vehicles/references/guide.md) | 多人乘坐、位置同步、独立舱室与进出权限 | [Skill](.agents/skills/mc-vehicles/SKILL.md) · [提示词](.agents/skills/mc-vehicles/references/prompts.md) · [示例](.agents/skills/mc-vehicles/scripts/demo.py) |
| [06 RPG 成长](.agents/skills/mc-rpg/references/guide.md) | 等级成长、技能解锁、装备属性与形态切换 | [Skill](.agents/skills/mc-rpg/SKILL.md) · [提示词](.agents/skills/mc-rpg/references/prompts.md) · [示例](.agents/skills/mc-rpg/scripts/demo.py) |
| [07 世界与建筑](.agents/skills/mc-world/references/guide.md) | 功能布局、结构生成、地形适配与跨区块放置 | [Skill](.agents/skills/mc-world/SKILL.md) · [提示词](.agents/skills/mc-world/references/prompts.md) · [示例](.agents/skills/mc-world/scripts/demo.py) |
| [08 UI 设计](.agents/skills/mc-ui/references/guide.md) | 终端布局、游戏内 HUD、界面缩放与操作反馈 | [Skill](.agents/skills/mc-ui/SKILL.md) · [提示词](.agents/skills/mc-ui/references/prompts.md) · [示例](.agents/skills/mc-ui/scripts/demo.py) |
| [09 服务器优化](.agents/skills/mc-performance/references/guide.md) | 卡顿定位、负载测试、工厂与区块性能优化 | [Skill](.agents/skills/mc-performance/SKILL.md) · [提示词](.agents/skills/mc-performance/references/prompts.md) · [示例](.agents/skills/mc-performance/scripts/demo.py) |
| [10 启动器开发](.agents/skills/mc-launcher/references/guide.md) | 版本校验、增量下载、配置保留与故障恢复 | [Skill](.agents/skills/mc-launcher/SKILL.md) · [提示词](.agents/skills/mc-launcher/references/prompts.md) · [示例](.agents/skills/mc-launcher/scripts/demo.py) |
| [11 AI 协同开发](.agents/skills/mc-ai-team/references/guide.md) | 需求拆分、任务分工、版本交接与独立复测 | [Skill](.agents/skills/mc-ai-team/SKILL.md) · [提示词](.agents/skills/mc-ai-team/references/prompts.md) · [示例](.agents/skills/mc-ai-team/scripts/demo.py) |
| [12 Skills 与提示词](.agents/skills/mc-skill-lab/references/guide.md) | Skill 适用范围、提示词编写、示例与跨项目测试 | [Skill](.agents/skills/mc-skill-lab/SKILL.md) · [提示词](.agents/skills/mc-skill-lab/references/prompts.md) · [示例](.agents/skills/mc-skill-lab/scripts/demo.py) |

## 建议阅读顺序

- **规划服务器玩法**　先读第 1 至 3 篇，理清交易、阵营和工业生产之间的关系，再结合第 6 篇设计个人成长路线。
- **制作机甲和载具**　从第 4、5 篇的模型、动画与多人驾驶开始，第 7、8 篇介绍建筑和界面的制作。
- **优化与更新**　第 9、10 篇讲性能分析、版本发布和更新失败后的恢复。
- **用 AI 参与开发**　第 11、12 篇讲怎样拆分任务、检查生成结果，以及把常用做法写成自己的 Skill。

## 如何使用

在目录中打开任意一篇的「提示词」，根据进度选择起步、实现、排错或验收。使用支持 Skill 的工具时，按[安装说明](START.md)复制对应文件夹。使用普通网页对话时，删去提示词首行的技能名，附上相关教程和自己的项目需求即可。

下载仓库后，在根目录运行以下命令即可测试全部示例。需要 Python 3.9 或更高版本，无需安装 Minecraft 或其他依赖。

```sh
python -B run_examples.py
```

示例使用虚构场景和教学数据，方便读者复现。实际模组还需在对应版本的游戏和测试服务器中验证。

本手册是非官方 Minecraft 教程，与 Mojang 和 Microsoft 没有隶属关系。
