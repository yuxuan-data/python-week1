import csv
from collections import defaultdict

raw_file = "raw_data.csv"
with open(raw_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "department", "salary"])
    writer.writerow(["张三", "研发", "8000"])
    writer.writerow(["李四", "测试", "6000"])
    writer.writerow(["张三", "研发", "8000"])
    writer.writerow(["王五", "研发", ""])
    writer.writerow(["赵六", "产品", "9000"])
    writer.writerow(["孙七", "测试", "6500"])

seen = set()
rows = []
with open(raw_file, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        key = (row["name"], row["department"], row["salary"])
        if key in seen:
            continue
        seen.add(key)
        if not row["salary"]:
            row["salary"] = "0"
        rows.append(row)

dept_count = defaultdict(int)
dept_salary_sum = defaultdict(float)
for row in rows:
    d = row["department"]
    dept_count[d] += 1
    dept_salary_sum[d] += float(row["salary"])

out_file = "cleaned_result.csv"
with open(out_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["department", "count", "avg_salary"])
    for d in dept_count:
        avg = dept_salary_sum[d] / dept_count[d]
        writer.writerow([d, dept_count[d], f"{avg:.2f}"])

print("清洗后记录数:", len(rows))
print("结果已保存到:", out_file)