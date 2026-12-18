
import pandas as pd
import numpy as np

class Ecommerce:
    def __init__(self, df):
        self.df = df

    def data_understanding(self):
        print("========== DATA UNDERSTANDING ==========")
        print(self.df.head(5))
        print("\n--- Info ---")
        print(self.df.info())
        print("\n--- Describe ---")
        print(self.df.describe())
        print(f"\nShape: {self.df.shape}\n")

    def data_cleaning(self):
        print("================ DATA CLEANING =================")
        print(f"Duplicated rows before: {self.df.duplicated().sum()}")
        self.df.drop_duplicates(inplace=True)
        print(f"Duplicated rows after: {self.df.duplicated().sum()}\n")

        id_cols = ["OrderID", "CustomerID"]
        str_cols = [col for col in self.df.select_dtypes(include=["object", "string"]).columns if col not in id_cols]

        for col in str_cols:
            self.df[col] = self.df[col].astype("string").str.strip().str.title()
            self.df[col] = self.df[col].replace(["Nan", "None", ""], pd.NA)

        self.df["PaymentMethod"] = self.df["PaymentMethod"].replace({
            "Esewa": "eSewa",
            "Cod": "COD"
        })

        self.df["OrderDate"] = pd.to_datetime(self.df["OrderDate"], errors="coerce")

        num_cols = ["Units", "UnitPrice", "DiscountPercent", "ShippingFee", "OrderAmount", 
                    "PromisedDeliveryDays", "ActualDeliveryDays", "DeliveredOnTime", "CustomerRating"]
        for col in num_cols:
            self.df[col] = pd.to_numeric(self.df[col], errors="coerce")

        self.df.loc[self.df["Units"] < 0, "Units"] = 0
        self.df.loc[self.df["ShippingFee"] < 0, "ShippingFee"] = 0
        self.df.loc[self.df["DiscountPercent"] > 100, "DiscountPercent"] = 0

        self.df["CustomerRating"] = self.df["CustomerRating"].clip(lower=1, upper=5)

        discounted_price = self.df["Units"] * self.df["UnitPrice"] * (1 - self.df["DiscountPercent"] / 100)
        self.df["OrderAmount"] = (discounted_price + self.df["ShippingFee"]).round(2)

        self.df.fillna({
            "City": "Unknown",
            "PaymentMethod": "Unknown",
            "ReturnReason": "Not Returned",
            "CancellationReason": "Not Cancelled"
        }, inplace=True)

        # डेलिभर भएका अर्डरहरूमा मात्र ActualDeliveryDays र CustomerRating को खाली ठाउँ भर्ने
        delivered_mask = self.df["OrderStatus"].isin(["Delivered", "Returned"])
        median_days = self.df.loc[delivered_mask, "ActualDeliveryDays"].median()
        mean_rating = round(self.df.loc[delivered_mask, "CustomerRating"].mean(), 1)

        self.df.loc[delivered_mask, "ActualDeliveryDays"] = self.df.loc[delivered_mask, "ActualDeliveryDays"].fillna(median_days)
        self.df.loc[delivered_mask, "CustomerRating"] = self.df.loc[delivered_mask, "CustomerRating"].fillna(mean_rating)
        self.df["DeliveredOnTime"] = self.df["DeliveredOnTime"].fillna(0)

        print("Missing values after cleaning:")
        print(self.df.isnull().sum())
        print()

    def business_performance(self):
        print("=========== BUSINESS PERFORMANCE ===============")

        valid_orders = self.df[self.df["OrderStatus"] != "Cancelled"]

        total_orders = self.df["OrderID"].nunique()
        total_sales = valid_orders["OrderAmount"].sum()  

        print(f"Total Orders (All): {total_orders}")
        print(f"Total Valid Sales (Excluding Cancelled): Rs. {total_sales:,.2f}")

        highest_sales_cat = valid_orders.groupby("ProductCategory")["OrderAmount"].sum().idxmax()
        print(f"Highest Sales Category: {highest_sales_cat}")

        highest_city_order = self.df["City"].value_counts().idxmax()
        print(f"Highest Order City: {highest_city_order}")

        most_used_channel = self.df["SalesChannel"].value_counts().idxmax()
        print(f"Most Popular Sales Channel: {most_used_channel}")

        most_used_payment = self.df["PaymentMethod"].value_counts().idxmax()
        print(f"Most Popular Payment Method: {most_used_payment}")


def main():
    file_path = "/Users/sureshpun/Documents/Programming folder/Pandas-and-numpy-ML-Project/Pandas_practice_project/ecommerce_order_fullfillment/ecommerce_order_fulfillment_advanced.csv"
    df = pd.read_csv(file_path)

    e1 = Ecommerce(df)
    e1.data_understanding()
    e1.data_cleaning()
    e1.business_performance()

if __name__ == "__main__":
    main()
