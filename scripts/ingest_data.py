# ingest_data.py - copies input file to data/raw with timestamp
import sys, shutil, datetime
from pathlib import Path
RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)
def move_file(src):
    src = Path(src)
    stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    dest = RAW / f"{src.stem}_{stamp}{src.suffix}"
    shutil.copy2(src, dest)
    print(dest)
    return dest
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print('Uso: python ingest_data.py <caminho_arquivo>')
    else:
        move_file(sys.argv[1])
