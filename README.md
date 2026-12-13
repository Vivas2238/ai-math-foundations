# ai-math-foundations

[![CI](https://github.com/Vivas2238/ai-math-foundations/actions/workflows/ci.yml/badge.svg)](https://github.com/Vivas2238/ai-math-foundations/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/Python-%E2%89%A53.12%20%7C%203.14-3776ab?style=flat-square&logo=python&logoColor=white)](https://www.python.org)
[![Git](https://img.shields.io/badge/Git-Ed25519%20Signed-blue?style=flat-square&logo=git&logoColor=white)](https://git-scm.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](LICENSE)

First-principles numerical linear algebra, reverse-mode scalar automatic differentiation, and pure-NumPy subsurface reservoir kernels (2D steady-state Darcy pressure grids and radial Darcy inflow with skin factor and productivity index), engineered for deterministic CPU-only execution under a `< 2 GB` memory footprint.

## Problem Statement

Modern machine learning frameworks abstract away the numerical mechanics behind matrix solves, automatic differentiation, and physical verification checks. For applied engineering in subsurface petroleum systems, teams need deterministic, memory-bounded (`< 2 GB` RAM) baselines that verify analytical gradients against finite differences and validate conservation invariants (flux balance residual and radial Thiem log-profile parity) without heavy GPU dependencies.

## Current Status & Scope

- **Live on `main` (Phase 01 Foundation)**: Python package layout (`src/ai_math_foundations/`), `pyproject.toml` configuration (`Python >= 3.12`, `NumPy >= 2.0`), automated GitHub Actions CI running `ruff check .` and `pytest -v` (`3/3` smoke tests passing across Python `3.12` and `3.14`), and Ed25519 SSH-signed trunk-based git history.
- **In Progress / Planned (Not Yet Merged on `main`)**: Linear algebra primitives (`dot`, `norm`, `projection`, linear solves), unit-validated SI/oilfield Darcy flow conversions (`0.001127` linear, `0.00708` radial inflow with skin factor `S`), reverse-mode scalar `Value` DAG autograd, vectorized `50x50` 2D steady-state Darcy pressure solver, and `cProfile`/`tracemalloc` benchmarks.

## Target Architecture

- **Linear Algebra & Subsurface Formulation**: Pure-NumPy vector/matrix primitives (`dot`, `norm`, `projection`, linear solves), unit-validated SI/oilfield Darcy flow conversions (`0.001127`), and radial Darcy inflow / productivity index (`J`) utilities.
- **Reverse-Mode Scalar Autograd**: Lightweight DAG `Value` node with topological-sort backpropagation (`+`, `*`, `**`, `exp`, `log`, `tanh`, `ReLU`), numerically verified against central finite differences (`< 1e-5` max error, zero `NaN`/`inf` leaks).
- **2D Darcy Flow & Radial Inflow Verification**: Vectorized `50x50` 2D finite-difference steady-state Darcy pressure solver (flux balance residual `< 1e-6`) and radial Darcy inflow + skin-factor sensitivity module verified against closed-form analytical Thiem solutions.
- **Verification & Profiling**: `cProfile` and `tracemalloc` benchmarks (`< 2 GB` RAM ceiling), Architecture Decision Records (`docs/adr/`), automated Ruff + Pytest CI across Python `3.12` and `3.14`, and Ed25519-signed releases.

## Development Milestones

| Phase | Status | Component | Verification Target |
| :--- | :--- | :--- | :--- |
| **01** | `In Progress` | Packaging, Linear Algebra & Darcy Formulation | `pyproject.toml`, CI (`3/3` smoke tests on Python `3.12`/`3.14`), and signed trunk workflow live on `main`; `dot`/`norm`/`projection`/`solve` and linear/radial Darcy formulation in progress |
| **02** | `Planned` | Reverse-Mode Scalar Autograd Engine | DAG `Value` engine + topological backward pass verified against central finite differences (`< 1e-5` error) with `25+` unit assertions |
| **03** | `Planned` | 2D Darcy Finite-Difference Grid & Radial Inflow Kernel | Vectorized `50x50` Darcy solver (`< 1e-6` flux residual), radial Darcy inflow + skin factor parity check, and pure-Python vs. NumPy benchmarks |
| **04** | `Planned` | Profiling, ADRs & `v1.0.0` Release | Memory/runtime profile audit, `docs/adr/0001-*.md`, green CI across Python `3.12`/`3.14`, and signed `v1.0.0` tag |

## Repository Layout

```text
ai-math-foundations/
├── .github/workflows/ci.yml        # Ruff lint + pytest matrix (Python 3.12, 3.14)
├── src/ai_math_foundations/
│   └── __init__.py                 # Package root (__version__ = "0.1.0")
├── tests/
│   └── test_smoke.py               # 3/3 smoke tests (version, Python >= 3.12, NumPy)
├── LICENSE                         # MIT License
├── pyproject.toml                  # Build metadata, NumPy >= 2.0, Ruff & Pytest config
└── README.md
```

## Quickstart & Local Verification

Create an isolated virtual environment and install development dependencies:

```bash
python3 -m venv .venv
.venv/bin/pip install --upgrade pip
.venv/bin/pip install -e ".[dev]"
```

Run linting and unit tests:

```bash
.venv/bin/ruff check .
.venv/bin/pytest -v
```

## Git & Commit Standards

- **Workflow**: Trunk-based development on `main` with automated CI verification on every push and pull request.
- **Commit Signing**: Every commit is cryptographically signed with an Ed25519 SSH key (`gpg.format = ssh`, `commit.gpgsign = true`).
- **Commit Format**: [Conventional Commits](https://www.conventionalcommits.org/) (`feat:`, `fix:`, `test:`, `docs:`, `chore:`).

## License

Released under the [MIT License](LICENSE).
