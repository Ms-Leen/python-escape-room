
import streamlit as st

# PAGE SETTINGS
st.set_page_config(
    page_title="Python Escape Room",
    page_icon="🔐",
    layout="wide"
)

# GAME DESIGN
st.markdown("""


<style>
.stApp {
    background: #101827;
    color: #F1F5F9;
}

/* HEADINGS AND TEXT */
h1, h2, h3, p, label {
    color: #F1F5F9 !important;
}

/* BUTTONS */
.stButton > button {
    background-color: #2563EB !important;
    color: #FFFFFF !important;
    border: 1px solid #60A5FA !important;
    border-radius: 10px;
    font-weight: bold;
    min-height: 46px;
    opacity: 1 !important;
}

.stButton > button p,
.stButton > button span {
    color: #FFFFFF !important;
    opacity: 1 !important;
}

.stButton > button:hover {
    background-color: #0891B2 !important;
    border-color: #67E8F9 !important;
}

/* ALL MESSAGE BOXES */
div[data-testid="stAlert"] {
    background: #172B40 !important;
    border: 1px solid #22D3EE !important;
    border-radius: 12px !important;
}

/* REMOVE PALE INNER BACKGROUNDS */
div[data-testid="stAlert"] > div {
    background: #172B40 !important;
    border-radius: 12px !important;
}

/* MESSAGE TEXT */
div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span,
div[data-testid="stAlert"] label {
    color: #FFFFFF !important;
    opacity: 1 !important;
}

/* SUCCESS MESSAGE */
div[data-testid="stAlert"]:has(svg[data-testid="stSuccessIcon"]) {
    background: #15372F !important;
    border: 1px solid #34D399 !important;
}

/* HINT AND SUCCESS MESSAGE BOXES */
div[data-testid="stAlert"] {
    background-color: #172B40 !important;
    border: 1px solid #22D3EE !important;
    border-radius: 12px !important;
}

div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span,
div[data-testid="stAlert"] div {
    color: #F1F5F9 !important;
    opacity: 1 !important;
}

/* RADIO ANSWERS */
.stRadio label {
    color: #FFFFFF !important;
}
</style>
""", unsafe_allow_html=True)

# GAME QUESTIONS
questions = [
    {
        "room": "VARIABLE VAULT",
        "name": "The Missing Value",
        "code": "score = 10\nscore = score + 5\nprint(score)",
        "question": "What will Python print?",
        "options": ["10", "15", "105", "Error"],
        "answer": "15",
        "hint": "Follow the second assignment carefully.",
        "explanation": "The original value is 10. Adding 5 updates score to 15.",
        "points": 100
    },
    {
        "room": "VARIABLE VAULT",
        "name": "The Valid Identity",
        "code": "",
        "question": "Which is a valid Python variable name?",
        "options": [
            "2student",
            "student_name",
            "student-name",
            "class"
        ],
        "answer": "student_name",
        "hint": "Consider Python naming rules and reserved keywords.",
        "explanation": "A variable name can contain underscores and cannot begin with a number or use a reserved keyword.",
        "points": 100
    },
    {
        "room": "VARIABLE VAULT",
        "name": "The Value Swap",
        "code": "a = 5\nb = 9\na = b\nprint(a)",
        "question": "What is the final value of a?",
        "options": ["5", "9", "14", "Error"],
        "answer": "9",
        "hint": "An assignment copies the value on the right into the variable on the left.",
        "explanation": "a receives the current value of b, which is 9.",
        "points": 100
    },
    {
        "room": "OPERATOR LAB",
        "name": "The Division Lock",
        "code": "x = 17\ny = 5\nprint(x // y)",
        "question": "What is the output?",
        "options": ["3", "3.4", "2", "4"],
        "answer": "3",
        "hint": "Think about division that keeps only the whole-number result.",
        "explanation": "Floor division returns the whole-number quotient: 17 // 5 = 3.",
        "points": 100
    },
    {
        "room": "OPERATOR LAB",
        "name": "The Remainder Key",
        "code": "print(17 % 5)",
        "question": "What does the modulus operator return here?",
        "options": ["2", "3", "3.4", "5"],
        "answer": "2",
        "hint": "Find what remains after dividing 17 into groups of 5.",
        "explanation": "17 divided by 5 leaves a remainder of 2.",
        "points": 100
    },
    {
        "room": "OPERATOR LAB",
        "name": "The Power Generator",
        "code": "a = 2\nb = 3\nprint(a ** b)",
        "question": "What is the result?",
        "options": ["6", "8", "9", "5"],
        "answer": "8",
        "hint": "The double asterisk represents exponentiation.",
        "explanation": "2 ** 3 means 2 × 2 × 2 = 8.",
        "points": 100
    },
    {
        "room": "OBJECT FACTORY",
        "name": "The String Scanner",
        "code": 'name = "Python"\nprint(type(name))',
        "question": "What is the data type of this object?",
        "options": ["int", "float", "str", "bool"],
        "answer": "str",
        "hint": "Look at the quotation marks around the value.",
        "explanation": "The value is a string object. Its type is str.",
        "points": 100
    },
    {
        "room": "OBJECT FACTORY",
        "name": "The Method Machine",
        "code": 'name = "python"\nprint(name.upper())',
        "question": "What will be displayed?",
        "options": ["python", "Python", "PYTHON", "Error"],
        "answer": "PYTHON",
        "hint": "Think about what upper() does to letters.",
        "explanation": "The upper() method returns a string with all letters converted to uppercase.",
        "points": 100
    },
    {
        "room": "OBJECT FACTORY",
        "name": "The List Factory",
        "code": 'tools = ["keyboard", "mouse"]\ntools.append("monitor")\nprint(len(tools))',
        "question": "How many items are in the list?",
        "options": ["2", "3", "4", "1"],
        "answer": "3",
        "hint": "append() adds one item. Count the items after the operation.",
        "explanation": "The list now contains keyboard, mouse and monitor: three items.",
        "points": 100
    },
    {
        "room": "MASTER CODE",
        "name": "The Final Escape",
        "code": 'numbers = [3, 6, 9]\nnumbers.append(12)\nresult = numbers[1] + numbers[3]\nprint(result * 2)',
        "question": "What is the final output?",
        "options": ["24", "30", "36", "42"],
        "answer": "36",
        "hint": "Remember that list indexing starts at zero. Trace each line before calculating.",
        "explanation": "numbers[1] = 6 and numbers[3] = 12. Their sum is 18, multiplied by 2 gives 36.",
        "points": 200
    }
]

