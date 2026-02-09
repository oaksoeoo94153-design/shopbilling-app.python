from colorama import Fore, Style, init


#items = ["MacBook", "iPad", "iPhone", "Apple Pencil", "AirPod"]
print("-------wellcome to the apple store-------")
print("stock list- macbook,ipad,iphone,applepencil,airpod")
print("\033[92mဘယ်ပစ္စည်းဝယ်ဝယ် 10% discount ရှိသည်။\033[0m")
userchoice=input(" which one do you want to buy:")
if userchoice==("macbook"):
            print("Macbook instock list- m2,m4 today have")
            print("M2---price-$450","M4---price-$600")
            modelchoice=input("which model do you want")

            if modelchoice=="M2":
                original_price = 450
            elif modelchoice== "M4":
                original_price = 600
            else:
                original_price =0  
            if original_price > 0:
                 discount  = original_price * 0.1
                 final_price =original_price-discount
                 print("--- you order is ready---") 
                 print(f"final price after discount is - ${final_price}")
            comfirm = input("do you want to order?(yes/no):")
            if comfirm=="yes":
                 print(f"{Fore.CYAN}You order confirmed✅✅")
elif userchoice==("ipad"):
            print("ipad instock list- ipad m2, m2 pro today have")
            print (" ipad m2= price$400 , ipad m2 pro = price $650")
            modelchoice=input("which one do u want to order ")
            if modelchoice=="ipadm2":
             original_price=400
            elif modelchoice=="ipad m2 pro":
                original_price=650
            else:
                original_price =0  
            if original_price > 0:
                 discount  = original_price * 0.1
                 final_price =original_price-discount
                 print("--- you order is ready---") 
                 print(f"final price after discount is - ${final_price}")
            comfirm = input("do you want to order?(yes/no):")
            if comfirm=="yes":
                 print(f"{Fore.CYAN}You order confirmed✅✅")
elif userchoice==("iphone"):
            print("instock list iphone 17, iphone 17 air, iphone 17 pro, iphone 17pro max")
            print("iphone 17= price$799, iphone 17air= price$999,ipone 17pro= price $1099,iphone 17promax=price$1,199")
            modelchoice=input ("which model do u want to buy")
            if modelchoice=="17":
                  original_price=799
            elif modelchoice=="17air":
                  original_price=999
            elif modelchoice=="17pro":
                  original_price=1099
            elif modelchoice=="17promax":
                  original_price=1199
            else:
                  original_price=0
            if      original_price>0:
                 discount=original_price*0.1
                 final_price= original_price-discount
                 print("--- you order is ready---") 
                 print(f"final price after discount is - ${final_price}")
            comfirm = input("do you want to order?(yes/no):")
            if comfirm=="yes":
                 print(f"{Fore.CYAN}You order confirmed✅✅")
elif userchoice==("apple pencil"):
            print("apple pencil(pro$129),apple pencil(2nd Generation$129),apple pencil ( 1st Generation$99)")
            print("pencil pro,2nd gen, 1st gen")
            modelchoice=input("which model do u want to buy")
            if modelchoice=="pencil pro":
                  original_price=129
            elif modelchoice=="2nd gen":
                  original_price=129
            elif modelchoice=="1st gen":
                  original_price=99
            else:
                  original_price=0
            if original_price>0:
                  discount=original_price*0.1
                  final_price=original_price-discount
                  print("--- you order is ready---") 
                  print(f"final price after discount is - ${final_price}")
            comfirm = input("do you want to order?(yes/no):")
            if comfirm=="yes":
                 print(f"{Fore.CYAN}You order confirmed✅✅")
elif userchoice==("airpod"):
            print("airpod4-($129),airpod3 pro -($249),airpod3 -($169),airpod2-($129)")
            modelchoice=("which model do u want to buy")
            if modelchoice=="airpod4":
                  original_price=129
            elif modelchoice=="airpod3 pro":
                  original_price=249
            elif modelchoice=="airpod3":
                  original_price=169
            elif modelchoice=="airpod2":
                    original_price=129
            else:
                  original_price=0
            if     original_price>0:
                  discount=original_price*0.1
                  final_price=original_price-discount
                  print("--- you order is ready---") 
                  print(f"final price after discount is - ${final_price}")
            comfirm = input("do you want to order?(yes/no):")
            if comfirm=="yes":
                 print(f"{Fore.CYAN}You order confirmed✅✅")
print(f"{Fore.CYAN}{Style.BRIGHT}please check your order list ✔️") 
items = {
    "macbookm2":405,
    "macbookm4":540,
    "ipadm2":360,
    "ipadm2pro":585,
    "iphone17":719,
    "iphone17air":899,
    "iphone17pro":989,
    "iphone17promax":1079,
    "apple pencil pro":116,
    "apple pencil 2st gen":116,
    "apple pencil 1st gen":90,
    "airpod4":116,
    "airpod3pro":224,
    "airpod3":152,
    "airpod2":116
}
total = 0
cart = []

print("\n--- Available Items ---")
for name, price in items.items():
    print(f"{name} : {price} USD")

while True:
    choice = input("\nEnter item name (or type 'done' to finish): ").lower()

    if choice == "done":
        break

    if choice in items:
        total += items[choice]
        cart.append(choice)
        print(f"✅ Added {choice} ({items[choice]} USD)")
    else:
        print("❌ Item not found, try again")

print("\n🛒 Your Order List")
for item in cart:
    print(f"- {item} : {items[item]} USD")
    print(f"\n💰 Total Amount = {total} USD")
print("order completed")


