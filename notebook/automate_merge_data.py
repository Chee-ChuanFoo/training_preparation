import pandas as pd

def load_data():
    df_sales = pd.read_csv("../datasets/sales_data.csv")
    df_customer = pd.read_csv("../datasets/customer_data.csv")
    df_product = pd.read_csv("../datasets/product_catalog.csv")
    return df_sales, df_customer, df_product

def merge_sales_customer_product(df_sales, df_customer, df_product):
    sales_with_customers = pd.merge(
        df_sales,
        df_customer,
        on='customer_id',
        how='inner'
    )
    sales_complete = pd.merge(
        sales_with_customers,
        df_product[['product_id', 'product_name', 'category']],
        on='product_id',
        how='inner'
    )
    return sales_complete

def export_data(df_to_export, file_name):
    df_to_export.to_csv(f"../datasets/{file_name}", index=False)

def main():
    df_sales, df_customer, df_product = load_data()
    sales_complete = merge_sales_customer_product(df_sales, df_customer, df_product)
    export_data(sales_complete, "sales_complete.csv")

if __name__ == "__main__":
    main()