import pandas as pd

class Ingestor:
    def __init__(self):
        self.data = None

    def load(self, path: str):
        if path.endswith('.csv'):
            self.data = pd.read_csv(path)
        elif path.endswith('.json'):
            self.data = pd.read_json(path)
        elif path.endswith('.xlsx'):
            self.data = pd.read_excel(path)
        else:
            raise ValueError("Unsupported file format")
