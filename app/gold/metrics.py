from snowflake.snowpark import Session, DataFrame
from snowflake.snowpark.functions import col, count, sum as fsum, to_date
import logging

logger = logging.getLogger(__name__)

def generate_daily_metrics(session: Session, source_table: str, target_table: str) -> None:
    """
    Aggregate daily transaction metrics for the Gold layer.
    """
    logger.info(f"Generating metrics from {source_table} -> {target_table}")
    
    df: DataFrame = session.table(source_table)
    
    daily_metrics = (
        df.with_column("TXN_DATE", to_date(col("TXN_TS")))
        .group_by("TXN_DATE", "CURRENCY", "TXN_TYPE")
        .agg(
            count("*").as_("TXN_COUNT"), 
            fsum(col("AMOUNT")).as_("TOTAL_AMOUNT")
        )
    )
    
    daily_metrics.write.mode("overwrite").save_as_table(target_table)
    logger.info(f"Gold table {target_table} updated.")