# INITIALIZE SESSION
defaults = {
    "started": False,
    "player": "",
    "current": 0,
    "score": 0,
    "hint_used": False,
    "hint_shown": False,
    "status": "playing",
    "finished": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# HEADER
st.title("🔐 PYTHON ESCAPE ROOM")
st.subheader("THE LOST CODE")
st.write("Your mission: Solve Python puzzles and escape the digital laboratory.")

st.markdown("---")

# REGISTRATION
if not st.session_state.started:

    st.header("🕵️ AGENT REGISTRATION")
    st.write("Enter your name to begin your individual mission.")

    name = st.text_input("Agent name", placeholder="Enter your name...")

    if st.button("🚀 START MISSION", use_container_width=True):

        if name.strip():
            st.session_state.player = name.strip()
            st.session_state.started = True
            st.rerun()
        else:
            st.warning("Please enter your name.")

# GAME SCREEN
elif not st.session_state.finished:

    i = st.session_state.current
    q = questions[i]

    st.markdown(
        f"### Welcome, Agent {st.session_state.player}!"
    )

    st.progress((i + 1) / len(questions))

    col1, col2, col3 = st.columns(3)

    col1.metric("MISSION", f"{i + 1}/10")
    col2.metric("YOUR SCORE", st.session_state.score)
    col3.metric("AVAILABLE POINTS", q["points"])

    st.markdown("---")

    st.markdown(
        f'<div class="room-card">'
        f'<h2>🔒 {q["room"]}</h2>'
        f'<h3>{q["name"]}</h3>'
        f'</div>',
        unsafe_allow_html=True
    )

    st.subheader("Your challenge:")
    st.write(q["question"])

    if q["code"]:
        st.code(q["code"], language="python")

    st.write("### Select your answer:")

    answer = st.radio(
        "Choose one answer:",
        q["options"],
        index=None,
        key=f"answer_{i}"
    )

    col_a, col_b = st.columns(2)

    with col_a:
        if st.button("🔓 CHECK ANSWER", use_container_width=True):

            if answer is None:
                st.warning("Choose an answer first.")

            elif answer == q["answer"]:

                earned = q["points"]

                if st.session_state.hint_used:
                    earned = max(0, earned - 50)

                st.session_state.score += earned
                st.session_state.room_scores[q["room"]] += earned
                st.session_state.status = "correct"
                st.rerun()

            else:
                st.session_state.status = "wrong"
                st.rerun()

    with col_b:
        if st.button("💡 SHOW HINT", use_container_width=True):
            st.session_state.hint_used = True
            st.session_state.hint_shown = True
            st.rerun()

    if st.session_state.hint_shown:
        st.info("💡 Hint: " + q["hint"])

    if st.session_state.status == "wrong":
        st.error("❌ Incorrect! Review the code and try again.")

    if st.session_state.status == "correct":

        st.success("🎉 ACCESS GRANTED!")

        st.markdown("### Explanation")
        st.write(q["explanation"])

        earned = q["points"]
        if st.session_state.hint_used:
            earned = max(0, earned - 50)

        st.info(f"You earned {earned} points!")

        if st.button("➡️ UNLOCK NEXT CHALLENGE", use_container_width=True):

            st.session_state.current += 1
            st.session_state.hint_used = False
            st.session_state.hint_shown = False
            st.session_state.status = "playing"

            if st.session_state.current >= len(questions):
                st.session_state.finished = True

            st.rerun()

# FINAL RESULTS
else:

    st.balloons()

    st.title("🏆 MISSION COMPLETE!")
    st.subheader(f"Congratulations, Agent {st.session_state.player}!")

    st.metric(
        "FINAL SCORE",
        f'{st.session_state.score} / 1100'
    )
        st.subheader("🏆 ROOM SCOREBOARD")

        room_cols = st.columns(4)

        room_names = [
            "VARIABLE VAULT",
            "OPERATOR LAB",
            "OBJECT FACTORY",
            "MASTER CODE"
        ]

        for col, room in zip(room_cols, room_names):
            col.metric(
                room,
                st.session_state.room_scores[room]
            )
    room_total = sum(st.session_state.room_scores.values())
    st.write("Room scores total:", room_total)

    percentage = st.session_state.score / 1100 * 100

    st.progress(percentage / 100)

    if percentage >= 90:
        st.success("MASTER CODER! Outstanding work!")
    elif percentage >= 70:
        st.success("EXCELLENT! You escaped the laboratory!")
    elif percentage >= 50:
        st.info("GOOD WORK! Keep practising Python!")
    else:
        st.warning("MISSION COMPLETE! More practice will make you stronger.")

    st.write("You completed all 10 Python challenges.")

    if st.button("🔄 PLAY AGAIN"):

        for key in list(st.session_state.keys()):
            del st.session_state[key]

        st.rerun()
