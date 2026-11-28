import pandas as pd

def main():
    n = int(input().strip())
    data = []
    for _ in range(n):
        category, value = input().strip().split()
        data.append({"Category": category, "Value": value})

    df = pd.DataFrame(data)
    df["Value"] = pd.to_numeric(df["Value"], errors="coerce")

    missing_count = int(df["Value"].isna().sum())

    # Fill missing with mean of its category
    df["Value"] = df.groupby("Category")["Value"].transform(
        lambda x: x.fillna(x.mean())
    )

    print(f"Missing Values Filled: {missing_count}")

    # Category average in alphabetical order
    avg = df.groupby("Category")["Value"].mean().sort_index()
    for cat, val in avg.items():
        print(f"{cat}: {val:.2f}")

    df.to_csv("cleaned_data.csv", index=False)

if __name__ == "__main__":
    main()
