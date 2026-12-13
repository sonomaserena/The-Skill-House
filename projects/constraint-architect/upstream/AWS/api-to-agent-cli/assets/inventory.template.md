# Inventory — `<your-cli-name>`

> Phase 1 产出。把"有什么 API"和"agent 要做什么任务"两份清单都列出来。

**起手日期**：YYYY-MM-DD
**API 来源**：<OpenAPI spec 路径 / Swagger URL / SDK 仓库 / 内部 wiki>

---

## A. Endpoint 清单

按 resource 分组。每个 endpoint 一行。

### Resource: `users`

| Method | Path | 说明 | Auth scope |
|--------|------|------|----------|
| GET | `/v1/users` | 列出 users（支持 filter） | `users:read` |
| GET | `/v1/users/{id}` | 获取单个 user | `users:read` |
| POST | `/v1/users` | 创建 user | `users:write` |
| PATCH | `/v1/users/{id}` | 更新 user | `users:write` |
| DELETE | `/v1/users/{id}` | 删除 user | `users:delete` |

### Resource: `orders`

| Method | Path | 说明 | Auth scope |
|--------|------|------|----------|
| GET | `/v1/orders` | 列出 orders | `orders:read` |
| GET | `/v1/orders/{id}` | 获取单个 order | `orders:read` |
| POST | `/v1/orders/{id}/refund` | 退款 | `orders:write` |
| POST | `/v1/orders/{id}/cancel` | 取消 | `orders:write` |
| ... | ... | ... | ... |

### Resource: `<...>`

...

**Endpoint 总数**：__ 个

---

## B. Agent Task 清单 ⭐

**这是关键**——不是"用户能做什么"，而是"**agent 在和用户对话时**会发起什么调用"。每条任务必须能描述 agent 触发场景。

| # | Agent Task | 触发场景（agent 看到什么会发起这个调用） | 期望输入 | 期望输出 | 当前需要几个 endpoint |
|---|-----------|--------------------------------------|---------|---------|--------------------|
| 1 | 安排会议 | 用户："帮我和 Jane 约个 30 分钟会议讨论 Q1" | name + topic + duration | 会议链接 + 时间 | 4 |
| 2 | 处理退款 | 用户："给 jane@acme.com 的最近订单退 $847" | customer + amount + reason | 退款 ID + 通知状态 | 5 |
| 3 | 查找争议订单 | 用户："最近有哪些争议订单？" | filter（time / customer / status） | 订单列表 | 1（已 list） |
| 4 | 调研客户 | 用户："给我看看 jane@acme.com 的历史" | customer | 历史订单 + 退款 + tickets | 4 |
| 5 | 给新员工开账号 | 用户："给 alice@acme.com 开个工程师账号" | email + role + manager | 账号 + 加组 + SaaS 授权 | 7 |
| ... | ... | ... | ... | ... | ... |

**Agent task 数量**：__ 个

**强制约束**：≥ 10 个 agent task。少于这个数 → 用户没认真想，回去补。

---

## C. 初步合并比预估

```
endpoint_count = __
expected_command_count ≈ agent_task_count × 1.2  (留 20% 给纯查询/admin)
expected_merge_ratio = endpoint_count / expected_command_count
```

**目标 merge_ratio 区间**：3-10。

如果你算出来 < 3 → 这是 1:1 包装陷阱信号。可能原因：
- agent task 列得太碎（"获取 user"应合并到"调研客户"里）
- endpoint 本来就少（< 30），那这个 Skill 可能不需要——直接用 raw API 即可

如果 > 10 → 可能合并过度，agent 会有"超级命令"难以理解。

---

## D. 先验风险标记

标注下面这些 endpoint 在 Phase 2-3 需要特别关注：

- [ ] 有哪些 endpoint 涉及 **destructive 操作**（DELETE / 不可逆 update）？这些命令必须在 Phase 3 加 `--dry-run`
- [ ] 有哪些 endpoint 接受 **PII**（customer email / SSN / payment info）？这些参数在 Phase 3 必须有 input validation
- [ ] 有哪些 endpoint 返回 **大 payload**（> 5KB / > 50 字段）？Phase 3 必须默认 field mask
- [ ] 有哪些 endpoint **需要特殊 auth**（admin scope / cross-account）？Phase 4 SKILL.md 必须说明
- [ ] 有哪些 endpoint **限流严格**（< 10 req/min）？Phase 3 错误处理必须含 retry_after_seconds

---

## E. Open Questions

写完 Phase 1 后，列出还需要用户回答的问题。Phase 2 开工前必须解决：

- [ ] 用户实际部署环境（agent 有 shell 吗？是 Claude Code 还是 API-only？）
- [ ] Token 哪里来（已有 token 系统？还是要新设计？）
- [ ] 是否需要 cross-tenant 支持
- [ ] 灰度策略（先支持哪些 agent task？）
- [ ] ...

---

## Gate

- [ ] Endpoint 清单完整（按 resource 分组）
- [ ] Agent task 数量 ≥ 10
- [ ] 每个 agent task 有触发场景描述
- [ ] Merge ratio 预估在 3-10 区间
- [ ] 先验风险标记完成
- [ ] Open questions 用户已回答

**全部 ✓ 才能进 Phase 2。**
