from abc import ABC, abstractmethod
from dataclasses import dataclass
import time


@dataclass
class SearchResult:
    found: bool
    house: dict | None
    steps: int
    time_ns: int
    algorithm: str
    complexity: str


class SearchStrategy(ABC):
    @abstractmethod
    def search(self, houses, target_id):
        pass


class LinearSearch(SearchStrategy):
    def search(self, houses, target_id):
        steps = 0
        matched = None

        start = time.perf_counter_ns()
        for house in houses:
            steps += 1
            if house["id"] == target_id:
                matched = house
                break
        end = time.perf_counter_ns()

        return SearchResult(
            found=matched is not None,
            house=matched,
            steps=steps,
            time_ns=end - start,
            algorithm="Linear Search (Iteratif)",
            complexity="O(n)",
        )


class BinarySearch(SearchStrategy):
    def search_recursive(self, houses, target_id, low, high, steps):
        if low > high:
            return None, steps

        mid = (low + high) // 2
        steps += 1
        mid_id = houses[mid]["id"]

        if mid_id == target_id:
            return houses[mid], steps
        if target_id < mid_id:
            return self.search_recursive(houses, target_id, low, mid - 1, steps)
        return self.search_recursive(houses, target_id, mid + 1, high, steps)

    def search(self, houses, target_id):
        start = time.perf_counter_ns()
        matched, steps = self.search_recursive(houses, target_id, 0, len(houses) - 1, 0)
        end = time.perf_counter_ns()

        return SearchResult(
            found=matched is not None,
            house=matched,
            steps=steps,
            time_ns=end - start,
            algorithm="Binary Search (Rekursif)",
            complexity="O(log n)",
        )


def merge_sort(houses):
    if len(houses) <= 1:
        return houses

    mid = len(houses) // 2
    left = merge_sort(houses[:mid])
    right = merge_sort(houses[mid:])
    return merge(left, right)


def merge(left, right):
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i]["id"] <= right[j]["id"]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    while i < len(left):
        result.append(left[i])
        i += 1

    while j < len(right):
        result.append(right[j])
        j += 1

    return result


class PropertySearcher:
    def __init__(self, strategy):
        self.strategy = strategy

    def set_strategy(self, strategy):
        self.strategy = strategy

    def search(self, houses, target_id):
        return self.strategy.search(houses, target_id)
