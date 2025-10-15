#!/usr/bin/env python3
"""
BigCodeBench-Instruct 데이터셋을 MARTI 훈련용 형식으로 변환하는 스크립트
"""

import json
import os
from pathlib import Path

def convert_bigcodebench_to_marti():
    """BigCodeBench-Instruct 데이터를 MARTI 형식으로 변환"""
    
    # BigCodeBench 데이터 경로
    bigcodebench_path = "/home/jhna/MARTI/qwencoder-eval/instruct/BigCodeBench/data/bigcodebench_full.json"
    
    # 출력 디렉토리 생성
    output_dir = Path("/home/jhna/MARTI/data/BigCodeBench")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # 데이터 로딩
    print("Loading BigCodeBench data...")
    with open(bigcodebench_path, 'r') as f:
        data = json.load(f)
    
    print(f"Loaded {len(data)} tasks")
    
    # MARTI 형식으로 변환
    marti_data = []
    
    for task_id, task_data in data.items():
        # instruct_prompt을 prompt로, canonical_solution을 answer로 사용
        # 테스트 정보를 포함한 label 생성
        label_with_test = {
            "canonical_solution": task_data.get("canonical_solution", ""),
            "test": task_data.get("test", ""),
            "entry_point": task_data.get("entry_point", "")
        }
        
        marti_sample = {
            "prompt": task_data.get("instruct_prompt", ""),
            "answer": label_with_test,  # 테스트 정보가 포함된 딕셔너리
            "task_id": task_id
        }
        marti_data.append(marti_sample)
    
    # 훈련/테스트 분할 (80:20)
    split_idx = int(len(marti_data) * 0.8)
    train_data = marti_data[:split_idx]
    test_data = marti_data[split_idx:]
    
    # 저장
    train_path = output_dir / "train.json"
    test_path = output_dir / "test.json"
    
    with open(train_path, 'w', encoding='utf-8') as f:
        json.dump(train_data, f, indent=2, ensure_ascii=False)
    
    with open(test_path, 'w', encoding='utf-8') as f:
        json.dump(test_data, f, indent=2, ensure_ascii=False)
    
    print(f"Converted {len(train_data)} training samples to {train_path}")
    print(f"Converted {len(test_data)} test samples to {test_path}")
    
    # 샘플 출력
    print("\nSample training data:")
    print(json.dumps(train_data[0], indent=2, ensure_ascii=False)[:500] + "...")
    
    return train_path, test_path

if __name__ == "__main__":
    convert_bigcodebench_to_marti()
