import random

choices = ["rock", "paper", "scissor"]

print("Hello, welcome to Rock ✊, Paper 📄, Scissor ✂ game!")

user_choice = input("Select between rock ✊, paper 📄, and scissor ✂ : ").lower()
computer_choice = random.choice(choices)

print("Computer selected:", computer_choice)

if user_choice == computer_choice:
    print("It's a draw 🤝")
elif (user_choice == "rock" and computer_choice == "scissor") or \
     (user_choice == "paper" and computer_choice == "rock") or \
     (user_choice == "scissor" and computer_choice == "paper"):
    print("Congraxxx 🎉 You win! 👏👏")
elif user_choice in choices:
    print("You lost 😢")
else:
    print("Choice is invalid, please select between", choices)
