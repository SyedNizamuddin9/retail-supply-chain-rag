

def row_to_text(row):
    """
    Converts one row of store sales data into a natural language sentence.
    """
    sentence = (
        f"In {row['month']}, "
        f"store {row['store']} sold {row['sales']} units "
        f"of article {row['article']} "
        f"and had {row['stock_out']} stock-out events."
        f" Reason for stock out {row['reason']}."
    )
    return sentence
