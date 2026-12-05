
import pandas as pd

n = int(input())

records = []

for i in range(n):
    name, marks, attendance = input().split()

    records.append({
        "name": name,
        "marks": float(marks),
        "attendance": float(attendance)
    })

df = pd.DataFrame(records)

eligible = df[
    (df["marks"] >= 60) &
    (df["attendance"] >= 75)
]

eligible = eligible.sort_values(
    by=["marks", "name"],
    ascending=[False, True]
)

if len(eligible) == 0:
    print("No Eligible Students")
else:
    print(eligible.to_string(index=False))

print("Total Eligible Students:", len(eligible))
