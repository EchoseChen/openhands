export LLM_BASE_URL=https://llm-proxy.miracleplus.com/v1/
export LLM_API_KEY=sk-3FZjcHSjGRmbe23njsUFUg

# Use local terminal-bench code instead of installed package
cd /root/OpenHands/evaluation/benchmarks/terminal_bench/terminal-bench
python -m terminal_bench.cli.tb.main run \
    --dataset-name terminal-bench-core \
    --dataset-version 0.1.1 \
    --agent openhands \
    --model openai/deepseek-v3-0324 \
    --cleanup
