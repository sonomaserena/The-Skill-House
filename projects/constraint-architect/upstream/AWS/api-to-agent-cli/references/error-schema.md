# Structured Error Schema

所有错误必须返回结构化 JSON，**不能**是 stack trace 或纯 error code。

---

## JSON Schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "required": ["error", "message", "exit_code"],
  "properties": {
    "error": {
      "type": "string",
      "description": "snake_case 错误标识，agent 用它分支处理",
      "examples": ["order_not_found", "invalid_amount", "rate_limited", "auth_expired"]
    },
    "message": {
      "type": "string",
      "description": "1-2 句人类可读说明，含具体上下文（哪个资源、什么值）"
    },
    "suggestion": {
      "type": "string",
      "description": "Agent 该做什么的具体建议，含可执行的命令示例"
    },
    "exit_code": {
      "type": "integer",
      "enum": [1, 2, 3, 4, 124]
    },
    "retryable": {
      "type": "boolean",
      "description": "true = 等待后重试可能成功；false = 必须修正输入或停止"
    },
    "retry_after_seconds": {
      "type": "integer",
      "description": "仅在 retryable=true 且确切已知 backoff 时设置"
    },
    "context": {
      "type": "object",
      "description": "附加结构化数据（candidates 列表、当前 quota、相关 ID 等）"
    }
  }
}
```

---

## Exit Code 体系

| Code | 含义 | retryable | Agent 该做什么 |
|------|------|-----------|---------------|
| 0 | 成功 | — | 继续下一步 |
| 1 | 瞬态错误（连接断开 / 5xx） | true | 读 stderr 诊断，等待后重试 |
| 2 | 配置/认证错误（token 过期 / 缺凭证） | false | 停止，报告缺失凭证 |
| 3 | 输入验证失败（参数错 / 资源不存在） | false | 修正输入后重试 |
| 4 | 速率限制 | true (with retry_after) | 等待 retry_after_seconds 后重试 |
| 124 | 超时 | true | 重试，或拆分请求 |

---

## 范例集

### Resource Not Found

```json
{
  "error": "order_not_found",
  "message": "Order ID 'ORD-99999' does not exist in account 'acme-corp'",
  "suggestion": "Use 'internal-cli list-disputed-orders --customer jane@acme.com' to find valid order IDs",
  "exit_code": 3,
  "retryable": false
}
```

### Ambiguous Input（多匹配）

```json
{
  "error": "ambiguous_user",
  "message": "Multiple users matched 'jane'",
  "suggestion": "Provide a more specific identifier (email or full name)",
  "exit_code": 3,
  "retryable": false,
  "context": {
    "candidates": [
      {"id": "u_4f8a", "name": "Jane Smith", "email": "jane.smith@acme.com"},
      {"id": "u_9c2d", "name": "Jane Doe", "email": "jane.doe@acme.com"}
    ]
  }
}
```

### Auth Failure

```json
{
  "error": "auth_token_expired",
  "message": "API token expired at 2026-05-26T10:23:00Z",
  "suggestion": "Refresh INTERNAL_API_TOKEN env var, or run 'internal-cli auth refresh' (non-interactive)",
  "exit_code": 2,
  "retryable": false
}
```

### Rate Limited

```json
{
  "error": "rate_limited",
  "message": "Rate limit exceeded for endpoint 'orders.search'",
  "suggestion": "Wait 60s and retry, or batch requests using 'orders bulk-get'",
  "exit_code": 4,
  "retryable": true,
  "retry_after_seconds": 60,
  "context": {
    "current_rate": "120/min",
    "limit": "100/min"
  }
}
```

### Validation Failure

```json
{
  "error": "invalid_refund_amount",
  "message": "Refund amount $1500.00 exceeds order total $847.00",
  "suggestion": "Use --amount with a value <= $847.00, or use 'orders get --order-id ORD-12345' to confirm the order total",
  "exit_code": 3,
  "retryable": false,
  "context": {
    "order_total": 847.00,
    "requested_refund": 1500.00,
    "max_allowed": 847.00
  }
}
```

### Transient（5xx）

```json
{
  "error": "upstream_unavailable",
  "message": "Backend service 'orders-api' returned 503 Service Unavailable",
  "suggestion": "Retry in 10-30s. If failures persist > 5min, escalate via 'internal-cli health-check --service orders-api'",
  "exit_code": 1,
  "retryable": true,
  "retry_after_seconds": 15
}
```

### Timeout

```json
{
  "error": "timeout",
  "message": "Request to 'reports.generate' exceeded 30s timeout",
  "suggestion": "Reduce scope (e.g. shorter time-range), or use 'reports.generate-async' for long-running reports",
  "exit_code": 124,
  "retryable": true
}
```

---

## 实现要点

### Python Typer 实现

```python
import typer, json, sys
from enum import IntEnum

class ExitCode(IntEnum):
    SUCCESS = 0
    TRANSIENT = 1
    AUTH = 2
    VALIDATION = 3
    RATE_LIMIT = 4
    TIMEOUT = 124

def emit_error(
    error: str,
    message: str,
    suggestion: str,
    exit_code: ExitCode,
    retryable: bool = False,
    retry_after: int | None = None,
    context: dict | None = None,
):
    payload = {
        "error": error,
        "message": message,
        "suggestion": suggestion,
        "exit_code": int(exit_code),
        "retryable": retryable,
    }
    if retry_after is not None:
        payload["retry_after_seconds"] = retry_after
    if context is not None:
        payload["context"] = context
    print(json.dumps(payload), file=sys.stderr)
    raise typer.Exit(code=int(exit_code))
```

### 关键约束

- **stderr 写错误 JSON**，stdout 只放成功输出（避免 mixed stream）
- **单行 JSON**（不 pretty-print），stderr 解析方便
- **suggestion 必须是可执行的**（含具体命令或参数），不是"please check your input"
- **retryable=true 时尽量带 retry_after_seconds**，agent 不用瞎猜 backoff
