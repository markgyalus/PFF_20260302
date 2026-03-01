# Python for Finance Session - Setup Instructions for Students

**Read this 1 week before the session and complete setup by session day.**

---

## What You Need

This session requires:
1. **Python 3.7 or newer** installed on your computer
2. **A text editor or IDE** to write Python code
3. **The code files** for the session

Don't have a computer with Python? No problem! Use **Replit.com** (in the cloud, no installation needed).

---

## Option 1: Install Python Locally (Recommended)

### Step 1: Download Python
1. Go to **https://www.python.org/downloads/**
2. Click the large **"Download Python 3.x.x"** button (version 3.9 or higher)
3. Run the installer

### Step 2: Installation (Windows)
1. Run the installer you downloaded
2. **IMPORTANT:** Check the box "Add Python to PATH"
3. Click "Install Now"
4. Wait for installation to complete

### Step 3: Installation (Mac)
1. Run the installer you downloaded
2. Follow the prompts
3. Installation should complete automatically

### Step 4: Installation (Linux)
1. Open Terminal
2. Run: `sudo apt install python3 python3-pip`
3. Wait for installation

### Step 5: Verify Installation
1. Open Terminal/Command Prompt
2. Type: `python --version`
3. You should see: `Python 3.x.x`

If you see an error, you may need to use `python3` instead of `python`. Make note of this.

---

## Option 2: Choose a Code Editor

Pick ONE of these (all are free):

### VS Code (Recommended for Learning)
1. Go to **https://code.visualstudio.com**
2. Download and install
3. Install "Python" extension (search in Extensions tab)
4. Open a `.py` file → it will be ready to code!

### PyCharm Community Edition
1. Go to **https://www.jetbrains.com/pycharm/download**
2. Download the "Community Edition"
3. Install
4. Create a new Python project

### Thonny (Beginner-Friendly)
1. Go to **https://thonny.org**
2. Download and install
3. Easy-to-use interface built for learning
4. No extra configuration needed

### Jupyter Notebook (Best for Interactive Learning)
1. Open Terminal/Command Prompt
2. Run: `pip install jupyter`
3. Run: `jupyter notebook`
4. Your browser opens automatically
5. Create a new Python notebook
6. Ready to code!

### Replit (Cloud-Based, No Installation)
1. Go to **https://replit.com**
2. Click "Sign up" (use Google or GitHub)
3. Click "+ Create Repl"
4. Select "Python"
5. Start coding in your browser!

---

## Option 3: Get the Code Files

Choose ONE way to get the code:

### Method A: GitHub (Recommended)
1. Go to: [GitHub link to repository]
2. Click green "Code" button
3. Click "Download ZIP"
4. Extract the ZIP file
5. Code files are in `session_code/` folder

### Method B: Email/Shared Drive
Your instructor will email you the files. Download and save them.

### Method C: Replit
Skip this—files will be provided in Replit during session.

---

## Verify Your Setup

### Test 1: Python Works
1. Open Terminal/Command Prompt
2. Type: `python --version`
3. You should see: `Python 3.x.x` ✓

### Test 2: Your Editor Works
1. Open your editor (VS Code, PyCharm, Thonny, Jupyter, etc.)
2. Create a new Python file
3. Type this code:
   ```python
   print("Hello, Python!")
   ```
4. Save the file as `test.py`
5. Run it (different for each editor, see below)

### Test 3: Run the Test Code

**In VS Code:**
- Right-click → "Run Python File in Terminal"

**In PyCharm:**
- Right-click → "Run 'test'"

**In Thonny:**
- Click the green Run button at top

**In Jupyter:**
- Click the play button next to the code cell

**In Replit:**
- Click the play button at top

If you see `Hello, Python!` → You're ready! ✓

---

## Troubleshooting Setup

### Problem: "Python not found" or "python: command not found"

**Solution for Windows:**
1. Go to Settings → System → Advanced System Settings
2. Click "Environment Variables"
3. Click "Path" → Edit
4. Add: `C:\Users\[Your Name]\AppData\Local\Programs\Python\Python39`
5. Restart Terminal

**Solution for Mac:**
1. Open Terminal
2. Type: `python3 --version`
3. Use `python3` instead of `python` for all commands

### Problem: Editor won't run Python code

**Try this:**
1. Open Terminal/Command Prompt
2. Navigate to your code file folder
3. Run: `python test.py`
4. If it works, your editor has a configuration issue
5. Check editor documentation or ask your instructor

### Problem: "No module named..." error

**Solution:**
1. Open Terminal/Command Prompt
2. Run: `pip install [module_name]`
3. Try your code again

### Can't Install Anything?

**Use Replit instead:**
- Go to **https://replit.com**
- Create account
- Everything is pre-installed!
- No setup needed!

### Still Stuck?

Email your instructor with:
- Your operating system (Windows/Mac/Linux)
- The exact error message you see
- Screenshot of the error (if possible)

---

## What to Expect in the Session

1. **You'll follow along** with the instructor typing Python code
2. **Your computer needs to run** the same code
3. **You'll modify code** to see what happens
4. **You'll write code** together with guidance
5. **You'll solve problems** as a group

Your editor should:
- [ ] Show code with colors (syntax highlighting)
- [ ] Let you run code with a button click
- [ ] Show the output/results

---

## Do I Need All 4 Code Files?

Yes! We use them in order:
1. `01_stock_calculator.py` - First 25 minutes
2. `02_portfolio_tracker.py` - Next 20 minutes
3. `03_compound_interest.py` - Next 20 minutes
4. `04_investment_comparison.py` - Main project, 35 minutes

Make sure you have all 4 before the session starts.

---

## Pre-Session Checklist

One week before:
- [ ] Python installed and verified
- [ ] Editor chosen and tested
- [ ] All 4 code files downloaded
- [ ] Test code runs successfully

One day before:
- [ ] Re-test Python runs
- [ ] Re-test editor works
- [ ] Make sure code files are accessible

Day of session:
- [ ] Open your editor
- [ ] Have code files ready to open
- [ ] Join call early (15 min before)
- [ ] Test your mic/camera

---

## Bonus: Extra Resources

Want to get a head start?

**Quick Python Intro Videos (15-30 min)**
- "Python in 100 Seconds" (YouTube)
- "Python Basics" (Codecademy)

**Interactive Practice**
- **Codecademy.com** (free lessons)
- **DataCamp** (beginner tracks)

**What Not to Do**
- Don't try to learn everything beforehand
- Don't be intimidated by error messages
- Don't compare yourself to others in the session
- Don't be afraid to ask questions!

---

## Questions Before the Session?

Email your instructor:
- Subject line: "Python Setup Help"
- Include: Your OS, what you're stuck on, any error messages

Your instructor will help you get set up!

---

## You're Ready!

If you've completed this checklist, you're ready for the session:
- ✅ Python installed
- ✅ Editor set up
- ✅ Code files downloaded
- ✅ Test code ran successfully

See you in the session! 🚀

---

## During the Session

**Bring:**
- Your computer (fully charged)
- Notebook + pen (for notes)
- Open mind + curiosity!

**Have ready:**
- All 4 code files on your desktop
- Your editor open
- A clear desk space
- Water or snack (2-hour session!)

---

*Need help? Email your instructor!*

