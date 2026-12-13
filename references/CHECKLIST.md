# 发布前检查清单

每次上传技能前逐条过。**任一项不过，不上传。**

> 本清单来自 2026-12-06 的实战：同一个包被平台连驳四次（找不到 SKILL.md → name 是中文 → 缺五个字段 → 版本未递增）。四项全部可在发布前一次拦住。

---

## 一、结构与命名

- [ ] zip 顶层是 `<skill-name>/`，**SKILL.md 直接在这个目录下**（不是 `skills/xxx/SKILL.md`）
- [ ] `name` 是 hyphen-case：只含小写字母、数字、连字符（`^[a-z0-9-]+$`）
- [ ] `name` 不以连字符开头/结尾，无连续连字符
- [ ] 目录名与 `name` 一致（建议）

## 二、frontmatter 六字段

- [ ] `name`
- [ ] `version`
- [ ] `display_name`（中文展示名）
- [ ] `display_name_en`（英文展示名）
- [ ] `description_zh`（中文描述）
- [ ] `description_en`（英文描述）

> 少任何一个，平台都会驳回。

## 三、版本

- [ ] `version` **大于平台当前最新版本**（平台按号判断更新，不看内容）
- [ ] `CHANGELOG.md` 已记录本次变更
- [ ] 版本号规则：判据增删 → 主版本；新增判据/安全流程 → 次版本；措辞 → 修订号

## 四、内容

- [ ] `quick_validate.py` 通过（skill-creator 自带）
- [ ] 27 条判据四部件齐全（判据／为什么／失效条件／来源）
- [ ] 引用闭环：所有「判据 X-X」都有定义，无悬空编号
- [ ] 本地版与发布版正文逐字节一致（SKILL.md 的 frontmatter 除外）

## 五、打包后

- [ ] zip 内文件 vs 源逐字节一致
- [ ] zip 清单无缺项、无多余项
- [ ] zip mtime 晚于所有源文件（防「改了忘打包」）

---

## 一条命令跑完全部

```bash
python scripts/check_release.py <skill-dir>
```

（若该脚本不存在，按本节手工逐条过。）
