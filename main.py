name = input("Enter your name: ")
age = int(input("Enter your age: "))
final_balance = int(input("Enter your total from your last visit: "))
rewards_member = input("Are you a rewards member? (Yes/No): ")

if age <= 13:
    print("Due to your age, you do not qualify as a rewards member")
elif age >= 13 and final_balance < 25 and rewards_member == "No":
    print(f"Due to your balance being under $25 (${final_balance}) and you not elgible.")
elif age >= 13 and final_balance < 25 and rewards_member == "Yes":
    print(f"Due to your balance being under $25 (${final_balance}), you are not elgible.")
elif age >= 13 and final_balance >= 25 and rewards_member == "No":
    print(f"Due to you not being a rewards member you don't qualify")
elif age >= 13 and final_balance >= 25 and rewards_member == "Yes" :
    print("You qualify!")