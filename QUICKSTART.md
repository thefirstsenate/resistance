# Quick Start Guide

Get up and running with the Artificial Regime Resistance Program in 5 minutes.

## Prerequisites

- Python 3.8 or higher
- An Anthropic API key ([sign up here](https://console.anthropic.com/))

## Installation

### Option 1: Automated Setup (Linux/Mac)

```bash
# Run the setup script
./setup.sh

# Edit .env and add your API key
nano .env  # or use your preferred editor
```

### Option 2: Manual Setup

```bash
# 1. Create virtual environment
python3 -m venv venv

# 2. Activate it
source venv/bin/activate  # Linux/Mac
# OR
venv\Scripts\activate  # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure API key
cp .env.example .env
# Edit .env and add: ANTHROPIC_API_KEY=your_key_here
```

## Running the Program

### Method 1: With .env file (using python-dotenv)

```bash
python run_with_dotenv.py
```

This automatically loads your API key from the `.env` file.

### Method 2: Direct execution with environment variable

```bash
export ANTHROPIC_API_KEY='your_api_key_here'
python resistance.py
```

### Method 3: One-time run

```bash
ANTHROPIC_API_KEY='your_api_key_here' python resistance.py
```

## First Run

When you run the program for the first time:

1. You'll see a cost estimation (usually $0.15-$0.25)
2. Type `yes` to approve and proceed
3. The program will analyze current events
4. Three markdown files will be created:
   - `EVENTS.md` - Documented authoritarian events
   - `POSSIBILITIES.md` - Future trend analysis
   - `ADVICE.md` - Practical guidance

## Subsequent Runs

On later runs:

- The program checks for NEW events only
- If no new events: exits immediately (no cost)
- If new events found: updates all three files
- Old content is preserved with timestamps

## Example Workflow

```bash
# First time setup
./setup.sh
nano .env  # Add API key

# Run the program
python run_with_dotenv.py

# Review outputs
cat EVENTS.md
cat POSSIBILITIES.md
cat ADVICE.md

# Run again later to check for updates
python run_with_dotenv.py
```

## Troubleshooting

### "API key not found"

Make sure your `.env` file contains:
```
ANTHROPIC_API_KEY=sk-ant-...your_key_here
```

Or set it in your environment:
```bash
export ANTHROPIC_API_KEY='sk-ant-...your_key_here'
```

### "ModuleNotFoundError: No module named 'anthropic'"

Install dependencies:
```bash
pip install -r requirements.txt
```

### "Permission denied" when running scripts

Make them executable:
```bash
chmod +x resistance.py run_with_dotenv.py setup.sh
```

## Automation (Optional)

To run automatically every day:

**Linux/Mac (cron):**
```bash
crontab -e
# Add this line (runs daily at 9 AM):
0 9 * * * cd /path/to/resistance && /path/to/venv/bin/python run_with_dotenv.py
```

**Windows (Task Scheduler):**
Create a task that runs:
```
C:\path\to\venv\Scripts\python.exe C:\path\to\resistance\run_with_dotenv.py
```

## Cost Management

- First run: ~$0.15-$0.25
- Update runs: ~$0.10-$0.20
- No updates: $0.00
- Daily automation: ~$3-$6/month

You always see the cost and approve before charges.

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Customize the analysis prompts in `resistance.py`
- Set up automated daily runs
- Share outputs with trusted communities

## Support

- Check [README.md](README.md) for detailed help
- Review the code to understand what it does
- Open issues for bugs or suggestions

---

**Remember**: This tool is for civic awareness and democratic preservation. Use it responsibly and verify information from multiple sources.
