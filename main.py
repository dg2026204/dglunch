# main.py
# 두근두근 급식실 - 눈과 크리스마스 트리 배경에서 메뉴에 하트와 싫어요를 눌러 보는 스트림릿 앱

import random

import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭에 보이는 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="❤️")


# 2. 크리스마스 트리 그림 만들기
# SVG는 코드로 그림을 그리는 방법이에요. 확대해도 깨지지 않아요.
# (HTML 줄 앞에 공백을 넣으면 코드 블록으로 오해받을 수 있어서 공백 없이 이어 붙였어요.)
def make_tree_svg(uid):
    # uid: 트리가 두 개라서 그라데이션 이름이 겹치지 않게 붙이는 구분 글자예요.
    # 장식 공: (가로 위치, 세로 위치, 색)
    ornaments = [
        (88, 100, "#ff4d6d"), (118, 108, "#ffd166"),
        (70, 150, "#4dabf7"), (105, 145, "#ff4d6d"), (140, 158, "#ffd166"),
        (52, 205, "#ffd166"), (88, 200, "#4dabf7"), (125, 208, "#ff4d6d"), (156, 215, "#4dabf7"),
    ]
    balls = ""
    for i, (x, y, color) in enumerate(ornaments):
        # 장식마다 반짝이는 시간을 다르게 해서 자연스럽게 보이게 해요.
        balls += (
            f'<circle class="twinkle" cx="{x}" cy="{y}" r="6" fill="{color}" '
            f'style="animation-delay:{(i % 5) * 0.4}s"/>'
        )

    svg = (
        '<svg viewBox="0 0 200 290" xmlns="http://www.w3.org/2000/svg">'
        "<defs>"
        f'<linearGradient id="leaf{uid}" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#2f9e6b"/>'
        '<stop offset="100%" stop-color="#0b4d33"/>'
        "</linearGradient>"
        f'<linearGradient id="trunk{uid}" x1="0" y1="0" x2="1" y2="0">'
        '<stop offset="0%" stop-color="#5c3a21"/>'
        '<stop offset="50%" stop-color="#8d5a34"/>'
        '<stop offset="100%" stop-color="#5c3a21"/>'
        "</linearGradient>"
        f'<radialGradient id="star{uid}">'
        '<stop offset="0%" stop-color="#fff3b0"/>'
        '<stop offset="100%" stop-color="#f5b700"/>'
        "</radialGradient>"
        "</defs>"
        # 줄기
        f'<rect x="87" y="238" width="26" height="40" rx="3" fill="url(#trunk{uid})"/>'
        # 잎 (아래 층부터 위 층까지 겹쳐 그려요)
        f'<polygon points="100,120 182,240 18,240" fill="url(#leaf{uid})"/>'
        f'<polygon points="100,78 166,178 34,178" fill="url(#leaf{uid})"/>'
        f'<polygon points="100,38 150,120 50,120" fill="url(#leaf{uid})"/>'
        # 금색 전구 줄
        '<path d="M62,106 Q100,126 138,106" stroke="#ffd700" stroke-width="3" fill="none" stroke-dasharray="2 6" stroke-linecap="round"/>'
        '<path d="M46,162 Q100,190 154,162" stroke="#ffd700" stroke-width="3" fill="none" stroke-dasharray="2 6" stroke-linecap="round"/>'
        '<path d="M30,222 Q100,256 170,222" stroke="#ffd700" stroke-width="3" fill="none" stroke-dasharray="2 6" stroke-linecap="round"/>'
        # 장식 공
        + balls +
        # 꼭대기 별
        f'<polygon class="twinkle" points="100,6 106,22 123,23 110,33 114,50 100,41 86,50 90,33 77,23 94,22" fill="url(#star{uid})"/>'
        "</svg>"
    )
    return svg


