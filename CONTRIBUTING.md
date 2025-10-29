# Contributing to Artificial Regime Resistance Program

Thank you for your interest in improving this civic monitoring tool! This document provides guidelines for contributing.

## Philosophy

This tool is designed for:
- **Civic engagement** and democratic preservation
- **Factual documentation** of authoritarian trends
- **Evidence-based analysis** and predictions
- **Practical guidance** for concerned citizens

All contributions should align with these principles.

## Ways to Contribute

### 1. Bug Reports

If you find a bug:
- Check if it's already reported in Issues
- Provide clear steps to reproduce
- Include error messages and logs
- Specify your Python version and OS

### 2. Feature Requests

Ideas for improvements:
- Better duplicate detection algorithms
- Multi-source verification
- Export to different formats (JSON, CSV, PDF)
- Integration with fact-checking APIs
- Historical trend analysis
- Visualization capabilities
- Multi-language support

### 3. Code Improvements

Areas for enhancement:
- **Token estimation accuracy** - Improve cost predictions
- **Duplicate detection** - Better semantic similarity checking
- **Error handling** - More robust error recovery
- **Testing** - Add unit tests and integration tests
- **Performance** - Optimize API usage and caching
- **Documentation** - Improve inline comments and docs

### 4. Documentation

Help make the tool more accessible:
- Clarify installation steps
- Add troubleshooting guides
- Create video tutorials
- Translate documentation
- Add usage examples

## Development Setup

```bash
# Fork and clone the repository
git clone https://github.com/yourusername/resistance.git
cd resistance

# Create development environment
python3 -m venv venv-dev
source venv-dev/bin/activate

# Install dependencies + development tools
pip install -r requirements.txt
pip install pytest black flake8 mypy

# Install pre-commit hooks (optional)
pip install pre-commit
pre-commit install
```

## Code Standards

### Python Style

- Follow PEP 8 style guide
- Use type hints where possible
- Write docstrings for all functions/classes
- Keep functions focused and modular

### Formatting

Use Black for formatting:
```bash
black resistance.py
```

### Linting

Check code quality:
```bash
flake8 resistance.py
mypy resistance.py
```

### Example Code Style

```python
def analyze_events(self, existing_events: str) -> Optional[str]:
    """
    Analyze and document authoritarian events.

    Args:
        existing_events: Previously documented events to avoid duplication

    Returns:
        New events as markdown string, or None if no new events

    Raises:
        APIError: If Claude API call fails
    """
    # Implementation
    pass
```

## Testing

### Adding Tests

Create test files in `tests/` directory:

```python
# tests/test_resistance.py
import pytest
from resistance import ResistanceMonitor

def test_token_estimation():
    monitor = ResistanceMonitor(api_key="test-key")
    tokens = monitor.estimate_tokens("Hello world")
    assert tokens > 0

def test_cost_calculation():
    monitor = ResistanceMonitor(api_key="test-key")
    cost = monitor.calculate_cost(1000, 2000)
    assert cost > 0
```

### Running Tests

```bash
pytest tests/
```

## Submitting Changes

### Pull Request Process

1. **Fork the repository**
2. **Create a feature branch**
   ```bash
   git checkout -b feature/improved-duplicate-detection
   ```

3. **Make your changes**
   - Write clear, focused commits
   - Add tests for new functionality
   - Update documentation

4. **Test thoroughly**
   ```bash
   pytest tests/
   black resistance.py
   flake8 resistance.py
   ```

5. **Commit with clear messages**
   ```bash
   git commit -m "Add semantic similarity for duplicate detection

   - Implement sentence-transformers for event comparison
   - Add threshold-based duplicate filtering
   - Update tests and documentation"
   ```

6. **Push and create PR**
   ```bash
   git push origin feature/improved-duplicate-detection
   ```

7. **Describe your changes**
   - What problem does it solve?
   - How did you test it?
   - Any breaking changes?

### Commit Message Format

```
Short summary (50 chars or less)

More detailed explanation if needed. Wrap at 72 characters.
Explain the problem, your solution, and any important details.

- Bullet points are fine
- Reference issues: Fixes #123
```

## Priority Contributions

These improvements would be especially valuable:

### High Priority

1. **Semantic Duplicate Detection**
   - Use embeddings to detect similar events
   - Avoid re-documenting the same event with different wording

2. **Source Verification**
   - Integrate fact-checking APIs
   - Add credibility scoring for sources
   - Link to original sources automatically

3. **Testing Suite**
   - Unit tests for core functions
   - Integration tests with mock API
   - Test coverage reporting

4. **Better Token Estimation**
   - Use actual tokenizer (tiktoken or similar)
   - Track actual vs. estimated for improvement

### Medium Priority

5. **Export Formats**
   - JSON export for data analysis
   - PDF generation for sharing
   - CSV export for spreadsheets

6. **Historical Analysis**
   - Track trends over time
   - Generate visualizations
   - Compare to historical patterns

7. **Configuration File**
   - YAML/JSON config for customization
   - User-defined analysis criteria
   - Adjustable sensitivity levels

### Nice to Have

8. **Web Interface**
   - Simple Flask/FastAPI dashboard
   - View history and trends
   - Configure and run from browser

9. **Multi-Model Support**
   - Support GPT-4, other LLMs
   - Model comparison features
   - Ensemble analysis

10. **Notifications**
    - Email alerts for critical events
    - Slack/Discord integration
    - RSS feed generation

## Code Review Criteria

Pull requests will be reviewed for:

- **Functionality** - Does it work as intended?
- **Code quality** - Is it clean, readable, maintainable?
- **Testing** - Are there adequate tests?
- **Documentation** - Is it well documented?
- **Compatibility** - Does it work on different systems?
- **Performance** - Is it efficient?
- **Security** - Are there any security concerns?

## Ethical Guidelines

All contributions must:

- ✓ Promote democratic values and civic engagement
- ✓ Be based on factual, verifiable information
- ✓ Respect privacy and civil discourse
- ✓ Follow applicable laws and regulations

Do not contribute code that:

- ✗ Spreads misinformation or propaganda
- ✗ Enables harassment or doxxing
- ✗ Violates privacy or security
- ✗ Promotes violence or illegal activity

## Questions?

- Open a Discussion for general questions
- Open an Issue for specific problems
- Review existing Issues and PRs

## License

By contributing, you agree that your contributions will be licensed under the same license as the project.

## Recognition

Contributors will be acknowledged in:
- README.md contributors section
- Release notes
- Project documentation

Thank you for helping preserve democracy through civic engagement and informed awareness!

---

**Remember**: Code is political. Every tool we build reflects values. Let's build tools that strengthen democracy, not undermine it.
