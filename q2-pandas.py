import pandas as pd

n = int(input())

names = []
marks = []
attendance = []

for i in range(n):
    name, mark, attend = input().split()
    names.append(name)
    marks.append(int(mark))
    attendance.append(int(attend))

df = pd.DataFrame({
    "Name": names,
    "Marks": marks,
    "Attendance": attendance
})

eligible = df[(df["Marks"] >= 60) & (df["Attendance"] >= 75)]

eligible = eligible.sort_values(
    by=["Marks", "Name"],
    ascending=[False, True]
)

if eligible.empty:
    print("No eligible students")
else:
    print(eligible.to_string(index=False))

print("Total eligible:", len(eligible))