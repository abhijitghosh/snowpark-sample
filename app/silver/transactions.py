from snowflake.snowpark import Session, DataFrame
from snowflake.snowpark.functions import col, to_timestamp
import logging

logger = logging.getLogger(__name__)

def transform_transactions(session: Session, source_table: str, target_table: str) -> None:
    """
    Clean and cast transactions from Bronze to Silver.
    """
    logger.info(f"Transforming {source_table} -> {target_table}")
    
    df: DataFrame = session.table(source_table).select(
        col("TRANSACTION_ID"),
        col("ACCOUNT_ID"),
        col("CUSTOMER_ID"),
        to_timestamp(col("TXN_TS")).as_("TXN_TS"),
        col("TXN_TYPE"),
        col("MERCHANT"),
        col("AMOUNT").cast("double").as_("AMOUNT"),
        col("CURRENCY"),
        col("STATUS").as_("TXN_STATUS"),
        col("REFERENCE"),
    )
    
    df.write.mode("overwrite").save_as_table(target_table)
    logger.info(f"Silver table {target_table} updated.")
