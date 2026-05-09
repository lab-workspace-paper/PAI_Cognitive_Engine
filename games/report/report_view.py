import streamlit as st
import os
import base64
from games.report.aggregator import get_final_aggregated_data
from games.report.charts import draw_cognitive_chart

def show_report():
    # 스타일 수정 및 레이아웃 재배치
    st.markdown("""
        <style>
            /* 0. 전체 앱 배경과 리포트 컨테이너 배경을 짙은 남색으로 고정 */
            .stApp { background-color: #000033 !important; }
            .report-wrapper { 
                background-color: #000033 !important;
                max-width: 900px; 
                margin: 0 auto; 
                text-align: center; 
            }
                    
            /* 1. 상단 여백 제거 (리포트가 화면 상단에 바로 붙게 함) */
            .block-container { padding-top: 3rem !important; }

            /* 2. 리포트 전체 컨테이너 */
            .report-wrapper { 
                max-width: 900px; 
                margin: 0 auto; 
                text-align: center; 
            }

            /* 3. 인지 영역 명칭(지남력, 기억력 등) 흰색 강제 지정 */
            div[data-testid="stMarkdownContainer"] p { 
                color: #FFFFFF !important; 
                font-weight: bold !important; 
            }
            
            /* 그래프 내부 요소도 여전히 흰색 유지 */
            .legendtext, .xtick text, .ytick text {
                fill: #FFFFFF !important;
            }
        </style>
    """, unsafe_allow_html=True)

    st.markdown('<div class="report-wrapper">', unsafe_allow_html=True)

    if 'csv_ready' in st.session_state:
        st.markdown('<h1>종합 인지 케어 리포트</h1>', unsafe_allow_html=True)
        
        final_scores = get_final_aggregated_data()
        
        st.subheader("📊 영역별 인지 성과 분석")
        
        # [디자인] 그래프 영역을 별도 컨테이너로 크게 배치
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        draw_cognitive_chart(final_scores)
        st.markdown('</div>', unsafe_allow_html=True)
        
        # 종합 점수 카드
        total = sum(final_scores.values()) / len(final_scores) if final_scores else 0
        st.metric("종합 인지 수행도", f"{total:.1f}점")

    # ... (기존 그래프 및 점수 표시 코드 하단)

        st.markdown("---")
        
        # [학술적 코멘트 섹션]
        st.markdown(f"""
        <div style="background-color: #000044; padding: 20px; border-radius: 10px; border: 1px solid #D4AF37;">
            <p style="color: #FFFFFF; font-weight: bold; font-size: 1.1rem;">인지 수행도 해석</p>
            <p style="color: #DDDDDD; font-size: 0.95rem; line-height: 1.6;">
            • 90점 이상: 인지 기능이 매우 양호하게 유지되고 있는 상태입니다. 예방적 관리를 권장합니다.<br>
            • 70~89점: 연령 대비 인지 기능이 안정적이나, 규칙적인 인지 훈련이 유용한 상태입니다.<br>
            • 40~69점: 인지 기능의 미세한 저하가 관찰됩니다. 정기적인 추적 관찰과 전문가 상담을 권장합니다.<br>
            • 40점 미만: 인지 기능의 정밀한 지원이 필요한 상태입니다. 조속히 전문의의 진단을 받으시길 바랍니다.          </p>
            </p>
            <p style="color: #FFD700; font-size: 0.85rem; margin-top: 15px;">
            주의: 본 시스템은 인지 기능의 경향성을 확인하는 보조적 도구입니다. 
            의학적 진단은 반드시 전문 의료기관 및 의사와 상담하시기 바랍니다.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("🚫 세션 종료 및 초기화"):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)