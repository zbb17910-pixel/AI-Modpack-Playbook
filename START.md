# 使用指南

选一个你准备开发的系统，打开对应章节。每章都有制作指南、一个独立的 Skill、四段提示词和一个可以在本地运行的示例。已有工程的读者可以直接从排查问题或验收开始。

## 三种用法

### 在 Codex 项目里使用 Skill

先查看对应技能目录中的指令与代码。把所需的整个文件夹复制到你工程的 `.agents/skills/` 下，例如 `.agents/skills/mc-economy/SKILL.md`。保留旁边的 references 和 scripts。已有同名技能时先比较差异。别把整套仓库扔进游戏的 mods 文件夹。

在工程根目录打开 Codex，输入 `$mc-economy` 再写任务。若没有出现，确认不是多嵌套了一层目录，再尝试重新打开 Codex。仓库级发现与个人级配置见 [Codex Skills 官方指南](https://developers.openai.com/codex/skills/)。

### 在网页版 AI 中使用提示词

在首页点开某章的“提示词”，复制一个完整文本框，删去第一行技能名。把对应指南、游戏与加载器版本和最小复现条件一起给 AI。没有文件访问权限的 AI 可以给出代码和运行步骤。请在本地实际运行，带着结果进入排错阶段。不要把账号、令牌、完整生产日志或整份存档上传到对话。

### 在本地运行示例

在仓库根目录运行一个小实验，Windows 如果只有 py 命令，可以把 python 换成 py。

```sh
python -B .agents/skills/mc-economy/scripts/demo.py
python -B .agents/skills/mc-performance/scripts/demo.py
python -B examples/station.py
```

第一个示例演示市场交易中的资金变化，第二个比较两组服务器性能样本，第三个模拟阵营计分、载具、生产和领取之间的数据传递。示例都可以单独运行，无需先安装 Minecraft。

## 将示例接入模组工程

下面以已有的 Java 模组开发环境为例。不同加载器、版本和映射的接口会变化，先检查工程里的构建文件、依赖声明和能够运行的最小功能。

| 阶段 | 交给 AI 的输入 | 你要拿到的东西 |
| --- | --- | --- |
| 起步 | 空白测试目录、目标版本、玩家动作 | 最小工程或独立规则原型、构建命令、待接入列表 |
| 实现 | 工程入口、既有同类功能、变更范围 | 具体文件、可运行的测试和改动摘要 |
| 排错 | 准确复现步骤、脱敏报错、预期结果 | 修复前失败、修复后通过的同一组输入 |
| 验收 | 测试版本、独立世界、普通玩家身份 | 分别记录单人、专用服务器、多人联机和重启测试的结果 |

### 示例任务 · 开发矿站领取终端

```text
先读构建文件，告诉我确认到的游戏版本、加载器、JDK 和已有模组 ID。空目录请使用我指定版本的官方开发模板；版本未指定时，先用独立规则原型演示，不猜一套依赖。
第一批只做一个可交互的矿站柜台，右键能看到测试货单。第二批让按钮只提交领取意图，服务端按当前玩家核对库存并回传结果。第三批增加存档、双人同时领取和重启测试。
请直接在测试工程实施。每批输出改动文件、实际命令和失败原因。没有完整游戏环境时，保留规则测试和接入清单。不要改正式服。
```

以 Forge 1.20.x 为例，先按[官方入门](https://docs.minecraftforge.net/en/1.20.x/gettingstarted/)核对开发环境。柜台的持久状态可研究[方块实体](https://docs.minecraftforge.net/en/1.20.x/blockentities/)和[世界数据](https://docs.minecraftforge.net/en/1.20.x/datastorage/saveddata/)，GUI 与交互分别看[界面](https://docs.minecraftforge.net/en/1.20.x/gui/screens/)和[网络消息](https://docs.minecraftforge.net/en/1.20.x/networking/simpleimpl/)。配方扩展看[服务端配方](https://docs.minecraftforge.net/en/1.20.x/resources/server/recipes/)。切换版本时重新核对文档和已有代码。

若已有 Gradle Wrapper，先在可信副本里列出该工程的任务。Windows 使用 `.\gradlew.bat tasks`，其他环境按已有 Wrapper 执行。只运行工程实际列出的构建与开发任务。构建通过后记录产物 SHA-256，把同一份候选放进对应测试环境。专用服务器能否单独启动、客户端能否加载渲染资源、两个普通玩家是否看到一致结果，都要分别记录。

## 接手别人做了一半的项目

先运行旧版，拍下故障或保存匿名事件。复制[验收记录](templates/acceptance.md)，把本轮允许修改的范围写在最上方。尽量用干净项目或单独分支。若某次改动牵涉存档格式，先在副本中演练升级和恢复。停在“编译成功”的工作只能证明构建通过。
