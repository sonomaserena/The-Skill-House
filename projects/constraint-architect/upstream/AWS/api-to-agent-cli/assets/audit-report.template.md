# Agent-Readiness Audit — `<cli-name>`

> Phase 5 产出（也可独立调用）。基于 [audit-rubric.md](../references/audit-rubric.md) 的 11 维评分。

**审计日期**：YYYY-MM-DD
**CLI 版本**：vX.Y.Z
**抽样命令**（5 个）：`cmd1`, `cmd2`, `cmd3`, `cmd4`, `cmd5`

---

## Total Score: __/22

**状态**：✓ Pass (≥ 18) / ✗ Fail (< 18)

---

## 11 维明细

| # | 维度 | Score | Evidence | Gap / 修复建议 |
|---|------|-------|----------|--------------|
| 1 | Structured output | _/2 | 抽样：`cmd1 --output json` 返回 ... | |
| 2 | Semantic exit codes | _/2 | 测试：触发 5xx → exit 1；触发输入错 → exit ?  | |
| 3 | Input validation | _/2 | 测试：注入 `\x00` → ?；注入 `../` → ? | |
| 4 | Schema introspection | _/2 | `cmd1 schema --all` 返回 ... | |
| 5 | Help text quality | _/2 | `cmd1 --help` 前 3 行是否真实示例 | |
| 6 | Dry-run support | _/2 | mutation 命令清单：`cmd-x`, `cmd-y` 是否都有 `--dry-run` | |
| 7 | Non-interactive auth | _/2 | 检查 `auth` 模块是否有 stdin prompt | |
| 8 | Field masks / pagination | _/2 | List 命令：`cmd-list --limit ?`；`--fields` 是否生效 | |
| 9 | Error actionability | _/2 | 触发错误 → 是否含 `suggestion` 字段 | |
| 10 | Skill file presence | _/2 | 仓库里有没有 SKILL.md / CONTEXT.md，质量如何 | |
| 11 | Multi-surface exposure | _/2 | 有没有 MCP server / SDK / Skill 多 surface | |

---

## 反模式扣分

每命中扣 2 分。

| Anti-pattern | 命中？ | Evidence |
|--------------|-------|----------|
| 1:1 包装每个 API endpoint | ✓/✗ | merge_ratio = ? |
| 返回完整 API response | ✓/✗ | 抽样命令默认输出字段数 = ? |
| 用 UUID 做唯一标识 | ✓/✗ | 哪些命令必须用 UUID 输入 |
| 交互式确认 prompt | ✓/✗ | 是否有 `confirm()` / `input()` |
| 文档只在网页上 | ✓/✗ | 是否能 `cmd schema xxx` 自省 |
| 错误返回 stack trace | ✓/✗ | 触发 exception 看 stderr 输出 |
| 所有 tool schema 预加载 | ✓/✗ | agent runtime 注册时是否一次塞所有 |

**反模式扣分小计**：-_

---

## 调整后总分

```
Adjusted score = 11-dim score - antipattern penalty
              = __ - __
              = __/22
```

---

## 必须修复（按优先级）

### P0（阻塞 agent 可用）

- [ ] **维度 X：** <具体 gap>
  - 修复：<具体动作 + 文件位置>
  - 工作量：<预估>

### P1（影响 agent 性能）

- [ ] **维度 Y：** ...

### P2（agent 体验提升）

- [ ] **维度 Z：** ...

---

## 修复后重审

- [ ] 修复 P0
- [ ] 修复 P1
- [ ] 重新跑 audit，记录新分数
- [ ] 新分数 ≥ 18 即可发布

---

## 备注

- 抽样命令选择标准：覆盖 read / write / list / mutation 四种操作类型
- 评分时的 evidence 必须可复现——附完整命令 + 输出
- 反模式不是简单 yes/no，要看 prevalence；命中 1 次 vs 命中 5 次都按 1 次扣分（修复时需要全改）
