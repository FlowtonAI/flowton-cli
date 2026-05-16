import click
from flowton.commands import run, list_automations, info

@click.group()
@click.version_option(version="0.1.0", prog_name="flowton")
def main():
    """
    Flowton CLI - AI automation at your fingertips.

    Run automations, manage workflows, and supercharge your business processes.
    """
    pass

main.add_command(run.run)
main.add_command(list_automations.list_automations)
main.add_command(info.info)
