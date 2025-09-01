import matplotlib.pyplot as plt

class Visualizer:
    def plot(self, df, output_path):
        if df is None:
            raise ValueError("No data to visualize.")
        plt.figure(figsize=(10, 6))
        df.hist(figsize=(10, 6))
        plt.tight_layout()
        plt.savefig(output_path)
