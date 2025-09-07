import streamlit as st
import random

words = ["あり","あいす","いちご","うきわ","えんぴつ","おにぎり","かに","きゃべつ","くま","けーき","こあら","さかな","しゅーくりーむ","すいか","せんせい","そば","たこやき","ちーず","つばめ","てすと","とまと","なつやすみ","にっき","ぬりえ","ねこ","のり","はみがきこ","ひなまつり","ふりかけ","へちま","ほっかいどう","まくら","みらい","むらびと","めだまやき","もなか","やきいも","ゆきだるま","よーぐると","らっぷ","りんご","るーれっと","れもねーど","ろけっと","わたがし"]

a = random.randint(0,40)

st.title("しりとり")

if 'selected_word' not in st.session_state:
    st.session_state.selected_word = words[a]
    st.session_state.last_char = st.session_state.selected_word[-1]

st.write(f"前の単語は「{st.session_state.selected_word}」です")

user_input = st.text_input("文字をひらがなで入力してください")

if user_input:

    first_char = user_input[0]

    if st.session_state.last_char == first_char:
        matching_words = [word for word in words if word.startswith(user_input[-1])]

        if matching_words:
             
            st.session_state.selected_word = random.choice(matching_words)
            st.write(f"次の単語は「{st.session_state.selected_word}」です")
            st.session_state.last_char = st.session_state.selected_word[-1]
        else:
            st.write("単語がありません")
            
    else:
        st.write("単語が違います")
else:
    st.write("")