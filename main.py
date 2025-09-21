import streamlit as st
import random

words = ["あり","あいす","あめりか","いちご","いんたーねっと","いるか","うなぎ","うきわ","うぐいす","えんぴつ","えらー","えーじぇんと","おにぎり","おべんとう","おーく","かに","かすてら","かせい","がっこう","がちゃがちゃ","きゃべつ","きのこ","きいろ","ぎょうざ","ぎゃんぶる","くりすます","くま","くわ","ぐりーんぴーす","ぐーぐる","けーき","けしごむ","けんきゅう","げーむ","げんき","こあら","こなゆき","ころっけ","ごりら","ごま","さかな","さいたま","さとう","ざりがに","ざっそう","しゅーくりーむ","しょうがっこう","しょうがつ","じゃぐち","じゃがいも","すいか","すし","すいようび","ずっきーに","ずんだもち","せんせい","せんぱい","せろり","ぜんざい","ぜんさい","そば","そり","そふとうぇあ","ぞう","たこやき","たいや","だんご","ちーず","ちんあなご","つばめ","つりざお","てすと","てんとうむし","でんしゃ","とまと","とうもろこし","どーなっつ","なつやすみ","なす","にっき","にじ","ぬりえ","ぬま","ねこ","ねずみ","のり","のーと","はみがきこ","はくちょう","ばなな","ひまわり","ひなまつり","びょうぶ","ふりかけ","ふぁいる","へちま","へんしゅう","べんきょう","ほっかいどう","ほくとひちせい","ぼたもち","まくら","まよねーず","みらい","みーてぃんぐ","むらびと","むかで","めだまやき","めんたいこ","もなか","もも","やきいも","やおや","ゆきだるま","ゆでたまご","よーぐると","よる","らっぷ","らーゆ","らくだ","りんご","りす","るーれっと","るーる","れもねーど","れーる","ろけっと","ろうそく","わに","わたあめ"]

a = random.randint(0,129)

st.title("しりとり")

if 'selected_word' not in st.session_state:
    st.session_state.selected_word = words[a]
    st.session_state.last_char = st.session_state.selected_word[-1]
    st.session_state.input_count = 0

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

            st.session_state.input_count += 1
        else:
            st.write("最後に「ん」がつきました！")
            st.session_state.input_count = 0
            
    else:
        st.write("単語が違います")

st.write(f"{st.session_state.input_count}コンボ")