import click

@click.command()
def info():
    """Show information about Flowton and this CLI."""
    click.echo("")
    click.echo(click.style("⚡ Flowton", fg="cyan", bold=True))
    click.echo(click.style("─" * 40, fg="cyan"))
    click.echo("")
    click.echo("  AI-powered automation for modern businesses.")
    click.echo("")
    click.echo(click.style("  Website:  ", fg="white") + click.style("https://flowton.io", fg="cyan"))
    click.echo(click.style("  GitHub:   ", fg="white") + click.style("https://github.com/FlowtonAI", fg="cyan"))
    click.echo(click.style("  Version:  ", fg="white") + "0.1.0")
    click.echo("")
    click.echo(click.style("  Commands:", fg="white", bold=True))
    click.echo("    flowton list          — See all available automations")
    click.echo("    flowton run <name>    — Run a specific automation")
    click.echo("    flowton info          — Show this info panel")
    click.echo("")
