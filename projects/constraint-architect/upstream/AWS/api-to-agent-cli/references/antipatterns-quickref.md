# 7 个反模式 + 解法

每条都是 Anthropic / Justin Poehnelt / AXI 反复点名的典型错误。**命中 3 条以上，agent 调用基本会卡住。**

---

## 1. 1:1 包装每个 API endpoint

**症状**：每个 REST endpoint 对应一个 CLI command，几百个 endpoint = 几百个 command。

**为什么错**：
- Tool 数量泛滥，agent 选择困难
- 每个 tool 的 schema 定义 ~200-500 token，几十个就吃掉 context budget
- agent 必须自己拼 workflow，UUID 多次往返 → hallucinate 风险
- AXI benchmark：1:1 包装的成功率比 workflow-merged 低 14%+

**解法**：按 [workflow-merge-examples.md](workflow-merge-examples.md) 合并；目标 30-50 agent-facing command，merge ratio ≥ 3:1。

---

## 2. 返回完整 API response

**症状**：`--output json` 直接 dump 后端的完整 response，动辄几千 token 一次。

**为什么错**：
- 单次调用就把 context window 吃光
- agent 看到的 99% 字段它根本不需要
- 后续调用 retrieval 时性能下降

**解法**：
- 默认输出 3-4 个核心字段（如 `id, name, status`）
- 提供 `--fields "id,name,status"` field mask 自定义
- 大文本字段自动截断 + `--full` escape hatch
- 列表类有 `--limit`（默认 20）+ `--page-token`

---

## 3. 用 UUID 做唯一标识

**症状**：所有命令都要 UUID 作为输入，agent 必须先查再用。

**为什么错**：
- Agent 极易 hallucinate UUID（生成形似但错位的字符串）
- 增加一次 round-trip（先 list/search 再 get）
- UUID 在不同 API 之间没语义关联，agent 容易跨 endpoint 混用

**解法**：
- 接受语义化标识：`name` / `email` / `slug` / `handle`
- UUID 只在内部使用，CLI 边界做 resolve
- 多结果时返回 disambiguation：`error: ambiguous, candidates: [...]`

```bash
# ✗
internal-cli orders cancel --order-id u_4f8a3b2c-...

# ✓
internal-cli orders cancel --order-id ORD-12345
internal-cli users update --user "jane@acme.com" --role admin
```

---

## 4. 交互式确认 prompt

**症状**：`Are you sure? (y/n)` 等 stdin 提示，OAuth 浏览器跳转，密码输入。

**为什么错**：Agent 无法处理 stdin 提示——它会卡死或乱填。

**解法**：
- destructive 操作用 `--confirm` flag 显式确认
- 两步式：`--dry-run` 先看预期变更 → 去掉 flag 真执行
- 认证用环境变量 / credential 文件 / service account / 系统 keychain
- 永远不要让 agent "press enter to continue"

---

## 5. 文档只在网页上

**症状**：CLI 没有 schema introspection，文档全在 confluence 或 dev portal。

**为什么错**：
- Agent 查文档每次消耗 context（fetch + parse）
- 文档过期 agent 不知道
- agent 在 sandboxed 环境可能无法访问外网

**解法**：
- `--describe` / `schema` runtime 自省，文档随代码走
- `internal-cli schema orders.create` 返回完整方法签名
- `internal-cli schema --all` 返回所有 command 索引（tool discovery 用）
- Help 文本前 2-3 行必须是真实使用例子

---

## 6. 错误返回 stack trace

**症状**：错误是 `java.lang.NullPointerException at OrderService.java:847`、HTTP error code、或纯英文 message 没结构。

**为什么错**：
- Agent 无法解析 stack trace 提取可操作信息
- error code 没有 suggestion，agent 不知道下一步做什么
- 同一个错误码可能多种原因，agent 容易瞎重试

**解法**：[error-schema.md](error-schema.md) 定义的结构化 JSON：

```json
{
  "error": "order_not_found",
  "message": "Order ID 12345 does not exist",
  "suggestion": "Use 'internal-cli orders search --customer X' to find valid order IDs",
  "exit_code": 1,
  "retryable": false
}
```

`suggestion` 是关键——告诉 agent **怎么修**，不是只说"错了"。

---

## 7. 所有 tool schema 预加载

**症状**：CLI 注册到 agent runtime 时，把所有 command 的 schema 一次塞进 system prompt。

**为什么错**：
- 50 个 command × 300 token / schema = 15K token 系统开销
- agent 每次对话都要"读"这些 schema，挤压实际推理空间
- CWC 2026 #14：12 个 custom tool → 3 primitives 让 eval pass rate 从 62% 跳到 92%

**解法**：
- Progressive disclosure：只暴露核心 command（5-10 个），其他用 `schema --all` 或 SKILL.md 索引
- Tool search：agent 不知道用哪个 command 时，调 `schema --search "...keyword..."` 检索
- SKILL.md 里写 "Common Workflows"，agent 从 workflow 反查需要哪些 command

---

## 自检

Phase 3 stub 写完后，回答这 7 个 yes/no：

- [ ] 我**没有**做 1:1 包装（merge ratio ≥ 3）
- [ ] 输出**默认精简**（3-4 字段），不是完整 response
- [ ] 接受**语义化标识**作为输入（不强制 UUID）
- [ ] 没有任何 **interactive prompt**（用 `--confirm` 或 `--dry-run` 替代）
- [ ] 有 **schema 子命令**做 runtime introspection
- [ ] 错误返回**结构化 JSON 含 suggestion 字段**
- [ ] tool schema 不**全部预加载**（只暴露核心 + 索引）

任一条 no → 回到对应 phase 修。
