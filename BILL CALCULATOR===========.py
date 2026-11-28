# ======BILL CALCULATOR===========
unit=int(input(" enter your unit: "))
unit_price= unit*40

if unit >500:
    print ("Your units are more than 500 so 1000 charges are added")
    additional_cost =  unit_price + 1000
    print(f"Your bill is:{additional_cost:,}")
else:
    print(f"Your bill is:{unit_price:,}")  
