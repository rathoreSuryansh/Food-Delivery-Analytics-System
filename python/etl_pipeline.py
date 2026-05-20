import logging
import subprocess
import sys
import os

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def run_script(script_name):
    """Utility to run a Python script as a subprocess."""
    script_path = os.path.join(os.path.dirname(__file__), script_name)
    logging.info(f"Starting {script_name}...")
    try:
        env = os.environ.copy()
        env["PYTHONIOENCODING"] = "utf-8"
        result = subprocess.run([sys.executable, script_path], check=True, capture_output=True, text=True, env=env, encoding='utf-8')
        logging.info(f"✅ {script_name} completed successfully.")
        # Print output for debugging if needed
        for line in result.stdout.split('\n'):
            if line.strip():
                logging.info(f"[{script_name}] {line}")
    except subprocess.CalledProcessError as e:
        logging.error(f"❌ {script_name} failed with error code {e.returncode}")
        logging.error(f"Error output:\n{e.stderr}")
        sys.exit(1)

def main():
    logging.info("🚀 Starting Master ETL Pipeline for Food Delivery Analytics...")
    
    # Step 1: Data Cleaning (Simulated if we had real kaggle data, we assume data_cleaning.py does it)
    # run_script('data_cleaning.py')
    
    # Step 2: Synthetic Data Generation
    # This generates the realistic data with peak hour surges, etc.
    run_script('generate_synthetic_data.py')
    
    # Step 3: Load to MySQL
    # This loads all generated CSVs into the relational database
    run_script('load_to_mysql.py')
    
    logging.info("🎉 Master ETL Pipeline completed successfully!")

if __name__ == "__main__":
    main()
