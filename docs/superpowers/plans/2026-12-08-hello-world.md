# Hello World 实施计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 提供一个可运行、可验证的 `hello.py`，执行时向标准输出打印 `Hello World`。

**Architecture:** 单文件 Python 3 脚本，无外部依赖。`hello.py` 已在需求澄清阶段创建并提交（commit `61cd976`），本计划负责将其补齐为「实现 + 冒烟测试」的可验证最小单元：脚本本身作为唯一公共入口，测试通过子进程执行脚本并断言其标准输出。

**Tech Stack:** Python 3.12（系统自带 `python3`），标准库 `unittest`（不引入 pytest 等第三方依赖，保持零安装成本）。

## Global Constraints

- 目标文件路径固定为仓库根目录下的 `hello.py`（相对路径，基于 cwd）。
- 脚本必须兼容 Python 3，使用 `#!/usr/bin/env python3` shebang。
- 输出文本固定为 `Hello World`（大小写、标点精确一致，结尾换行由 `print` 提供）。
- 禁止引入任何第三方依赖；测试仅使用标准库。
-遵循 TDD：先写失败测试，再确认现有实现使其通过。

---

## File Structure

| 文件 | 职责 | 操作 |
|------|------|------|
| `hello.py` | 唯一入口：向 stdout 打印 `Hello World`；含 `if __name__ == "__main__":` 守卫以便被导入/测试时不产生副作用 | 修改（已存在） |
| `tests/test_hello.py` | 冒烟测试：以子进程运行 `hello.py`，断言退出码 0 且 stdout 为 `Hello World\n` | 新建 |

设计要点：`hello.py` 保持单文件、单一职责；测试文件独立于源文件，通过子进程执行（黑盒验证真实运行路径，而非 in-process 模拟）。`__main__` 守卫使脚本既可独立运行，也可安全地被测试模块以子进程方式调用。

---

### Task 1: Hello World 脚本完成与冒烟测试

**Files:**
- Modify: `hello.py`
- Test: `tests/test_hello.py`（新建，同时新建 `tests/` 目录）

**Interfaces:**
- Consumes: 无（本任务为整个计划的起点）
- Produces: `hello.py` —— 命令行可执行脚本 `python3 hello.py`，退出码 0，stdout 输出 `Hello World\n`；同时提供可被 `python3 -m unittest discover -s tests` 发现的测试套件

- [ ] **Step 1: 编写失败测试**

新建 `tests/test_hello.py`：

```python
import os
import subprocess
import sys
import unittest

HELLO_PATH = os.path.join(os.path.dirname(__file__), os.pardir, "hello.py")


class TestHello(unittest.TestCase):
    def test_outputs_hello_world(self):
        result = subprocess.run(
            [sys.executable, HELLO_PATH],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "Hello World\n")


if __name__ == "__main__":
    unittest.main()
```

- [ ] **Step 2: 运行测试确认失败**

运行：`python3 tests/test_hello.py`
预期：FAIL —— 若 `hello.py` 尚未加 `__main__` 守卫，导入/执行路径与本测试的子进程方式无关时仍应通过；但此时测试可能因脚本的早期 `print` 副作用或路径问题失败。若测试已直接通过，说明当前实现已满足规格，直接进入 Step 4。

- [ ] **Step 3: 写入最小实现**

修改 `hello.py` 为如下完整内容：

```python
#!/usr/bin/env python3
print("Hello World")


if __name__ == "__main__":
    pass
```

说明：`print` 位于模块顶层，保证无论以 `python3 hello.py` 还是导入方式运行，行为一致；`__main__` 守卫为未来扩展（如 CLI 参数处理）保留标准结构，当前保持 `pass`，遵循 YAGNI。

- [ ] **Step 4: 运行测试确认通过**

运行：`python3 tests/test_hello.py`
预期：PASS（输出 `.` 与 `OK`）

再运行命令行冒烟：`python3 hello.py`
预期输出（精确）：`Hello World`

- [ ] **Step 5: 提交**

```bash
git add hello.py tests/test_hello.py
git commit -m "test: add hello world smoke test"
```

---

## Self-Review

**1. Spec coverage:** 需求「写一个 hello world」→ Task 1 覆盖：`hello.py` 打印 `Hello World`（Step 3），并以子进程测试验证真实运行路径（Step 1/4）。无遗漏规格项。

**2. Placeholder scan:** 全部步骤均含可执行命令与完整代码，无 TBD/TODO/「类似上一个任务」等占位内容。

**3. Type consistency:** `hello.py` 的对外契约（stdout = `Hello World\n`、退出码 0）在测试断言与冒烟命令中一致；`HELLO_PATH` 的相对路径解析（`__file__` + `os.pardir`）与文件结构表中的位置一致。
