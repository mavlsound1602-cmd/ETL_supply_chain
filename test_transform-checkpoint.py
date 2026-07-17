from src.extract import DataExtractor
from src.transform import DataTransformer

extractor = DataExtractor()
transformer = DataTransformer()

# Extract
orders = extractor.extract_orders()
customers = extractor.extract_customers()
products = extractor.extract_products()
suppliers = extractor.extract_suppliers()
shipping = extractor.extract_shipping()
inventory = extractor.extract_inventory()

# Transform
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

print("Fact Table Shape:", fact.shape)

print("\nNew Columns:")
print(fact[[
    "delivery_days",
    "is_late_delivery",
    "profit"
]].head())