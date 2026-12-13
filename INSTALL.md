# 安装说明（WorkBuddy / Claude Code / Codex / DeepSeek Harness）

本 skill 遵循通用 SKILL.md 规范，**四个平台用同一份文件**。区别只在放哪个目录。

---

## 一、四个平台的目录

| 平台 | 项目级（只对这个仓库生效） | 用户级（所有项目生效） |
|---|---|---|
| **WorkBuddy** | 插件目录 `~/.workbuddy/plugins/` 或市场安装 | 市场安装 |
| **Claude Code** | `.claude/skills/relationship-game-handbook/` | `~/.claude/skills/relationship-game-handbook/` |
| **Codex** | `.agents/skills/relationship-game-handbook/` | `~/.agents/skills/relationship-game-handbook/` |
| **DeepSeek Harness** | `.dsh/skills/...` 或 `.agents/skills/...` | `~/.dsh/skills/...` 或 `~/.agents/skills/...` |

**关键**：`.agents/skills/` 是 **Codex 与 DeepSeek Harness 共用**的目录。放一处，两个都能用。

---

## 二、安装命令

### macOS / Linux

```bash
# 1. 克隆
git clone https://github.com/LeonMa199401/relationship-game-handbook.git /tmp/rgh
# 国内加速：git clone https://gitee.com/leonma19940126/relationship-game-handbook.git /tmp/rgh

# 2. Codex + DeepSeek Harness（共用）
mkdir -p ~/.agents/skills
cp -r /tmp/rgh/relationship-game-handbook ~/.agents/skills/

# 3. Claude Code
mkdir -p ~/.claude/skills
cp -r /tmp/rgh/relationship-game-handbook ~/.claude/skills/

# 4. WorkBuddy：在专家/技能市场里安装，或把目录放进插件目录后用「导入」
```

### Windows（PowerShell）

```powershell
git clone https://github.com/LeonMa199401/relationship-game-handbook.git $env:TEMP\rgh

New-Item -ItemType Directory -Force "$env:USERPROFILE\.agents\skills"
Copy-Item -Recurse "$env:TEMP\rgh\relationship-game-handbook" "$env:USERPROFILE\.agents\skills\"

New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills"
Copy-Item -Recurse "$env:TEMP\rgh\relationship-game-handbook" "$env:USERPROFILE\.claude\skills\"
```

---

## 三、验证装好了没

| 平台 | 验证方法 |
|---|---|
| **Claude Code** | 输入 `/` 看菜单有没有 `relationship-game-handbook`；或说「按判据看我这段关系」 |
| **Codex** | `/skills` 浏览，或 `$relationship-game-handbook` 强制调用 |
| **DeepSeek Harness** | 输入 `/` 看技能目录；发一条命中描述的提示词，看有没有 skill-catalog 注入 |
| **WorkBuddy** | 技能列表里出现「两性关系博弈手册」 |

**目录检查**（最快）：
```bash
ls ~/.agents/skills/relationship-game-handbook/SKILL.md
```

---

## 四、常见问题

**Q：装完没反应？**
三个 Agent 平台**都只扫一层**：
```
✓ ~/.agents/skills/relationship-game-handbook/SKILL.md
✗ ~/.agents/skills/skills/relationship-game-handbook/SKILL.md   （多套一层）
✗ ~/.agents/skills/relationship-game-handbook/references/SKILL.md（SKILL.md 放错）
```

**Q：Codex 放 `.codex/skills/` 不识别？**
Codex 读的是 `.agents/skills/`，不是 `.codex/skills/`——从 Claude Code 迁过来最常犯这个错。

**Q：中文文件名乱码？**
`unzip -O UTF-8`，或用 7-Zip 解压（勾 UTF-8）。git clone 不受影响。

**Q：判据正文读不到？**
SKILL.md 是入口，判据在 `references/`。若 agent 只读了 SKILL.md 就答，提醒它：「读 references/编三-承诺.md 再答」。

**Q：frontmatter 里有 version、display_name 这些字段，别的平台会报错吗？**
不会。Claude Code / Codex / DSH 只读 `name` 与 `description`，**忽略不认识的字段且不报错**。这六个字段是 WorkBuddy 的要求，一份文件通吃。

**Q：需要联网吗？**
不需要。全部本地文件，零依赖。
