from src.extract import DataExtractor

extractor = DataExtractor()

orders = extractor.extract_orders()
products = extractor.extract_products()
customers = extractor.extract_customers()
suppliers = extractor.extract_suppliers()
inventory = extractor.extract_inventory()
shipping = extractor.extract_shipping()

print("Orders:", orders.shape)
print("Products:", products.shape)
print("Customers:", customers.shape)
print("Suppliers:", suppliers.shape)
print("Inventory:", inventory.shape)
print("Shipping:", shipping.shape)