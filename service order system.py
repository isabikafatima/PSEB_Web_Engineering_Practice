print("Service Order System")

name= input("Enter your name: ")
area= input("Enter your area: ")
phone= input("Enter your Phone Number: ")
hours= int(input("Enter the hours required for service: "))

clean_phone =phone.replace("-","").replace(" ","")

while len(clean_phone) != 11 or not clean_phone.isdigit():
    print ("Invalid phone number! Phone number must be 11 digits.")
    phone= input("Enter your Phone Number: ")
    clean_phone =phone.replace("-","").replace(" ","")

print("\n")
print("1. AC Service 1000, Additional Hours 800")
print("2. Carpenter 1200, Additional Hours 800")
print("3. Electrician 1500, Additonal Hours 900")


choice= input("Select Service(1, 2, or 3): ")

if choice=="1":
    basic_rate= 1000
    extra_charges=800

elif choice=="2":
    basic_rate= 1200
    extra_charges=800

elif choice=="3":
    basic_rate= 1500
    extra_charges=900

else:
    print("Invalid selection.")   


if hours<= 1:
    total_bill=basic_rate
else:
    total_bill=basic_rate + ( hours - 1) * extra_charges    



print("="*50)

print(f"Thankyou for Order {name}")
print(f"Our Representative will arrive to {area}")
print(f"Your Contact no is {clean_phone:}")
print(f"\nYour total Bill is: {total_bill:,}")

print("="*50)