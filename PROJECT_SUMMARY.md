# Project Summary: Artificial Regime Resistance Program

## Overview

The Artificial Regime Resistance Program (ARRP) is a Python-based civic monitoring tool that leverages Claude AI to document authoritarian events, analyze political trends, and provide practical guidance for citizens concerned about democratic preservation.

## Core Features

### 1. Event Documentation (EVENTS.md)
- Monitors current US administration for authoritarian events
- Documents specific incidents with dates and sources
- Focuses on: democratic norm violations, institutional attacks, dissent suppression, power concentration, and civil liberty threats
- Intelligent duplicate detection prevents redundant documentation

### 2. Future Analysis (POSSIBILITIES.md)
- Analyzes documented events to predict future trends
- Identifies patterns and potential escalation scenarios
- Provides likelihood assessments and timeframes
- Based on historical parallels and current trajectories

### 3. Citizen Guidance (ADVICE.md)
- Generates practical, legal, actionable advice
- Covers: staying informed, civic engagement, legal protections, organizing strategies
- Only generated when reasonable advice is available
- Empowering rather than fear-inducing

### 4. Cost Transparency
- Calculates estimated token usage before API calls
- Displays projected costs in USD
- Requires user approval before proceeding
- No charges if no new events detected

### 5. Intelligent Updates
- Compares against existing documentation
- Only adds genuinely new information
- Preserves historical record with timestamps
- Maintains state across runs

## Technical Architecture

### Main Program: `resistance.py`

**ResistanceMonitor Class:**
- Manages API interactions with Anthropic Claude
- Handles file I/O for markdown documents
- Tracks state between runs
- Estimates tokens and calculates costs

**Key Methods:**
- `estimate_tokens()` - Approximates token usage
- `calculate_cost()` - Computes USD cost
- `get_user_approval()` - Requests permission before API calls
- `query_claude()` - Sends prompts to Claude API
- `analyze_events()` - Identifies new authoritarian events
- `analyze_possibilities()` - Generates future scenarios
- `generate_advice()` - Creates citizen guidance
- `update_file()` - Appends new content to markdown files
- `run()` - Orchestrates entire workflow

### Configuration

**API Settings:**
- Model: Claude 3.5 Sonnet (claude-3-7-sonnet-20250219)
- Input: $3/million tokens
- Output: $15/million tokens
- Typical run: $0.10-$0.25

**File Structure:**
```
resistance/
├── resistance.py              # Main program
├── run_with_dotenv.py        # Runner with .env support
├── setup.sh                   # Automated setup script
├── requirements.txt           # Python dependencies
├── .env.example              # Environment template
├── .gitignore                # Git ignore rules
├── README.md                 # Full documentation
├── QUICKSTART.md             # Quick start guide
├── CONTRIBUTING.md           # Contribution guidelines
├── PROJECT_SUMMARY.md        # This file
├── EVENTS.md                 # Generated: Events log
├── POSSIBILITIES.md          # Generated: Analysis
├── ADVICE.md                 # Generated: Guidance
└── .resistance_state.json    # Generated: State tracking
```

## Workflow

```
┌─────────────────────────────────────────────────────────┐
│                    User Runs Program                    │
└──────────────────────┬──────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────┐
│           Load Existing Content & State                 │
│  - Read EVENTS.md, POSSIBILITIES.md, ADVICE.md          │
│  - Load .resistance_state.json                          │
└──────────────────────┬──────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────┐
│          Estimate Tokens & Calculate Cost               │
│  - Estimate input/output tokens needed                  │
│  - Calculate USD cost                                   │
│  - Display to user                                      │
└──────────────────────┬──────────────────────────────────┘
                       │
                       ▼
                   ┌───────┐
                   │Approve?│
                   └───┬───┘
                   No  │   Yes
              ┌────────┴────────┐
              ▼                 ▼
         ┌────────┐    ┌────────────────┐
         │  Exit  │    │ Query Events   │
         └────────┘    │ (API Call #1)  │
                       └────────┬────────┘
                                │
                                ▼
                         ┌──────────────┐
                         │ New Events?  │
                         └──────┬───────┘
                            No  │   Yes
                       ┌────────┴────────┐
                       ▼                 ▼
                  ┌────────┐    ┌────────────────────┐
                  │  Exit  │    │ Update EVENTS.md   │
                  │  (No   │    │                    │
                  │ charge)│    └─────────┬──────────┘
                  └────────┘              │
                                          ▼
                              ┌────────────────────────┐
                              │ Query Possibilities    │
                              │ (API Call #2)          │
                              └─────────┬──────────────┘
                                        │
                                        ▼
                              ┌────────────────────────┐
                              │ Update POSSIBILITIES.md│
                              └─────────┬──────────────┘
                                        │
                                        ▼
                              ┌────────────────────────┐
                              │ Query Advice           │
                              │ (API Call #3)          │
                              └─────────┬──────────────┘
                                        │
                                        ▼
                              ┌────────────────────────┐
                              │ Update ADVICE.md       │
                              │ (if reasonable)        │
                              └─────────┬──────────────┘
                                        │
                                        ▼
                              ┌────────────────────────┐
                              │ Save State             │
                              │ Display Summary        │
                              │ Exit                   │
                              └────────────────────────┘
```

