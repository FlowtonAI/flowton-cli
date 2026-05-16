# flowton-cli

> AI-powered automation at your fingertips.

The official command-line interface for [Flowton](https://flowton.io) — run business automations, manage workflows, and integrate AI into your daily operations without writing a single line of code.

---

## Installation

```bash
pip install flowton
```

Requires Python 3.9+

---

## Usage

```bash
# See all available automations
flowton list

# Run a specific automation
flowton run invoice-automator

# Show info and version
flowton info
flowton --version
```

---

## Available Automations

| Name | Description |
|------|-------------|
| `invoice-automator` | Extracts invoice data from emails and logs it to a spreadsheet |
| `lead-enrichment` | Enriches a list of leads with company info and contact details |
| `meeting-notes` | Converts a meeting transcript into summaries and action items |
| `social-autopilot` | Repurposes content across social platforms using AI |

More automations are being added regularly. Follow along at [flowton.io](https://flowton.io).

---

## Development

```bash
# Clone the repo
git clone https://github.com/FlowtonAI/flowton-cli.git
cd flowton-cli

# Install in editable mode
pip install -e .

# Run the CLI locally
flowton --help
```

---

## Roadmap

- [ ] Authentication with Flowton API
- [ ] Config file support (`flowton.config.json`)
- [ ] Real-time automation logs
- [ ] Webhook triggers
- [ ] PyPI release (stable v1.0)

---

## License

MIT © [Flowton](https://flowton.io)
