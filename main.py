LINE = "I resolved to save money in January, then celebrated my discipline by buying a second dessert 'for tomorrow' and eating both before midnight."
import os
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(LINE)
