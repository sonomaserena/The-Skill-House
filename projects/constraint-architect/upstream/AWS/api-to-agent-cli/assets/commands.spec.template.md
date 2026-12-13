# Commands Spec — `<your-cli-name>`

> Phase 2 产出。把 N 个 endpoint 合并成 30-50 个 agent-facing command。

**Inventory 链接**：[inventory.md](./inventory.md)
**起手日期**：YYYY-MM-DD

---

## Merge 统计

| 指标 | 数值 |
|------|------|
| Endpoint 总数 | __ |
| Command 总数 | __ |
| **Merge ratio** | __ ✓ / ✗（< 3 触发警报）|

---

## Command 清单

按合并模式分组。每个 command 一个 section。

### 模式：Resolve-Then-Act

#### `schedule-meeting`

**对应 agent task**：#1 安排会议

**描述**：和指定的人约一次会议；自动找双方空闲时间，创建事件并发邀请。

**输入参数**：

| Flag | Type | Required | 说明 |
|------|------|----------|------|
| `--with` | string | yes | 会议对方（name 或 email；语义标识） |
| `--topic` | string | yes | 会议主题 |
| `--duration` | string | yes | 时长（如 `30m`, `1h`） |
| `--within` | string | no | 时间窗口（如 `next 3 days`，默认 7 天） |
| `--output` | enum | no | `json` / `table` / `toon` |

**Mutation**：✓ 是（创建事件 + 发邀请）→ Phase 3 必须加 `--dry-run`

**内部 fan-out**：
1. `GET /v1/users?search={with}` → resolve user_id（多匹配 → 返回 disambiguation）
2. `GET /v1/users/{user_id}` → 拿 timezone
3. `POST /v1/calendar/free-busy` → 计算双方共同空闲
4. `POST /v1/events` → 创建事件
5. `POST /v1/events/{id}/invites` → 发邀请

**输出（成功）**：
```json
{
  "event_id": "evt_8a3f",
  "scheduled_at": "2026-05-27T14:00:00Z",
  "attendees": ["me@acme.com", "jane@acme.com"],
  "invite_sent": true,
  "calendar_link": "https://..."
}
```

**错误场景**：
- `ambiguous_user` → 返回 candidates list
- `no_common_slot` → 返回前 3 个可选时间，suggestion 是"放宽 --within 或调整 --duration"
- `unauthorized` → exit_code 2

---

#### `<其他 resolve-then-act 命令...>`

---

### 模式：Lifecycle Bundling

#### `refund-order`

**对应 agent task**：#2 处理退款

**描述**：执行退款（含创建退款记录、通知客户、更新订单状态）。

**输入参数**：

| Flag | Type | Required | 说明 |
|------|------|----------|------|
| `--order-id` | string | yes | Order ID（语义化前缀 `ORD-`） |
| `--amount` | float | yes | 退款金额（USD） |
| `--reason` | string | yes | 退款原因（审计用） |
| `--dry-run` | bool | no | 不执行，只显示预期变更 |

**Mutation**：✓ 是 → 已含 `--dry-run`

**内部 fan-out**：
1. `GET /v1/orders/{order_id}` → 验证存在 + 拿当前 status / total
2. validate amount ≤ order.total
3. dry-run? 渲染预期变更 + return
4. `POST /v1/orders/{order_id}/refund` → refund_id
5. `POST /v1/notifications/refund-confirmed` → notify customer
6. `PATCH /v1/orders/{order_id}` → status = "refunded"

---

#### `<其他 lifecycle bundling 命令...>`

---

### 模式：Parallel Aggregation

#### `investigate`

...

---

### 模式：Business-Logic Encapsulation

#### `provision-user`

...

---

### 模式：纯查询（不需要合并）

这部分保留接近 1:1 的命令——简单的 list/get 不需要合并。

#### `list-orders`

```
GET /v1/orders → list-orders --filter status=pending --limit 20
```

---

## Self-Check

为每个 command 过一遍：

| Command | 动词-名词命名 | 语义化输入 | 内部减少 round-trip | mutation 有 dry-run | 错误含 suggestion | 输出含 contextual disclosure |
|---------|--------------|-----------|---------------------|---------------------|------------------|------------------------------|
| `schedule-meeting` | ✓ | ✓ | ✓ (4→1) | ✓ | ✓ | ✓ |
| `refund-order` | ✓ | ✓ | ✓ (5→1) | ✓ | ✓ | ✓ |
| ... | | | | | | |

任一列 ✗ → 回去改。

---

## Gate

- [ ] Merge ratio ≥ 3
- [ ] 每个 command 都列了内部 fan-out
- [ ] 所有 mutation 都标了 dry-run 需求
- [ ] 输入用语义化标识（不强制 UUID）
- [ ] 错误场景列出 + suggestion 设计
- [ ] 用户 review 确认

**全部 ✓ 才能进 Phase 3。**
