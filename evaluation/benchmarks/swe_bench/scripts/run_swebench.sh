#!/usr/bin/env bash
# ----------------------------------------
# Script: run_codeactagent.sh
# 功能 : 运行 SWE‑Bench 推理脚本
# 用法 : ./run_codeactagent.sh        # 默认参数
#       ./run_codeactagent.sh split   # 指定数据集子集，如 dev / test
# ----------------------------------------

set -euo pipefail

# 1) 固定参数（如需调整可修改下方变量）
SCRIPT_DIR="./evaluation/benchmarks/swe_bench/scripts"
INFER_SCRIPT="${SCRIPT_DIR}/run_infer.sh"

MODEL="llm.claude4"
BRANCH="HEAD"
AGENT="CodeActAgent"
EVAL_LIMIT=1
MAX_ITER=100      # 模型最大推理轮数
NUM_WORKERS=50
DATASET="princeton-nlp/SWE-bench_Verified"

# 2) 可选位置参数：数据集 split（默认 test）
SPLIT="${1:-test}"

# 3) 执行
if [[ ! -x "${INFER_SCRIPT}" ]]; then
  echo "❌ 找不到可执行脚本: ${INFER_SCRIPT}" >&2
  exit 1
fi

echo "🚀 Running inference..."
bash "${INFER_SCRIPT}" \
  "${MODEL}" \
  "${BRANCH}" \
  "${AGENT}" \
  "${EVAL_LIMIT}" \
  "${MAX_ITER}" \
  "${NUM_WORKERS}" \
  "${DATASET}" \
  "${SPLIT}"
