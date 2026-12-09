import numpy as np  

class Warehouse : 
    def __init__(self , stock , sales,restock , price , minimum_stock):
        self.stock = stock  
        self.sales  = sales  
        self.restock  = restock  
        self.price  = price  
        self.minimum_stock  = minimum_stock  

    def SalesAnalysis (self) : 
        self.EP_TUS   =  np.sum(self.sales , axis= 1 , keepdims= True)
        print(f"Every product total units sales is : \n {self.EP_TUS}")  

        self.EP_ADS  = np.mean(self.sales ,axis=   0 , keepdims= True)
        print(f"Every Product Average Daily sales is : {self.EP_ADS}")

        three =  np.argmax(self.EP_TUS)
        print(F"highest sales product is : {three}")

        ED_TS = np.sum(self.sales , axis= 0 , keepdims= True)
        print(f"Every day total sales is : {ED_TS} ")

        five  = np.sum(self.sales)å
        print(f"product total units sales is : {five}")

        self.EP_TR  = self.EP_TUS * self.price.reshape(-1,1)
        print(f"Every product total revenue is : \n {self.EP_TR}")

        seven  = np.argmax(self.EP_TR)
        print(f"Highest revenue generate product is : {seven}")
        print()

    def InventoryAnalysis (self) : 
        self.EP_AS  = np.mean(self.stock , axis= 1 , keepdims= True)
        print(f"Every product average stock is  : \n {self.EP_AS}")

        mini  = np.min(self.stock ,axis= 1 , keepdims= True)
        print(f"Every product minimum stock is : \n {mini}")

        maxi = np.max(self.stock , axis= 1 , keepdims= True)
        print(f"Every product maximum stock is : \n {maxi}")  

        self.last_day_stock  = self.stock[  : , -1]
        print(f"every prdouct last day stock is :{self.last_day_stock}")  

        # eleven   = question is uncear  

        twelve  = self.stock [   :  , 0 ]    - self.last_day_stock
        print(f"stock depletion : {twelve}") 

        #twelve   = How to get i don't kwno   
        print() 

    def AdvancedNumpy (self) :  
        cond  =  [ 
            self.stock <=self.minimum_stock.reshape (-1,1)  , 
            self.stock <= self.minimum_stock.reshape(-1,1) * 1.5 
        ]
        choice = ["Critical" , "Low"]
        fourteen  = np.select(cond , choice , default= "Healthy")
        print(f"Inventory classification :  \n {fourteen}" )   

        fifteen  = np.where (self.last_day_stock < self.minimum_stock)
        print(fifteen)

        self.sixteen = np.std(self.sales , axis= 1 , keepdims= True)
        print(self.sixteen)

        low_stock_positions = np.argwhere(self.stock < 100)
        print(f"Product/day positions with stock below 100: ")
        print(low_stock_positions)  

        eighteen  = self.EP_TR  - self.EP_AS
        print(f"sales revenue and average stock's ration is : {eighteen} \n ")  
        print()

    def RealWorld(self) :  
        nineteen = np.flatnonzero(self.last_day_stock < self.minimum_stock)
        if nineteen.size:
            print("Products needing immediate restock (product number: current stock, minimum stock):")
            for product in nineteen:
                print(f"Product {product + 1}: {self.last_day_stock[product]}, minimum {self.minimum_stock[product]}")
        else:
            print("No products need immediate restocking.")

        warehouse_report = np.column_stack((
            self.EP_TUS.ravel(),
            np.mean(self.sales, axis=1),
            self.EP_TR.ravel(),
            self.last_day_stock,
            self.minimum_stock,
            self.stock[:, 0] - self.last_day_stock,
            self.sixteen.ravel()
        ))
        print("Final warehouse report (total sales, average daily sales, total revenue, final stock, minimum stock, stock depletion, sales standard deviation):")
        print(warehouse_report)

        




        


def main () : 

# Daily available stock
    stock = np.array([
        [500, 450, 420, 380, 350, 300, 270],
        [300, 280, 250, 220, 200, 180, 150],
        [800, 780, 750, 730, 700, 680, 650],
        [200, 180, 150, 130, 100,  80,  50],
        [600, 580, 560, 530, 500, 470, 440],
        [150, 130, 110,  90,  70,  50,  30]
    ])

    # Units sold each day
    sales = np.array([
        [50, 30, 40, 35, 50, 30, 30],
        [20, 30, 30, 20, 20, 20, 30],
        [20, 30, 20, 30, 20, 20, 30],
        [20, 30, 20, 30, 20, 20, 30],
        [20, 20, 30, 30, 30, 30, 30],
        [20, 20, 20, 20, 20, 20, 20]
    ])

    # Units restocked each day
    restock = np.array([
        [0, 0, 50, 0, 0, 0, 0],
        [0, 0, 0, 0, 50, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 50, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0]
    ])

    # Selling price of each product
    price = np.array([1200, 2500, 800, 5000, 1500, 3000])

    # Minimum stock required for each product
    minimum_stock = np.array([200, 120, 300, 100, 250, 80]) 

    w  = Warehouse(stock , sales , restock , price , minimum_stock)
    w.SalesAnalysis()
    w.InventoryAnalysis()
    w.AdvancedNumpy()
    w.RealWorld()

if __name__ == "__main__" : 
    main()

