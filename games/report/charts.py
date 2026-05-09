import streamlit as st

def draw_cognitive_chart(results_dict):
    """
    인지 영역별 성과를 고대비 막대 그래프로 시각화
    results_dict: {"지남력": 90, "기억력": 75, ...}
    """
    st.markdown("""
        <style>
            .bar-container { background-color: #E9ECEF; border-radius: 12px; width: 100%; height: 28px; border: 1px solid #D4AF37; margin: 8px 0; }
            .bar-fill { background-color: #000033; height: 100%; border-radius: 10px; display: flex; align-items: center; }
            .bar-text { color: #D4AF37; font-size: 0.9rem; font-weight: 900; padding-left: 12px; }
            .domain-label { font-weight: 800; color: #000033; font-size: 1rem; margin-top: 10px; }
        </style>
    """, unsafe_allow_html=True)

    for domain, score in results_dict.items():
        # 영역 이름과 막대 그래프를 행으로 배치
        col1, col2 = st.columns([1, 3])
        
        with col1:
            st.markdown(f"<p class='domain-label'>{domain}</p>", unsafe_allow_html=True)
            
        with col2:
            st.markdown(f"""
                <div class='bar-container'>
                    <div class='bar-fill' style='width: {score}%;'>
                        <span class='bar-text'>{score}점</span>
                    </div>
                </div>
            """, unsafe_allow_html=True)

def draw_summary_metrics(total_score, status_text):
    """
    전체 요약 통계를 카드 형태로 출력
    """
    st.markdown(f"""
        <div style="background-color: #FFFFFF; padding: 20px; border-radius: 15px; border: 2px solid #000033; text-align: center; margin-bottom: 20px;">
            <p style="font-size: 1rem; color: #666; margin: 0;">종합 인지 수행도</p>
            <h1 style="color: #000033; font-size: 2.5rem; margin: 5px 0;">{total_score} <span style="font-size: 1.2rem;">/ 100</span></h1>
            <p style="font-weight: 800; color: #D4AF37; background-color: #000033; padding: 5px; border-radius: 5px;">{status_text}</p>
        </div>
    """, unsafe_allow_html=True)