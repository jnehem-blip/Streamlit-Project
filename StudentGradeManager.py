import streamlit as st

# -----------------------------
# Custom CSS Styling
# -----------------------------
st.markdown("""
<style>
.stApp {
    background-color: #F0F8FF;
}

h1 {
    color: #4B0082;
    text-align: center;
}

h3 {
    color: #008080;
    text-align: center;
}

.stButton > button {
    background-color: #FF6B6B;
    color: white;
    border-radius: 10px;
    height: 3em;
    width: 100%;
    font-size: 18px;
    font-weight: bold;
    border: none;
}

.stButton > button:hover {
    background-color: #FF4757;
    color: white;
}

div[data-testid="stTable"] {
    background-color: white;
    border-radius: 10px;
    padding: 10px;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# Title
# -----------------------------
st.title("🎓 Student Grade Manager")

st.markdown(
    "<h3>📚 Convert Student Marks into Grades</h3>",
    unsafe_allow_html=True
)

st.write("Enter a mark between **0 and 100** and find the corresponding grade.")

# -----------------------------
# Grade Table
# -----------------------------
st.markdown("### 🎯 Grading Scale")

st.table({
    "Mark Range": [
        "90 - 100 🟢",
        "80 - 89 🔵",
        "70 - 79 🟡",
        "60 - 69 🟠",
        "Below 60 🔴"
    ],
    "Grade": [
        "A",
        "B",
        "C",
        "D",
        "F"
    ]
})

# -----------------------------
# Input
# -----------------------------
mark = st.text_input("📝 Enter Mark (0 - 100)")

# -----------------------------
# Button Action
# -----------------------------
if st.button("Get Grade"):

    if mark.strip() == "":
        st.warning("⚠️ Please enter a mark.")

    else:
        try:
            mark = int(mark)

            if mark < 0 or mark > 100:
                st.error("❌ Mark must be between 0 and 100.")

            else:

                st.write(f"### 📊 Student Mark: {mark}")

                if mark >= 90:
                    st.balloons()
                    st.success("🏆 Excellent! You scored an A.")

                elif mark >= 80:
                    st.success("🎉 Great Job! You scored a B.")

                elif mark >= 70:
                    st.info("👍 Not Bad! You scored a C.")

                elif mark >= 60:
                    st.warning("🙂 You scored a D. Keep practicing!")

                else:
                    st.error("📚 You scored an F. Don't give up, try again!")

        except ValueError:
            st.error("❌ Please enter a valid number.")