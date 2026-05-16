import click

AUTOMATIONS = {
    "invoice-automator": "Extracts invoice data from emails and logs it to a spreadsheet.",
    "lead-enrichment": "Enriches a list of leads with company info and contact details.",
    "meeting-notes": "Converts a meeting transcript into structured summaries and action items.",
    "social-autopilot": "Repurposes content across social platforms using AI.",
}

@click.command("list")
def list_automations():
    """List all available Flowton automations."""
    click.echo("")
    click.echo(click.style("Flowton Automations", fg="cyan", bold=True))
    click.echo(click.style("─" * 40, fg="cyan"))
    click.echo("")
    for name, description in AUTOMATIONS.items():
        click.echo(click.style(f"  {name}", fg="green", bold=True))
        click.echo(f"    {description}")
        click.echo("")
    click.echo(click.style("More automations coming soon at flowton.io", fg="yellow"))
    click.echo("")
