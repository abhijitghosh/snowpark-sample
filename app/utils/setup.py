from snowflake.snowpark import Session
import logging

logger = logging.getLogger(__name__)

def setup_schemas(session: Session, database: str) -> None:
    """Ensure all required schemas exist."""
    schemas = ["DEMO_BRONZE", "DEMO_SILVER", "DEMO_GOLD"]
    for schema in schemas:
        full_schema_path = f"{database}.{schema}"
        logger.info(f"Creating schema if not exists: {full_schema_path}")
        session.sql(f"CREATE SCHEMA IF NOT EXISTS {full_schema_path}").collect()
