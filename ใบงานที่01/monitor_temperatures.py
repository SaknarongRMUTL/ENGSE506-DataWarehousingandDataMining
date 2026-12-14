# ใบงานที่ 1 ข้อที่ 1: ระบบแจ้งเตือนอุณหภูมิวิกฤต (monitor_temperatures)
temps = [850, 890, 920, 880, 940, 870]
threshold = 900

def monitor_temperatures(temps, threshold):
    alert_hours = []
    index = 0
    for temp in temps:
        if temp > threshold:
            alert_hours += [index]
        index += 1
    return alert_hours


result = monitor_temperatures(temps, threshold)
print(f"Input temps     : {temps}")
print(f"Threshold       : {threshold}")
print(f"Alert Index     : {result}")
