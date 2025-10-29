#!/usr/bin/env python3
"""
Artificial Regime Resistance Program (ARRP)
A civic monitoring tool that documents authoritarian events, analyzes possibilities,
and provides advice for citizens.
"""

import os
import sys
import json
from datetime import datetime
from typing import Dict, List, Optional, Tuple
import anthropic
from pathlib import Path


class ResistanceMonitor:
    """Main class for the Artificial Regime Resistance Program."""

    def __init__(self, api_key: Optional[str] = None):
        """Initialize the monitor with API key."""
        self.api_key = api_key or os.environ.get("ANTHROPIC_API_KEY")
        if not self.api_key:
            raise ValueError(
                "API key not found. Set ANTHROPIC_API_KEY environment variable "
                "or pass it to the constructor."
            )

        self.client = anthropic.Anthropic(api_key=self.api_key)
        self.model = "claude-3-7-sonnet-20250219"  # Using latest Sonnet model

        # File paths
        self.events_file = Path("EVENTS.md")
        self.possibilities_file = Path("POSSIBILITIES.md")
        self.advice_file = Path("ADVICE.md")
        self.state_file = Path(".resistance_state.json")

        # Token pricing (per million tokens) - Claude 3.5 Sonnet pricing
        self.input_price_per_mtok = 3.00
        self.output_price_per_mtok = 15.00

    def estimate_tokens(self, text: str) -> int:
        """
        Estimate token count for text.
        Rough approximation: 1 token ≈ 4 characters for English text.
        """
        return len(text) // 4

    def calculate_cost(self, input_tokens: int, output_tokens: int) -> float:
        """Calculate estimated cost in USD."""
        input_cost = (input_tokens / 1_000_000) * self.input_price_per_mtok
        output_cost = (output_tokens / 1_000_000) * self.output_price_per_mtok
        return input_cost + output_cost

    def load_existing_content(self) -> Dict[str, str]:
        """Load existing content from markdown files."""
        content = {}

        for file_path, key in [
            (self.events_file, "events"),
            (self.possibilities_file, "possibilities"),
            (self.advice_file, "advice")
        ]:
            if file_path.exists():
                content[key] = file_path.read_text(encoding="utf-8")
            else:
                content[key] = ""

        return content

    def load_state(self) -> Dict:
        """Load previous state to track what's been analyzed."""
        if self.state_file.exists():
            with open(self.state_file, 'r') as f:
                return json.load(f)
        return {"last_run": None, "event_count": 0}

    def save_state(self, state: Dict):
        """Save current state."""
        with open(self.state_file, 'w') as f:
            json.dump(state, f, indent=2)

    def estimate_total_tokens(self, existing_content: Dict[str, str]) -> Tuple[int, int]:
        """
        Estimate total tokens needed for all API calls.
        Returns: (estimated_input_tokens, estimated_output_tokens)
        """
        # Base system prompts
        system_prompt_tokens = self.estimate_tokens(
            "You are a political analyst monitoring authoritarian trends. "
            "Analyze events, identify patterns, and provide insights."
        )

        # Events query
        events_input = system_prompt_tokens + self.estimate_tokens(
            existing_content["events"]
        ) + self.estimate_tokens(
            "Identify and document fascist or authoritarian events from the current "
            "US administration. Focus on: violations of democratic norms, attacks on "
            "institutions, suppression of dissent, concentration of power, erosion of "
            "checks and balances, discriminatory policies, and threats to civil liberties. "
            "Provide specific events with dates and sources where possible."
        )
        events_output = 4000  # Estimated output tokens

        # Possibilities query (depends on events)
        possibilities_input = system_prompt_tokens + events_output + self.estimate_tokens(
            existing_content["possibilities"]
        ) + 500
        possibilities_output = 3000

        # Advice query (depends on events and possibilities)
        advice_input = system_prompt_tokens + events_output + 500
        advice_output = 2000

        total_input = events_input + possibilities_input + advice_input
        total_output = events_output + possibilities_output + advice_output

        return total_input, total_output

    def get_user_approval(self, estimated_input: int, estimated_output: int) -> bool:
        """Ask user to approve estimated cost."""
        estimated_cost = self.calculate_cost(estimated_input, estimated_output)

        print("\n" + "="*70)
        print("ARTIFICIAL REGIME RESISTANCE PROGRAM")
        print("Token and Cost Estimation")
        print("="*70)
        print(f"\nEstimated input tokens:  {estimated_input:,}")
        print(f"Estimated output tokens: {estimated_output:,}")
        print(f"Total estimated tokens:  {estimated_input + estimated_output:,}")
        print(f"\nEstimated cost: ${estimated_cost:.4f} USD")
        print(f"\nModel: {self.model}")
        print(f"Pricing: ${self.input_price_per_mtok}/MTok input, "
              f"${self.output_price_per_mtok}/MTok output")
        print("\nNote: This is an estimate. Actual usage may vary.")
        print("="*70)

        response = input("\nDo you want to proceed? (yes/no): ").strip().lower()
        return response in ['yes', 'y']

    def query_claude(self, prompt: str, max_tokens: int = 4096) -> str:
        """Send query to Claude API."""
        try:
            message = self.client.messages.create(
                model=self.model,
                max_tokens=max_tokens,
                messages=[{
                    "role": "user",
                    "content": prompt
                }]
            )
            return message.content[0].text
        except Exception as e:
            print(f"Error querying Claude API: {e}", file=sys.stderr)
            raise

    def analyze_events(self, existing_events: str) -> Optional[str]:
        """Analyze and document authoritarian events."""
        print("\n[1/3] Analyzing authoritarian events...")

        today = datetime.now().strftime("%Y-%m-%d")

        prompt = f"""Today's date is {today}.

You are a political analyst monitoring authoritarian and fascist trends in the current US administration.

Existing documented events:
{existing_events if existing_events else "(No events documented yet)"}

Your task:
1. Identify recent authoritarian or fascist events from the current US administration
2. Focus on: violations of democratic norms, attacks on institutions, suppression of dissent,
   concentration of power, erosion of checks and balances, discriminatory policies, and
   threats to civil liberties
3. Only include NEW events not already documented above
4. Provide specific events with dates and credible sources
5. Be objective and factual, citing specific actions and statements

If there are NO new events to document, respond with exactly: "NO_NEW_EVENTS"

Otherwise, format your response as:
### [Date] - [Event Title]
**Description**: [Detailed description]
**Significance**: [Why this is authoritarian/fascist]
**Sources**: [Credible sources]

---
"""

        response = self.query_claude(prompt, max_tokens=4096)

        if "NO_NEW_EVENTS" in response:
            print("   No new events detected.")
            return None

        return response

    def analyze_possibilities(self, events_content: str) -> str:
        """Analyze possible future developments."""
        print("\n[2/3] Analyzing future possibilities...")

        prompt = f"""Based on these documented authoritarian events:

{events_content}

Analyze and predict possible future developments. Consider:
1. Logical progressions from current trends
2. Historical parallels from other authoritarian regimes
3. Institutional vulnerabilities being exploited
4. Potential escalation scenarios
5. Impact on different groups and institutions

Format as:
## Possibility Category
### [Specific Scenario]
**Likelihood**: [Low/Medium/High]
**Timeframe**: [Short-term/Medium-term/Long-term]
**Analysis**: [Detailed explanation]
**Warning Signs**: [What to watch for]

---

Be analytical but not alarmist. Focus on evidence-based projections."""

        return self.query_claude(prompt, max_tokens=3500)

    def generate_advice(self, events_content: str, possibilities_content: str) -> Optional[str]:
        """Generate practical advice for citizens."""
        print("\n[3/3] Generating citizen advice...")

        prompt = f"""Based on these authoritarian events and possible future developments:

EVENTS:
{events_content[:2000]}

POSSIBILITIES:
{possibilities_content[:2000]}

Provide practical, actionable advice for citizens concerned about democratic backsliding.

Include:
1. Ways to stay informed from reliable sources
2. Civic engagement opportunities
3. Legal protections and rights to know
4. Community organizing strategies
5. Documentation and evidence preservation
6. Support networks and resources

Format as:
## [Category]
- **[Action]**: [Specific guidance]

Be practical and empowering, not fearful. Only include reasonable, legal, and constructive advice.

If you cannot formulate responsible advice, respond with: "SKIP_ADVICE"
"""

        response = self.query_claude(prompt, max_tokens=2500)

        if "SKIP_ADVICE" in response:
            print("   Skipping advice generation (no reasonable advice available).")
            return None

        return response

    def update_file(self, file_path: Path, new_content: str, header: str):
        """Update markdown file with new content."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        if file_path.exists():
            existing = file_path.read_text(encoding="utf-8")
        else:
            existing = f"# {header}\n\n*Automated monitoring by Artificial Regime Resistance Program*\n\n---\n\n"

        updated = existing + f"\n\n## Update: {timestamp}\n\n{new_content}\n\n---\n"

        file_path.write_text(updated, encoding="utf-8")
        print(f"   ✓ Updated {file_path}")

    def run(self):
        """Main execution flow."""
        print("\n" + "="*70)
        print("ARTIFICIAL REGIME RESISTANCE PROGRAM")
        print("Civic Monitoring for Democratic Preservation")
        print("="*70)

        # Load existing content
        existing_content = self.load_existing_content()
        state = self.load_state()

        # Estimate tokens and get approval
        est_input, est_output = self.estimate_total_tokens(existing_content)

        if not self.get_user_approval(est_input, est_output):
            print("\nOperation cancelled by user.")
            return

        print("\n" + "="*70)
        print("Beginning analysis...")
        print("="*70)

        # Step 1: Analyze events
        new_events = self.analyze_events(existing_content["events"])

        if new_events is None:
            print("\n" + "="*70)
            print("No new authoritarian events detected.")
            print("All files are up to date.")
            print("="*70)
            return

        # Update events file
        self.update_file(
            self.events_file,
            new_events,
            "Authoritarian Events Log"
        )

        # Step 2: Analyze possibilities
        full_events = self.load_existing_content()["events"]
        possibilities = self.analyze_possibilities(full_events)

        self.update_file(
            self.possibilities_file,
            possibilities,
            "Future Possibilities Analysis"
        )

        # Step 3: Generate advice
        advice = self.generate_advice(full_events, possibilities)

        if advice:
            self.update_file(
                self.advice_file,
                advice,
                "Citizen Advice and Action Guide"
            )

        # Update state
        state["last_run"] = datetime.now().isoformat()
        state["event_count"] = state.get("event_count", 0) + 1
        self.save_state(state)

        print("\n" + "="*70)
        print("Analysis complete!")
        print("="*70)
        print(f"\n✓ {self.events_file} - Updated with new events")
        print(f"✓ {self.possibilities_file} - Updated with analysis")
        if advice:
            print(f"✓ {self.advice_file} - Updated with advice")
        else:
            print(f"⊘ {self.advice_file} - Skipped (no reasonable advice)")
        print(f"\nTotal runs: {state['event_count']}")
        print(f"Last run: {state['last_run']}")
        print("\n" + "="*70)


def main():
    """Entry point for the program."""
    try:
        monitor = ResistanceMonitor()
        monitor.run()
    except ValueError as e:
        print(f"Configuration error: {e}", file=sys.stderr)
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.")
        sys.exit(0)
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
