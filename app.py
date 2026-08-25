import streamlit as st

# print('hello streamlit')

# st.title('Hello Streamlit!')
# st.write('This is a simple Streamlit app.')

# name = st.text_input("Your name")
# age = st.number_input("Your age", step=1)


# print('age:', age)
# if age<0 or age>150:
#     st.write('You cant do that.')
# else:
#     st.write(f"Hello {name}, your age is {age}.")

# # widgets

# # slider
# score = st.slider(
#     "Score",
#     min_value=0,
#     max_value=100,
#     value=50
# )

# st.write(score)
# st.divider()
# # checkbox
# show = st.checkbox("Air Conditioner on/off")

# if show:
#     st.success("🎉 Air Conditioner is on!")

# st.divider()

# # radio buttons
# color = st.radio(
#     "Favorite color",
#     ["Red", "Blue", "Green"]
# )

# st.write(color)
# st.divider()

# # selectbox
# fruit = st.selectbox(
#     "Choose a fruit",
#     ["Apple", "Banana", "Orange", 'x', 'y', 'z', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w']
# )

# st.write(fruit)
# st.divider()

# # multiselect
# languages = st.multiselect(
#     "Languages",
#     ["Python", "SQL", "Java", "C++"]
# )

# st.write(languages)
# st.divider()

# # button
# if st.button("Run"): # True/False
#     st.write("Running...")

# # import module
# import game as game
# st.write(game.say_hi())



# 猜數字 24 V
# 接受一個數字輸入，按下按鈕然後判斷是否猜中預設的數字
# 數字必須在0-100之間
# 比較數字是否與答案相同2423
# 如果猜的數字比答案大，提示 "Too high!"
# 如果猜的數字比答案小，提示 "Too low!"
# 把你的判斷數字的邏輯包裝在另一個module裡面，然後在這個app裡面import進來使用



import game

number=st.number_input('Enter your guess:', step=1)
if st.button('Guess Number'):
    game.guess_number(number)

# if st.button('Reset'):
#     st.rerun()