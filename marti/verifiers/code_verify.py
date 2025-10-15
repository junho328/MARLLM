"""
코드 생성 작업을 위한 UnitTest 기반 보상 함수
"""

import re
import ast
import sys
import io
import contextlib
from typing import List, Union

def code_reward_fn(output: str, label) -> float:
    """
    UnitTest 통과 여부에 따른 이진 보상 함수
    
    Args:
        output: 생성된 코드
        label: 정답 코드와 테스트 정보가 포함된 딕셔너리
    
    Returns:
        float: 1.0 (테스트 통과) 또는 0.0 (테스트 실패)
    """
    
    try:
        # 1. 코드에서 Python 블록 추출
        code_blocks = re.findall(r'```python\n(.*?)\n```', output, re.DOTALL)
        if not code_blocks:
            code_blocks = re.findall(r'```\n(.*?)\n```', output, re.DOTALL)
        
        if not code_blocks:
            return 0.0
            
        generated_code = code_blocks[0].strip()
        
        # 2. 문법 검사
        try:
            ast.parse(generated_code)
        except SyntaxError:
            return 0.0
        
        # 3. label에서 테스트 정보 추출
        if isinstance(label, dict):
            test_code = label.get("test", "")
            entry_point = label.get("entry_point", "")
        else:
            # label이 문자열인 경우
            test_code = str(label)
            entry_point = ""
        
        if not test_code:
            # 테스트 코드가 없으면 기본 검증만 수행
            return 1.0 if generated_code else 0.0
        
        # 4. 생성된 코드와 테스트 코드를 결합하여 실행
        # entry_point가 있으면 함수명을 확인
        if entry_point and entry_point not in generated_code:
            # entry_point 함수가 생성된 코드에 없으면 0.0 반환
            return 0.0
        
        full_code = f"{generated_code}\n\n{test_code}"
        
        # 5. 코드 실행 및 테스트 결과 확인
        with contextlib.redirect_stdout(io.StringIO()) as f:
            with contextlib.redirect_stderr(io.StringIO()) as e:
                try:
                    # 안전한 실행을 위한 네임스페이스
                    namespace = {}
                    exec(full_code, namespace)
                    
                    # 테스트 실행 성공 시 1.0 반환
                    return 1.0
                except Exception as e:
                    # 실행 실패 시 0.0 반환
                    return 0.0
                    
    except Exception:
        # 모든 예외 상황에서 0.0 반환
        return 0.0

def code_reward_fn_format(output: str, label: str) -> float:
    """
    포맷된 출력에 대한 UnitTest 기반 보상 함수
    """
    return code_reward_fn(output, label)
