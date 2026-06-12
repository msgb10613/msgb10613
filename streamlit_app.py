import streamlit as st

# 애플리케이션 제목 설정
st.title("📰 신문 구독 서비스 신청")
st.subheader("원하시는 신문사와 구독제를 선택해주세요.")
st.markdown("---")

# 데이터 정의
new = ['취소', '청렴일보', '바른속보']
sub = ['취소', '단기 구독제', '장기 구독제']

# 1단계: 신문사 선택
st.write("### 1. 신문사 선택")
st.info(f"정기 구독 가능한 신문사 목록: {', '.join(new[1:])}") # 취소 제외 안내

selected_news = st.selectbox("구독하실 신문사를 선택하세요:", new, key="news_select")

# 신문사를 올바르게 선택했을 때 (취소가 아닌 청렴일보나 바른속보를 선택했을 때)
if selected_news in ['청렴일보', '바른속보']:
    st.success(f"👉 **[{selected_news}]**를 선택하셨습니다.")
    st.markdown("---")
    
    # 2단계: 구독제 선택
    st.write("### 2. 구독제 선택")
    st.info(f"선택 가능한 구독제 목록: {', '.join(sub[1:])}") # 취소 제외 안내
    
    selected_sub = st.selectbox("해당 구독제를 선택하세요:", sub, key="sub_select")
    
    # 구독제를 올바르게 선택했을 때 (단기 또는 장기 구독제)
    if selected_sub in ['단기 구독제', '장기 구독제']:
        st.success(f"👉 **[{selected_sub}]**를 선택하셨습니다.")
        
        # 3단계: 최종 결과 출력
        st.markdown("---")
        st.write("### 🎉 신청 완료")
        st.success(f"최종 **{selected_news}**에 해당하는 **{selected_sub}**의 서비스가 제공됩니다. 감사합니다!")
        
    elif selected_sub == '취소':
        st.warning("구독제 선택을 취소하셨습니다. 다시 선택해주세요.")
    else:
        st.error("다시 입력해주십시오. (올바른 구독제를 선택해주세요)")

elif selected_news == '취소':
    st.warning("신문사 선택을 취소하셨습니다. 구독을 원하시면 신문사를 선택해주세요.")
else:
    st.error("다시 입력해주십시오. (올바른 신문사를 선택해주세요)")