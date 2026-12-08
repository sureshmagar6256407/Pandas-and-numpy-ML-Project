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
        print(self.df.info())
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
             "TotalCharges" : self.df["TotalCharges"].mean()} , 
            inplace= True 
        )




def main () :  
    df   = pd.read_csv("telecom_customer_churn_advanced.csv",encoding="latin1")
    t1  = Telecome(df)
    t1.understandingCsv()
    t1.DataCleaning()


if __name__ == "__main__" : 
    main()
         

