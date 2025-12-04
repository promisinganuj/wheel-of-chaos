# 🎡 Wheel of Chaos

A fun and interactive game where participants are randomly assigned tasks to complete, with scoring and competitive gameplay. Perfect for team building, parties, or just having a good time with friends!

## 🎮 Game Overview

Wheel of Chaos is a Streamlit-based web application that randomly pairs participants with tasks. Players must complete their assigned tasks within a time limit, earn scores from their peers, and compete to become the Champion of Chaos!

## ✨ Features

- **Random Task Assignment**: Spin the wheel to randomly select a participant and task
- **Timed Gameplay**: Set game duration (15, 30, 45, or 60 minutes)
- **Peer Scoring**: Players score each other's performances (0.0 - 10.0)
- **Pass Option**: Can't do the task? Pass and choose your own custom task (but score 0!)
- **Live Statistics**: Track remaining players, tasks, and completion progress
- **Task Timer**: Each task has a 1-minute time limit
- **Winner Declaration**: Automatic leaderboard and winner announcement
- **Sample Data**: Built-in demo data to try the game instantly
- **Score Privacy**: Toggle to show/hide scores during gameplay

## 📋 Game Rules

1. **Random Selection**: User and Task are picked at random by spinning the wheel
2. **Time Limit**: Each user must act on their task within **one minute**
3. **Scoring**: The person who did the last task scores the next performance. Host scores the first performance
4. **Score Range**: Scores are between **0 and 10** with 1 decimal precision (e.g., 5.4, 3.0, 8.7)
5. **Adding Score**: The scorer shares the score with the host who enters it before moving to the next task
6. **Pass Option**: You can pass your assigned task, but must choose a custom task instead
7. **Passed Tasks**: For passed tasks, the score is automatically **0**
8. **Winner**: Once everyone has had their turn, all scores are revealed and the winner is declared! 🏆

## 🚀 Getting Started

### Option 1: Local Installation

#### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

#### Installation Steps

1. **Clone the repository** (or download the files):
```bash
git clone <repository-url>
cd wheel-of-chaos
```

2. **Create a virtual environment** (recommended):
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**:
```bash
pip install streamlit pandas openpyxl
```

4. **Run the application**:
```bash
streamlit run app.py
```

5. **Open your browser** to the URL shown in the terminal (usually `http://localhost:8501`)

### Option 2: Streamlit Community Cloud (Hosted)

Deploy your own instance for free on Streamlit Community Cloud:

1. **Fork this repository** to your GitHub account
2. **Sign up** at [share.streamlit.io](https://share.streamlit.io)
3. **Deploy**: Click "New app" and select your forked repository
4. **Share**: Get a public URL to share with your participants!

## 📂 Preparing Your Data

### Participants File
Create a CSV or Excel file with one participant name per row:

**participants.csv**:
```
Alice
Bob
Charlie
Diana
```

### Tasks File
Create a CSV or Excel file with one task per row:

**tasks.csv**:
```
Do 10 jumping jacks
Sing a song for 30 seconds
Tell a joke
Do 5 push-ups
Dance for 20 seconds
```

**Note**: Sample files are included in the `sample-data/` folder!

## 🎯 How to Play

### Setup Phase
1. **Upload Files**: Use the sidebar to upload your participants and tasks CSV/Excel files
   - OR click "🎲 Load Sample Data" to try with demo data
2. **Set Duration**: Choose game duration (15, 30, 45, or 60 minutes)

### Gameplay
1. **Spin the Wheel**: Click the big "🎡 SPIN THE WHEEL!" button
2. **Perform the Task**: The selected participant has 1 minute to complete their task
3. **Score the Performance**: Enter a score between 0.00 and 10.00
   - Previous performer scores current performer
   - Host scores the first performer
4. **Complete or Pass**:
   - Click "✅ Task Completed!" to record the score
   - Click "⏭️ Pass Task" to skip and enter a custom task (scores 0)
5. **Repeat**: Continue until all participants have had their turn or time runs out

### End Game
1. Click "🏁 End Game & Show Winner" in the sidebar (or when all participants are done)
2. View the final leaderboard and champion announcement
3. Click "🔄 Reset Game" to start over

## 📊 Game Statistics

During gameplay, the sidebar displays:
- ⏱️ **Time Remaining**: Live countdown timer
- 👥 **Remaining Players**: How many participants haven't gone yet
- 📋 **Remaining Tasks**: How many unique tasks are left
- ✅ **Completed**: Total number of completed tasks
- ⏭️ **Passed**: Number of tasks that were passed

## 🎨 Features Explained

### Task Passing
- If a participant can't or won't do their assigned task, they can pass
- They must then choose a custom task to do instead
- Passed tasks automatically receive a score of 0

### Score Privacy
- Toggle "👁️ Show Scores" / "🙈 Hide Scores" to control visibility
- Keeps gameplay suspenseful until the final reveal!
- Prevents bias in scoring

### Task Reuse
- If all tasks are used but participants remain, tasks are reused
- No one gets the same task twice until all tasks have been used once

## 🛠️ Technical Details

**Built with**:
- [Streamlit](https://streamlit.io/) - Web framework
- [Pandas](https://pandas.pydata.org/) - Data handling
- Python 3.8+

**File Structure**:
```
wheel-of-chaos/
├── app.py              # Main application
├── README.md           # This file
└── sample-data/        # Sample CSV files
    ├── participants.csv
    └── tasks.csv
```

## 🤝 Contributing

Feel free to fork this project and customize it for your needs! Some ideas:
- Add sound effects
- Custom themes
- Team-based gameplay
- Different scoring modes
- Task categories/difficulty levels

## 📝 License

This project is open source and available for personal and commercial use.

## 🎉 Have Fun!

Enjoy the chaos! May the best performer win! 🏆

---

**Questions or Issues?** Open an issue on GitHub or reach out to the maintainers.
