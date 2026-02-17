def get_failure_rate(marks):
    # count how many students failed
    fail_count = 0
    for score in marks:
        if score < 50:
            fail_count += 1

    # total students
    total_students = len(marks)

    # failure rate = failed / total
    failure_rate = fail_count / total_students
    return failure_rate


# ---- Testing the function ----
marks_list = [80, 60, 45, 85]
print(get_failure_rate(marks_list))  # Expected: 0.25 (1 out of 4 failed)

print(get_failure_rate([40, 30, 20]))  # Expected: 1.0 (all failed)
print(get_failure_rate([90, 100, 75]))  # Expected: 0.0 (none failed)
print(get_failure_rate([50]))  # Expected: 0.0 (score is 50, not fail)
print(get_failure_rate([49]))  # Expected: 1.0 (fail)
