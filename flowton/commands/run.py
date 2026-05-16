import click

AUTOMATIONS = {
    "invoice-automator": "Extracts invoice data from emails and logs it to a spreadsheet.",
    "lead-enrichment": "Enriches a list of leads with company info and contact details.",
    "meeting-notes": "Converts a meeting transcript into structured summaries and action items.",
    "social-autopilot": "Repurposes content across social platforms using AI.",
}

@click.command()
@click.argument("automation_name")
def run(automation_name):
    """Run a Flowton automation by name.

    Example: flowton run invoice-automator
    """
    if automation_name not in AUTOMATIONS:
        click.echo(
            click.style(f"❌ Unknown automation: '{automation_name}'", fg="red")
        )
        click.echo("")
        click.echo("Available automations:")
        for name in AUTOMATIONS:
            click.echo(f"  • {name}")
        click.echo("")
        click.echo("Run 'flowton list' to see all automations with descriptions.")
        return

    click.echo(click.style(f"🚀 Running: {automation_name}", fg="green", bold=True))
    click.echo(f"   {AUTOMATIONS[automation_name]}")
    click.echo("")
    click.echo(click.style("⚙️  This automation is coming soon. Stay tuned at flowton.io", fg="yellow"))
