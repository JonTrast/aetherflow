import typer
from aetherflow.ingest import Ingestor
from aetherflow.transform import Transformer
from aetherflow.query import QueryEngine
from aetherflow.visualize import Visualizer

app = typer.Typer()
ingestor = Ingestor()
transformer = Transformer()
query_engine = QueryEngine()
visualizer = Visualizer()

@app.command()
def ingest(path: str):
    ingestor.load(path)
    typer.echo(f"Data loaded from {path}")

@app.command()
def transform(operation: str, column: str, value: str = None):
    transformer.apply(ingestor.data, operation, column, value)
    typer.echo(f"Transformation '{operation}' applied on {column}")

@app.command()
def query(expression: str):
    result = query_engine.filter(ingestor.data, expression)
    typer.echo(f"Query result:\n{result}")

@app.command()
def visualize(output: str = "visual.png"):
    visualizer.plot(ingestor.data, output)
    typer.echo(f"Visualization saved to {output}")
