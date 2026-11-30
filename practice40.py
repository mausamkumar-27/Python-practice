raw_orders = [" Pen | 3 units ", "bad_entry", "PEN| 4 UNITS", " Book | 2 units ", "book: 5 units", "Pencil | 10 units", " pen | 1 units "]
min_qty = 3
filtered_orders=[i.strip() for i in raw_orders if "|" in i and i.strip().lower().endswith("units")]
print(filtered_orders)