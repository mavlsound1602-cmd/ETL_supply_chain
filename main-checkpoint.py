"""
main.py

Main entry point for the Supply Chain ETL Pipeline.

Workflow:
1. Extract raw datasets
2. Transform and enrich the data
3. Save processed dataset
4. Load data into SQLite
"""

from src.config import PROCESSED_DATA_PATH
from src.extract import DataExtractor
from src.load import DataLoader
from src.logger import get_logger
from src.transform import DataTransformer


logger = get_logger()


def main():
    """Run the complete ETL pipeline."""

    logger.info("=" * 60)
    logger.info("Supply Chain ETL Pipeline Started")
    logger.info("=" * 60)

    # ==========================================================
    # Initialize Components
    # ==========================================================
    extractor = DataExtractor()
    transformer = DataTransformer()
    loader = DataLoader()

    # ==========================================================
    # Extract
    # ==========================================================
    logger.info("Step 1/4 : Extracting datasets...")

    orders = extractor.extract_orders()
    customers = extractor.extract_customers()
    products = extractor.extract_products()
    suppliers = extractor.extract_suppliers()
    shipping = extractor.extract_shipping()
    inventory = extractor.extract_inventory()

    logger.info("Extraction completed successfully.")

    # ==========================================================
    # Transform
    # ==========================================================
    logger.info("Step 2/4 : Transforming datasets...")

    orders = transformer.clean_orders(orders)
    orders = transformer.create_order_metrics(orders)

    fact = transformer.build_fact_table(
        orders,
        customers,
        products,
        suppliers,
        shipping,
        inventory
    )

    fact = transformer.finalize_fact_table(fact)

    logger.info("Transformation completed successfully.")

    # ==========================================================
    # Save Processed Dataset
    # ==========================================================
    logger.info("Step 3/4 : Saving processed dataset...")

    PROCESSED_DATA_PATH.mkdir(parents=True, exist_ok=True)

    processed_file = PROCESSED_DATA_PATH / "fact_orders.csv"

    fact.to_csv(
        processed_file,
        index=False
    )

    logger.info(f"Processed dataset saved to: {processed_file}")

    # ==========================================================
    # Load into SQLite
    # ==========================================================
    logger.info("Step 4/4 : Loading data into SQLite...")

    loader.load_table(orders, "orders")
    loader.load_table(customers, "customers")
    loader.load_table(products, "products")
    loader.load_table(suppliers, "suppliers")
    loader.load_table(shipping, "shipping")
    loader.load_table(inventory, "inventory")
    loader.load_table(fact, "fact_orders")

    logger.info("All tables loaded successfully.")

    logger.info("=" * 60)
    logger.info("ETL Pipeline Completed Successfully")
    logger.info("=" * 60)


if __name__ == "__main__":
    main()