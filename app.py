import streamlit as st
import pandas as pd
import random
import time
from datetime import datetime, timedelta

st.set_page_config(page_title="🎡 Wheel of Chaos", layout="wide", initial_sidebar_state="expanded")

# --- Load data or initialize session state ---
if "participants" not in st.session_state:
    st.session_state.participants = []
if "tasks" not in st.session_state:
    st.session_state.tasks = []
if "history" not in st.session_state:
    st.session_state.history = []
if "spinning" not in st.session_state:
    st.session_state.spinning = False
if "show_result" not in st.session_state:
    st.session_state.show_result = False
if "show_pass_dialog" not in st.session_state:
    st.session_state.show_pass_dialog = False
if "show_scores" not in st.session_state:
    st.session_state.show_scores = False
if "game_ended" not in st.session_state:
    st.session_state.game_ended = False
if "game_start_time" not in st.session_state:
    st.session_state.game_start_time = None
if "task_start_time" not in st.session_state:
    st.session_state.task_start_time = None
if "game_duration_minutes" not in st.session_state:
    st.session_state.game_duration_minutes = 30
if "game_started" not in st.session_state:
    st.session_state.game_started = False


def reset_all():
    st.session_state.history = []
    st.session_state.game_ended = False
    st.session_state.show_scores = False
    st.session_state.game_start_time = None
    st.session_state.task_start_time = None
    st.session_state.game_started = False
    st.success("✅ Everything reset! You can start over.")


def draw_next():
    remaining_people = [
        p for p in st.session_state.participants
        if p not in [h["person"] for h in st.session_state.history]
    ]
    remaining_tasks = [
        t for t in st.session_state.tasks
        if t not in [h["task"] for h in st.session_state.history]
    ]

    if not remaining_people:
        st.warning("🎉 All participants are done!")
        return False

    # If no tasks left but people remain, reuse all tasks
    if not remaining_tasks:
        remaining_tasks = st.session_state.tasks.copy()

    person = random.choice(remaining_people)
    task = random.choice(remaining_tasks)

    # Start task timer
    st.session_state.task_start_time = datetime.now()
    
    st.session_state.history.append({
        "person": person, 
        "task": task, 
        "passed": False,
        "custom_task": None,
        "completed": False,
        "score": 0,
        "time_taken": None,
        "task_start": st.session_state.task_start_time
    })
    return True


def mark_as_passed(custom_task):
    """Mark the last task as passed and record the custom task"""
    if st.session_state.history:
        # Calculate time taken
        if st.session_state.task_start_time:
            time_taken = (datetime.now() - st.session_state.task_start_time).total_seconds()
            st.session_state.history[-1]["time_taken"] = time_taken
        
        st.session_state.history[-1]["passed"] = True
        st.session_state.history[-1]["custom_task"] = custom_task
        st.session_state.history[-1]["completed"] = True
        st.session_state.history[-1]["score"] = 0
        st.session_state.task_start_time = None


# --- Custom CSS ---
st.markdown("""
<style>
    .main-title {
        text-align: center;
        font-size: 3.5em;
        font-weight: bold;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 10px;
    }
    .subtitle {
        text-align: center;
        font-size: 1.2em;
        color: #666;
        margin-bottom: 30px;
    }
    .result-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 40px;
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.3);
        margin: 30px 0;
        animation: slideIn 0.5s ease-out;
    }
    .person-display {
        font-size: 2.5em;
        font-weight: bold;
        color: white;
        text-align: center;
        margin-bottom: 20px;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    .task-display {
        font-size: 1.8em;
        color: #f0f0f0;
        text-align: center;
        padding: 20px;
        background: rgba(255,255,255,0.1);
        border-radius: 10px;
        backdrop-filter: blur(10px);
    }
    .spinning-wheel {
        text-align: center;
        font-size: 8em;
        animation: spin 1s linear infinite;
        margin: 40px 0;
    }
    @keyframes spin {
        from { transform: rotate(0deg); }
        to { transform: rotate(360deg); }
    }
    @keyframes slideIn {
        from {
            opacity: 0;
            transform: translateY(-30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    .stats-box {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        padding: 15px;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 10px 0;
    }
    .big-button {
        font-size: 1.5em !important;
        padding: 20px !important;
        border-radius: 15px !important;
        font-weight: bold !important;
    }
</style>
""", unsafe_allow_html=True)

