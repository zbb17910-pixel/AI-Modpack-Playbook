# MAX

**Minecraft 模组战争服务器开发手册**

从设计玩家交易、阵营和科技树，到制作机甲、排查联机故障和优化服务器，MAX 用 **12 篇教程** 介绍如何借助 AI 开发模组战争服。每篇都配有一个可单独使用的 Skill、四段提示词和一个能在本地运行的示例。

## 选一条路线开工

| 想做到什么 | 建议顺序 | 第一件能交付的东西 |
| --- | --- | --- |
| 一个人先把小服做起来 | 01 → 03 → 08 → 09 | 一笔可以成交、加工、领取和查账的订单 |
| 让不同集团有理由竞争 | 02 → 01 → 03 → 06 | 一场有到期奖励、散人也能参与经济的矿站赛 |
| 从画模型做到能联机驾驶 | 04 → 05 → 08 → 07 | 一台可登乘、能下车、有车库的搬运机 |
| 学会让多个 AI 协作 | 11 → 12 → 任选一篇 → 10 | 一张可交接的任务卡和能复测的更新候选 |

**第一次使用，先看[上手指南](START.md)**。不装模组也能运行小实验。拿到压缩包后，在解压后的仓库根目录执行以下命令。需要 Python 3.9 或更高版本，脚本只用标准库。

```sh
python -B run_examples.py
```

想先看一个完整案例，直接读[矿站联调实验](INTEGRATION.md)。它把争夺、货艇、加工和领取串在一起，故意在结算、断线、满仓这三处制造故障。

## 十二篇实战

| 编号 | 制作指南 | 解决的问题 | 直接使用 |
| --- | --- | --- | --- |
| 01 | [服务器经济](.agents/skills/mc-economy/references/guide.md) | 让一笔交易撑起市场、银行和拍卖 | [Skill](.agents/skills/mc-economy/SKILL.md) · [提示词](.agents/skills/mc-economy/references/prompts.md) · [实验](.agents/skills/mc-economy/scripts/demo.py) |
| 02 | [阵营战争](.agents/skills/mc-factions/references/guide.md) | 把集团、公会和城邦做成能持续竞争的阵营 | [Skill](.agents/skills/mc-factions/SKILL.md) · [提示词](.agents/skills/mc-factions/references/prompts.md) · [实验](.agents/skills/mc-factions/scripts/demo.py) |
| 03 | [科技与工业](.agents/skills/mc-industry/references/guide.md) | 从一张分支图走到能断电续作的工厂 | [Skill](.agents/skills/mc-industry/SKILL.md) · [提示词](.agents/skills/mc-industry/references/prompts.md) · [实验](.agents/skills/mc-industry/scripts/demo.py) |
| 04 | [机甲制作](.agents/skills/mc-mech/references/guide.md) | 从剪影、关节到游戏里的第一人称 | [Skill](.agents/skills/mc-mech/SKILL.md) · [提示词](.agents/skills/mc-mech/references/prompts.md) · [实验](.agents/skills/mc-mech/scripts/demo.py) |
| 05 | [大型载具](.agents/skills/mc-vehicles/references/guide.md) | 让两名玩家共乘一艘货艇，断线后还能下船 | [Skill](.agents/skills/mc-vehicles/SKILL.md) · [提示词](.agents/skills/mc-vehicles/references/prompts.md) · [实验](.agents/skills/mc-vehicles/scripts/demo.py) |
| 06 | [RPG 成长](.agents/skills/mc-rpg/references/guide.md) | 让技能、装备与形态在重登后仍然一致 | [Skill](.agents/skills/mc-rpg/SKILL.md) · [提示词](.agents/skills/mc-rpg/references/prompts.md) · [实验](.agents/skills/mc-rpg/scripts/demo.py) |
| 07 | [世界与建筑](.agents/skills/mc-world/references/guide.md) | 让一座观测塔在不同地形都能进、能用、能重访 | [Skill](.agents/skills/mc-world/SKILL.md) · [提示词](.agents/skills/mc-world/references/prompts.md) · [实验](.agents/skills/mc-world/scripts/demo.py) |
| 08 | [UI 设计](.agents/skills/mc-ui/references/guide.md) | 同一笔订单，怎样做成玩家一眼看懂的终端 | [Skill](.agents/skills/mc-ui/SKILL.md) · [提示词](.agents/skills/mc-ui/references/prompts.md) · [实验](.agents/skills/mc-ui/scripts/demo.py) |
| 09 | [服务器优化](.agents/skills/mc-performance/references/guide.md) | 用相同工作量证明服务器真的更流畅 | [Skill](.agents/skills/mc-performance/SKILL.md) · [提示词](.agents/skills/mc-performance/references/prompts.md) · [实验](.agents/skills/mc-performance/scripts/demo.py) |
| 10 | [启动器开发](.agents/skills/mc-launcher/references/guide.md) | 版本检查、增量更新与可恢复的失败 | [Skill](.agents/skills/mc-launcher/SKILL.md) · [提示词](.agents/skills/mc-launcher/references/prompts.md) · [实验](.agents/skills/mc-launcher/scripts/demo.py) |
| 11 | [AI 协同开发](.agents/skills/mc-ai-team/references/guide.md) | 一个服主怎样安排规划、制作和独立复测 | [Skill](.agents/skills/mc-ai-team/SKILL.md) · [提示词](.agents/skills/mc-ai-team/references/prompts.md) · [实验](.agents/skills/mc-ai-team/scripts/demo.py) |
| 12 | [Skills 与提示词](.agents/skills/mc-skill-lab/references/guide.md) | 把一次成功的制作过程写成别人能复用的 Skill | [Skill](.agents/skills/mc-skill-lab/SKILL.md) · [提示词](.agents/skills/mc-skill-lab/references/prompts.md) · [实验](.agents/skills/mc-skill-lab/scripts/demo.py) |

## 现在就可以发给 AI

```text
$mc-economy
在独立练习目录做一笔矿站寄售。甲 100 元，乙 20 元。甲买最后一个 40 元的衬套，乙收 38 元，2 元进入可支出的公共金库。
模拟成功消息重发、买家背包满和重启领取。实际写出最小可运行示例，跑完给我看每个账户和货物的前后变化。没有游戏环境就注明哪些部分只验证了账本。
```

不支持 Skill 的工具可删掉第一行，附上对应章节的制作指南和任务提示。提示词无需指定固定品牌或付费档位。需要记录成果时复制[验收记录](templates/acceptance.md)。

## 阅读边界

实验脚本只做局部规则演示。真实模组仍需匹配你的游戏版本、加载器和依赖，经过构建、专用测试服以及客户端实测。请在独立测试副本中操作。

这是独立制作的非官方 Minecraft 教程，与 Mojang 和 Microsoft 没有隶属关系。
