"""
Minnesota Class D Driver's Test Practice Game
=============================================
File-based state persistence for Streamlit.
"""

import json
import os
import random
import streamlit as st

QUESTIONS = [
    {"id": 1, "question": "Under Minnesota's 'Vanessa's Law,' what penalty applies to a driver under 21 caught driving with any alcohol in their system?", "options": ["A) A 30-day license suspension", "B) A 90-day license suspension and a $680 reinstatement fee", "C) A $100 fine only", "D) Mandatory driving school with no license penalty"], "correct_answer": "B", "category": "Traffic Laws", "image": None, "explanation": "MN Rule of Thumb: Vanessa's Law means a 90-day license revocation AND a $680 reinstatement fee for any detectable alcohol by a driver under 21."},
    {"id": 2, "question": "What does Minnesota's 'Move Over Law' require when approaching a stopped emergency vehicle with flashing lights on the shoulder?", "options": ["A) Slow down to 20 mph below the speed limit", "B) Move over to the adjacent lane if safe, or slow down to a safe speed", "C) Stop completely until the emergency vehicle leaves", "D) Honk your horn to alert the driver"], "correct_answer": "B", "category": "Traffic Laws", "image": None, "explanation": "MN Rule of Thumb: Move over one lane for flashing lights. If you can't move over, slow down to a safe speed."},
    {"id": 3, "question": "A driver under 18 in Minnesota is using a cell phone while driving. Which of the following is TRUE?", "options": ["A) It's legal as long as they use a hands-free device", "B) It's completely legal if they're talking to a parent", "C) It is illegal — drivers under 18 cannot use a cell phone at all while driving, not even hands-free", "D) It's only illegal between 11 PM and 5 AM"], "correct_answer": "C", "category": "Traffic Laws", "image": None, "explanation": "MN Rule of Thumb: Drivers under 18 cannot use a cell phone at all — no calls, no texts, no navigation, not even hands-free."},
    {"id": 4, "question": "You approach a school bus with its red lights flashing and stop arm extended on a two-lane road. What must you do?", "options": ["A) Slow down to 10 mph and proceed with caution", "B) Stop at least 20 feet away and remain stopped until the lights stop flashing", "C) Honk and proceed if no children are crossing", "D) Stop only if children are visible"], "correct_answer": "B", "category": "Traffic Laws", "image": None, "explanation": "MN Rule of Thumb: Stop at least 20 feet from a bus with flashing red lights. Stay stopped until the lights turn off and the stop arm retracts."},
    {"id": 5, "question": "When must you turn on your headlights in Minnesota?", "options": ["A) Only between sunset and sunrise", "B) Any time visibility is less than 500 feet and when using your windshield wipers", "C) Only when driving on freeways at night", "D) Between 6 PM and 6 AM regardless of conditions"], "correct_answer": "B", "category": "Traffic Laws", "image": None, "explanation": "MN Rule of Thumb: Headlights on when visibility is under 500 feet and when wipers are on."},
    {"id": 6, "question": "What is the legal blood alcohol concentration (BAC) limit for drivers 21 and older in Minnesota?", "options": ["A) 0.10%", "B) 0.05%", "C) 0.08%", "D) 0.12%"], "correct_answer": "C", "category": "Traffic Laws", "image": None, "explanation": "MN Rule of Thumb: 0.08% for 21+. Under 21 = 'Not a Drop' — zero tolerance."},
    {"id": 7, "question": "How many questions are on the Minnesota Class D written knowledge test, and what score is needed to pass?", "options": ["A) 30 questions, 75% pass rate (23 correct)", "B) 40 questions, 80% pass rate (32 correct)", "C) 50 questions, 80% pass rate (40 correct)", "D) 40 questions, 70% pass rate (28 correct)"], "correct_answer": "B", "category": "Traffic Laws", "image": None, "explanation": "MN Rule of Thumb: 40 questions, 80% to pass (32 correct). First 2 attempts included in $29.50 permit fee; retakes cost $10."},
    {"id": 8, "question": "What does this road sign mean?", "options": ["A) Stop ahead", "B) Yield right-of-way", "C) Do not enter", "D) School zone ahead"], "correct_answer": "B", "category": "Road Signs", "image": "assets/yield_sign.png", "explanation": "MN Rule of Thumb: Downward-pointing red triangle = YIELD. Slow down and yield to cross traffic."},
    {"id": 9, "question": "What does a pentagon-shaped sign indicate?", "options": ["A) A railroad crossing ahead", "B) A school zone or school crossing ahead", "C) A hospital nearby", "D) A yield area"], "correct_answer": "B", "category": "Road Signs", "image": "assets/school_zone_sign.png", "explanation": "MN Rule of Thumb: Pentagon = school zone ahead. Slow down and watch for children."},
    {"id": 10, "question": "When parking on a hill with your car facing downhill and there is a curb, which way should you turn your front wheels?", "options": ["A) Away from the curb", "B) Toward the curb", "C) Straight ahead", "D) It doesn't matter on a downhill slope"], "correct_answer": "B", "category": "Traffic Laws", "image": None, "explanation": "MN Rule of Thumb: Downhill = wheels TOWARD the curb. Uphill = wheels away. 'Down to the curb.'"},
    {"id": 11, "question": "What is the maximum speed limit on a Minnesota interstate freeway unless otherwise posted?", "options": ["A) 55 mph", "B) 60 mph", "C) 65 mph", "D) 70 mph"], "correct_answer": "D", "category": "Traffic Laws", "image": None, "explanation": "MN Rule of Thumb: 70 mph on interstates unless posted lower."},
    {"id": 12, "question": "How far ahead should you signal before making a turn in Minnesota?", "options": ["A) At least 50 feet", "B) At least 100 feet", "C) At least 200 feet", "D) At least 500 feet"], "correct_answer": "B", "category": "Traffic Laws", "image": None, "explanation": "MN Rule of Thumb: Signal at least 100 feet before turning."},
    {"id": 13, "question": "A solid white line between lanes of traffic means:", "options": ["A) You are free to change lanes at any time", "B) You should not change lanes — it indicates lane changes are discouraged", "C) You must stop", "D) Passing is always permitted"], "correct_answer": "B", "category": "Road Signs", "image": "assets/solid_white_line.png", "explanation": "MN Rule of Thumb: Solid white line = lane changes discouraged. Double solid white = prohibited."},
    {"id": 14, "question": "In Minnesota, what is the 'Not a Drop' law?", "options": ["A) You cannot spill any beverage in your vehicle", "B) Drivers under 21 cannot have ANY detectable amount of alcohol in their system", "C) You cannot drink any liquid while driving", "D) Passengers cannot drink alcohol in the vehicle"], "correct_answer": "B", "category": "Traffic Laws", "image": None, "explanation": "MN Rule of Thumb: 'Not a Drop' = zero tolerance for drivers under 21."},
    {"id": 15, "question": "You come to an intersection with a four-way stop. Who has the right-of-way?", "options": ["A) The largest vehicle at the intersection", "B) The vehicle on the left goes first", "C) The vehicle that arrived first, or the vehicle to the right if they arrived at the same time", "D) The vehicle going straight has priority over turning vehicles"], "correct_answer": "C", "category": "Traffic Laws", "image": None, "explanation": "MN Rule of Thumb: First to arrive goes first. If same time, the vehicle on the RIGHT has right-of-way."},
]

