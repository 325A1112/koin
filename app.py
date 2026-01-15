import streamlit as st
import random

st.title("🎲 コイントス当てゲーム")
st.write("表か裏を選んでください")

# 選択肢
choice = st.radio("あなたの選択:", ("表", "裏"))

# ボタンが押されたら実行
if st.button("コインを投げる"):
    result = random.choice(["表", "裏"])
    st.write(f"コインの結果: **{result}**")

    if choice == result:
        st.success("当たり！")
    else:
        st.error("ハズレ")