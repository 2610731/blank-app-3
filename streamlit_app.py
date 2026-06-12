import streamlit as st

# 1. 페이지 제목 및 설정
st.set_page_config(page_title="단백질 추적기", page_icon="💪")
st.title("💪 단백질 섭취량 추적기")
st.write("오늘의 단백질 섭취 목표를 달성해 보세요!")

# 2. 목표값 및 데이터 초기화 (세션 상태 관리)
goal = 1000

if 'total' not in st.session_state:
    st.session_state.total = 0
if 'protein_list' not in st.session_state:
    st.session_state.protein_list = []

# 3. 사이드바 - 설정 및 초기화
with st.sidebar:
    st.header("설정")
    if st.button("데이터 초기화"):
        st.session_state.total = 0
        st.session_state.protein_list = []
        st.rerun()

# 4. 입력 UI
st.subheader("섭취량 입력")
# 사용자가 숫자를 입력할 수 있는 위젯
amount = st.number_input("섭취한 단백질의 양(g)을 입력하세요", min_value=0, step=1)

if st.button("기록하기"):
    if amount > 0:
        st.session_state.protein_list.append(amount)
        st.session_state.total += amount
        st.success(f"✅ {amount}g이 추가되었습니다!")
    elif amount == 0:
        st.warning("0보다 큰 숫자를 입력해 주세요.")

# 5. 결과 출력 UI
st.divider()
st.subheader("현재 현황")

# 메트릭(Metric) 위젯으로 깔끔하게 표시
col1, col2 = st.columns(2)
with col1:
    st.metric(label="총 섭취량", value=f"{st.session_state.total} g")
with col2:
    st.metric(label="목표량", value=f"{goal} g", delta=f"{st.session_state.total - goal} g")

# 진행 바(Progress Bar) 시각화
progress = min(st.session_state.total / goal, 1.0) # 100%를 넘지 않게 설정
st.progress(progress)

# 6. 목표 달성 체크
if st.session_state.total >= goal:
    st.balloons() # 축하 풍선 효과
    st.success(f"🎉 목표 달성! (총 {st.session_state.total}g 섭취)")
else:
    remaining = goal - st.session_state.total
    st.info(f"🏃 목표까지 {remaining}g 남았습니다. 조금 더 힘내세요!")

# 7. 입력 기록 리스트 확인
with st.expander("상세 섭취 기록 보기"):
    if st.session_state.protein_list:
        st.write(st.session_state.protein_list)
        # 테이블 형태로 보기 원할 경우 st.table(st.session_state.protein_list) 사용 가능
    else:
        st.write("아직 기록된 데이터가 없습니다.")