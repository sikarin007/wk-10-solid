import csv
from interfaces.data_source import ILogSource

class CsvLogSource(ILogSource):
    """
    CsvLogSource reads logs from a CSV file.
    This class is created for the OCP challenge, conforming to Open/Closed Principle
    by extending the system with a new log source without modifying the existing FileLogSource.
    """
    def __init__(self, file_path: str):
        self.file_path = file_path

    def get_logs(self) -> list[str]:
        logs = []
        try:
            with open(self.file_path, mode='r', encoding='utf-8') as file:
                reader = csv.reader(file)
                for row in reader:
                    logs.append(", ".join(row))
        except FileNotFoundError:
            logs.append(f"Error: CSV file not found at {self.file_path}")
        return logs