STATE_FILE = os.path.join(os.path.dirname(__file__), ".quiz_state.json")


def load_state():
    """Load quiz state from JSON file, or return defaults."""
    default = {"idx": 0, "score": 0, "answers": {}, "wrong": [], "step": "answer", "order": None}
    if os.path.exists(STATE_FILE):
        try:
            with open(STATE_FILE) as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            pass
    return dict(default)


def save_state(state):
    """Save quiz state to JSON file."""
    with open(STATE_FILE, "w") as f:
        json.dump(state, f)


def reset_state():
    """Delete state file for a fresh start."""
    if os.path.exists(STATE_FILE):
        os.remove(STATE_FILE)


def main():
    st.set_page_config(page_title="MN Driver's Test", page_icon="🚗", layout="centered")

    # Load persistent state from disk
    state = load_state()

    # First-time setup
    if state["order"] is None:
        ids = [q["id"] for q in QUESTIONS]
        random.shuffle(ids)
        state["order"] = ids
        state["idx"] = 0
        state["score"] = 0
        state["answers"] = {}
        state["wrong"] = []
        state["step"] = "answer"
        save_state(state)

    # Build ordered question list
    ordered = [next(q for q in QUESTIONS if q["id"] == qid) for qid in state["order"]]

    total = len(ordered)
    idx = state["idx"]
    answers = state["answers"]
    score = state["score"]

    # --- Sidebar ---
    with st.sidebar:
        st.markdown("## 🚗 MN DVS Practice")
        n = len(answers)
        st.metric("Answered", f"{n} / {total}")
        if n > 0:
            st.metric("Correct", f"{score} / {n}")
            pct = (score / n) * 100
            st.metric("Score", f"{pct:.0f}%")
            proj = (score / n) * 40
            st.caption(f"Projected: {proj:.0f}/40 ({'PASS' if proj >= 32 else 'NEEDS WORK'})")
            if pct >= 80:
                st.success("✅ On Track")
            elif pct >= 60:
                st.warning("⚠️ Improving")
            else:
                st.error("❌ Needs Work")
        with st.expander("📋 Fee Structure"):
            st.markdown("Permit $29.50 | Retake $10 | Pass: 32/40")
        if st.button("🔄 New Session", use_container_width=True):
            reset_state()
            st.rerun()

    # --- Main ---
    st.title("🎯 MN Class D Driver's Test")

    if idx >= total:
        render_scorecard(total, state)
        return

    q = ordered[idx]
    qnum = idx + 1

    st.markdown(f"### Question {qnum} of {total}")
    st.progress(qnum / total)
    col = "#E67E22" if q["category"] == "Road Signs" else "#1E88E5"
    st.markdown(f"<span style='background:{col};color:white;padding:2px 12px;border-radius:12px'>{q['category']}</span>", unsafe_allow_html=True)

    if q.get("image"):
        img_path = os.path.join(os.path.dirname(__file__), q["image"])
        if os.path.exists(img_path):
            st.image(img_path, width=180, use_container_width=False)
        else:
            st.info(f"🪧 **{os.path.splitext(os.path.basename(q['image']))[0].replace('_',' ').title()}**")

    st.markdown(f"**{q['question']}**")

    # === TWO MODES ===
    if state["step"] == "review" and str(q["id"]) in answers:
        user = answers[str(q["id"])]
        correct = user == q["correct_answer"]
        idx_found = next((i for i, o in enumerate(q["options"]) if o.startswith(user)), 0)
        st.radio("Your answer:", q["options"], index=idx_found, disabled=True)
        if correct:
            st.success("✅ **Correct!**")
        else:
            st.error(f"❌ **Incorrect.** Correct answer: **{q['correct_answer']}**.")
        st.info(f"💡 {q['explanation']}")
        if st.button("➡️ Next Question" if qnum < total else "📊 See Results", use_container_width=True):
            state["idx"] += 1
            state["step"] = "answer"
            save_state(state)
            st.rerun()
    else:
        sel = st.radio("Choose your answer:", q["options"])
        if st.button("📝 Submit Answer", type="primary", use_container_width=True):
            if sel:
                letter = sel[0].upper()
                state["answers"][str(q["id"])] = letter
                if letter == q["correct_answer"]:
                    state["score"] += 1
                else:
                    state["wrong"].append(q["id"])
                state["step"] = "review"
                save_state(state)
                st.rerun()


