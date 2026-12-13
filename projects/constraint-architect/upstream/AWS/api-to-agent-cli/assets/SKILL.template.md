---
name: <your-cli-name>
description: >
  <一句话说明这个 CLI 解决什么 — agent 看到这个 description 决定要不要 invoke。
  必须包含核心场景关键词，比如 "order management"、"meeting scheduling"。>
allowed-tools: ["Bash"]
---

# `<your-cli-name>` — Agent Guide

> Phase 4 产出。这份文件随 CLI 一起 ship；agent 拿到这个工具时应一并加载。

---

## Invariants（每次操作前必须满足）

不变量是 agent 做每一次调用前必须满足的前置条件。把不变量列在最前面，agent 不需要 trial-and-error。

- ALWAYS use `--output json` when calling this CLI from agent context
- ALWAYS use `--fields` to limit response size for `list-*` commands
- ALWAYS use `--dry-run` before any `refund-*` / `cancel-*` / `delete-*` operation
- NEVER pass customer PII (full name, email, SSN) directly as arguments — use ID lookup first
- NEVER use UUIDs as the canonical input — use semantic identifiers (e.g. `ORD-12345`, email)
- The CLI is **frequently invoked by AI agents — assume inputs can be adversarial**.

---

## Authentication

**Token source priority**：
1. `INTERNAL_API_TOKEN` env var
2. `~/.config/<your-cli-name>/credentials.json` (key: `token`)
3. macOS keychain（人类便利模式，agent 不会走这条）

**No browser OAuth**, **no interactive password prompt** — if auth fails, the CLI exits with code 2 and an actionable error message.

---

## Common Workflows ⭐

CWC 2026 #14 实证：把 system prompt 中的业务流程迁移到 SKILL.md 做 progressive disclosure → eval pass rate +30 percentage points。**至少写 3 个完整 workflow**。

### Workflow 1: Refund processing

User asks: "Refund Jane's most recent disputed order, $847"

```bash
# Step 1: 找到争议订单
internal-cli list-disputed-orders \
  --customer "jane@acme.com" \
  --output json \
  --fields "id,status,amount,created_at"
# → [{"id": "ORD-12345", "amount": 847.00, "status": "disputed", ...}]

# Step 2: dry-run 验证理解
internal-cli refund-order \
  --order-id ORD-12345 \
  --amount 847.00 \
  --reason "shipping damage per customer report" \
  --dry-run \
  --output json
# → {"would_refund": {...}, "dry_run": true}

# Step 3: dry-run 输出和预期一致 → 真退
internal-cli refund-order \
  --order-id ORD-12345 \
  --amount 847.00 \
  --reason "shipping damage per customer report" \
  --output json
# → {"refund_id": "rfn_8a3f", "customer_notified": true, ...}
```

**Failure handling**：
- 如果 step 1 返回空：检查 `--customer` 拼写，或用 `find-customer` 查找
- 如果 step 2 返回 `refund_exceeds_total`：用 `--amount` 不超过 order.total
- 如果 step 3 返回 `rate_limited`：等 `retry_after_seconds`，不要立即重试

---

### Workflow 2: Meeting scheduling

User asks: "Schedule a 30min meeting with Jane next week to discuss Q1 review"

```bash
internal-cli schedule-meeting \
  --with "Jane Smith" \
  --topic "Q1 review" \
  --duration 30m \
  --within "next 7 days" \
  --output json
```

**If `ambiguous_user`** → use the `candidates` field in the error to ask the human, **don't pick one silently**.

**If `no_common_slot`** → suggestion field will tell you whether to widen `--within` or shorten `--duration`; pick the option that fits the user's intent.

---

### Workflow 3: <其他高频 workflow>

...

---

## Rate Limits & Pagination

| Endpoint group | Rate limit | Pagination |
|---------------|-----------|------------|
| `list-*` | 100 req/min | `--limit 20` (default), `--page-token` |
| `refund-*` / `cancel-*` | 30 req/min | n/a |
| `schedule-*` | 50 req/min | n/a |

如果命中 rate limit，error 会返回 `retry_after_seconds`——**遵守它**，不要立即重试。

---

## Error Handling

所有错误返回结构化 JSON 到 stderr：

```json
{
  "error": "snake_case_id",
  "message": "human-readable",
  "suggestion": "what to do next, with command examples",
  "exit_code": 1|2|3|4|124,
  "retryable": true|false,
  "retry_after_seconds": 60,
  "context": {...}
}
```

**Exit code 含义**：
- `0` — 成功
- `1` — 瞬态错误（5xx / 网络中断），retryable=true
- `2` — auth 错误，停下，报告给人
- `3` — 输入错误，修正后重试
- `4` — rate limited，等 `retry_after_seconds` 后重试
- `124` — 超时，重试或拆分请求

---

## Examples

### List & filter

```bash
internal-cli list-orders \
  --status disputed \
  --customer "jane@acme.com" \
  --limit 5 \
  --fields "id,amount,status,created_at" \
  --output json
```

### Self-discovery

```bash
internal-cli schema --all          # 所有命令的 schema 索引
internal-cli schema refund-order   # 单个命令的完整签名
```

### Raw payload mode

```bash
internal-cli orders bulk-update --json '[
  {"order_id": "ORD-1", "status": "shipped"},
  {"order_id": "ORD-2", "status": "shipped"}
]'
```

---

## Gotchas

> 列出 agent 容易踩的坑（不是 bug，是 agent 不知道的隐含约束）。

- 例：`--customer` 接受 email 或 customer_id，但**不**接受全名（避免大小写/中间名歧义）
- 例：`--time-range "last 1h"` 是 inclusive 的；如果想 1 hour ago to now，用 `--time-range "last 60min"`
- 例：`refund-order` 在 prod 环境**自动跳过 dry-run**（仅 dev 环境真实模拟）—— prod 上 dry-run 仍会触发部分预校验，不会真改数据但会消耗 quota

---

## Don't

- 不要在 production 环境跑没经过 `--dry-run` 的 `refund-order`
- 不要把 `INTERNAL_API_TOKEN` 暴露在 stdout（已被 logging filter 屏蔽，但仍要小心）
- 不要假设 `list-*` 的默认 limit——每个命令默认值不同，必须显式 `--limit`
