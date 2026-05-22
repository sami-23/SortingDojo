import random

class SortingAlgorithms:
    def __init__(self):
        self.leaderboard = {}

    def race_algorithms(self, dataset):
        self.results = {}
        algorithms = [
            self.bubble_sort, self.selection_sort, self.insertion_sort,
            self.merge_sort, self.quick_sort, self.heap_sort,
            self.shell_sort, self.radix_sort
        ]
        for algo in algorithms:
            data_copy = dataset.copy()
            name = algo.__name__
            self.results[name] = {
                'progress': [False] * len(data_copy),
                'comparisons': 0, 'swaps': 0
            }
            sorted_list, comparisons, swaps = algo(data_copy)
            self.results[name]['progress'] = [
                True if x == y else False
                for x, y in zip(sorted_list, sorted(dataset))
            ]
            self.results[name]['comparisons'] = comparisons
            self.results[name]['swaps'] = swaps

            if name not in self.leaderboard:
                self.leaderboard[name] = {'wins': 0}

        winning_algo = min(
            self.results.items(),
            key=lambda x: (x[1]['swaps'], x[1]['comparisons'])
        )[0]
        self.leaderboard[winning_algo]['wins'] += 1
        return self.results

    def get_leaderboard(self):
        return [
            {'algorithm': algo, 'wins': data['wins']}
            for algo, data in sorted(
                self.leaderboard.items(),
                key=lambda item: item[1]['wins'],
                reverse=True
            )
        ]

    def bubble_sort(self, data):
        n = len(data)
        comparisons = 0
        swaps = 0
        for i in range(n):
            for j in range(0, n - i - 1):
                comparisons += 1
                if data[j] > data[j + 1]:
                    data[j], data[j + 1] = data[j + 1], data[j]
                    swaps += 1
        return data, comparisons, swaps

    def selection_sort(self, data):
        n = len(data)
        comparisons = 0
        swaps = 0
        for i in range(n):
            min_idx = i
            for j in range(i + 1, n):
                comparisons += 1
                if data[j] < data[min_idx]:
                    min_idx = j
            data[i], data[min_idx] = data[min_idx], data[i]
            swaps += 1
        return data, comparisons, swaps

    def insertion_sort(self, data):
        comparisons = 0
        swaps = 0
        for i in range(1, len(data)):
            key = data[i]
            j = i - 1
            while j >= 0 and key < data[j]:
                comparisons += 1
                data[j + 1] = data[j]
                j -= 1
                swaps += 1
            data[j + 1] = key
        return data, comparisons, swaps

    def merge_sort(self, data):
        comparisons = [0]
        swaps = [0]

        def _merge_sort(arr):
            if len(arr) > 1:
                mid = len(arr) // 2
                L = arr[:mid]
                R = arr[mid:]

                _merge_sort(L)
                _merge_sort(R)

                i = j = k = 0
                while i < len(L) and j < len(R):
                    comparisons[0] += 1
                    if L[i] < R[j]:
                        arr[k] = L[i]
                        i += 1
                    else:
                        arr[k] = R[j]
                        j += 1
                    k += 1
                    swaps[0] += 1

                while i < len(L):
                    arr[k] = L[i]
                    i += 1
                    k += 1
                    swaps[0] += 1

                while j < len(R):
                    arr[k] = R[j]
                    j += 1
                    k += 1
                    swaps[0] += 1

        _merge_sort(data)
        return data, comparisons[0], swaps[0]

    def quick_sort(self, data):
        comparisons = 0
        swaps = 0

        def partition(arr, low, high):
            nonlocal comparisons, swaps
            i = low - 1
            pivot = arr[high]

            for j in range(low, high):
                comparisons += 1
                if arr[j] <= pivot:
                    i = i + 1
                    arr[i], arr[j] = arr[j], arr[i]
                    swaps += 1
            arr[i + 1], arr[high] = arr[high], arr[i + 1]
            swaps += 1
            return i + 1

        def quick_sort_recursive(arr, low, high):
            if low < high:
                pi = partition(arr, low, high)
                quick_sort_recursive(arr, low, pi - 1)
                quick_sort_recursive(arr, pi + 1, high)

        if len(data) > 0:
            quick_sort_recursive(data, 0, len(data) - 1)
        return data, comparisons, swaps

    def heap_sort(self, data):
        import heapq
        comparisons = 0
        swaps = 0

        # Build a min-heap copy so we don't destroy the input list structure
        heap = data[:]
        heapq.heapify(heap)
        sorted_data = []
        while heap:
            sorted_data.append(heapq.heappop(heap))
            comparisons += 1

        # Copy sorted result back into data in-place
        for i, val in enumerate(sorted_data):
            data[i] = val
            swaps += 1

        return data, comparisons, swaps

    def shell_sort(self, data):
        comparisons = 0
        swaps = 0
        gaps = [5, 3, 1]
        n = len(data)
        for gap in gaps:
            for i in range(gap, n):
                temp = data[i]
                j = i
                while j >= gap and data[j - gap] > temp:
                    comparisons += 1
                    data[j] = data[j - gap]
                    j -= gap
                    swaps += 1
                data[j] = temp
        return data, comparisons, swaps

    def radix_sort(self, data):
        if not data:
            return data, 0, 0

        RADIX = 10
        placement = 1
        max_digit = max(data)
        comparisons = 0
        swaps = 0

        while placement <= max_digit:
            buckets = [[] for _ in range(RADIX)]
            for i in data:
                tmp = int((i // placement) % RADIX)
                buckets[tmp].append(i)
                comparisons += 1

            a = 0
            for b in range(RADIX):
                bucket = buckets[b]
                for i in bucket:
                    data[a] = i
                    a += 1
                    swaps += 1
            placement *= RADIX
        return data, comparisons, swaps