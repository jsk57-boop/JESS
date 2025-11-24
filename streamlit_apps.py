import streamlit as st

theme = st.radio(
    "Select Design Theme",
    ["Modern", "Creative", "Classic"],
    horizontal=True
)


def inject_css(css):
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


if theme == "Modern":
    inject_css("""
        body { background-color: #ffffff; font-family: 'Helvetica', sans-serif; }
        .main { color: #222222; }
        h1, h2, h3 { color: #111111; }
        .box { padding: 1.2rem; border-radius: 8px; background-color: #f3f3f3; }
    """)

    st.title("Modern Theme")
    col1, col2, col3 = st.columns([1, 1, 1])

    with col1:
        st.markdown("<div class='box'>Geometric Block 1</div>", unsafe_allow_html=True)

    with col2:
        st.markdown("<div class='box'>Geometric Block 2</div>", unsafe_allow_html=True)

    with col3:
        st.markdown("<div class='box'>Geometric Block 3</div>", unsafe_allow_html=True)

    with st.expander("More Content"):
        st.write("Single monochromatic scheme, minimalist layout, ample whitespace.")

elif theme == "Creative":
    inject_css("""
        body { background-color: #ffe9f3; font-family: 'Inter', sans-serif; }
        .main { color: #3a0ca3; }
        h1 { color: #ff006e; }
    """)

    st.title("✨ Creative Theme 🎨")
    st.write("Bold contrast, icons, expressive layout!")

    tab1, tab2 = st.tabs(["🔥 Hot", "💡 Ideas"])

    with tab1:
        st.subheader("🔥 Highlight Zone")
        st.write("Two contrasting colors and expressive emojis.")

    with tab2:
        st.subheader("💡 Creative Concepts")
        st.write("Playful and non-standard layout using tabs.")

else:
    inject_css("""
        body { background-color: #f9f6ef; color: black; }
        .main { font-family: 'Georgia', serif; }
        h1, h2, h3 { color: black; }
    """)

    st.title("Classic Theme")
    st.write("Black and white/off-white only. Serif font. Sequential flow.")

    st.write("---")
    st.subheader("Section One")
    st.write("This is a traditional single-column reading layout.")

    st.write("---")
    st.subheader("Section Two")
    st.write("Classic typography and minimal styling.")

    st.write("---")