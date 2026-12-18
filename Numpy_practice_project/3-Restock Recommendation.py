import numpy as np 

class RestockRecommendation  : 
    def __init__ (self,bookings , available_rooms , room_price,maintenance_cost,minimum_available) : 
        self.bookings = bookings 
        self.available_rooms  = available_rooms  
        self.room_price = room_price  
        self.maintenance_cost = maintenance_cost  
        self.minimum_available = minimum_available 







def main(): 
    bookings = np.array([
        [20, 25, 22, 28, 30, 26, 32],
        [15, 18, 20, 22, 25, 23, 27],
        [35, 38, 40, 42, 45, 43, 48],
        [10, 12, 15, 18, 20, 19, 22],
        [28, 30, 32, 35, 38, 40, 42],
        [ 8, 10, 12, 14, 15, 16, 18]
    ])
    
    available_rooms = np.array([
        [30, 25, 28, 22, 20, 24, 18],
        [35, 32, 30, 28, 25, 27, 23],
        [15, 12, 10,  8,  5,  7,  2],
        [40, 38, 35, 32, 30, 31, 28],
        [22, 20, 18, 15, 12, 10,  8],
        [42, 40, 38, 36, 35, 34, 32]
    ])
    
    room_price = np.array([5000, 3500, 8000, 2500, 6000, 2000])
    
    maintenance_cost = np.array([
        [500, 450, 400, 550, 600, 500, 450],
        [300, 350, 320, 400, 380, 360, 340],
        [800, 750, 900, 850, 950, 900, 1000],
        [200, 250, 220, 280, 300, 270, 260],
        [600, 650, 620, 700, 750, 720, 680],
        [150, 180, 160, 200, 220, 190, 210]
    ])
    
    minimum_available = np.array([10, 12, 5, 15, 8, 20])  

    RR  = RestockRecommendation(bookings , available_rooms , room_price , maintenance_cost , minimum_available)
    
    
    
if __name__ == "__main__" : 
    main()