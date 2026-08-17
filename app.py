import streamlit as st

st.set_page_config(
    page_title="행렬과 연립일차방정식 변환기",
    page_icon="▦",
    layout="centered",
)

# -----------------------------
# 스타일
# -----------------------------
st.markdown(
    """
    <style>
    .stApp {
        background: #ffffff;
    }

    .block-container {
        max-width: 980px;
        padding-top: 2.2rem;
        padding-bottom: 2.5rem;
    }

    .hero-title {
        text-align: center;
        font-size: 2.15rem;
        font-weight: 800;
        letter-spacing: -0.04em;
        margin-bottom: .35rem;
        color: #172033;
    }

    .hero-sub {
        text-align: center;
        color: #6b7280;
        margin-bottom: 1.6rem;
        font-size: .98rem;
    }

    .section-title {
        font-size: 1.15rem;
        font-weight: 750;
        color: #1f2937;
        margin: .4rem 0 .8rem 0;
    }

    /* 입력칸 공통 */
    div[data-testid="stTextInput"] {
        margin: 0 !important;
    }

    div[data-testid="stTextInput"] input {
        height: 46px !important;
        min-height: 46px !important;
        padding: 0 8px !important;
        text-align: center !important;
        font-size: 1.03rem !important;
        font-weight: 650 !important;
        border: 1.5px solid #cbd5e1 !important;
        border-radius: 8px !important;
        background: #ffffff !important;
        color: #111827 !important;
        box-shadow: none !important;
    }

    div[data-testid="stTextInput"] input:focus {
        border-color: #4f46e5 !important;
        box-shadow: 0 0 0 3px rgba(79,70,229,.10) !important;
    }

    /* A, B 행렬용 컨테이너를 실제 괄호처럼 보이게 */
    div[data-testid="stVerticalBlockBorderWrapper"]:has(.matrix-a-marker),
    div[data-testid="stVerticalBlockBorderWrapper"]:has(.matrix-b-marker) {
        border-top: 0 !important;
        border-bottom: 0 !important;
        border-left: 3px solid #1f2937 !important;
        border-right: 3px solid #1f2937 !important;
        border-radius: 24px / 55px !important;
        background: transparent !important;
        box-shadow: none !important;
    }

    div[data-testid="stVerticalBlockBorderWrapper"]:has(.matrix-a-marker) {
        padding: 9px 12px !important;
    }

    div[data-testid="stVerticalBlockBorderWrapper"]:has(.matrix-b-marker) {
        padding: 9px 10px !important;
    }

    div[data-testid="stVerticalBlockBorderWrapper"]:has(.matrix-a-marker)
      div[data-testid="stVerticalBlock"],
    div[data-testid="stVerticalBlockBorderWrapper"]:has(.matrix-b-marker)
      div[data-testid="stVerticalBlock"] {
        gap: .45rem !important;
    }

    .matrix-a-marker,
    .matrix-b-marker {
        display: block;
        height: 0;
        line-height: 0;
        margin: 0;
        padding: 0;
    }

    .matrix-label {
        text-align: center;
        font-size: .84rem;
        font-weight: 700;
        color: #64748b;
        margin-bottom: .15rem;
    }

    .symbol-box {
        text-align: center;
        font-size: 1.45rem;
        font-weight: 700;
        color: #111827;
        line-height: 1.65;
        white-space: nowrap;
    }

    .equals-box {
        text-align: center;
        font-size: 2rem;
        font-weight: 700;
        color: #111827;
    }

    .result-card {
        border: 1px solid #e5e7eb;
        border-radius: 14px;
        padding: 1rem 1.1rem;
        margin-top: .7rem;
        background: #fafafa;
    }

    .learning-note {
        background: #f8fafc;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: .9rem 1rem;
        color: #334155;
        margin-top: .7rem;
        line-height: 1.65;
    }

    .step-caption {
        text-align: center;
        font-size: .9rem;
        color: #64748b;
        margin-top: .15rem;
    }

    /* 라디오 버튼 중앙 정렬 */
    div[role="radiogroup"] {
        justify-content: center;
    }

    /* 버튼 폭이 너무 커지지 않도록 */
    .stButton > button {
        border-radius: 10px;
        font-weight: 700;
        min-height: 42px;
    }

    @media (max-width: 760px) {
        .hero-title { font-size: 1.75rem; }
        .block-container { padding-left: 1rem; padding-right: 1rem; }
        div[data-testid="stTextInput"] input { font-size: .95rem !important; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# -----------------------------
# 도우미 함수
# -----------------------------
def parse_number(text: str):
    text = text.strip().replace(",", "")
    if text == "":
        raise ValueError
    return float(text)


def fmt(v):
    if float(v).is_integer():
        return str(int(v))
    return f"{float(v):.6f}".rstrip("0").rstrip(".")


def linear_expr(a, b):
    terms = []
    for coef, var in ((a, "x"), (b, "y")):
        if coef == 0:
            continue

        abs_coef = abs(coef)
        body = var if abs_coef == 1 else f"{fmt(abs_coef)}{var}"

        if not terms:
            terms.append(("-" if coef < 0 else "") + body)
        else:
            terms.append((" - " if coef < 0 else " + ") + body)

    return "".join(terms) if terms else "0"


def read_matrix_inputs():
    return (
        parse_number(st.session_state.a11),
        parse_number(st.session_state.a12),
        parse_number(st.session_state.a21),
        parse_number(st.session_state.a22),
        parse_number(st.session_state.b1),
        parse_number(st.session_state.b2),
    )


def read_equation_inputs():
    return (
        parse_number(st.session_state.e1_x),
        parse_number(st.session_state.e1_y),
        parse_number(st.session_state.e1_c),
        parse_number(st.session_state.e2_x),
        parse_number(st.session_state.e2_y),
        parse_number(st.session_state.e2_c),
    )


# -----------------------------
# 헤더
# -----------------------------
st.markdown('<div class="hero-title">행렬과 연립일차방정식 변환기</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="hero-sub">행렬의 한 행이 하나의 일차방정식이 되는 과정을 직접 확인해보세요.</div>',
    unsafe_allow_html=True,
)

mode = st.radio(
    "변환 모드를 선택하세요",
    ["행렬 → 연립일차방정식", "연립일차방정식 → 행렬"],
    horizontal=True,
    label_visibility="collapsed",
)

st.divider()

# ============================================================
# 1. 행렬 → 연립일차방정식
# ============================================================
if mode == "행렬 → 연립일차방정식":
    st.markdown('<div class="section-title">행렬 방정식의 빈칸을 채워보세요</div>', unsafe_allow_html=True)

    # 화면 중앙의 좁은 영역 안에 수식 전체를 모음
    side_l, formula_area, side_r = st.columns([2.2, 5.6, 2.2])

    with formula_area:
        a_col, x_col, eq_col, b_col = st.columns(
            [2.25, 0.72, 0.40, 1.38],
            gap="small",
            vertical_alignment="center",
        )

        with a_col:
            st.markdown('<div class="matrix-label">A</div>', unsafe_allow_html=True)
            with st.container(border=True):
                st.markdown('<span class="matrix-a-marker"></span>', unsafe_allow_html=True)

                r1 = st.columns(2, gap="small")
                with r1[0]:
                    st.text_input("a11", value="", placeholder="", key="a11", label_visibility="collapsed")
                with r1[1]:
                    st.text_input("a12", value="", placeholder="", key="a12", label_visibility="collapsed")

                r2 = st.columns(2, gap="small")
                with r2[0]:
                    st.text_input("a21", value="", placeholder="", key="a21", label_visibility="collapsed")
                with r2[1]:
                    st.text_input("a22", value="", placeholder="", key="a22", label_visibility="collapsed")

        with x_col:
            st.markdown('<div class="matrix-label">X</div>', unsafe_allow_html=True)
            st.latex(r"\begin{pmatrix}x\\y\end{pmatrix}")

        with eq_col:
            st.markdown('<div class="matrix-label">&nbsp;</div>', unsafe_allow_html=True)
            st.markdown('<div class="equals-box">=</div>', unsafe_allow_html=True)

        with b_col:
            st.markdown('<div class="matrix-label">B</div>', unsafe_allow_html=True)
            with st.container(border=True):
                st.markdown('<span class="matrix-b-marker"></span>', unsafe_allow_html=True)
                st.text_input("b1", value="", placeholder="", key="b1", label_visibility="collapsed")
                st.text_input("b2", value="", placeholder="", key="b2", label_visibility="collapsed")

        st.markdown('<div class="step-caption">예: 2, 3, 3, 1과 39000, 41000을 입력해보세요.</div>', unsafe_allow_html=True)
        st.write("")
        if st.button("변환하기", type="primary", use_container_width=True, key="btn_matrix_to_eq"):
            st.session_state.show_matrix_result = True

    if st.session_state.get("show_matrix_result", False):
        try:
            a11, a12, a21, a22, b1, b2 = read_matrix_inputs()

            st.divider()
            st.markdown('<div class="section-title">변환 결과</div>', unsafe_allow_html=True)

            st.latex(
                rf"""
                \begin{{pmatrix}}
                {fmt(a11)} & {fmt(a12)}\\
                {fmt(a21)} & {fmt(a22)}
                \end{{pmatrix}}
                \begin{{pmatrix}}x\\y\end{{pmatrix}}
                =
                \begin{{pmatrix}}{fmt(b1)}\\{fmt(b2)}\end{{pmatrix}}
                """
            )

            eq1 = linear_expr(a11, a12)
            eq2 = linear_expr(a21, a22)
            st.latex(
                rf"""
                \begin{{cases}}
                {eq1}={fmt(b1)}\\
                {eq2}={fmt(b2)}
                \end{{cases}}
                """
            )

            st.markdown('<div class="section-title">행과 열이 어떻게 곱해질까요?</div>', unsafe_allow_html=True)
            choice = st.radio(
                "확인할 행",
                ["첫 번째 행", "두 번째 행"],
                horizontal=True,
                label_visibility="collapsed",
                key="row_choice",
            )

            if choice == "첫 번째 행":
                p, q, const = a11, a12, b1
                row_no = 1
            else:
                p, q, const = a21, a22, b2
                row_no = 2

            expr = linear_expr(p, q)

            c1, c2, c3 = st.columns(3, vertical_alignment="center")
            with c1:
                st.latex(rf"\begin{{pmatrix}}{fmt(p)} & {fmt(q)}\end{{pmatrix}}")
                st.markdown(f'<div class="step-caption">{row_no}번째 행 선택</div>', unsafe_allow_html=True)
            with c2:
                st.latex(rf"{fmt(p)}\times x\; +\; {fmt(q)}\times y")
                st.markdown('<div class="step-caption">같은 위치끼리 곱하기</div>', unsafe_allow_html=True)
            with c3:
                st.latex(rf"{expr}={fmt(const)}")
                st.markdown('<div class="step-caption">하나의 방정식 완성</div>', unsafe_allow_html=True)

            st.markdown(
                '<div class="learning-note"><b>핵심:</b> 계수행렬의 한 행과 미지수 열벡터를 곱하면 연립일차방정식의 한 식이 만들어집니다.</div>',
                unsafe_allow_html=True,
            )

        except ValueError:
            st.warning("여섯 개의 빈칸에 숫자를 모두 입력해주세요.")


# ============================================================
# 2. 연립일차방정식 → 행렬
# ============================================================
else:
    st.markdown('<div class="section-title">연립일차방정식의 빈칸을 채워보세요</div>', unsafe_allow_html=True)

    side_l, eq_area, side_r = st.columns([1.8, 6.4, 1.8])

    with eq_area:
        st.markdown('<div class="matrix-label">첫 번째 식</div>', unsafe_allow_html=True)
        row1 = st.columns([1.25, .34, .36, 1.25, .34, .42, 1.55], gap="small", vertical_alignment="center")
        with row1[0]:
            st.text_input("e1_x", value="", key="e1_x", label_visibility="collapsed")
        row1[1].markdown('<div class="symbol-box">x</div>', unsafe_allow_html=True)
        row1[2].markdown('<div class="symbol-box">+</div>', unsafe_allow_html=True)
        with row1[3]:
            st.text_input("e1_y", value="", key="e1_y", label_visibility="collapsed")
        row1[4].markdown('<div class="symbol-box">y</div>', unsafe_allow_html=True)
        row1[5].markdown('<div class="symbol-box">=</div>', unsafe_allow_html=True)
        with row1[6]:
            st.text_input("e1_c", value="", key="e1_c", label_visibility="collapsed")

        st.write("")
        st.markdown('<div class="matrix-label">두 번째 식</div>', unsafe_allow_html=True)
        row2 = st.columns([1.25, .34, .36, 1.25, .34, .42, 1.55], gap="small", vertical_alignment="center")
        with row2[0]:
            st.text_input("e2_x", value="", key="e2_x", label_visibility="collapsed")
        row2[1].markdown('<div class="symbol-box">x</div>', unsafe_allow_html=True)
        row2[2].markdown('<div class="symbol-box">+</div>', unsafe_allow_html=True)
        with row2[3]:
            st.text_input("e2_y", value="", key="e2_y", label_visibility="collapsed")
        row2[4].markdown('<div class="symbol-box">y</div>', unsafe_allow_html=True)
        row2[5].markdown('<div class="symbol-box">=</div>', unsafe_allow_html=True)
        with row2[6]:
            st.text_input("e2_c", value="", key="e2_c", label_visibility="collapsed")

        st.write("")
        if st.button("행렬로 변환하기", type="primary", use_container_width=True, key="btn_eq_to_matrix"):
            st.session_state.show_eq_result = True

    if st.session_state.get("show_eq_result", False):
        try:
            e1_x, e1_y, e1_c, e2_x, e2_y, e2_c = read_equation_inputs()

            st.divider()
            st.markdown('<div class="section-title">행렬 형태</div>', unsafe_allow_html=True)

            st.latex(
                rf"""
                \begin{{pmatrix}}
                {fmt(e1_x)} & {fmt(e1_y)}\\
                {fmt(e2_x)} & {fmt(e2_y)}
                \end{{pmatrix}}
                \begin{{pmatrix}}x\\y\end{{pmatrix}}
                =
                \begin{{pmatrix}}{fmt(e1_c)}\\{fmt(e2_c)}\end{{pmatrix}}
                """
            )

            st.markdown(
                '<div class="learning-note"><b>핵심:</b> 첫 번째 식의 x, y 계수가 행렬의 첫 번째 행이 되고, 두 번째 식의 x, y 계수가 두 번째 행이 됩니다. 우변의 상수항은 B 벡터가 됩니다.</div>',
                unsafe_allow_html=True,
            )

        except ValueError:
            st.warning("두 식의 여섯 개 빈칸에 숫자를 모두 입력해주세요.")

st.divider()
st.markdown(
    '<div style="text-align:center;color:#94a3b8;font-size:.88rem;">행렬과 연립일차방정식은 같은 정보를 서로 다른 방식으로 표현합니다.</div>',
    unsafe_allow_html=True,
)
