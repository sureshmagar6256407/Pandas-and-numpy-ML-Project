import pandas as pd 


class Ecommerce : 
    def __init__ (self, df) : 
        self.df = df 


def main () : 
    df = pd.read_csv("/Users/sureshpun/Documents/Programming folder/Pandas-and-numpy-ML-Project/Pandas_practice_project/ecommerce_order_fullfillment/ecommerce_order_fulfillment_advanced.csv")  

    e1 = Ecommerce(df)

if __name__ == "__main__" : 
    main()