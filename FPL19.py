import numpy as np

def main():
    n = int(input().strip())
    arr_input = list(map(int, input().strip().split()))[:n]
    arr = np.array(arr_input)

    print(f"Maximum: {np.max(arr)}")
    print(f"Minimum: {np.min(arr)}")
    print(f"Mean: {np.mean(arr):.2f}")
    print(f"Elements at odd indices: {arr[1::2]}")
    print(f"Array after adding 5: {arr + 5}")

if __name__ == "__main__":
    main()
