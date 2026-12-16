

def bubbleSort(L):
    """
    :type L: List[int]
    :rtype: List[int]
    """
    length = len(L)-1
    for i in range(length):
        for j in range(length-i):
            if L[j] > L[j+1]:
                L[j], L[j+1] = L[j+1], L[j]
    return L


def insertionSort(L):
    """
    :type L: List[int]
    :rtype: List[int]
    """
    for i in range(1, len(L)):
        j = i - 1
        key = L[i]
        while j >= 0 and L[j] > key:
            L[j+1] = L[j]
            j = j - 1
        L[j+1] = key
    return L


def quickSort(L):
    """
    :type L: List[int]
    :rtype: List[int]
    """
    if len(L) < 2:
        return L

    pivot = L[len(L) // 2]
    less = list()
    more = list()
    equal = list()
    for a in L:
        if a < pivot:
            less.append(a)
        elif a > pivot:
            more.append(a)
        else:
            equal.append(a)

    return quickSort(less) + equal + quickSort(more)


def mergeSort(L):
    """
    :type L: List[int]
    :rtype: List[int]
    """
    if len(L) < 2:
        return L

    mid = len(L) // 2
    low = mergeSort(L[:mid])
    high = mergeSort(L[mid:])

    merged = []
    l, h = 0, 0
    while l < len(low) and h < len(high):
        if low[l] <= high[h]:
            merged.append(low[l])
            l += 1
        else:
            merged.append(high[h])
            h += 1
    merged += low[l:]
    merged += high[h:]
    return merged


if __name__ == "__main__":
    
    import numpy as np
    import time

    np.random.seed(42)
    e0 = [5, 3, 7, 6, 2, 1, 4]
    e1 = np.random.permutation(10).tolist()
    e2 = np.random.permutation(100).tolist()
    e3 = np.random.permutation(1000).tolist()
    e4 = [j for j in range(2**13,0,-1)]

    method = [bubbleSort, insertionSort, quickSort, mergeSort]
    E = [e0, e1, e2, e3, e4]
    for e in E:
        print("\nnumber of elements:", len(e))
        expected = sorted(e)
        for m in method:

            data = e.copy()
            start = time.perf_counter()
            sorted_list = m(data)
            elapsed = time.perf_counter() - start

            print(m.__name__, ":", elapsed, "seconds")
            if len(e) <= 10:
                print(sorted_list)
