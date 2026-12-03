# main.py
# 두근두근 급식실 - 눈 내리는 배경에서 메뉴에 하트와 싫어요를 눌러 보는 스트림릿 앱

import random

import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭에 보이는 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="❤️")


# 2. 눈 내리는 배경 만들기
# CSS는 웹 화면을 꾸미는 언어예요. 눈송이(❄)를 화면 위에서 아래로 떨어지게 합니다.
def make_snow_html(count=40):
    # 시드(seed)를 고정하면 화면이 다시 실행되어도 눈송이 위치가 똑같아서 깜빡이지 않아요.
    rnd = random.Random(42)
    flakes = ""
    for _ in range(count):
        left = rnd.randint(0, 100)             # 가로 위치 (0~100%)
        size = rnd.randint(12, 28)             # 눈송이 크기(px)
        duration = rnd.randint(6, 14)          # 떨어지는 데 걸리는 시간(초)
        delay = rnd.randint(0, 10)             # 시작을 늦추는 시간(초)
        flakes += (
            f'<div class="snowflake" style="left:{left}%; font-size:{size}px; '
            f'animation-duration:{duration}s; animation-delay:-{delay}s;">❄</div>'
        )

    css = (
        "<style>"
        ".snowflake {"
        "  position: fixed; top: -40px;"
        "  color: #9ecbff;"                            # 연한 하늘색 눈송이
        "  text-shadow: 0 0 4px rgba(0, 0, 0, 0.25);"   # 흰 배경에서도 보이게 그림자
        "  pointer-events: none;"                       # 눈이 버튼 클릭을 막지 않게 해요.
        "  z-index: 999;"
        "  animation-name: snowfall;"
        "  animation-timing-function: linear;"
        "  animation-iteration-count: infinite;"
        "}"
        "@keyframes snowfall {"
        "  0%   { transform: translateY(0) translateX(0); }"
        "  50%  { transform: translateY(55vh) translateX(25px); }"
        "  100% { transform: translateY(110vh) translateX(-15px); }"
        "}"
        "</style>"
    )
    return css + flakes


# 만든 눈 효과를 화면에 넣어요. (HTML을 그대로 쓰려면 unsafe_allow_html=True가 필요해요.)
st.markdown(make_snow_html(), unsafe_allow_html=True)

# 3. 앱 제목 표시
st.title("두근두근 급식실")
st.subheader("12월 3일(목) 점심 메뉴")

# 4. 오늘의 메뉴와 그림 주소
# 딕셔너리: "이름: 값" 형태로 짝을 지어 저장하는 상자예요.
menu_images = {
    "친환경잡곡밥": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
    "꿀호떡": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
    "설렁탕": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
    "고등어무조림": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
    "시금치나물": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
    "미트볼데리야끼볶음": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
    "배추김치": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp",
}

# 5. 하트 수와 싫어요 수를 저장할 공간 만들기
# st.session_state는 버튼을 눌러 화면이 다시 실행되어도 값을 기억해 주는 저장 공간이에요.
# 처음 실행할 때만 모든 메뉴의 수를 0으로 만들어 줍니다.
if "hearts" not in st.session_state:
    st.session_state["hearts"] = {menu: 0 for menu in menu_images}

if "dislikes" not in st.session_state:
    st.session_state["dislikes"] = {menu: 0 for menu in menu_images}


# 6. 버튼을 눌렀을 때 실행될 함수들
def add_heart(menu_name):
    # 해당 메뉴의 하트 수를 1 올립니다.
    st.session_state["hearts"][menu_name] += 1


def add_dislike(menu_name):
    # 해당 메뉴의 싫어요 수를 1 올립니다.
    st.session_state["dislikes"][menu_name] += 1


# 7. 메뉴를 한 줄씩 보여 주기
# .items()를 쓰면 메뉴 이름(menu)과 그림 주소(image_url)를 함께 꺼낼 수 있어요.
for menu, image_url in menu_images.items():
    # 화면을 네 칸(그림 / 메뉴 이름 / 하트 버튼 / 싫어요 버튼)으로 나눕니다.
    col_image, col_name, col_heart, col_dislike = st.columns(
        [2, 3, 1.5, 1.5], vertical_alignment="center"
    )

    # 첫 번째 칸: 메뉴 그림 보여 주기
    with col_image:
        st.image(image_url, use_container_width=True)

    # 두 번째 칸: 메뉴 이름을 글자로 보여 주기
    with col_name:
        st.write(f"🍽️ {menu}")

    # 세 번째 칸: 하트 버튼 (버튼 글자에 현재 하트 수가 함께 보임)
    with col_heart:
        st.button(
            f"❤️ {st.session_state['hearts'][menu]}",
            key=f"heart_{menu}",       # 버튼마다 서로 다른 이름표(key)가 필요해요.
            on_click=add_heart,        # 눌렀을 때 실행할 함수
            args=(menu,),              # 함수에 넘겨줄 값(메뉴 이름)
        )

    # 네 번째 칸: 싫어요 버튼 (버튼 글자에 현재 싫어요 수가 함께 보임)
    with col_dislike:
        st.button(
            f"👎 {st.session_state['dislikes'][menu]}",
            key=f"dislike_{menu}",     # 하트 버튼과 key가 겹치지 않게 이름을 다르게 해요.
            on_click=add_dislike,
            args=(menu,),
        )
