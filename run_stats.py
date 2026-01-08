from stats_utils import mean, variance


def main() -> None:
    data = [1, 2, 3, 4, 5]
    print("Data:", data)
    print("Mean:", mean(data))
    print("Variance:", variance(data))


if __name__ == "__main__":
    main()
