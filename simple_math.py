def add_numbers(first_number, second_number):
    """두 숫자를 더한 결과를 돌려주는 함수입니다."""
    # 함수 안으로 들어온 두 값을 더해서 result 변수에 저장합니다.
    result = first_number + second_number

    # 계산된 값을 함수 밖으로 돌려줍니다.
    return result


def multiply_numbers(first_number, second_number):
    """두 숫자를 곱한 결과를 돌려주는 함수입니다."""
    # 곱셈 결과를 result 변수에 저장합니다.
    result = first_number * second_number

    # 계산된 값을 함수 밖으로 돌려줍니다.
    return result


# 이 파일을 직접 실행했을 때만 아래 코드가 실행됩니다.
# 다른 파일에서 import할 때는 실행되지 않습니다.
if __name__ == "__main__":
    number_a = 3
    number_b = 5

    print("더하기 결과:", add_numbers(number_a, number_b))
    print("곱하기 결과:", multiply_numbers(number_a, number_b))
