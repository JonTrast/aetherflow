class Transformer:
    def apply(self, df, operation, column, value=None):
        if df is None:
            raise ValueError("No data loaded.")
        if operation == "fillna":
            df[column] = df[column].fillna(value)
        elif operation == "dropna":
            df.dropna(subset=[column], inplace=True)
        elif operation == "scale":
            df[column] = df[column] / df[column].max()
        else:
            raise ValueError("Unknown operation")
