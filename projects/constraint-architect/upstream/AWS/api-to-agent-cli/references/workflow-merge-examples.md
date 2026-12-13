# Workflow Merge 5 个真实案例

**这是这个 Skill 最重要的 reference。** Phase 2 卡壳的本质是：用户面对一份 OpenAPI spec，想不出来"这些 endpoint 怎么合并"。下面 5 个案例覆盖典型的合并模式。

每个案例分三块：1) 1:1 包装的样子（陷阱）/ 2) workflow merge 后的样子 / 3) merge 内部串了哪些 endpoint。

---

## Case 1：日历 — schedule-meeting

**场景**：Agent 帮用户安排一次会议。

### ✗ 1:1 包装（4 个 endpoint → 4 个 command）

```bash
# Agent 必须自己拼装 workflow
internal-cli users search --query "Jane Smith"
# → [{id: "u_4f8a", name: "Jane Smith"}, ...]
internal-cli users get --id u_4f8a
# → {id, email, timezone, ...}
internal-cli calendar free-busy --user-id u_4f8a --start ... --end ...
# → [{start: ..., end: ...}, ...]
internal-cli events create --calendar-id u_4f8a --title ... --start ... --end ... --attendees ...
# → {event_id: ...}
```

**问题**：4 步、4 次 round-trip、UUID 多次往返（hallucinate 风险）、agent 必须自己处理时区计算。

### ✓ Workflow Merge（1 个 command）

```bash
internal-cli schedule-meeting \
  --with "Jane Smith" \
  --topic "Q1 review" \
  --duration 30m \
  --within "next 3 days" \
  --output json
```

**输入用语义化标识**（"Jane Smith"，不是 UUID）；时间窗口是自然语言；duration 是人类格式。

### 内部 fan-out

```
schedule-meeting 内部：
  1. resolve_user(name) → user_id (模糊匹配 + 多结果时返回 disambiguation)
  2. get_user_timezone(user_id) → tz
  3. find_common_free_slots(my_id, user_id, duration, window)
     → 取第一个 slot
  4. create_event(...) → event_id
  5. send_invite(...)
```

**注意**：找不到唯一用户时，返回 `error: ambiguous_user, candidates: [...]`，让 agent 用更精确的输入重试，不要默默选第一个。

---

## Case 2：订单 — refund-order

**场景**：Agent 处理客户退款。

### ✗ 1:1 包装（5 个 endpoint）

```bash
internal-cli orders search --customer-id ...
internal-cli orders get --order-id ...
internal-cli refunds create --order-id ... --amount ...
internal-cli refunds notify-customer --refund-id ...
internal-cli orders update-status --order-id ... --status refunded
```

### ✓ Workflow Merge

```bash
# Step 1: 查找争议订单
internal-cli list-disputed-orders --customer "jane@acme.com" --output json

# Step 2: 退款（dry-run 先）
internal-cli refund-order \
  --order-id ORD-12345 \
  --amount 847.00 \
  --reason "shipping damage" \
  --dry-run

# Step 3: dry-run OK，去掉 flag 真退
internal-cli refund-order \
  --order-id ORD-12345 \
  --amount 847.00 \
  --reason "shipping damage"
```

**Mutation 类命令必须有 `--dry-run`。** Agent 会先 dry-run 验证，再执行。

### 内部 fan-out

```
refund-order 内部：
  1. validate_order_exists(order_id) → 否则 error: order_not_found + suggestion
  2. validate_refund_amount(order_id, amount) → 否则 error: invalid_amount
  3. dry_run? → 渲染预期变更，不写
  4. create_refund() → refund_id
  5. notify_customer(refund_id)
  6. update_order_status(order_id, "refunded")
  7. 返回 {refund_id, customer_notified: true, order_status: "refunded"}
```

---

## Case 3：日志 — investigate-error

**场景**：Agent 排查生产 bug，需要查日志、相关 metrics、最近部署。

### ✗ 1:1 包装（6 个 endpoint）

```bash
logs query --service api-gw --level error --since 1h
metrics query --metric error_rate --dimension service=api-gw
deployments list --service api-gw --since 1h
incidents list --service api-gw
traces query --service api-gw --status error
alerts list --service api-gw --status active
```

### ✓ Workflow Merge

```bash
internal-cli investigate \
  --service api-gw \
  --time-range "last 1h" \
  --output json
```

返回一个**整合的 investigation report**：

```json
{
  "errors": {"count": 47, "top_pattern": "503 Service Unavailable", ...},
  "metrics_anomalies": [{"metric": "p99_latency", "delta": "+340%"}],
  "recent_deployments": [{"version": "v2.1.4", "deployed_at": "...", "rollback_available": true}],
  "active_alerts": [...],
  "suggestion": "deployment v2.1.4 (15min ago) correlates with error spike — consider rollback"
}
```

