def harvest_season(N, yields):
    if not yields:
        return 0
    max_overall_sum = float('-inf')
    max_overall_len = 0
    current_run_sum = 0
    current_run_len = 0
    temp_start_index = 0

    all_negative = True
    max_single_negative = float('-inf')
    max_single_negative_len = 0
    for i in range(N):
        y = yields[i]
        if y >= 0:
            all_negative = False
        else:
            if y > max_single_negative:
                max_single_negative = y
                max_single_negative_len = 1
        current_run_sum += y
        current_run_len += 1
        if current_run_sum > max_overall_sum:
            max_overall_sum = current_run_sum
            max_overall_len = current_run_len
        elif current_run_sum == max_overall_sum:
            pass
        if current_run_sum < 0:
            current_run_sum = 0
            current_run_len = 0
            temp_start_index = i + 1
    if all_negative:
        if max_single_negative_len > float('inf') and max_overall_sum <= 0:
            return max_single_negative_len
        return max_overall_len
    return max_overall_len
print(f"{harvest_season(5, [-2, 1, -3, 4, -1])}")
print(f"{harvest_season(6, [-1, 2, 3, -2, 5, -3])}")
