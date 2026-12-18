import pandas as pd  

class Ecommerce : 
    def __init__ (self, df) :

        self.df =df

    def data_understanding(self) : 
        print(self.df.head(10))  
        print()
        print(self.df.tail(10))  
        print()
        print(self.df.describe())
        print()
        print(self.df.info()) 
        print()
        print(self.df.shape)  
        print()
        print(self.df.columns)  
        print() 

    def  data_cleaning (self) :   
        print(f"checking the duplicated value : {self.df.duplicated().sum()}")
        self.df.drop_duplicates(inplace= True)
        print(f"after droping the duplicated value : {self.df.duplicated().sum()}")
        print()
        print(f"missing values are : {self.df.isnull().sum()}")
        print()  

        #making the format correctly  
        str_cols = self.df.select_dtypes (include =["object" , "string"]).columns  
        for col  in str_cols : 
            self.df[col]  = self.df[col].astype("string").str.strip().str.capitalize()       

        #making the intger correctly  
        num_col = self.df.select_dtypes (include = ["number"]).columns  
        for col in num_col : 
            self.df[col] = pd.to_numeric(self.df[col] , errors="coerce")  

        self.df.loc[self.df["Units"] < 0  , "Units" ]   =  0  
        self.df.loc[self.df["ShippingFee"] < 0,"ShippingFee"]  =  0   
        self.df.loc[self.df["DiscountPercent"] > 100 , "DiscountPercent"] = 0        

        self.df.fillna ( 
            {"City" : "Unknown" ,
            "PaymentMethod" : "Unknown",  
            "ActualDeliveryDays" : self.df["ActualDeliveryDays"].median()  ,
            "DeliveredOnTime" : 0    , 
            "CustomerRating" : round(self.df["CustomerRating"].mean() , 0) , 
            "ReturnReason" : "Unknown" , 
            "CancellationReason" : "Unknown"}   , 
            inplace = True   
        )  
        

        print(f"after filling the missing values :  \n {self.df.isnull().sum().sum()}" )

    def business_performance(self) : 
        total_orders = self.df["OrderID"].nunique()

        if "TotalAmount" in self.df.columns:
            total_sales = self.df["TotalAmount"].sum()
        elif {"Units", "UnitPrice", "DiscountPercent", "ShippingFee"}.issubset(self.df.columns):
            discounted_sales = (
                self.df["Units"]
                * self.df["UnitPrice"]
                * (1 - self.df["DiscountPercent"] / 100)
            )
            total_sales = (discounted_sales + self.df["ShippingFee"]).sum()
        else:
            total_sales = 0

        print(f"Total orders: {total_orders}")
        print(f"Total sales: {total_sales:,.2f}")

        




def main () : 
    df = pd.read_csv("/Users/sureshpun/Documents/Programming folder/Pandas-and-numpy-ML-Project/Pandas_practice_project/ecommerce_order_fullfillment/ecommerce_order_fulfillment_advanced.csv")  

    e1 = Ecommerce(df) 
    e1.data_understanding()
    e1.data_cleaning()
    e1.business_performance()

if __name__ == "__main__" : 
    main()

