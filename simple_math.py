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


def divide_numbers(first_number, second_number):
    """첫 번째 숫자를 두 번째 숫자로 나눈 결과를 돌려주는 함수입니다."""
    # 0으로 나누면 Python에서 에러가 나므로, 먼저 직접 확인합니다.
    if second_number == 0:
        raise ValueError("0으로 나눌 수 없습니다.")

    return first_number / second_number


def calculate_average(numbers):
    """숫자 목록의 평균을 계산하는 함수입니다."""
    # 비어 있는 목록은 평균을 낼 수 없으므로 에러를 발생시킵니다.
    if len(numbers) == 0:
        raise ValueError("평균을 계산하려면 숫자가 하나 이상 필요합니다.")

    total = sum(numbers)
    count = len(numbers)

    return total / count


def find_largest_number(numbers):
    """숫자 목록에서 가장 큰 값을 찾는 함수입니다."""
    # max() 함수도 비어 있는 목록에서는 사용할 수 없으므로 먼저 확인합니다.
    if len(numbers) == 0:
        raise ValueError("가장 큰 값을 찾으려면 숫자가 하나 이상 필요합니다.")

    return max(numbers)


def is_even(number):
    """숫자가 짝수인지 확인하는 함수입니다."""
    # 어떤 숫자를 2로 나누었을 때 나머지가 0이면 짝수입니다.
    return number % 2 == 0


# 이 파일을 직접 실행했을 때만 아래 코드가 실행됩니다.
# 다른 파일에서 import할 때는 실행되지 않습니다.
if __name__ == "__main__":
    number_a = 10
    number_b = 5
    sample_numbers = [3, 8, 2, 10, 7]

    print("더하기 결과:", add_numbers(number_a, number_b))
    print("곱하기 결과:", multiply_numbers(number_a, number_b))
    print("나누기 결과:", divide_numbers(number_a, number_b))
    print("평균 결과:", calculate_average(sample_numbers))
    print("가장 큰 숫자:", find_largest_number(sample_numbers))
    print("10은 짝수인가요?", is_even(number_a))
