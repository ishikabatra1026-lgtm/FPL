import pandas as pd

def main():
    n = int(input().strip())
    data = []
    for _ in range(n):
        name, marks, attendance = input().strip().split()
        data.append({"Name": name, "Marks": int(marks), "Attendance": int(attendance)})

    df = pd.DataFrame(data)

    eligible = df[(df["Marks"] >= 60) & (df["Attendance"] >= 75)]
    eligible = eligible.sort_values(by=["Marks", "Name"], ascending=[False, True])

    if eligible.empty:
        print("No Eligible Students")
    else:
        for _, row in eligible.iterrows():
            print(f"{row['Name']} {row['Marks']} {row['Attendance']}")
    print(f"Total Eligible: {len(eligible)}")

if __name__ == "__main__":
    main()