## Dependencies

- **anthropic** (>=0.39.0) - Claude API client
- Python standard library:
  - os, sys - System operations
  - json - State persistence
  - datetime - Timestamps
  - pathlib - File handling
  - typing - Type hints

**Optional:**
- **python-dotenv** - Load environment from .env file

## Security Considerations

### Protected Information
- `.env` file (contains API key) - gitignored
- `.resistance_state.json` (run history) - gitignored
- API keys never logged or displayed

### Data Privacy
- All data stored locally
- No external sharing (except Claude API)
- User controls all outputs
- Transparent about API usage

### Ethical Use
Designed for:
- ✓ Civic monitoring
- ✓ Democratic preservation
- ✓ Political education
- ✓ Evidence-based documentation

NOT for:
- ✗ Harassment or doxxing
- ✗ Misinformation
- ✗ Illegal activities
- ✗ Violence or threats

## Extension Points

### Easy Customizations

1. **Change Model**
   - Edit `self.model` in ResistanceMonitor.__init__()
   - Update pricing constants

2. **Adjust Analysis Focus**
   - Modify prompts in analyze_events()
   - Add additional criteria or categories

3. **Customize Output Format**
   - Edit markdown formatting in update_file()
   - Change file names and headers

4. **Add New Analysis Types**
   - Create new methods similar to analyze_events()
   - Add corresponding file outputs
   - Update run() workflow

### Advanced Extensions

1. **Multi-Source Verification**
   ```python
   def verify_event(self, event: str) -> bool:
       # Check against multiple news sources
       # Use fact-checking APIs
       # Return credibility score
   ```

2. **Semantic Duplicate Detection**
   ```python
   from sentence_transformers import SentenceTransformer

   def is_duplicate(self, new_event: str, existing: str) -> bool:
       # Use embeddings for similarity
       # Return True if semantically similar
   ```

3. **Visualization**
   ```python
   def generate_timeline(self):
       # Create visual timeline of events
       # Plot trends over time
       # Export as image/HTML
   ```

4. **Alert System**
   ```python
   def send_alert(self, event: str, severity: str):
       # Email notification
       # Slack/Discord webhook
       # SMS via Twilio
   ```

## Usage Patterns

### Daily Monitoring
```bash
# Set up cron job
0 9 * * * cd /path/to/resistance && python run_with_dotenv.py
```

### Weekly Deep Dive
```bash
# Run manually, review outputs
python run_with_dotenv.py
cat EVENTS.md | less
cat POSSIBILITIES.md | less
```

### Research and Analysis
```bash
# Export for external analysis
python -c "from resistance import ResistanceMonitor; m = ResistanceMonitor(); m.run()"
# Parse markdown to JSON/CSV for data science
```

### Community Sharing
```bash
# Review and curate outputs
# Share relevant sections with trusted groups
# Cite sources and maintain accuracy
```

## Future Roadmap

### Version 1.1 (Near-term)
- [ ] Semantic duplicate detection
- [ ] Better token estimation (tiktoken)
- [ ] Unit test suite
- [ ] JSON export option

### Version 1.2 (Medium-term)
- [ ] Source verification integration
- [ ] Historical trend tracking
- [ ] Configuration file support
- [ ] Multiple output formats

### Version 2.0 (Long-term)
- [ ] Web dashboard
- [ ] Multi-model support
- [ ] Visualization tools
- [ ] API for external tools

## Success Metrics

The project succeeds if it:
1. ✓ Accurately documents authoritarian events
2. ✓ Provides actionable civic guidance
3. ✓ Empowers informed citizen engagement
4. ✓ Maintains accuracy and credibility
5. ✓ Respects ethical boundaries
6. ✓ Remains accessible and usable

## Credits

**Concept**: User request for civic monitoring tool
**Implementation**: Claude AI (Anthropic)
**Purpose**: Democratic preservation through informed awareness
**License**: Open source for civic good

## Philosophy

This tool embodies the principle that **democracy requires vigilance**. By documenting authoritarian trends systematically, analyzing their implications, and providing practical guidance, we empower citizens to engage meaningfully with threats to democratic institutions.

The goal is not to create panic, but to create awareness. Not to spread fear, but to enable informed action. Not to replace human judgment, but to augment our capacity to recognize and resist authoritarianism.

**Stay informed. Stay engaged. Resist authoritarianism.**

---

*Last Updated: 2025-10-29*
*Version: 1.0.0*
