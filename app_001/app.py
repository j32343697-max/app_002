import streamlit as st

# 페이지 설정
st.set_page_config(page_title="모임 회비 관리 계산기", layout="wide")

# 제목 및 설명
st.title("모임 회비 관리 계산기")
st.caption("총 금액, 인원 수, 팁 비율을 입력하여 1인당 부담할 금액을 계산합니다.")

# 화면을 두 칸으로 나눔 (왼쪽: 입력, 오른쪽: 결과)
col1, col2 = st.columns(2)

with col1:
    st.subheader("입력")
    # 총 금액 입력
    total_amount = st.number_input("총 금액 (원)", min_value=0, value=100000, step=1000)
    
    # 인원 수 입력
    people_count = st.number_input("인원 수 (명)", min_value=1, value=4, step=1)
    
    # 팁 비율 슬라이더
    tip_percent = st.slider("팁/서비스 비율 (%)", min_value=0, max_value=20, value=10)

# 계산 로직
total_with_tip = total_amount * (1 + tip_percent / 100)
per_person = total_with_tip / people_count if people_count > 0 else 0

with col2:
    st.subheader("결과")
    # 결과창 스타일링 (왼쪽 사진처럼 박스 형태로 출력)
    st.info(f"**1인당 금액 (원)**\n\n ### {int(per_person):,} 원")
    st.success(f"**팁 포함 총 금액 (원)**\n\n ### {int(total_with_tip):,} 원")

# 하단 버튼 (Streamlit은 입력 시 자동 계산되지만, 디자인을 위해 배치)
if st.button("Clear"):
    st.rerun()