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





def main () : 
    df = pd.read_csv("/Users/sureshpun/Documents/Programming folder/Pandas-and-numpy-ML-Project/Pandas_practice_project/ecommerce_order_fullfillment/ecommerce_order_fulfillment_advanced.csv")  

    e1 = Ecommerce(df) 
    e1.data_understanding()

if __name__ == "__main__" : 
    main()