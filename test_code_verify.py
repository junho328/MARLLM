#!/usr/bin/env python3
"""
코드 검증 함수 테스트
"""

import sys
sys.path.append('/home/jhna/MARTI')

from marti.verifiers.code_verify import code_reward_fn

def test_code_verify():
    """코드 검증 함수 테스트"""
    
    # 테스트 케이스 1: 올바른 코드
    output1 = """
```python
def add(a, b):
    return a + b
```
"""
    
    label1 = {
        "canonical_solution": "def add(a, b): return a + b",
        "test": "assert add(2, 3) == 5\nassert add(0, 0) == 0",
        "entry_point": "add"
    }
    
    result1 = code_reward_fn(output1, label1)
    print(f"Test 1 (올바른 코드): {result1}")
    
    # 테스트 케이스 2: 잘못된 코드
    output2 = """
```python
def add(a, b):
    return a - b  # 잘못된 구현
```
"""
    
    result2 = code_reward_fn(output2, label1)
    print(f"Test 2 (잘못된 코드): {result2}")
    
    # 테스트 케이스 3: 문법 오류
    output3 = """
```python
def add(a, b):
    return a + b
    print("hello"  # 문법 오류: 괄호 미닫힘
```
"""
    
    result3 = code_reward_fn(output3, label1)
    print(f"Test 3 (문법 오류): {result3}")
    
    # 테스트 케이스 4: 코드 블록 없음
    output4 = "This is just text without code blocks"
    
    result4 = code_reward_fn(output4, label1)
    print(f"Test 4 (코드 블록 없음): {result4}")

if __name__ == "__main__":
    test_code_verify()
