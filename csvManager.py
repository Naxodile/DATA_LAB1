import csv
import os

class csvManager:
    
    def __init__(self, filename, data_dir = "./data"):
        """Initialize CSV manager with data directory."""
        self.data_dir = data_dir
        self.data_dir.mkdir(exist_ok=True)
        self.filepath = self.data_dir / f"{filename}.csv"
        if not self.filepath.exists():
            self.filepath.touch()

    def read_csv(self):
        """
        Read CSV file and return list of dictionaries.
        Args:
            filename: Name of CSV file without extension
        Returns:
            List of dictionaries representing rows
        """
        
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
        """
        Write records to CSV file.
        Args:
            records: List of dictionaries to write
            fieldnames: Column names for the CSV
        Returns:
            True if successful, False otherwise
        """
        
        try:
            with open(self.filepath, 'w', newline='', encoding='utf-8') as file:
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(records)
            return True
        except Exception as e:
            print(f"Error writing CSV file {self.filepath}: {e}")
            return False