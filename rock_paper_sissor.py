# import random
# options = ["rock","paper","scissors"]

# def get_computer_choice():
#     return random.choice(options)

# winner = lambda player,computer: "draw" if player == computer else ("player" if (player=="rock" and computer=="scissors") 
# or (player =="paper" and computer=="rock")or (player=="scissors" and computer=="paper")else "computer")

# def play_game():
#     print("welcom to the game")
#     rounds = int(input("how many rounds"))
#     players_score = 0
#     computer_score = 0

#     for round in range(1,rounds+1):
#         print(f"\nRound {round}")
#         player = input("enter rock,paper or scissors").lower()
#         if player not in options:
#             print("invalid input")
#             continue
#         computer = get_computer_choice()
#         print(f"computer choice {computer}")
#         result=winner(player,computer)
#         if result == "player":
#             print("player win this round")
#             players_score +=1
#         elif result == "computer":
#             print("computer wins this round")
#             computer_score +=1
#         else:
#             print("its a draw")

#     print("final score")
#     print(f"player:{players_score} | computer:{computer_score}")
#     if players_score>computer_score:
#         print("you win the game")
#     elif players_score <computer_score:
#         print("computer wins the game")
#     else:
#         print("its a tie")

# play_game()





import streamlit as st
import random

# Available options
options = ["rock", "paper", "scissors"]

# Function to get computer's choice
def get_computer_choice():
    return random.choice(options)

# Lambda function to determine the winner
winner = lambda player, computer: (
    "draw" if player == computer else (
        "player" if (player == "rock" and computer == "scissors") 
        or (player == "paper" and computer == "rock") 
        or (player == "scissors" and computer == "paper")
        else "computer"
    )
)

# Streamlit app
st.title("🪨 Rock - 📄 Paper - ✂️ Scissors Game")
st.write("Play against the computer!")

# Initialize session state
if "player_score" not in st.session_state:
    st.session_state.player_score = 0
if "computer_score" not in st.session_state:
    st.session_state.computer_score = 0
if "round" not in st.session_state:
    st.session_state.round = 1
if "total_rounds" not in st.session_state:
    st.session_state.total_rounds = 0
if "game_started" not in st.session_state:
    st.session_state.game_started = False

# Input total rounds
if not st.session_state.game_started:
    st.session_state.total_rounds = st.number_input("Enter number of rounds:", min_value=1, max_value=10, step=1)
    if st.button("Start Game"):
        st.session_state.game_started = True
        st.session_state.player_score = 0
        st.session_state.computer_score = 0
        st.session_state.round = 1

# Game play
if st.session_state.game_started and st.session_state.round <= st.session_state.total_rounds:
    st.subheader(f"Round {st.session_state.round} of {st.session_state.total_rounds}")
    player_choice = st.radio("Choose your move:", options)
    if st.button("Play Round"):
        computer_choice = get_computer_choice()
        st.write(f"Computer chose: **{computer_choice}**")
        result = winner(player_choice, computer_choice)

        if result == "player":
            st.success("🎉 You win this round!")
            st.session_state.player_score += 1
        elif result == "computer":
            st.error("💻 Computer wins this round!")
            st.session_state.computer_score += 1
        else:
            st.info("🤝 It's a draw!")

        st.session_state.round += 1

# Final result
if st.session_state.game_started and st.session_state.round > st.session_state.total_rounds:
    st.subheader("🏁 Final Score")
    st.write(f"**Player:** {st.session_state.player_score} | **Computer:** {st.session_state.computer_score}")

    if st.session_state.player_score > st.session_state.computer_score:
        st.success("🎉 You win the game!")
    elif st.session_state.player_score < st.session_state.computer_score:
        st.error("💻 Computer wins the game!")
    else:
        st.info("🤝 It's a tie!")

    if st.button("Play Again"):
        for key in st.session_state.keys():
            del st.session_state[key]
        st.rerun()