# --- UI Layout ---
st.markdown('<div class="main-title">🎡 Wheel of Chaos</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Spin the wheel and discover your fate!</div>', unsafe_allow_html=True)

st.write("---")

### Sidebar for uploads and stats
with st.sidebar:
    st.header("📊 Game Controls")
    
    # Stats
    if st.session_state.participants and st.session_state.tasks:
        # Timer display
        if st.session_state.game_start_time and not st.session_state.game_ended:
            elapsed = datetime.now() - st.session_state.game_start_time
            elapsed_minutes = int(elapsed.total_seconds() / 60)
            elapsed_seconds = int(elapsed.total_seconds() % 60)
            total_minutes = st.session_state.game_duration_minutes
            remaining_total_seconds = max(0, (total_minutes * 60) - elapsed.total_seconds())
            remaining_minutes = int(remaining_total_seconds / 60)
            remaining_seconds = int(remaining_total_seconds % 60)
            
            if remaining_minutes == 0 and remaining_seconds == 0:
                timer_color = "#f5576c"
                timer_text = "⏰ TIME'S UP!"
            elif remaining_minutes < 5:
                timer_color = "#ff9800"
                timer_text = f"⏰ {remaining_minutes:02d}:{remaining_seconds:02d}"
            else:
                timer_color = "#4CAF50"
                timer_text = f"⏱️ {remaining_minutes:02d}:{remaining_seconds:02d}"
            
            st.markdown(f'<div class="stats-box" style="background: {timer_color};"><strong>Time Remaining</strong><br>{timer_text}</div>', unsafe_allow_html=True)
        
        remaining_people = len([p for p in st.session_state.participants if p not in [h["person"] for h in st.session_state.history]])
        remaining_tasks = len([t for t in st.session_state.tasks if t not in [h["task"] for h in st.session_state.history]])
        passed_count = len([h for h in st.session_state.history if h.get("passed", False)])
        
        st.markdown(f'<div class="stats-box"><strong>👥 Remaining Players</strong><br>{remaining_people}/{len(st.session_state.participants)}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="stats-box"><strong>📋 Remaining Tasks</strong><br>{remaining_tasks}/{len(st.session_state.tasks)}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="stats-box"><strong>✅ Completed</strong><br>{len(st.session_state.history)}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="stats-box"><strong>⏭️ Passed</strong><br>{passed_count}</div>', unsafe_allow_html=True)
        
        # Progress bar
        if st.session_state.participants:
            progress = min(1.0, len(st.session_state.history) / len(st.session_state.participants))
            st.progress(progress)
    
    st.write("---")
    
    # Game duration settings
    if not st.session_state.game_started:
        st.subheader("⏱️ Game Settings")
        duration = st.selectbox(
            "Game Duration:",
            options=[15, 30, 45, 60],
            index=1,
            format_func=lambda x: f"{x} minutes",
            key="duration_selector"
        )
        st.session_state.game_duration_minutes = duration
    
    st.write("---")
    st.subheader("📁 Upload Files")
    
    # Sample data button
    if st.button("🎲 Load Sample Data", width='stretch', help="Load demo participants and tasks to try the game"):
        st.session_state.participants = [
            "Participant 1", "Participant 2", "Participant 3", "Participant 4", "Participant 5",
            "Participant 6", "Participant 7", "Participant 8", "Participant 9", "Participant 10"
        ]
        st.session_state.tasks = [
            "Do 10 jumping jacks",
            "Sing a song for 30 seconds",
            "Tell a joke",
            "Do 5 push-ups",
            "Dance for 20 seconds",
            "Recite the alphabet backwards",
            "Do an impression of a celebrity",
            "Balance on one foot for 15 seconds",
            "Name 5 countries in 10 seconds",
            "Do your best animal sound"
        ]
        st.success("✅ Loaded sample data! Ready to play!")
        st.rerun()
    
    st.write("**OR**")
    
    participants_file = st.file_uploader("Upload participants list (CSV or Excel)", type=["csv", "xlsx"])
    tasks_file = st.file_uploader("Upload tasks list (CSV or Excel)", type=["csv", "xlsx"])

    if participants_file:
        if participants_file.name.endswith(".csv"):
            df_people = pd.read_csv(participants_file, header=None)
        else:
            df_people = pd.read_excel(participants_file, header=None)

        st.session_state.participants = df_people.iloc[:, 0].tolist()
        st.success(f"✅ Loaded {len(st.session_state.participants)} participants!")

    if tasks_file:
        if tasks_file.name.endswith(".csv"):
            df_tasks = pd.read_csv(tasks_file, header=None)
        else:
            df_tasks = pd.read_excel(tasks_file, header=None)

        st.session_state.tasks = df_tasks.iloc[:, 0].tolist()
        st.success(f"✅ Loaded {len(st.session_state.tasks)} tasks!")
    
    st.write("---")
    
    # End Game button
    if st.session_state.history and not st.session_state.game_ended:
        if st.button("🏁 End Game & Show Winner", width='stretch', type="primary"):
            st.session_state.game_ended = True
            st.session_state.show_scores = True
            st.rerun()
    
    if st.button("🔄 Reset Game", width='stretch'):
        reset_all()
        st.rerun()

