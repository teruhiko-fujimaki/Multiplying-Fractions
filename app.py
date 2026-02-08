import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import math

def draw_fraction_visualizer(num1, den1, num2, den2, mode='both'):
    """
    Matplotlib figure drawing logic for fraction multiplication visualization.
    mode: 'vertical', 'horizontal', 'both'
    """
    fig, ax = plt.subplots(figsize=(6, 6))
    
    ax.set_aspect('equal')
    
    # Draw the main unit square outline
    unit_square = patches.Rectangle((0, 0), 1, 1, linewidth=2, edgecolor='black', facecolor='none', zorder=10)
    ax.add_patch(unit_square)
    
    # --- Visualization Logic ---
    blue_width = num1 / den1
    red_height = num2 / den2

    # 1. Vertical (Fraction 1)
    if mode in ['vertical', 'both']:
        # Draw vertical grid lines
        for i in range(1, den1):
            x = i / den1
            ax.plot([x, x], [0, 1], color='blue', linestyle='--', linewidth=0.5, alpha=0.5)
            
        # Fill blue area
        blue_rect = patches.Rectangle((0, 0), blue_width, 1, linewidth=0, facecolor='cyan', alpha=0.4, label=f'Fraction 1')
        ax.add_patch(blue_rect)

    # 2. Horizontal (Fraction 2)
    if mode in ['horizontal', 'both']:
        # Draw horizontal grid lines
        for i in range(1, den2):
            y = i / den2
            ax.plot([0, 1], [y, y], color='red', linestyle='--', linewidth=0.5, alpha=0.5)
            
        # Fill red area
        red_rect = patches.Rectangle((0, 0), 1, red_height, linewidth=0, facecolor='magenta', alpha=0.4, label=f'Fraction 2')
        ax.add_patch(red_rect)

    # 3. Overlap
    if mode == 'both':
        overlap_rect = patches.Rectangle((0, 0), blue_width, red_height, linewidth=2, edgecolor='purple', facecolor='none', linestyle='-', zorder=5)
        ax.add_patch(overlap_rect)
    
    ax.set_xlim(-0.05, 1.05)
    ax.set_ylim(-0.05, 1.05)
    ax.axis('off')
    
    return fig

def main():
    st.set_page_config(page_title="分数の掛け算ビジュアライザー", layout="wide")
    
    st.title("🔢 分数の掛け算ビジュアライザー")
    st.markdown("縦の分割と横の分割を重ね合わせることで、計算の仕組みを理解しましょう。")

    # --- Sidebar ---
    st.sidebar.header("設定")
    
    st.sidebar.subheader("分数 1 (縦分割・青)")
    # Educational flow: First decide total divisions (denominator), then how many to take (numerator).
    den1 = st.sidebar.slider("分母 1 (いくつに分ける？)", 1, 10, 3, key='d1')
    num1 = st.sidebar.slider("分子 1 (いくつとる？)", 1, den1, 1, key='n1') # max_value restricted to den1
    
    st.sidebar.subheader("分数 2 (横分割・赤)")
    den2 = st.sidebar.slider("分母 2 (いくつに分ける？)", 1, 10, 4, key='d2')
    num2 = st.sidebar.slider("分子 2 (いくつとる？)", 1, den2, 2, key='n2') # max_value restricted to den2

    # --- Main Calculation ---
    product_num = num1 * num2
    product_den = den1 * den2
    
    # GCD for simplification
    common_divisor = math.gcd(product_num, product_den)
    simp_num = product_num // common_divisor
    simp_den = product_den // common_divisor

    # --- Calculations Logic Display ---
    st.subheader("数式と図解")
    
    st.latex(r"\frac{%d}{%d} \times \frac{%d}{%d} = \frac{%d}{%d}" % (
        num1, den1, num2, den2, product_num, product_den
    ))

    # --- Visualizations (3 Columns) ---
    v_col1, v_col2, v_col3 = st.columns(3)
    
    with v_col1:
        st.markdown(f"**① 縦に分ける** ($\\frac{{{num1}}}{{{den1}}}$)")
        fig1 = draw_fraction_visualizer(num1, den1, num2, den2, mode='vertical')
        st.pyplot(fig1)
        st.caption(f"全体を縦に {den1} 等分し、{num1} つ塗る")

    with v_col2:
        st.markdown(f"**② 横に分ける** ($\\frac{{{num2}}}{{{den2}}}$)")
        fig2 = draw_fraction_visualizer(num1, den1, num2, den2, mode='horizontal')
        st.pyplot(fig2)
        st.caption(f"全体を横に {den2} 等分し、{num2} つ塗る")

    with v_col3:
        st.markdown(f"**③ 重ねる (掛け算)**")
        fig3 = draw_fraction_visualizer(num1, den1, num2, den2, mode='both')
        st.pyplot(fig3)
        st.caption(f"①と②を重ねると、全体は {product_den} 等分され、重なりは {product_num} 個")

    # Layout for explanation
    st.markdown("---")
    st.info(f"""
    **まとめ**
    
    1. **分母**は「いくつに分けたか」→ 縦に{den1} × 横に{den2} = **{product_den}** 等分
    2. **分子**は「いくつ選んだか」→ 縦に{num1} × 横に{num2} = **{product_num}** 個分
    
    だから、掛け算の答えは **$\\frac{{{product_num}}}{{{product_den}}}$** になります。
    """)
    
    # Optional: Simplification
    if common_divisor > 1:
        with st.expander("約分を見る"):
             st.latex(r"\frac{%d}{%d} = \frac{%d}{%d}" % (product_num, product_den, simp_num, simp_den))


if __name__ == "__main__":
    main()
