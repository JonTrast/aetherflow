class QueryEngine:
    def filter(self, df, expression):
        if df is None:
            raise ValueError("No data loaded.")
        try:
            return df.query(expression)
        except Exception as e:
            raise ValueError(f"Invalid query: {e}")