### Main spinning wheel area
if not st.session_state.participants or not st.session_state.tasks:
    # Display game rules
    st.markdown("## 📋 Game Rules")
    
    st.markdown("""
    <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                padding: 30px; 
                border-radius: 15px; 
                color: white; 
                font-size: 1.1em;
                line-height: 1.8;">
        <ol style="margin: 0; padding-left: 25px;">
            <li><strong>Random Selection:</strong> User and Task are picked at random by spinning the wheel.</li>
            <li><strong>Time Limit:</strong> Each user must act on their task within <strong>one minute</strong>.</li>
            <li><strong>Scoring:</strong> The person who did the last task scores the next performance. Host will score the first performance.</li>
            <li><strong>Score Range:</strong> Scores are between <strong>0 and 10</strong> with 1 decimal precision (e.g., 5.4, 3.0, 8.7).</li>
            <li><strong>Adding Score:</strong> The scorer pings the score to the host who enters it on the UI before moving to the next task.</li>
            <li><strong>Pass Option:</strong> You have the option to pass your assigned task, but you must choose a custom task for yourself instead.</li>
            <li><strong>Passed Tasks:</strong> For passed tasks, the score is automatically <strong>0</strong>.</li>
            <li><strong>Winner:</strong> Once everyone has had their turn, we will reveal all scores and declare the winner! 🏆</li>
        </ol>
    </div>
    """, unsafe_allow_html=True)
    
    st.write("")
    st.write("---")
    st.info("👈 Please upload participants and tasks files from the sidebar to begin!")
    
    st.write("")
    st.markdown("### 🎯 Ready to Play?")
    st.markdown("Upload your participant and task files from the sidebar to start the Wheel of Chaos!")
