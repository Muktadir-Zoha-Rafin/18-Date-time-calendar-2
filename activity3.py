def hotel_cost(nights) :
    return 140 * nights
def plane_ride (city):
    if "Dhaka"==city:
        return 200
    elif "Shylet"==city:
        return 115
    elif "Chittagong"==city:
        return 300
    elif "Rangpur"==city:
        return 275
def rental_car(days):
    if days>=7:
        return 30 * days - 35
    elif days>=3:
        return 30 * days - 15
    else:
        return 40* days
    
def trip_cost (city , days , spending_money):
     return rental_car(days) + hotel_cost(days)+ plane_ride (city)+ spending_money
print("Cost of plane ride : " ,plane_ride("Chittagong"))
print("Cost of car rental : " ,rental_car(6))
print("Cost of hotel cost  : " , hotel_cost(7))