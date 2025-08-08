#!/bin/bash

# SWE-Gym Evaluation Script
# This script evaluates inference results using the SWE-Bench evaluation pipeline

set -e


# Get version info
source "evaluation/utils/version_control.sh"
get_openhands_version


# Run evaluation
# echo "### Evaluating on $INPUT_FILE ... ###"
COMMAND="poetry run python evaluation/benchmarks/swe_bench/eval_infer.py \
--eval-num-workers 10 \
--input-file '/root/OpenHands/evaluation/evaluation_outputs/outputs/SWE-Gym__SWE-Gym-train/CodeActAgent/<gala>claude-sonnet-4-20250514_maxiter_100_N_v0.50.0-no-hint-try-20250805-1-run_1/output.jsonl' \
--dataset SWE-Gym/SWE-Gym \
--split train"

if [ -n "$EVAL_LIMIT" ]; then
    echo "EVAL_LIMIT: $EVAL_LIMIT"
    COMMAND="$COMMAND --eval-n-limit $EVAL_LIMIT"
fi

echo "Running command: $COMMAND"
# Run the command
eval $COMMAND

echo "### Evaluation completed successfully. ###"
