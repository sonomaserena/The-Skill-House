# Python Typer 写法指南

**主推 Python + [Typer](https://typer.tiangolo.com)**——Typer 用 type hints 自动生成 schema、help、validation。10 条原则中至少 5 条它自动给你。

完整可运行示例见 [`assets/example-hello-cli/`](../assets/example-hello-cli/)，下面是写法要点。

---

## 安装

```bash
pip install typer rich
```

---

## 项目骨架

```
my-cli/
├── pyproject.toml
├── SKILL.md                    # ← Phase 4 产出，必须 ship
├── README.md
├── src/my_cli/
│   ├── __init__.py
│   ├── main.py                 # Typer app 入口
│   ├── commands/
│   │   ├── orders.py
│   │   ├── users.py
│   │   └── ...
│   ├── core/
│   │   ├── output.py           # JSON/table 输出 + field masks
│   │   ├── errors.py           # 结构化 error
│   │   ├── validate.py         # input hardening
│   │   └── auth.py             # 非交互式认证
│   └── schema.py               # schema 自省命令
└── tests/
```

---

## 核心写法

### 1. 全局 `--output` flag

```python
import typer
from typing import Annotated
from enum import Enum

app = typer.Typer(
    no_args_is_help=True,
    pretty_exceptions_enable=False,  # ← 关键：不要 rich traceback，agent 解析不了
)

class OutputFormat(str, Enum):
    table = "table"
    json = "json"
    toon = "toon"

@app.callback()
def main(
    ctx: typer.Context,
    output: Annotated[
        OutputFormat,
        typer.Option("--output", "-o", help="Output format (auto: json when stdout is not TTY)"),
    ] = OutputFormat.table,
):
    """Internal CLI for ACME — agent-friendly."""
    # 关键：stdout 非 TTY 自动切 JSON
    import sys
    if not sys.stdout.isatty() and output == OutputFormat.table:
        output = OutputFormat.json
    ctx.obj = {"output": output}
```

### 2. 命令：`orders refund` 完整范式

```python
import typer
from typing import Annotated, Optional
from .core.output import emit
from .core.errors import emit_error, ExitCode
from .core.validate import validate_id, validate_reason

orders_app = typer.Typer()
app.add_typer(orders_app, name="orders")

@orders_app.command("refund")
def refund(
    ctx: typer.Context,
    order_id: Annotated[
        str,
        typer.Option("--order-id", help="Order ID, e.g. ORD-12345 (semantic, not UUID)"),
    ],
    amount: Annotated[
        float,
        typer.Option("--amount", help="Refund amount in USD"),
    ],
    reason: Annotated[
        str,
        typer.Option("--reason", help="Required for audit trail"),
    ],
    dry_run: Annotated[
        bool,
        typer.Option("--dry-run", help="Show what would change without executing"),
    ] = False,
    fields: Annotated[
        Optional[str],
        typer.Option("--fields", help="Comma-separated fields to include in output"),
    ] = None,
):
    """
    Refund an order. Mutation — always use --dry-run first.

    Examples:
      internal-cli orders refund --order-id ORD-12345 --amount 847.00 --reason "shipping damage" --dry-run
      internal-cli orders refund --order-id ORD-12345 --amount 847.00 --reason "shipping damage"
    """
    # Input hardening
    validate_id(order_id, prefix="ORD-")
    validate_reason(reason)
    if amount <= 0:
        emit_error(
            error="invalid_refund_amount",
            message=f"Refund amount {amount} must be positive",
            suggestion="Use --amount with a value > 0",
            exit_code=ExitCode.VALIDATION,
        )

    # Business logic（占位 — 用户/后续 agent 填）
    order = fetch_order(order_id)  # noqa
    if not order:
        emit_error(
            error="order_not_found",
            message=f"Order ID '{order_id}' does not exist",
            suggestion=f"Use 'internal-cli list-disputed-orders --customer ...' to find valid order IDs",
            exit_code=ExitCode.VALIDATION,
        )

    if amount > order.total:
        emit_error(
            error="refund_exceeds_total",
            message=f"Refund amount ${amount:.2f} exceeds order total ${order.total:.2f}",
            suggestion=f"Use --amount with a value <= ${order.total:.2f}",
            exit_code=ExitCode.VALIDATION,
            context={"order_total": order.total, "requested_refund": amount},
        )

    if dry_run:
        emit(
            ctx,
            {
                "would_refund": {
                    "order_id": order_id,
                    "amount": amount,
                    "current_status": order.status,
                    "next_status": "refunded",
                    "customer_will_be_notified": True,
                },
                "dry_run": True,
            },
            fields=fields,
        )
        return

    refund_id = create_refund(order_id, amount, reason)  # noqa
    notify_customer(refund_id)  # noqa
    update_order_status(order_id, "refunded")  # noqa

    emit(
        ctx,
        {
            "refund_id": refund_id,
            "order_id": order_id,
            "amount": amount,
            "customer_notified": True,
            "order_status": "refunded",
        },
        fields=fields,
    )
```

### 3. `core/output.py` — JSON / field masks / TTY 检测

```python
import json, sys, typer
from typing import Optional, Any

def emit(ctx: typer.Context, data: Any, fields: Optional[str] = None):
    """统一输出。根据 ctx.obj['output'] 选 format；fields 做投影。"""
    fmt = ctx.obj["output"]

    # Field mask
    if fields and isinstance(data, dict):
        keep = [f.strip() for f in fields.split(",")]
        data = {k: v for k, v in data.items() if k in keep}
    elif fields and isinstance(data, list):
        keep = [f.strip() for f in fields.split(",")]
        data = [{k: v for k, v in item.items() if k in keep} for item in data]

    if fmt == "json":
        print(json.dumps(data))
    elif fmt == "toon":
        from .toon import dumps as toon_dumps  # 自行实现或用第三方
        print(toon_dumps(data))
    else:
        from rich.console import Console
        from rich.table import Table
        # ... 渲染 table
```

### 4. `core/errors.py` — 结构化错误

参见 [error-schema.md](error-schema.md)。完整 `emit_error` 实现在那里。

### 5. `core/validate.py` — Input hardening

```python
import re
from .errors import emit_error, ExitCode

CONTROL_CHARS = re.compile(r"[\x00-\x1f\x7f]")
SUSPICIOUS_CHARS = re.compile(r"[?#%]")

def validate_id(value: str, prefix: str = "", max_len: int = 64):
    if CONTROL_CHARS.search(value):
        emit_error(
            error="invalid_input_control_chars",
            message=f"Input contains control characters",
            suggestion="Strip control characters from input before retrying",
            exit_code=ExitCode.VALIDATION,
        )
    if SUSPICIOUS_CHARS.search(value):
        emit_error(
            error="invalid_input_suspicious_chars",
            message=f"Resource ID contains '?', '#' or '%' — likely malformed",
            suggestion=f"Use a clean ID like '{prefix}12345', without query strings or URL encoding",
            exit_code=ExitCode.VALIDATION,
        )
    if len(value) > max_len:
        emit_error(
            error="invalid_input_too_long",
            message=f"Input length {len(value)} exceeds limit {max_len}",
            suggestion=f"Truncate input to {max_len} characters",
            exit_code=ExitCode.VALIDATION,
        )
    if prefix and not value.startswith(prefix):
        emit_error(
            error="invalid_input_prefix",
            message=f"Expected ID with prefix '{prefix}', got '{value}'",
            suggestion=f"Use IDs like '{prefix}12345'",
            exit_code=ExitCode.VALIDATION,
        )

def validate_reason(value: str, max_len: int = 500):
    if CONTROL_CHARS.search(value):
        emit_error(
            error="invalid_input_control_chars",
            message="Reason contains control characters",
            suggestion="Provide a plain text reason",
            exit_code=ExitCode.VALIDATION,
        )
    if len(value) > max_len:
        emit_error(
            error="invalid_input_too_long",
            message=f"Reason length {len(value)} exceeds limit {max_len}",
            suggestion=f"Truncate reason to {max_len} characters",
            exit_code=ExitCode.VALIDATION,
        )
```

### 6. `schema.py` — Runtime introspection

```python
import json, typer
from typer.main import get_command

@app.command("schema")
def schema_cmd(
    command_path: str = typer.Argument(None, help="Command path, e.g. orders.refund. Omit for all."),
    all: bool = typer.Option(False, "--all"),
):
    """Print JSON schema for command(s) — agents use this for self-discovery."""
    cli = get_command(app)
    if all or command_path is None:
        out = walk_commands(cli)  # 递归 dump
    else:
        out = describe_command(cli, command_path.split("."))
    print(json.dumps(out, indent=2))
```

### 7. `core/auth.py` — 非交互式认证

```python
import os
from pathlib import Path

def get_token() -> str:
    # 优先级：env > credential file > keychain
    token = os.environ.get("INTERNAL_API_TOKEN")
    if token:
        return token

    cred_file = Path.home() / ".config" / "internal-cli" / "credentials.json"
    if cred_file.exists():
        import json
        return json.loads(cred_file.read_text())["token"]

    # macOS keychain（仅人类便利路径，agent 不会走这里）
    # ...

    from .errors import emit_error, ExitCode
    emit_error(
        error="auth_missing",
        message="No API token found",
        suggestion="Set INTERNAL_API_TOKEN env var, or place credentials at ~/.config/internal-cli/credentials.json",
        exit_code=ExitCode.AUTH,
    )
```

---

## Type Hints 红线

- **所有参数都用 `Annotated[Type, typer.Option(...)]`**——不要用裸 `typer.Option(...)` 默认值
- **枚举用 `Enum` 子类**——Typer 自动生成 enum validation 和 help
- **Optional 用 `Optional[T]`** 或 `T | None`，不要用空字符串占位
- **Boolean 用 `--flag` 形式**（Typer 默认支持 `--dry-run` / `--no-dry-run`）

```python
# ✗ 不好
def cmd(name: str = typer.Option(...)):
    pass

# ✓ 好
def cmd(
    name: Annotated[str, typer.Option("--name", help="Customer name (e.g. 'Jane Smith')")],
):
    pass
```

---

## 不要做的事

- **不要 rich traceback**——`pretty_exceptions_enable=False`，agent 解析不了
- **不要 `click.confirm()` 或 `input()`**——任何 stdin 交互
- **不要 mix stdout/stderr**——成功输出走 stdout，错误走 stderr
- **不要在 stdout 输出 logging**——agent 会 parse 失败

---

## 替代框架的取舍

如果团队已经在用其他语言：

| 框架 | 语言 | 取舍 |
|------|------|------|
| **Typer** | Python | ⭐ 主推。type hints 直接出 schema；最适合 agent；社区最大 |
| Click | Python | 用过的话保留；新项目选 Typer |
| Cobra | Go | Go 生态主流；自动出 shell completion；schema 自省要自己写 |
| Commander | TypeScript/Node | TS 生态主流；schema 自省也要自己写 |
| Clap | Rust | 性能极好；schema 自省支持有限 |

**决策原则**：选团队已经熟的框架，比"理论上最好"重要。这个 Skill 的 prescriptive workflow（Phase 1-5）和原则适用所有框架，模板代码本身只是参考。
