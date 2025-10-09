def demo_continue():
    print("Starting loop:")
    for i in range(1, 11):  # loop from 1 to 10
        if i == 5:
            # Skip the rest of this iteration when i is 5
            print("Skipping 5")
            continue
        print("Current number:", i)
    print("Loop ended")

if __name__ == "__main__":
    demo_continue()
