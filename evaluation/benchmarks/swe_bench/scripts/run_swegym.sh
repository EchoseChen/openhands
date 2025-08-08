#!/usr/bin/env bash
# ----------------------------------------
# Script: run_swegym.sh
# 功能 : 运行 SWE-Gym 推理脚本
# 用法 : ./run_swegym.sh        # 默认参数
#       ./run_swegym.sh split   # 指定数据集子集，如 test / train
# ----------------------------------------

set -euo pipefail

# 1) 固定参数（如需调整可修改下方变量）
SCRIPT_DIR="./evaluation/benchmarks/swe_bench/scripts"
INFER_SCRIPT="${SCRIPT_DIR}/run_infer.sh"

MODEL="llm.deepseek_v3"
BRANCH="HEAD"
AGENT="CodeActAgent"
EVAL_LIMIT=1
MAX_ITER=100      # 模型最大推理轮数
NUM_WORKERS=50
DATASET="SWE-Gym/SWE-Gym"  # 改为 SWE-Gym 数据集

# SWE-Gym 环境配置
export USE_INSTANCE_IMAGE=true
export USE_HINT_TEXT=false
export RUN_WITH_BROWSING=false

# 运行时配置
if [ -z "$ALLHANDS_API_KEY" ]; then
    echo "ALLHANDS_API_KEY is not set. Will run locally using Docker."
    export RUNTIME=docker
else
    echo "ALLHANDS_API_KEY is set. Continuing with remote runtime..."
    export RUNTIME=remote
    export SANDBOX_REMOTE_RUNTIME_API_URL="https://runtime.eval.all-hands.dev"
    export EVAL_DOCKER_IMAGE_PREFIX="us-central1-docker.pkg.dev/evaluation-092424/swe-bench-images"
fi

# 2) 可选位置参数：数据集 split（默认 test）
SPLIT="${1:-test}"

# 3) 执行
if [[ ! -x "${INFER_SCRIPT}" ]]; then
  echo "❌ 找不到可执行脚本: ${INFER_SCRIPT}" >&2
  exit 1
fi

echo "🚀 Running SWE-Gym inference..."
echo "DATASET: $DATASET"
echo "SPLIT: $SPLIT"
echo "USE_HINT_TEXT: $USE_HINT_TEXT"

bash "${INFER_SCRIPT}" \
  "${MODEL}" \
  "${BRANCH}" \
  "${AGENT}" \
  "${EVAL_LIMIT}" \
  "${MAX_ITER}" \
  "${NUM_WORKERS}" \
  "${DATASET}" \
  "${SPLIT}"
