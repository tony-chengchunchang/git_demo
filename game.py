import streamlit as st
import random

# 猜數字 24 V
# 接受一個數字輸入，按下按鈕然後判斷是否猜中預設的數字
# 數字必須在0-100之間
# 比較數字是否與答案相同
# 如果猜的數字比答案大，提示 "Too high!"
# 如果猜的數字比答案小，提示 "Too low!"
# 把你的判斷數字的邏輯包裝在另一個module裡面，然後在這個app裡面import進來使用

random_num = random.randint(0, 100)


def guess_number(number):

    if number <0 or number > 100:
        st.write('You cant do that.')
    elif number > random_num:
        st.write('Too High!')
    elif number < random_num:
        st.write('Too Low!')
    elif number == random_num:
        st.write('You guessed the correct number.')
