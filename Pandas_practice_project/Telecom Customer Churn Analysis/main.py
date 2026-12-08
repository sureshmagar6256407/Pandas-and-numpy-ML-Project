import pandas as pd  


class Telecome : 
    def __init__(self , df): 
        self.df  = df  

    def understandingCsv (self) : 
        "-------------- understanding the csv data -------------"   
        print(self.df.head(10))
        print()
        print(self.df.tail(10))
        print()
        self.df.info()
        print()
        print(self.df.describe())
        print()
        print(self.df.columns)
        print(self.df.shape) 
        print()

    def  DataCleaning (self) :
        "------------Phase1  : Data cleaning-----------"
        #making the positive
        self.df["MonthlyCharges"]  = self.df["MonthlyCharges"].abs()  

        #making the invalid value correct
        num_cols   = self.df.select_dtypes (include=["number"]).columns
        for col in num_cols : 
            self.df[col] = pd.to_numeric(self.df[col] , errors="coerce")

        string_cols  = self.df.select_dtypes(include=["string" , "object"]).columns
        for col in string_cols : 
            self.df[col]   = self.df[col].str.strip().str.title()   


        #Droping the duplicated value 
        self.df.drop_duplicates(inplace= True)

        #Filling the null vale 
        self.df.fillna( 
            {"Partner" : "Unknown"
             ,"InternetService" :"Unknown" , 
             "PaymentMethod" :"Unknown" , 
             "TotalCharges" : 0} , 
            inplace= True 
        )

    def EDA (self) : 
        churn_yes  = self.df.loc[self.df["Churn"] == "Yes" , "CustomerID"].count()  
        print(f"churn yes customer count is : {churn_yes}")        
        total_customers = self.df.shape[0]
        churn_yes_perce = (churn_yes / total_customers * 100) if total_customers else 0
        print(f"Churn yes rate: {churn_yes_perce:.2f}%")
    

        churn_no  = self.df.loc[self.df["Churn"] == "No" ,"CustomerID"].count()
        print(f"Churn  No custoemr count is : {churn_no}")
        churn_no_perce   = (churn_no / total_customers * 100) if total_customers else 0
        print(f"churn no rate : {churn_no_perce:.2f}%")

        contract_summary = self.df.groupby("Contract").agg(
            customer_count=("CustomerID", "count"),
            churned_customers=("Churn", lambda churn: (churn == "Yes").sum()),
        )
        contract_summary["churn_percentage"] = (
            contract_summary["churned_customers"]
            / contract_summary["customer_count"]
            * 100
        )
        print(f"Customer count and churn percentage by contract type:\n{contract_summary}")

        payment_summary = self.df.groupby("PaymentMethod").agg(
            customer_count=("CustomerID", "count"),
            churned_customers=("Churn", lambda churn: (churn == "Yes").sum()),
        )
        payment_summary["churn_percentage"] = (
            payment_summary["churned_customers"]
            / payment_summary["customer_count"]
            * 100
        )
        print(f"Customer count and churn percentage by payment method:\n{payment_summary}")

        





def main () :  
    df   = pd.read_csv("telecom_customer_churn_advanced.csv",encoding="latin1")
    t1  = Telecome(df)
    t1.understandingCsv()
    t1.DataCleaning()  
    t1.EDA()


if __name__ == "__main__" : 
    main()
         