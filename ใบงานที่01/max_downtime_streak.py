# ใบงานที่ 1 ข้อที่ 3: คำนวณช่วงเวลาเครื่องจักรหยุดทำงานต่อเนื่องสูงสุด (max_downtime_streak)
machine_logs = [1, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1]

def max_downtime_streak(machine_logs):
    max_streak = 0
    current_streak = 0

    for status in machine_logs:
        if status == 0:
            current_streak += 1
            if current_streak > max_streak:
                max_streak = current_streak
        else:
            current_streak = 0

    return max_streak

result = max_downtime_streak(machine_logs)
print(f"Input machine_logs  : {machine_logs}")
print(f"Max Downtime Streak : {result} รอบ ({result * 5} นาที)")
