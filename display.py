def format_row(values):
    cells = [... for v in values]   # each number as exactly 2 characters
    return " ".join(cells)


if __name__ == "__main__":
    print(format_row([10, 9, 8, 7, 7]))
    print(format_row([0, 0, 8, 33, 77]))
    print(format_row([-2, 0, 5, 100, 100]))
