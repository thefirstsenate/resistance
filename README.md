# Artificial Regime Resistance Program (ARRP)

A civic monitoring tool that uses Claude AI to document authoritarian events, analyze future possibilities, and provide actionable advice for citizens concerned about democratic preservation.

## Overview

The Artificial Regime Resistance Program is an automated monitoring system that:

1. **Documents Events** - Identifies and logs authoritarian or fascist events from the current US administration
2. **Analyzes Possibilities** - Examines potential future developments based on documented trends
3. **Provides Advice** - Generates practical, legal guidance for civic engagement and democratic preservation

## Features

- **Intelligent Duplicate Detection** - Only adds new information, avoiding redundancy
- **Cost Estimation** - Calculates and requests approval for API costs before running
- **Transparent Documentation** - All outputs saved to readable markdown files
- **State Tracking** - Maintains history of analysis runs
- **Modular Design** - Clean, extensible Python architecture

## Output Files

The program generates three markdown files:

- `EVENTS.md` - Chronological log of authoritarian events with dates and sources
- `POSSIBILITIES.md` - Analysis of potential future developments and trends
- `ADVICE.md` - Practical guidance for citizens (generated only when reasonable)

## Prerequisites

- Python 3.8 or higher
- An Anthropic API key ([get one here](https://console.anthropic.com/settings/keys))
- Internet connection for API calls

## Installation

### 1. Clone or Download

```bash
git clone <repository-url>
cd resistance
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

Or using a virtual environment (recommended):

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure API Key

Create a `.env` file or set environment variable:

**Option A: Environment Variable**
```bash
export ANTHROPIC_API_KEY='your_api_key_here'
```

**Option B: Using .env file**
```bash
cp .env.example .env
# Edit .env and add your API key
```

**Option C: Load in Python (for .env file)**
You can use `python-dotenv`:
```bash
pip install python-dotenv
```

Then modify the script to load from .env:
```python
from dotenv import load_dotenv
load_dotenv()
```

## Usage

### Basic Usage

Simply run the program:

```bash
python resistance.py
```

Or make it executable:

```bash
chmod +x resistance.py
./resistance.py
```

### What Happens When You Run It

1. **Estimation Phase**
   - Program calculates estimated token usage
   - Displays estimated cost in USD
   - Asks for your approval to proceed

2. **Analysis Phase** (if approved)
   - Analyzes current authoritarian events
   - Compares against existing documentation
   - Identifies only NEW events

3. **Update Phase** (if new events found)
   - Updates EVENTS.md with new entries
   - Regenerates POSSIBILITIES.md analysis
   - Updates ADVICE.md with current guidance
   - Saves state for future runs

4. **No New Events**
   - If no new events are detected, program exits without making changes
   - No additional API calls are made
   - Existing files remain unchanged

### Example Output

```
======================================================================
ARTIFICIAL REGIME RESISTANCE PROGRAM
Token and Cost Estimation
======================================================================

Estimated input tokens:  8,500
Estimated output tokens: 9,000
Total estimated tokens:  17,500

Estimated cost: $0.1605 USD

Model: claude-3-7-sonnet-20250219
Pricing: $3.00/MTok input, $15.00/MTok output

Note: This is an estimate. Actual usage may vary.
======================================================================

Do you want to proceed? (yes/no): yes

======================================================================
Beginning analysis...
======================================================================

[1/3] Analyzing authoritarian events...
   ✓ New events detected

[2/3] Analyzing future possibilities...

[3/3] Generating citizen advice...

======================================================================
Analysis complete!
======================================================================

✓ EVENTS.md - Updated with new events
✓ POSSIBILITIES.md - Updated with analysis
✓ ADVICE.md - Updated with advice

Total runs: 1
Last run: 2025-10-29T10:30:45.123456

======================================================================
```

## File Structure

```
resistance/
├── resistance.py           # Main program
├── requirements.txt        # Python dependencies
├── .env.example           # Example environment configuration
├── README.md              # This file
├── .gitignore            # Git ignore rules
├── EVENTS.md             # Generated: Event log
├── POSSIBILITIES.md      # Generated: Future analysis
├── ADVICE.md             # Generated: Citizen guidance
└── .resistance_state.json # Generated: Program state
```

## Cost Information

The program uses Claude 3.5 Sonnet with the following pricing:

- **Input**: $3.00 per million tokens
- **Output**: $15.00 per million tokens

Typical run costs:
- **First run** (no existing data): ~$0.15 - $0.25 USD
- **Subsequent runs** (with existing data): ~$0.10 - $0.20 USD
- **No new events**: $0.00 USD (no API calls made)

You will always see the estimated cost and approve before charges occur.

## Monitoring and Automation

### Manual Runs

Run whenever you want to check for new events:

```bash
python resistance.py
```

### Scheduled Runs (Optional)

You can schedule the program to run automatically:

**Using cron (Linux/Mac)**:
```bash
# Edit crontab
crontab -e

# Add line to run daily at 9 AM
0 9 * * * cd /path/to/resistance && /path/to/python resistance.py >> logs/resistance.log 2>&1
```

**Using Task Scheduler (Windows)**:
Create a scheduled task that runs `python resistance.py` at your desired interval.

## Privacy and Security

- **API Key Security**: Never commit your `.env` file or expose your API key
- **Local Storage**: All data is stored locally on your machine
- **No External Sharing**: The program does not send data anywhere except to Claude's API
- **Open Source**: Review the code to verify what it does

## Customization

### Change the Model

Edit `resistance.py` line 22:

```python
self.model = "claude-3-7-sonnet-20250219"  # Change to your preferred model
```

### Adjust Output Length

Modify `max_tokens` parameters in the query methods (lines 200, 230, 260).

### Customize Analysis Focus

Edit the prompts in `analyze_events()`, `analyze_possibilities()`, and `generate_advice()` methods.

## Troubleshooting

### "API key not found" Error

Make sure you've set the `ANTHROPIC_API_KEY` environment variable:

```bash
export ANTHROPIC_API_KEY='your_key_here'
```

Or create a `.env` file with your key.

### "ModuleNotFoundError: No module named 'anthropic'"

Install dependencies:

```bash
pip install -r requirements.txt
```

### Rate Limiting

If you hit API rate limits, the program will show an error. Wait a few moments and try again.

## Contributing

This is a tool for civic engagement and democratic preservation. Contributions welcome:

- Improve duplicate detection algorithms
- Enhance cost estimation accuracy
- Add support for multiple AI providers
- Improve documentation and sources
- Add data export features

## License

This tool is provided for civic monitoring and educational purposes. Use responsibly and in accordance with applicable laws.

## Ethical Use

This program is designed for:
- ✓ Civic monitoring and engagement
- ✓ Democratic preservation
- ✓ Political education and awareness
- ✓ Evidence-based documentation

This program is NOT for:
- ✗ Harassment or doxxing
- ✗ Spreading misinformation
- ✗ Illegal activities
- ✗ Violence or threats

## Disclaimer

This tool provides AI-generated analysis based on publicly available information. Always:
- Verify information from multiple credible sources
- Exercise critical thinking
- Consult primary sources when possible
- Respect legal boundaries and civil discourse

## Support

For issues, questions, or suggestions, please open an issue in the repository.

---

**Remember**: Democracy requires vigilance, documentation, and engaged citizens. Use this tool responsibly to stay informed and take constructive action.
