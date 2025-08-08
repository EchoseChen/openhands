#!/usr/bin/env python3
import os
import re
from pathlib import Path

def analyze_log_files():
    log_dir = "/root/OpenHands/evaluation/evaluation_outputs/outputs/SWE-Gym__SWE-Gym-train/CodeActAgent/<gala>claude-sonnet-4-20250514_maxiter_100_N_v0.50.0-no-hint-try-20250805-1-run_1/output.swebench_eval.logs"

    resolved_true = []
    resolved_false = []

    # 获取所有.log文件
    log_files = list(Path(log_dir).glob("*.log"))

    for log_file in log_files:
        try:
            with open(log_file, 'r', encoding='utf-8') as f:
                lines = f.readlines()

            # 查找最后一行包含"Result for"的行
            last_line = None
            for line in reversed(lines):
                line = line.strip()
                if line.startswith("Result for"):
                    last_line = line
                    break

            if last_line:
                # 使用正则表达式提取instance_id和resolved状态
                match = re.match(r"Result for (.+): resolved: (True|False)", last_line)
                if match:
                    instance_id = match.group(1)
                    resolved_status = match.group(2)

                    if resolved_status == "True":
                        resolved_true.append(instance_id)
                    else:
                        resolved_false.append(instance_id)
                else:
                    print(f"无法解析文件 {log_file} 的最后一行: {last_line}")
            else:
                print(f"文件 {log_file} 中未找到 'Result for' 行")

        except Exception as e:
            print(f"处理文件 {log_file} 时出错: {e}")

    # 生成统计报告
    total_instances = len(resolved_true) + len(resolved_false)

    report = f"""SWE-Bench 评估结果统计报告
============================

总Instance数量: {total_instances}
已解决(resolved: True): {len(resolved_true)} 个
未解决(resolved: False): {len(resolved_false)} 个

解决率: {len(resolved_true)/total_instances*100:.2f}%

已解决的Instance列表 (共{len(resolved_true)}个):
{'-'*50}
"""

    for i, instance in enumerate(sorted(resolved_true), 1):
        report += f"{i:3d}. {instance}\n"

    report += f"\n未解决的Instance列表 (共{len(resolved_false)}个):\n"
    report += f"{'-'*50}\n"

    for i, instance in enumerate(sorted(resolved_false), 1):
        report += f"{i:3d}. {instance}\n"

    # 保存报告
    output_file = "/root/OpenHands/swebench_evaluation_report.txt"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(report)

    print(f"报告已生成并保存到: {output_file}")
    print(f"\n概要统计:")
    print(f"总数: {total_instances}")
    print(f"已解决: {len(resolved_true)}")
    print(f"未解决: {len(resolved_false)}")
    print(f"解决率: {len(resolved_true)/total_instances*100:.2f}%")

if __name__ == "__main__":
    analyze_log_files()
