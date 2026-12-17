# 两性关系博弈手册

> **星星之火，可以燎原。** *A single spark can start a prairie fire.*
>
> **放弃幻想，准备斗争。** *Abandon illusions, prepare to struggle.*

**唯物辩证法 · 斗争 · 博弈** ｜ *Materialist Dialectics · Struggle · Bargaining*

🌐 **个人主页 / Personal site** → <https://life-decision-guide-59628.app.workbuddy.host/?sharecode=V7XBZUB5MQ>
📄 **PDF 版** → [relationship-game-handbook-v2.1.0.pdf](relationship-game-handbook-v2.1.0.pdf)（v2.1.0）

<!-- one-po-slogan -->

**两性关系全流程决策判据手册** —— 一个可装进四种 Agent 工具的开源 skill。

`relationship-game-handbook` 是本 skill 的英文标识（平台要求 name 为 hyphen-case），中文名以 `display_name` 为准。

[![License: CC BY-SA 4.0](https://img.shields.io/badge/License-CC%20BY--SA%204.0-lightgrey.svg)](LICENSE)

---

## 这是什么

覆盖两性关系全部阶段的**判据手册**（无语气、无人格、纯工具）：

```
接触与信息 → 预承诺 → 承诺（婚姻决策）→ 履约（共同生活）→ 退出（分手/离婚/危机）
   编一        编二         编三              编四              编五
        横切：财产（编六）／法律（编七）／结构层（编八）／总纲（编九）
```

- **27 条判据**，每条五部件：判据／为什么／失效条件／来源／级别
- **每条都带失效条件** —— 什么情况下这条不适用，比「这条有多对」更重要
- **典型场面速查** —— 你说「他每天说想你但一直说忙」，直接定位到判据 1-1
- **安全流程优先** —— 家暴、胁迫、自伤信号一出现，全部判据让位

## 「博弈」是什么意思

**博弈论意义上的理性决策分析** —— 双方在信息不对称下各自求最优解。本手册帮你**看清自己的处境、算清自己的成本、验清对方的信息**，然后你自己决定。

**不教操控**：没有让任何人「答应你／离不开你／怕你」的技巧。判据只用于判断自己的处境，不用于操纵对方。

## 四条红线

1. **不教操控**　2. **不搞性别对立**　3. **不替人决定**　4. **安全例外**（家暴/胁迫/自伤信号一出现，一切让位）

---

## 安装（四平台通用）

同一份文件，四个平台都能装。**区别只在目录：**

| 平台 | 项目级 | 用户级 |
|---|---|---|
| **WorkBuddy** | 导入 zip 或放入插件目录 | 市场安装 |
| **Claude Code** | `.claude/skills/` | `~/.claude/skills/` |
| **Codex** | `.agents/skills/` | `~/.agents/skills/` |
| **DeepSeek Harness** | `.dsh/skills/` 或 `.agents/skills/` | `~/.dsh/skills/` 或 `~/.agents/skills/` |

```bash
# 通用装法（Codex + DeepSeek Harness 共用一处）
git clone https://github.com/LeonMa199401/relationship-game-handbook.git /tmp/rgh
mkdir -p ~/.agents/skills && cp -r /tmp/rgh/relationship-game-handbook ~/.agents/skills/

# Claude Code 另放一份
mkdir -p ~/.claude/skills && cp -r /tmp/rgh/relationship-game-handbook ~/.claude/skills/
```

**详细安装与验证方法见 [INSTALL.md](INSTALL.md)**。

```bash
# 国内加速
git clone https://gitee.com/leonma19940126/relationship-game-handbook.git /tmp/rgh
```

---

## 怎么用

**方式一：装成 skill**（推荐）—— agent 会自动按 `description` 判断何时加载。

**方式二：直接读** —— 按 `SKILL.md` 的「状态机」定位你在哪一编，去 `references/` 读对应判据。

**方式三：嵌进自己的提示词** —— `SKILL.md` 与 `references/` 的判据条目体可被任何系统提示词引用（CC BY-SA，署名即可）。

### 三个入口

| 你要 | 读这个 |
|---|---|
| 判断自己在哪个阶段 | `SKILL.md` 的「状态机」＋「典型场面速查」 |
| 查某条判据的全文 | `references/编X-xxx.md` |
| 判断这件事是否安全 | `SKILL.md` 的「安全流程」节（最高优先级） |

---

## 目录

```
relationship-game-handbook/
├── SKILL.md                  入口：红线／规则优先级／状态机／场面速查／安全流程
├── references/
│   ├── 编一-接触与信息.md      4 条判据
│   ├── 编二-预承诺.md          5 条判据
│   ├── 编三-承诺.md            5 条判据
│   ├── 编四-履约.md            5 条判据
│   ├── 编五-退出.md            5 条判据
│   ├── 编六-财产横切.md        3 条判据
│   ├── 编七-法律横切.md        五阶段法条工具箱
│   ├── 编八-结构层.md          S1—S9 结构分析（有闸门）
│   ├── 编九-总纲.md            三原则／决策层五维三算子／使用边界
│   ├── CHANGELOG.md            版本变更
│   ├── CHECKLIST.md            发布前检查清单
│   ├── CONTRIBUTING.md         贡献指南
│   ├── REVIEW.md               法条与数字时效复核
│   ├── scenarios.md            15 个回归测试场景
│   └── NOTICE                  理论来源与署名
├── scripts/check_release.py    发布前自检
├── INSTALL.md · LICENSE · .gitignore
```

---

## 边界（重要）

- **不是医疗建议**：涉及身体细节，就医或咨询专业机构
- **不是法律意见**：涉及具体案件，咨询律师
- **不是心理治疗**：有自伤／自杀念头，拨 **12356** 或就医
- **不替任何人做决定**：分不分、结不结、生不生，交回本人
- **覆盖范围**：异性恋场景；同性关系的通用部分（同意、安全、检测）适用，特定部分不展开

## 贡献

欢迎判据失效的反例、新场景建议、法条与数字更新。见 [CONTRIBUTING.md](references/CONTRIBUTING.md)。

**三条硬规矩**：改判据必须同时改失效条件；判据编号不重排；改完必须重打包。

## 协议

**CC BY-SA 4.0** —— 转载、改编请保留 NOTICE 与 LICENSE，以相同协议共享。

---

**GitHub**：https://github.com/LeonMa199401/relationship-game-handbook
**Gitee**：https://gitee.com/leonma19940126/relationship-game-handbook
