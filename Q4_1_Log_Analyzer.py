# Name: Payal Kumari | Roll No: RU-26-02343 | Unit: 4 | Question: 4.1
from collections import Counter
from datetime import datetime
import re

sample_logs = [
    "2026-12-01 09:00:00 INFO Server started successfully",
    "2026-12-01 09:05:00 INFO User login completed",
    "2026-12-01 09:10:00 WARNING High memory usage detected",
    "2026-12-01 09:15:00 ERROR Database connection failed",
    "2026-12-01 09:20:00 INFO Request processed",
    "2026-12-01 09:25:00 INFO User logout completed",
    "2026-12-01 09:30:00 WARNING Slow response time",
    "2026-12-01 09:35:00 ERROR File not found",
    "2026-12-01 09:40:00 INFO Backup completed",
    "2026-12-01 09:45:00 INFO Server health check passed",
    "2026-12-01 09:50:00 WARNING Disk space getting low",
    "2026-12-01 09:55:00 INFO New session created",
    "2026-12-01 10:00:00 ERROR Network timeout",
    "2026-12-01 10:05:00 INFO Report generated",
    "2026-12-01 10:10:00 INFO User login completed",
    "2026-12-01 10:15:00 WARNING CPU usage elevated",
    "2026-12-01 10:20:00 INFO Cache cleared",
    "2026-12-01 10:25:00 ERROR Permission denied",
    "2026-12-01 10:30:00 INFO Service restarted",
    "2026-12-01 10:35:00 INFO Server shutdown scheduled"
]

with open("server.log", "w", encoding="utf-8") as file:
    file.write("\n".join(sample_logs) + "\n")

with open("server.log", "r", encoding="utf-8") as file:
    lines = file.readlines()

severity = Counter()
all_words = []
for line in lines:
    match = re.search(r"\b(INFO|WARNING|ERROR)\b", line)
    if match:
        severity[match.group(1)] += 1
    all_words.extend(re.findall(r"[A-Za-z]+", line.lower()))

word_counts = Counter(all_words)
report = [
    "SERVER LOG ANALYSIS REPORT",
    f"Total lines: {len(lines)}",
    f"Total words: {len(all_words)}",
    f"Total characters: {sum(len(line) for line in lines)}",
    f"INFO: {severity['INFO']}",
    f"WARNING: {severity['WARNING']}",
    f"ERROR: {severity['ERROR']}",
    f"Top 5 words: {word_counts.most_common(5)}"
]
with open("report.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(report))
with open("audit.txt", "a", encoding="utf-8") as file:
    file.write(f"Analysis executed: {datetime.now():%Y-%m-%d %H:%M:%S}\n")

print("\n".join(report))
print("Created server.log, report.txt and updated audit.txt.")
