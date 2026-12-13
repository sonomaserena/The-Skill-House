# 11 维 Agent-Readiness Audit Rubric

来自 [agent-cli-builder](https://github.com/Zekai-Zhao-321/agent-cli-builder) 项目的 11 维评分卡，每维 0/1/2 分，总分 22。

**通过线**：≥ 18 分（即 9 项基本满分等价）。

**反模式扣分**：每命中 [antipatterns-quickref.md](antipatterns-quickref.md) 一条，**额外扣 2 分**。

---

## 评分细则

### 1. Structured output（结构化输出）

| 分 | 标准 |
|---|------|
| 0 | 没有 `--output json`，只有人类可读输出 |
| 1 | 有 `--output json` 但默认 dump 完整 response |
| 2 | 有 `--output json`，默认精简（3-4 字段），支持 `--fields`，stdout 非 TTY 自动切 JSON |

### 2. Semantic exit codes

| 分 | 标准 |
|---|------|
| 0 | 只有 0/1，错误时 exit 1 |
| 1 | 区分 success/error/auth，但没有完整 1/2/3/4/124 体系 |
| 2 | 完整体系（参考 [error-schema.md](error-schema.md)），每个 code 含义 agent 可推断重试策略 |

### 3. Input validation depth

| 分 | 标准 |
|---|------|
| 0 | 无 validation，或只有"参数缺失"检测 |
| 1 | 类型检查 + 必填字段检查 |
| 2 | + 防 hallucination：拒绝控制字符 / 路径穿越 / `?#%` 内嵌 / 长度上限 |

### 4. Schema introspection

| 分 | 标准 |
|---|------|
| 0 | 没有 schema 子命令，只能查文档或代码 |
| 1 | 有 `--help` / `--describe`，但输出不机器可读 |
| 2 | 有 `schema [cmd]` 和 `schema --all`，输出 JSON，含参数类型/枚举/示例/scope |

### 5. Help text quality

| 分 | 标准 |
|---|------|
| 0 | 默认 framework help（如 argparse 自动生成），没有示例 |
| 1 | 有 description 和参数说明，但无示例或示例不真实 |
| 2 | 前 2-3 行是真实使用例子；约束 flag 显示枚举；单 command help < 50 行 |

### 6. Dry-run support

| 分 | 标准 |
|---|------|
| 0 | mutation 命令无 dry-run |
| 1 | 部分 mutation 有 dry-run |
| 2 | 所有 mutation 有 `--dry-run`，输出预期变更，不实际执行 |

### 7. Non-interactive auth

| 分 | 标准 |
|---|------|
| 0 | 需要交互式登录（OAuth redirect / 密码 prompt）|
| 1 | 支持 token 但只有一种方式 |
| 2 | 支持环境变量 + credential 文件 + service account 至少 2 种；无任何交互式 prompt |

### 8. Field masks / pagination

| 分 | 标准 |
|---|------|
| 0 | 没有 pagination；输出无大小控制 |
| 1 | 有 `--limit` 但没有 `--fields`；或反之 |
| 2 | List 类命令有 `--limit` 和 `--page-token`；所有命令有 `--fields`；输出含 pre-computed aggregates |

### 9. Error actionability

| 分 | 标准 |
|---|------|
| 0 | 错误是 stack trace 或纯 error code |
| 1 | 错误是结构化 JSON 但没有 `suggestion` 字段 |
| 2 | 错误结构化 JSON 含 `error` / `message` / `suggestion` / `retryable`，符合 [error-schema.md](error-schema.md) |

### 10. Skill file presence

| 分 | 标准 |
|---|------|
| 0 | 没有配套 SKILL.md / CONTEXT.md |
| 1 | 有 SKILL.md 但只是 README 改名，没 invariants / workflows |
| 2 | SKILL.md 含 Invariants / Common Workflows ≥ 3 / Examples / Auth / Rate Limits 全部 section |

### 11. Multi-surface exposure

| 分 | 标准 |
|---|------|
| 0 | 只有 CLI 一个 surface，无 schema 自省 |
| 1 | CLI + schema 自省，但 MCP / SDK 等 surface 缺失 |
| 2 | 一份 schema source 生成 CLI + MCP（或 SDK / Skill），单一维护点 |

---

## 评分模板

用 [`assets/audit-report.template.md`](../assets/audit-report.template.md) 输出报告。简版：

```
| 维度 | 得分 | Gap / 建议 |
|------|------|----------|
| 1. Structured output | 2/2 | ✓ |
| 2. Semantic exit codes | 1/2 | 缺 124 (timeout)，重试逻辑无法区分超时 vs 一般错误 |
| 3. Input validation | 0/2 | 完全没有 hardening——agent 可注入控制字符 |
| ...
| 反模式 hits | -2 | 命中"返回完整 API response"（命令 list-orders 返回 35 字段） |

总分：14/22
状态：未通过（< 18）
必须修复：维度 3, 6, 10
```

---

## 评分时的判断

- **不要给"友善分"**：如果 SKILL.md 只有标题没有 invariants，就是 0 分，不是 1
- **关注 agent 视角**：agent 有没有办法在不查文档的情况下用对？这是核心
- **量化反模式**：抽样 5 个 command 检查，命中 1 次反模式扣 2 分
- **抽查动作**：跑 `internal-cli your-cmd --output json` 看输出格式；跑 `internal-cli schema your-cmd` 看自省；跑一个错误命令看 error 结构

---

## 独立调用模式

audit-rubric 可以独立于 5-phase 流程使用：

> 用户："给我看看现有 CLI 怎么样"

1. 让用户给一份 CLI 的 binary 路径或 git repo
2. 跑几个抽样 command 收集输出
3. 按 11 维评分
4. 用 [`assets/audit-report.template.md`](../assets/audit-report.template.md) 输出报告
5. **不要**自动开始改——先给评分报告让用户决定要不要走 Phase 1-4 重构
