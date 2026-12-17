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
        print(f"missing values are : {self.df.isna().sum()}")
        print()  

        #making the format correctly  
        str_cols = self.df.select_dtypes (include =["object" , "string"]).columns  
        for col  in str_cols : 
            self.df[col]  = self.df[col].str.strip().str.lower()       

        #making the intger correctly  
        num_col = self.df.select_dtypes (include = ["number"]).columns  
        for col in num_col : 
            self.df[col] = pd.to_numeric(self.df[col] , errors="coerce")
        


def main () : 
    df = pd.read_csv("/Users/sureshpun/Documents/Programming folder/Pandas-and-numpy-ML-Project/Pandas_practice_project/ecommerce_order_fullfillment/ecommerce_order_fulfillment_advanced.csv")  

    e1 = Ecommerce(df) 
    e1.data_understanding()
    e1.data_cleaning()

if __name__ == "__main__" : 
    main()

