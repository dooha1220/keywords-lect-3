def check_number(n):
    if n < 0:
        print("Negative number")
    elif n == 0:
        # placeholder: maybe do something later
        pass
    else:
        print("Positive number")

def main():
    nums = [5, 0, -3, 12]
    for x in nums:
        print("Checking:", x)
        check_number(x)
        print("-----")

if __name__ == "__main__":
    main()
