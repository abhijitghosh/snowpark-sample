import logging
import sys
from snowflake.snowpark import Session
from app.utils.setup import setup_schemas
from app.silver.transactions import transform_transactions
from app.gold.metrics import generate_daily_metrics

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[logging.StreamHandler(sys.stdout)]
)
logger = logging.getLogger(__name__)

def run_pipeline(session: Session, database: str = "MAIN"):
    """
    Main orchestration function for the Snowpark Medallion Pipeline.
    """
    logger.info(f"Starting Snowpark ETL Pipeline for database: {database}")
    
    # 0. Setup
    setup_schemas(session, database)
    
    # Table Paths
    bronze_txn = f"{database}.DEMO_BRONZE.TRANSACTIONS"
    silver_txn = f"{database}.DEMO_SILVER.BANKING_TRANSACTIONS"
    gold_metrics = f"{database}.DEMO_GOLD.BANKING_DAILY_TXN_METRICS"
    
    # 1. Silver Layer
    transform_transactions(session, bronze_txn, silver_txn)
    
    # 2. Gold Layer
    generate_daily_metrics(session, silver_txn, gold_metrics)
    
    logger.info("✓ Snowpark Medallion Pipeline completed successfully!")

if __name__ == "__main__":
    # In a real environment, you'd load connection params from a secure source
    # For now, this is a placeholder for local development
    # session = Session.builder.configs({...}).create()
    # run_pipeline(session)
    logger.info("Orchestration script loaded. Use run_pipeline() with a valid session.")
