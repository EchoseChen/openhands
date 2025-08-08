#!/usr/bin/env python3
import os
import shutil
import re
from pathlib import Path

def extract_timestamp(filename):
    """从文件名中提取时间戳"""
    match = re.search(r'default-(\d+(?:\.\d+)?)', filename)
    if match:
        return float(match.group(1))
    return 0

def find_latest_json_file(folder_path):
    """在指定文件夹中找到时间戳最晚的JSON文件"""
    json_files = []

    # 遍历文件夹中的所有文件
    for file in os.listdir(folder_path):
        if file.endswith('.json') and file.startswith('default-'):
            json_files.append(file)

    if not json_files:
        return None

    # 根据时间戳排序，返回最晚的文件
    latest_file = max(json_files, key=extract_timestamp)
    return latest_file

def process_llm_completions():
    """处理所有LLM completion文件夹"""

    # 源目录路径
    source_dir = "/root/OpenHands/evaluation/evaluation_outputs/outputs/SWE-Gym__SWE-Gym-train/CodeActAgent/<gala>claude-sonnet-4-20250514_maxiter_100_N_v0.50.0-no-hint-try-20250805-1-run_1/llm_completions"

    # 目标目录路径
    target_dir = "/root/OpenHands/evaluation/evaluation_outputs/outputs/claude4-0808"

    # 创建目标目录（如果不存在）
    os.makedirs(target_dir, exist_ok=True)

    # 统计信息
    processed_count = 0
    skipped_count = 0

    print(f"开始处理源目录: {source_dir}")
    print(f"目标目录: {target_dir}")
    print("=" * 60)

    # 遍历源目录中的所有子文件夹
    for item in os.listdir(source_dir):
        item_path = os.path.join(source_dir, item)

        # 只处理文件夹
        if os.path.isdir(item_path):
            print(f"处理文件夹: {item}")

            # 找到时间戳最晚的JSON文件
            latest_json = find_latest_json_file(item_path)

            if latest_json:
                # 源文件路径
                source_file = os.path.join(item_path, latest_json)

                # 目标文件名（使用母文件夹名称）
                target_filename = f"{item}.json"
                target_file = os.path.join(target_dir, target_filename)

                # 复制文件到目标目录
                shutil.copy2(source_file, target_file)

                timestamp = extract_timestamp(latest_json)
                print(f"  ✓ 找到最晚文件: {latest_json} (时间戳: {timestamp})")
                print(f"  ✓ 复制为: {target_filename}")
                processed_count += 1
            else:
                print(f"  ✗ 未找到JSON文件")
                skipped_count += 1

            print()

    print("=" * 60)
    print(f"处理完成!")
    print(f"成功处理: {processed_count} 个文件夹")
    print(f"跳过: {skipped_count} 个文件夹")
    print(f"所有文件已保存到: {target_dir}")

if __name__ == "__main__":
    process_llm_completions()
