# номер успешной посылки 157993552
# ссылкf на Google-документ со скриншотами заданий в Яндекс Контест:
# https://docs.google.com/document/d/1cEVaHEVW7gWmeb75BDpWcpWFPjnqNZL6t8gDJKMReB8/edit?usp=sharing
from typing import List


def quantity_platforms(weights: List[int], limit: int) -> int:

    weights.sort()
    left_pointer: int = 0
    right_pointer: int = len(weights) - 1
    platforms: int = 0

    while left_pointer <= right_pointer:
        if (weights[left_pointer] + weights[right_pointer]
           <= limit):
            left_pointer += 1
            right_pointer -= 1
        else:
            right_pointer -= 1

        platforms += 1

    return platforms


if __name__ == "__main__":
    weights: List[int] = list(map(int, input().split()))
    limit: int = int(input())

    result: int = quantity_platforms(weights, limit)
    print(result)
