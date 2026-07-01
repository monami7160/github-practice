# Git Practice Python Project

Git branch, commit, push 연습을 위해 만든 작은 Python 프로젝트입니다.

## 파일 구성

- `simple_math.py`: 계산 함수가 들어 있는 Python 파일
- `test_simple_math.py`: `simple_math.py`의 함수들을 확인하는 테스트 파일
- `README.md`: 프로젝트 설명 문서

## 제공하는 함수

`simple_math.py`에는 아래 함수들이 들어 있습니다.

- `add_numbers(first_number, second_number)`: 두 숫자를 더합니다.
- `multiply_numbers(first_number, second_number)`: 두 숫자를 곱합니다.
- `divide_numbers(first_number, second_number)`: 첫 번째 숫자를 두 번째 숫자로 나눕니다.
- `calculate_average(numbers)`: 숫자 목록의 평균을 계산합니다.
- `find_largest_number(numbers)`: 숫자 목록에서 가장 큰 값을 찾습니다.
- `is_even(number)`: 숫자가 짝수인지 확인합니다.

## 실행 방법

터미널에서 아래 명령어를 실행하면 예시 결과를 볼 수 있습니다.

```bash
python simple_math.py
```

## 사용 예시

Python 파일이나 인터프리터에서 아래처럼 함수를 가져와 사용할 수 있습니다.

```python
from simple_math import calculate_average, divide_numbers, is_even

print(divide_numbers(10, 2))
print(calculate_average([10, 20, 30]))
print(is_even(8))
```

예상 결과는 아래와 같습니다.

```text
5.0
20.0
True
```

## 테스트 실행 방법

이 프로젝트는 Python 기본 테스트 도구인 `unittest`를 사용합니다.
추가 설치 없이 아래 명령어로 테스트를 실행할 수 있습니다.

```bash
python -m unittest test_simple_math.py
```

## Git 연습 흐름

현재 작업은 `main` 브랜치를 직접 수정하지 않고 새 기능 브랜치에서 진행합니다.

```bash
git switch -c feature/advanced-math-functions
git status
git add README.md simple_math.py test_simple_math.py
git commit -m "Add advanced math functions and tests"
```