# 3. 배경 꾸미기 (눈 + 크리스마스 트리)
# 배경에서 문제가 생겨도 앱 전체가 멈추지 않도록 try / except로 감싸서 호출해요.
def show_background(count=30):
    # CSS: 웹 화면을 꾸미는 언어예요. (눈 떨어지는 움직임과 트리 위치를 정해요.)
    st.markdown(
        """
<style>
.snowflake {
    position: fixed;
    top: -40px;
    color: #9ecbff;
    pointer-events: none;
    z-index: 999;
    animation-name: snowfall;
    animation-timing-function: linear;
    animation-iteration-count: infinite;
}
.tree {
    position: fixed;
    bottom: 0;
    width: 200px;
    opacity: 0.55;
    pointer-events: none;
    z-index: 1;
    filter: drop-shadow(0 6px 8px rgba(0, 0, 0, 0.25));
}
.twinkle {
    animation: twinkle 2s ease-in-out infinite;
}
@keyframes twinkle {
    0%, 100% { opacity: 1; }
    50%      { opacity: 0.35; }
}
@keyframes snowfall {
    0%   { transform: translateY(0) translateX(0); }
    50%  { transform: translateY(55vh) translateX(25px); }
    100% { transform: translateY(110vh) translateX(-15px); }
}
</style>
""",
        unsafe_allow_html=True,
    )

    # 눈송이 만들기 (시드를 고정하면 다시 실행해도 위치가 같아요.)
    rnd = random.Random(42)
    html = ""
    for _ in range(count):
        left = rnd.randint(0, 100)
        size = rnd.randint(12, 28)
        duration = rnd.randint(6, 14)
        delay = rnd.randint(0, 10)
        html += (
            f'<div class="snowflake" style="left:{left}%;font-size:{size}px;'
            f'animation-duration:{duration}s;animation-delay:-{delay}s;">❄</div>'
        )

    # 왼쪽과 오른쪽에 트리를 하나씩 놓아요.
    html += f'<div class="tree" style="left:1%;">{make_tree_svg("L")}</div>'
    html += f'<div class="tree" style="right:1%;">{make_tree_svg("R")}</div>'

    st.markdown(html, unsafe_allow_html=True)


try:
    show_background()
except Exception:
    # 배경이 안 나와도 메뉴는 보이게 그냥 넘어가요.
    pass

# 4. 앱 제목과 날짜 표시
st.title("두근두근 급식실")
st.subheader("📅 12.03일(목) 점심 메뉴")

# 5. 오늘의 메뉴와 그림 주소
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

# 6. 하트 수와 싫어요 수를 저장할 공간 만들기
# st.session_state는 화면이 다시 실행되어도 값을 기억해 주는 저장 공간이에요.
if "hearts" not in st.session_state:
    st.session_state["hearts"] = {menu: 0 for menu in menu_images}

if "dislikes" not in st.session_state:
    st.session_state["dislikes"] = {menu: 0 for menu in menu_images}


# 7. 버튼을 눌렀을 때 실행될 함수들
def add_heart(menu_name):
    st.session_state["hearts"][menu_name] += 1


def add_dislike(menu_name):
    st.session_state["dislikes"][menu_name] += 1


# 8. 1등(왕관)과 꼴등(우웩)이 누구인지 찾기
max_hearts = max(st.session_state["hearts"].values())
max_dislikes = max(st.session_state["dislikes"].values())

# 9. 메뉴를 한 줄씩 보여 주기
for menu, image_url in menu_images.items():
    # 네 칸(그림 / 메뉴 이름 / 하트 버튼 / 싫어요 버튼)으로 나눠요.
    col_image, col_name, col_heart, col_dislike = st.columns([2, 3, 1.5, 1.5])

    hearts = st.session_state["hearts"][menu]
    dislikes = st.session_state["dislikes"][menu]

    # 첫 번째 칸: 메뉴 그림
    with col_image:
        st.image(image_url, width=120)

    # 두 번째 칸: 메뉴 이름과 타이틀
    with col_name:
        is_best = hearts > 0 and hearts == max_hearts
        is_worst = dislikes > 0 and dislikes == max_dislikes

        if is_best:
            st.write(f"👑 **{menu}**")
            st.caption("🏆 인기 1등!")
        else:
            st.write(f"🍽️ {menu}")

        if is_worst:
            st.caption("🤮 꼴등 우웩")

    # 세 번째 칸: 하트 버튼
    with col_heart:
        st.button(
            f"❤️ {hearts}",
            key=f"heart_{menu}",
            on_click=add_heart,
            args=(menu,),
        )

    # 네 번째 칸: 싫어요 버튼
    with col_dislike:
        st.button(
            f"👎 {dislikes}",
            key=f"dislike_{menu}",
            on_click=add_dislike,
            args=(menu,),
        )
