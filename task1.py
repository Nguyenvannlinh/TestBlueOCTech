def find_element (arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] == target:
            return "YES"
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return "NO"
print("testcase for find_element function")

arr1 = [1, 3, 5, 7, 9]
target1 = 5
print(f"Array: {arr1}, Target: {target1} => Result: {find_element(arr1, target1)}")

arr2 =[10,20,30,40,50]
target2 = 10
print(f"Array: {arr2}, Target: {target2} => Result: {find_element(arr2, target2)}")

arr3 = [1, 2, 3, 4, 5]
target3 = 5
print(f"Array: {arr3}, Target: {target3} => Result: {find_element(arr3, target3)}")\

arr4 = [2, 4, 6, 8, 10]
target4 = 7
print(f"Array: {arr4}, Target: {target4} => Result: {find_element(arr4, target4)}")

arr5 = []
target5 = 1
print(f"Array: {arr5}, Target: {target5} => Result: {find_element(arr5, target5)}")

arr6 = [46]
target6 = 42
print(f"Array: {arr6}, Target: {target6} => Result: {find_element(arr6, target6)}")

arr =[46]
target = 100
print(f"Array: {arr}, Target: {target} => Result: {find_element(arr, target)}")

def run_unit_tests_find_element():
    print("Running unit tests for find_element function...")
    tests =[
        ([1, 3, 5, 7, 9], 5, "YES"),
        ([10, 20, 30, 40, 50], 10, "YES"),
        ([1, 2, 3, 4, 5], 5, "YES"),
        ([2, 4, 6, 8, 10], 7, "NO"),
        ([], 1, "NO"),
        ([46], 42, "NO"),
        ([46], 100, "NO"),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 6, "YES"),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 0, "NO"),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 11, "NO"),
    ]
    for arr, target, expected in tests:
        result = find_element(arr, target)
        assert result == expected, f"Test failed for arr: {arr}, target: {target}. Expected {expected}, got {result}"
        print(f"Test passed for arr: {arr}, target: {target}. Result: {result}")
    print("All unit tests passed!")
run_unit_tests_find_element()