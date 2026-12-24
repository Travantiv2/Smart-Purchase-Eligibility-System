name = input("Enter your name: ")
age = int(input("Enter your age: "))
final_balance = int(input("Enter your total from your last visit: "))
rewards_member = input("Are you a rewards member? (Yes/No): ")
discount = final_balance * (15/100)
discounted_price = final_balance - discount

if age < 13:
    print(f"Sorry, {name}. Due to your age, you do not qualify as a rewards member")
elif age >= 13 and final_balance < 25 and rewards_member == "No":
    print(f"Sorry, {name}. Due to your balance being under $25 (${final_balance}) and you not eligible.")
elif age >= 13 and final_balance < 25 and rewards_member == "Yes":
    print(f"Sorry, {name}. Due to your balance being under $25 (${final_balance}), you are not eligible.")
elif age >= 13 and final_balance >= 25 and rewards_member == "No":
    print(f"Sorry, {name}. Due to you not being a rewards member you don't qualify")
elif age >= 13 and final_balance >= 25 and rewards_member == "Yes" :
    print(f"Congrats {name}, You qualify! Your order will now be ${discounted_price}")
else:
    print(f"Sorry, {name}. Invalid input. try again")
    
    