def render_scorecard(total, state):
    score = state["score"]
    pct = (score / total) * 100
    passed = pct >= 80

    st.markdown("---")
    st.markdown("## 📊 Practice Complete!")
    c1, c2, c3 = st.columns(3)
    c1.metric("✅ Correct", score)
    c2.metric("❌ Wrong", total - score)
    c3.metric("📈 Score", f"{pct:.0f}%")

    if passed:
        st.balloons()
        st.success(f"### ✅ Ready for the DVS Station! | Projected: **{(score/total)*40:.0f}/40**")
    else:
        st.error(f"### ❌ More Practice Needed | Projected: **{(score/total)*40:.0f}/40** (need 32/40)")
        if state["wrong"]:
            cats = {}
            for qid in state["wrong"]:
                q = next(q for q in QUESTIONS if q["id"] == qid)
                cats.setdefault(q["category"], []).append(q)
            for cat, qs in cats.items():
                icon = "🚦" if cat == "Traffic Laws" else "🪧"
                with st.expander(f"{icon} {cat} ({len(qs)})"):
                    for q in qs:
                        st.markdown(f"- **Q{q['id']}:** {q['question']} → **{q['correct_answer']}**")
                        st.caption(q["explanation"])

    if st.button("🔄 Try Again", type="primary", use_container_width=True):
        reset_state()
        st.rerun()


if __name__ == "__main__":
    main()
