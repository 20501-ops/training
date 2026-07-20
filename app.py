import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# 1. 페이지 설정 및 제목
st.set_page_config(page_title="기억 인출 경로 모델", layout="centered")
st.title("🧠 단기-장기 기억 인출 경로 타원 모델")
st.markdown("""
이 앱은 **간격 복습(Spaced Repetition)**에 따른 기억의 안정화를 타원의 이심률 변화로 시각화합니다.
- **초점 1 (F1):** 즉시 상기 경로 (단기기억)
- **초점 2 (F2):** 지연 상기 경로 (장기기억)
""")

# 2. 가상의 학습 데이터베이스 (구별 검색 기능용)
memory_db = {
    "hello": {"rep": 10, "desc": "기본 인사말 (완전한 장기기억)"},
    "photosynthesis": {"rep": 4, "desc": "광합성 - 과학 개념 (중간 단계)"},
    "mitochondria": {"rep": 1, "desc": "미토콘드리아 - 생물 개념 (방금 학습함)"},
    "eukaryote": {"rep": 2, "desc": "진핵생물 (복습 필요)"}
}

# 3. 사이드바: 단어 검색 및 수동 조작
st.sidebar.header("🔍 학습 단어 검색")
search_query = st.sidebar.text_input("학습한 단어를 입력하세요 (예: hello, photosynthesis):").lower()

if search_query in memory_db:
    rep_count = memory_db[search_query]["rep"]
    st.sidebar.success(f"검색 성공! '{search_query}'의 현재 복습 횟수: {rep_count}회")
    st.sidebar.info(memory_db[search_query]["desc"])
else:
    if search_query:
        st.sidebar.warning("데이터베이스에 없는 단어입니다. 수동으로 횟수를 조절해보세요.")
    rep_count = st.sidebar.slider("수동 복습 횟수 조절 (1~10)", min_value=1, max_value=10, value=1)

# 4. 수학적 모델링 (반복 횟수에 따른 이심률 계산)
# 반복이 1회일 때 이심률 0.95 (매우 찌그러진 타원)
# 반복이 10회일 때 이심률 0.05 (거의 원)
e = max(0.05, 1.0 - (rep_count * 0.095))
a = 10  # 장축의 절반 (총 인지적 부담의 절반으로 일정하게 고정)
c = a * e  # 초점까지의 거리
b = np.sqrt(a**2 - c**2) # 단축의 절반

# 5. 그래프 그리기
fig, ax = plt.subplots(figsize=(8, 6))

# 타원 좌표 생성
t = np.linspace(0, 2*np.pi, 100)
x = a * np.cos(t)
y = b * np.sin(t)
ax.plot(x, y, label=f"Memory Retrieval Path (e={e:.2f})", color='blue')

# 초점 (F1, F2) 표시
ax.scatter([-c, c], [0, 0], color='red', zorder=5)
ax.text(-c-0.5, 0.5, 'F1(Short-term)', fontsize=10, ha='right')
ax.text(c+0.5, 0.5, 'F2(Long-term)', fontsize=10, ha='left')

# 임의의 기억 인출 지점(P) 표시 및 선 연결
px = a * np.cos(np.pi/3)
py = b * np.sin(np.pi/3)
ax.scatter([px], [py], color='green', zorder=5)
ax.text(px+0.5, py+0.5, 'Recall Point (P)', fontsize=10)

# P와 초점들을 잇는 선 (인지적 부담)
ax.plot([-c, px], [0, py], 'r--', alpha=0.5)
ax.plot([c, px], [0, py], 'r--', alpha=0.5)

# 축 및 레이아웃 설정
ax.set_xlim(-12, 12)
ax.set_ylim(-12, 12)
ax.axhline(0, color='black', linewidth=0.5)
ax.axvline(0, color='black', linewidth=0.5)
ax.set_aspect('equal', adjustable='box')
ax.set_title(f"Repetition: {rep_count} | Eccentricity: {e:.2f}", fontsize=14)
ax.grid(True, linestyle=':', alpha=0.6)

# 스트림릿에 그래프 출력
st.pyplot(fig)

# 6. 결과 해석 텍스트
st.subheader("💡 현재 기억 상태 분석")
if rep_count <= 3:
    st.error("**편중된 기억 (Biased Memory)**\n\n초점이 양극단으로 벌어져 있습니다. 학습 직후(F1)에는 쉽게 기억나지만, 시간이 지나면(F2) 끄집어내기 위해 과도한 인지적 에너지가 필요하여 망각하기 쉽습니다.")
elif rep_count <= 7:
    st.warning("**통합 중인 기억 (Consolidating Memory)**\n\n단기기억과 장기기억의 회로가 점차 통합되며 타원이 원에 가까워지고 있습니다. 인지적 부담이 안정화되는 중입니다.")
else:
    st.success("**안정적 기억 (Stable Memory)**\n\n초점이 거의 하나로 합쳐져 원형을 이룹니다 (이심률 0 수렴). 언제 어떤 상황에서 정보를 인출하더라도 균일하고 적은 에너지만으로 확실하게 기억해낼 수 있습니다.")
