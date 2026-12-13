# 10 条原则 Quick Check

按实施 ROI 排序。前 3 条是最低门槛——做完 Phase 1 就能让现有 agent 立刻能用。

每条标注来源：[A] = Anthropic 官方 / [G] = Justin Poehnelt (Google) / [AXI] = AXI benchmark / [CWC] = Code with Claude 2026 #14。

---

## 1. 按 Workflow 合并，不做 1:1 包装 [A]

**核心**：每个 CLI command 对应一个 *agent 会自然采取的行动步骤*，不是一个底层 API endpoint。

- 几百 API → 30-50 个 agent-facing command 是正常合并比
- merge_ratio 应在 3-10 之间
- 命令名用动词-名词形式：`schedule-meeting` ✓，`events-create` ✗

**检查**：每个 command 是否能用一句话说清"agent 在什么场景会调它"？

---

## 2. 结构化输出是最低门槛 [G][AXI]

**必须有 `--output json`**（或 `--json`），每个命令都要。

- stdout 只放数据，stderr 放日志
- stdout 非 TTY 时自动切 JSON（agent 场景免手动加 flag）
- 默认输出 3-4 个核心字段，不是完整 response
- 大文本字段自动截断 + `--full` escape hatch
- 输出含 pre-computed aggregates（`count: 47 of 1203`），避免 agent 自己数
- TOON 格式比 JSON 省 ~40% token（AXI 实测）

---

## 3. Runtime Schema 自省 [G]

**必须有 `schema` 子命令**，runtime 返回机器可读的方法签名。

```bash
internal-cli schema orders.create   # 单 command 的 schema
internal-cli schema --all           # 所有 command 的索引
```

- schema 输出包含：参数类型、必填/可选、枚举值、示例、所需权限
- Help 文本前 2-3 行必须是真实使用例子
- 单个 command help < 50 行（过长稀释信号）
- 约束 flag 显示枚举：`--format json|table|csv`

---

## 4. Input Hardening 防 Hallucination [G]

**Agent 不是可信操作员。** 人类会 typo，agent 会 hallucinate——失败模式不同。

| 错误类型 | Agent 会犯？ | 防御 |
|---------|------------|------|
| 路径穿越 `../../.ssh` | 会（混淆路径段） | canonicalize + sandbox to CWD |
| 控制字符 | 会生成不可见字符 | reject ASCII < 0x20 |
| 资源 ID 内嵌 query | 会（`fileId?fields=name`） | reject `?` `#` in resource names |
| 双 URL 编码 | 常见（`%2e%2e`） | reject `%` in resource names |
| 超长输入 | 会把 context 长文本当参数 | enforce length limits |

每个 user-facing 输入都必须过 `validate_input()`。

---

## 5. `--dry-run` 是写操作必备 [G][AXI]

所有 mutation 操作（create/update/delete）必须支持 `--dry-run`。

```bash
internal-cli orders cancel --order-id 12345 --dry-run
# Output: Would cancel order 12345 (status: processing, amount: $847.00)
# 不实际执行
```

- agent 会先 dry-run 验证理解
- 错误成本不对称：dry-run 失败浪费一次调用，实际执行可能丢数据
- 不能有 "Are you sure? (y/n)" 交互式 prompt——agent 无法处理 stdin
- 用 `--confirm` flag 替代交互式确认

---

## 6. 非交互式认证 [G][AXI]

**永远不要要求浏览器 OAuth redirect 或交互式登录。**

✓ 可接受：环境变量 / credential 文件 / service account / 系统 keychain
✗ 不可接受：Press Enter to continue / 浏览器 OAuth consent / stdin 密码

---

## 7. 语义化错误处理 [A][G]

错误消息必须 **specific & actionable**，不是 opaque code 或 stack trace。

**正面**：
```json
{
  "error": "order_not_found",
  "message": "Order ID 12345 does not exist",
  "suggestion": "Use 'internal-cli orders search --customer X' to find valid order IDs",
  "exit_code": 1
}
```

**Exit Code 体系**：

| Code | 含义 | Agent 该怎么做 |
|------|------|---------------|
| 0 | 成功 | 继续 |
| 1 | 瞬态错误（可重试） | 读 stderr，等待后重试 |
| 2 | 配置/认证错误 | 停止，报告缺失凭证 |
| 3 | 输入验证失败 | 修正输入后重试 |
| 4 | 速率限制 | 等待后重试 |
| 124 | 超时 | 重试或拆分请求 |

详见 [error-schema.md](error-schema.md)。

---

## 8. Ship CONTEXT.md / SKILL.md [G][CWC]

`--help` 告诉 agent 参数格式，**SKILL.md 告诉 agent 不变量和最佳实践**。

CWC 2026 #14：Will Steuk 把 400 行 system prompt 中的业务逻辑迁移到 Skills 做 progressive disclosure。结果：system prompt 从 400 行压到 15 行，eval pass rate 从 62% 跳到 92%。

SKILL.md 必须包含：
- Invariants（每次操作前必须满足）
- Common Workflows（典型 agent 任务的执行序列）
- Examples（真实使用例子）

---

## 9. Response Token 纪律 [A][AXI]

Anthropic 硬规则："For Claude Code, we restrict tool responses to 25,000 tokens by default."

| 策略 | 实现 |
|------|------|
| Pagination | `--limit 20` + `--page-token` |
| Field masks | `--fields "id,name,status"` |
| Truncation + hint | 大字段截断 + `[truncated, 4.2KB total, use --full]` |
| Pre-computed aggregates | 输出含 `total: 1203, shown: 20, filtered: 47` |
| Token-efficient format | TOON / 压缩 JSON |

**Contextual Disclosure**（AXI 独家）：每个输出末尾附"下一步建议"，工具自己引导 agent。

---

## 10. Raw JSON Payload 路径 [G]

当 CLI 背后是 REST API 时，**提供"透传"路径**：

```bash
# 人类友好（bespoke flags）
internal-cli users create --name "Jane" --role admin --team engineering

# Agent 透传
internal-cli users create --json '{"name": "Jane", "role": "admin", ...}'
```

- 直接映射 API schema，零翻译损失
- 支持嵌套结构（bespoke flags 表达不了）
- LLM 天然擅长生成 JSON
- 消除 flag 顺序、引号转义等 shell 歧义

---

## Quick Check 清单（Phase 3 后过一遍）

- [ ] 每个命令有 `--output json` flag
- [ ] 每个命令有 `--fields` flag
- [ ] List 类命令有 `--limit` 和 `--page-token`
- [ ] Mutation 类命令有 `--dry-run` flag
- [ ] 有 `schema` 子命令
- [ ] 输入 validation 拦截路径穿越/控制字符/嵌入 query
- [ ] 错误返回结构化 JSON，含 `suggestion` 字段
- [ ] Exit code 体系按 [error-schema.md](error-schema.md) 落地
- [ ] 没有任何 `input("y/n")` 式交互
- [ ] 认证支持环境变量/credential 文件
- [ ] Help 文本前 2-3 行是真实示例
- [ ] 命名是动词-名词、语义化（不是 UUID 当主键）
