import numpy as np  

class Warehouse : 
    pass 


def main () : 
    import numpy as np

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

if __name__ == "__main__" : 
    main()

