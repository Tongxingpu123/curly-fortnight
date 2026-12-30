# curly-fortnight

curly-fortnight 的工程脚手架仓库，提供统一的目录结构、README 规范、许可证与基础 CI，供后续业务代码按约定落地。

> 当前状态：脚手架阶段。仓库尚无业务实现，`src/curly_fortnight/` 仅含包入口占位。

## 技术基线

| 项目 | 选型 | 说明 |
| --- | --- | --- |
| 语言 | Python 3.11+ | `requires-python = ">=3.11"`，CI 覆盖 3.11 / 3.13 |
| 构建 | setuptools + `pyproject.toml` | 单一配置源，不再使用 `setup.py` |
| 依赖管理 | pip + `pip install -e ".[dev]"` | 依赖声明统一写在 `pyproject.toml` |
| 代码检查 | ruff（lint + format） | 规则集见 `[tool.ruff.lint]` |
| 测试 | pytest | 用例放 `tests/`，与 `src/` 同名镜像 |

> 该基线是可替换的默认值：若后续确定其他技术栈，请在同一个 PR 内同步更新本表、`pyproject.toml` 与 CI 工作流。

## 快速开始

```bash
git clone https://github.com/Tongxingpu123/curly-fortnight.git
cd curly-fortnight

python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

## 开发命令

| 用途 | 命令 |
| --- | --- |
| 安装（含开发依赖） | `pip install -e ".[dev]"` |
| 代码检查 | `ruff check .` |
| 格式校验 | `ruff format --check .` |
| 自动格式化 | `ruff format .` |
| 运行测试 | `pytest` |
| 构建分发包 | `python -m build` |

提交前请至少保证 `ruff check .`、`ruff format --check .`、`pytest` 三条命令在本地通过。

## 目录结构约定

```text
.
├── .github/workflows/ci.yml   # CI：lint、format、test、build
├── docs/                      # 设计与规范文档
│   └── readme-standard.md     # README 编写规范
├── src/curly_fortnight/       # 全部业务代码，包名与项目名对应
│   └── __init__.py
├── tests/                     # 测试代码，目录结构与 src/ 镜像
│   └── test_package.py
├── pyproject.toml             # 项目元数据、依赖、lint 与 pytest 配置
├── LICENSE
└── README.md
```

约定细则：

- **源码只放 `src/`**：采用 src-layout，避免直接 `import` 到工作区未安装的文件，保证测试跑的是安装后的包。
- **测试只放 `tests/`**：文件名统一 `test_*.py`，模块名与 `src/` 下被测模块一一对应。
- **文档只放 `docs/`**：设计说明、规范、决策记录（ADR）等；根目录不再新增零散 `.md`。
- **配置集中在 `pyproject.toml`**：不新增 `setup.cfg`、`.flake8`、`pytest.ini` 等分散配置。
- **不要提交产物与凭据**：产物、缓存、虚拟环境、`.env` 由 `.gitignore` 拦截；新增敏感配置请先补 `.gitignore` 并提供 `.env.example`。

## README 规范

本仓库所有子模块如需独立 README，须遵循 [docs/readme-standard.md](docs/readme-standard.md)：固定的章节顺序、必填项、标题层级与命令块的写法。根 README 自身即按该规范编写。

## CI

`.github/workflows/ci.yml` 在 `push`（`main`）与所有 `pull_request` 上触发，包含：

1. `lint`：`ruff check` + `ruff format --check`；
2. `test`：Python 3.11 / 3.13 矩阵运行 `pytest`；
3. `build`：`python -m build` 验证打包可用。

上述任一环节失败即视为不通过，不应合并。

## 分支与提交

- 默认分支 `main`，禁止直接推送，改动一律走分支 + Pull Request；
- 分支命名建议 `feat/`、`fix/`、`chore/`、`docs/` 前缀；
- 提交信息采用 Conventional Commits（如 `feat: 增加订单校验`），一条提交只做一件事。

## 许可证

本项目采用 [MIT License](LICENSE)。