elif st.session_state.game_ended:
    # Show winner and final results
    st.markdown("## 🏆 Game Over - Final Results!")
    
    # Calculate winner
    completed_history = [h for h in st.session_state.history if h.get("completed", False)]
    if completed_history:
        # Group by person and calculate total scores
        person_scores = {}
        for h in completed_history:
            person = h["person"]
            score = h.get("score", 0)
            if person in person_scores:
                person_scores[person] += score
            else:
                person_scores[person] = score
        
        # Find winner(s)
        max_score = max(person_scores.values())
        winners = [person for person, score in person_scores.items() if score == max_score]
        
        # Display winner card
        if len(winners) == 1:
            st.markdown(
                f"""
                <div style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
                            padding: 50px;
                            border-radius: 20px;
                            text-align: center;
                            margin: 30px 0;
                            box-shadow: 0 10px 40px rgba(0,0,0,0.3);">
                    <div style="font-size: 4em;">🏆</div>
                    <div style="font-size: 3em; font-weight: bold; color: white; margin: 20px 0;">
                        {winners[0]}
                    </div>
                    <div style="font-size: 2em; color: white;">
                        Score: {max_score:.2f}
                    </div>
                    <div style="font-size: 1.5em; color: white; margin-top: 20px;">
                        🎉 Champion of Chaos! 🎉
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )
        else:
            winners_text = " & ".join(winners)
            st.markdown(
                f"""
                <div style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
                            padding: 50px;
                            border-radius: 20px;
                            text-align: center;
                            margin: 30px 0;
                            box-shadow: 0 10px 40px rgba(0,0,0,0.3);">
                    <div style="font-size: 4em;">🏆</div>
                    <div style="font-size: 2.5em; font-weight: bold; color: white; margin: 20px 0;">
                        {winners_text}
                    </div>
                    <div style="font-size: 2em; color: white;">
                        Score: {max_score:.2f}
                    </div>
                    <div style="font-size: 1.5em; color: white; margin-top: 20px;">
                        🎉 It's a Tie! Both are Champions! 🎉
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )
        
        st.balloons()
        
        # Show leaderboard
        st.write("")
        st.markdown("### 📊 Leaderboard")
        leaderboard = sorted(person_scores.items(), key=lambda x: x[1], reverse=True)
        leaderboard_data = [{"Rank": i+1, "Person": person, "Total Score": f"{score:.2f}"} for i, (person, score) in enumerate(leaderboard)]
        st.table(pd.DataFrame(leaderboard_data))
    else:
        st.warning("No completed tasks to determine a winner!")
    
    st.write("---")
    st.info("Click 'Reset Game' in the sidebar to start a new game!")
else:
    # Check if all participants have been drawn
    remaining_people = [p for p in st.session_state.participants if p not in [h["person"] for h in st.session_state.history]]
    
    if not remaining_people:
        # All participants done
        st.success("🎉 All participants have completed their tasks!")
        st.write("")
        st.markdown("### 🏁 Game Complete!")
        st.info("Click the button below to view the final results and declare the winner!")
        
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("🏆 Show Final Results", width='stretch', type="primary"):
                st.session_state.game_ended = True
                st.session_state.show_scores = True
                st.rerun()
    else:
        # Big spin button
        st.write("")
        col1, col2, col3 = st.columns([1, 2, 1])
        with col1:
            if st.button("🏁 End Game", width='stretch', type="secondary"):
                st.session_state.game_ended = True
                st.session_state.show_scores = True
                st.rerun()
        with col2:
            spin_button = st.button("🎡 SPIN THE WHEEL!", width='stretch', type="primary")
        with col3:
            st.write("")
        
        if spin_button:
            # Start game timer on first spin
            if not st.session_state.game_started:
                st.session_state.game_start_time = datetime.now()
                st.session_state.game_started = True
            
            st.session_state.spinning = True
            st.session_state.show_result = False
        
        # Spinning animation
        if st.session_state.spinning:
            st.markdown('<div class="spinning-wheel">🎡</div>', unsafe_allow_html=True)
            placeholder = st.empty()
            
            # Simulate spinning with countdown
            for i in range(3, 0, -1):
                placeholder.markdown(f'<h1 style="text-align: center; color: #667eea;">{i}</h1>', unsafe_allow_html=True)
                time.sleep(0.5)
            
            placeholder.empty()
            
            # Draw the result
            success = draw_next()
            if success:
                st.session_state.show_result = True
                st.balloons()
            
            st.session_state.spinning = False
            st.rerun()

    st.write("---")

    ### Show results with enhanced card design
    if len(st.session_state.history) > 0 and st.session_state.show_result:
        latest = st.session_state.history[-1]
        
        # Show pass dialog if active
        if st.session_state.show_pass_dialog:
            st.markdown(
                f"""
                <div class="result-card">
                    <div class="person-display">🎯 {latest["person"]}</div>
                    <div class="task-display" style="text-decoration: line-through; opacity: 0.6;">📋 {latest["task"]}</div>
                </div>
                """,
                unsafe_allow_html=True
            )
            
            st.warning("⏭️ Task passed! What would you like to do instead?")
            
            custom_task = st.text_input(
                "Enter your custom task:",
                placeholder="e.g., Tell us your favorite movie and why",
                key="custom_task_input"
            )
            
            col1, col2 = st.columns(2)
            with col1:
                if st.button("✅ Submit Custom Task", width='stretch', type="primary", disabled=not custom_task):
                    mark_as_passed(custom_task)
                    st.session_state.show_pass_dialog = False
                    st.session_state.show_result = False
                    st.success(f"Custom task recorded: {custom_task}")
                    st.rerun()
            with col2:
                if st.button("↩️ Go Back", width='stretch'):
                    st.session_state.show_pass_dialog = False
                    st.rerun()
        else:
            st.markdown(
                f"""
                <div class="result-card">
                    <div class="person-display">🎯 {latest["person"]}</div>
                    <div class="task-display">📋 {latest["task"]}</div>
                </div>
                """,
                unsafe_allow_html=True
            )
            
            # Add some spacing
            st.write("")
            
            # Score input with hidden value
            st.markdown("**Enter score for this task:**")
            score_text = st.text_input(
                "Score (0.00 - 10.00)",
                value="5.00",
                type="password",
                key="task_score_input",
                label_visibility="collapsed"
            )
            
            # Validate and convert score
            try:
                score = float(score_text)
                if score < 0.0 or score > 10.0:
                    st.warning("⚠️ Score must be between 0.00 and 10.00")
                    score = 5.0
            except ValueError:
                st.warning("⚠️ Please enter a valid number")
                score = 5.0
            
            # Completion and pass buttons
            col1, col2 = st.columns(2)
            with col1:
                if st.button("✅ Task Completed!", width='stretch', type="primary"):
                    # Calculate time taken
                    if st.session_state.task_start_time:
                        time_taken = (datetime.now() - st.session_state.task_start_time).total_seconds()
                        st.session_state.history[-1]["time_taken"] = time_taken
                    
                    st.session_state.history[-1]["completed"] = True
                    st.session_state.history[-1]["score"] = score
                    st.session_state.show_result = False
                    st.session_state.task_start_time = None
                    st.success(f"Great job! Earned {score} points! 🎉")
                    st.rerun()
            with col2:
                if st.button("⏭️ Pass Task", width='stretch', type="secondary"):
                    st.session_state.show_pass_dialog = True
                    st.rerun()
    elif len(st.session_state.history) > 0:
        st.info("👆 Click 'SPIN THE WHEEL' to reveal the next challenge!")

