import csv
import os

class csvManager:
    
    def __init__(self, filename, data_dir = "./data"):
        self.data_dir = data_dir
        os.makedirs(self.data_dir, exist_ok=True)
        self.filepath = os.path.join(self.data_dir, f"{filename}.csv")
        if not os.path.exists(self.filepath):
            open(self.filepath, 'a').close()

    def read_csv(self):
        try:
            records = []
            with open(self.filepath, 'r', newline='', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                if reader.fieldnames:
                    records = list(reader)
            return records
        except Exception as e:
            print(f"Error reading CSV file {self.filepath}: {e}")
            return []
    
    def write_csv(self, records, fieldnames):
        try:
            with open(self.filepath, 'w', newline='', encoding='utf-8') as file:
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(records)
            return True
        except Exception as e:
            print(f"Error writing CSV file {self.filepath}: {e}")
            return False