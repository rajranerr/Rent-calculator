def main():
    try:
        # Step 1: Get inputs from the user
        rent = float(input("Enter the total monthly room rent: "))
        food = float(input("Enter total expenses for food: "))
        electricity_bill = float(input("Enter the total electricity bill: "))
        roommates = int(input("Enter the number of roommates: "))

        # Step 2: Calculate total and individual share
        total_amount = rent + food + electricity_bill
        per_person_share = total_amount / roommates

        # Step 3: Display the results
        print("-" * 30)
        print(f"Total Amount to Pay : ₹{total_amount:.2f}")
        print(f"Each Person's Share : ₹{per_person_share:.2f}")
        print("-" * 30)

    except ValueError:
        print("Invalid input! Please enter numbers only.")

if __name__ == "__main__":
    main()