from src.extract import DataExtractor
from src.transform import DataTransformer
from src.load import DataLoader

# ------------------------
# Initialize
# ------------------------

extractor = DataExtractor()
transformer = DataTransformer()
loader = DataLoader()

# ------------------------
# Extract
# ------------------------

orders = extractor.extract_orders()
customers = extractor.extract_customers()
products = extractor.extract_products()
suppliers = extractor.extract_suppliers()
shipping = extractor.extract_shipping()
inventory = extractor.extract_inventory()

# ------------------------
# Transform
# ------------------------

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

# ------------------------
# Load
# ------------------------

loader.load_table(orders, "orders")
loader.load_table(customers, "customers")
loader.load_table(products, "products")
loader.load_table(suppliers, "suppliers")
loader.load_table(shipping, "shipping")
loader.load_table(inventory, "inventory")
loader.load_table(fact, "fact_orders")

print("\nETL Pipeline Completed Successfully!")