st.write("---")

### Show history
col_header1, col_header2 = st.columns([3, 1])
with col_header1:
    st.write("### ✔️ Completed")
with col_header2:
    st.write("")
    if not st.session_state.game_ended:
        show_hide_label = "🙈 Hide Scores" if st.session_state.show_scores else "👁️ Show Scores"
        if st.button(show_hide_label, width='stretch', key="toggle_scores"):
            st.session_state.show_scores = not st.session_state.show_scores
            st.rerun()

if len(st.session_state.history) > 0:
    # Format history for display
    display_history = []
    for h in st.session_state.history:
        # Determine status
        if not h.get("completed", False):
            status = "⏳ In Progress"
        elif h.get("passed", False):
            status = "⏭️ Passed"
        else:
            status = "✅ Completed"
        
        # Mask or show score
        score_value = h.get("score", 0)
        score_display = f"{score_value:.2f}" if st.session_state.show_scores else "***"
        
        # Determine which task to display
        task_display = h.get("custom_task") if h.get("passed", False) and h.get("custom_task") else h["task"]
        
        # Format time taken
        time_taken = h.get("time_taken")
        if time_taken is not None:
            minutes = int(time_taken / 60)
            seconds = int(time_taken % 60)
            time_display = f"{minutes}m {seconds}s"
        else:
            time_display = "-"
        
        display_item = {
            "Person": h["person"],
            "Task": task_display,
            "Status": status,
            "Time": time_display,
            "Score": score_display
        }
        display_history.append(display_item)
    
    df = pd.DataFrame(display_history)
    st.dataframe(df, width='stretch', hide_index=True)
else:
    st.info("No one has gone yet!")
