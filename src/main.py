import subprocess
import sys
import logging
from pathlib import Path
Path("logs").mkdir(exist_ok=True)
logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    force=True
)
def run_pipeline():
    scripts = [
        "src/extract.py",
        "src/transform.py",
        "src/load.py"
    ]
    logging.info("ETL Pipeline Started")
    print("\n===== STUDENT ETL PIPELINE STARTED =====")
    try:
        for script in scripts:
            print(f"\nRunning {script}...")
            logging.info(f"Started: {script}")
            subprocess.run(
                [sys.executable, script],
                check=True
            )
            logging.info(f"Completed: {script}")
            print(f"Successfully completed: {script}")
        logging.info("ETL Pipeline Completed Successfully")
        print("\n===== PIPELINE COMPLETED SUCCESSFULLY =====")

    except subprocess.CalledProcessError:
        logging.exception("A pipeline script failed")
        print("\nPIPELINE FAILED! Check logs/pipeline.log")

    except Exception:
        logging.exception("Unexpected pipeline error")
        print("\nUNEXPECTED ERROR! Check logs/pipeline.log")

if __name__ == "__main__":
    run_pipeline()
