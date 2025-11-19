from prefect import flow, task, get_run_logger
import subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
logger = get_run_logger()
@task(retries=1)
def ingest(src=None):
    cmd = ['python', str(ROOT / 'scripts' / 'ingest_data.py')]
    if src: cmd.append(src)
    subprocess.run(cmd, check=True)
@task(retries=1)
def process():
    cmd = ['python', str(ROOT / 'scripts' / 'process_weekly.py')]
    subprocess.run(cmd, check=True)
@task
def ai(processed=None):
    from glob import glob
    files = sorted(glob(str(ROOT / 'data' / 'processed' / '*.csv')))
    processed = files[-1] if files else None
    if processed:
        cmd = ['python', str(ROOT / 'scripts' / 'run_agent.py'), processed]
        subprocess.run(cmd, check=True)
@flow(name='weekly-pipeline')
def weekly_pipeline(src=None):
    ingest(src)
    process()
    ai(None)
if __name__ == '__main__':
    weekly_pipeline()
