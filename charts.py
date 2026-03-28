import matplotlib.pyplot as plt


def format_label(col_name):
    """
    convert column names to readable labels
    example:
    order_dow → Order Dow
    num_orders → Num Orders
    reorder_rate → Reorder Rate
    """
    return col_name.replace("_", " ").title()



def create_chart(df):

    # need at least 2 columns to visualize
    if df.shape[1] < 2:
        return None

    x_col = df.columns[0]
    y_col = df.columns[1]

# smaller chart size
    fig = plt.figure(figsize=(6,4))
    
    fig = plt.figure()

    # determine chart type dynamically
    if df[y_col].dtype in ["int64", "float64"]:

        # sort for better visualization
        df = df.sort_values(by=y_col, ascending=False)

        plt.bar(df[x_col].astype(str), df[y_col])

        plt.xlabel(format_label(x_col))
        plt.ylabel(format_label(y_col))

        plt.title(f"{format_label(y_col)} by {format_label(x_col)}")

        plt.xticks(rotation=45)

    plt.tight_layout()

    return fig