**关键设计点**：返回结果含 `suggestion`，告诉 agent 下一步。这就是 AXI 的 contextual disclosure。

### 内部 fan-out

```
investigate 内部并行：
  1. logs.query() ‖ metrics.query() ‖ deployments.list() ‖ incidents.list()
  2. 关联分析：deployment.deployed_at 是否在 error spike 窗口内？
  3. 输出整合 + suggestion
```

---

## Case 4：用户管理 — provision-user

**场景**：Agent 给新员工开通账号、加入组、授权 SaaS。

### ✗ 1:1 包装（7 个 endpoint）

```bash
users create --email ... --name ...
groups add-member --group engineering --user-id ...
saas grant --app github --user-id ...
saas grant --app slack --user-id ...
saas grant --app figma --user-id ...
emails send-welcome --user-id ...
audit log --action user_created --user-id ...
```

### ✓ Workflow Merge

```bash
internal-cli provision-user \
  --email "alice@acme.com" \
  --role engineer \
  --manager "bob@acme.com" \
  --start-date 2026-06-01 \
  --output json
```

`role` 决定加哪个组、授权哪些 SaaS——这是业务逻辑，不该 agent 自己拼。

### 内部 fan-out

```
provision-user 内部：
  1. role_to_groups_map(role) → ["engineering", "all-staff"]
  2. role_to_saas_apps(role) → ["github", "slack", "figma", "notion"]
  3. create_user() → user_id
  4. add_to_groups() ‖ grant_saas_apps()  (并行)
  5. send_welcome_email()
  6. audit_log()
  7. 返回 {user_id, groups_added: [...], saas_granted: [...], welcome_sent: true}
```

**关键**：`role` 是业务语义参数，agent 不需要知道"engineer 应该加哪些组"——这是 CLI 的职责。

---

## Case 5：报表 — generate-report

**场景**：Agent 生成销售周报。

### ✗ 1:1 包装（4 个 endpoint）

```bash
sales query --start ... --end ... --group-by region
sales query --start ... --end ... --group-by product  # 上一周对比
sales top-performers --start ... --end ...
forecasts get --period current-quarter
```

### ✓ Workflow Merge

```bash
internal-cli generate-report \
  --type sales-weekly \
  --week "this week" \
  --format markdown \
  --output json
```

返回结构化的报表对象，agent 可以直接 dump 给用户或继续处理。

### 内部 fan-out

```
generate-report 内部：
  1. resolve_time_range("this week") → (start, end)
  2. sales.query() ‖ sales.query(prev_week) ‖ top_performers() ‖ forecasts.get()  (并行)
  3. compute_deltas(this_week vs prev_week)
  4. format_markdown()
  5. 返回 {markdown: "...", json_data: {...}, metadata: {...}}
```

**为什么不让 agent 自己组装报表？**
- agent 串多个 command 时容易丢字段
- 周报"应该长什么样"是产品决策，不是 agent 决策
- 一次返回所有数据，比 agent 串 4 个 endpoint 快 50%+ 延迟

---

## Merge 模式归纳

从 5 个案例提炼出 **5 种典型合并模式**：

| 模式 | 特征 | 案例 |
|------|------|------|
| **Resolve-Then-Act** | 先用语义标识查到 ID，再用 ID 操作 | Case 1（用 name 找 user_id）|
| **Lifecycle Bundling** | 一个业务事件涉及多个状态变更 + 通知 | Case 2 退款（refund + notify + update）、Case 4 onboarding |
| **Parallel Aggregation** | 多个数据源并行查询，合并结果 + 分析 | Case 3 investigate、Case 5 report |
| **Business-Logic Encapsulation** | role/policy 决定下游行为，不让 agent 自己映射 | Case 4 provision-user 用 `role` |
| **Two-Step Mutation** | dry-run 验证 + 真实执行 | Case 2 refund-order |

---

## Phase 2 自检

为每个 agent task 设计 command 后，问自己：
1. command 名是不是动词-名词，agent 一眼能懂用途？
2. 输入是不是用了语义标识（name/email/slug），不是 UUID？
3. 内部 fan-out 是不是真的减少了 agent 的 round-trip？
4. mutation 是不是有 dry-run？
5. 错误是不是返回了 suggestion，引导 agent 下一步？
6. 输出是不是含 contextual disclosure（"下一步建议"）？

如果 6 个问题都是 yes，这个 command 算合格。

---

## 警告：常见 anti-merge

- **把"查一下 X 的 Y"也合并成 command**：太细的查询不需要合并，保留原 list/get 即可。合并的对象是 *workflow*，不是任意 endpoint
- **合并到一个超级 command**：`internal-cli do-everything --task X` 不是合并，是把责任甩给 agent
- **合并成 stateful session**：`internal-cli session start` 然后多次调用——这是 MCP 模式，不是 CLI 模式
