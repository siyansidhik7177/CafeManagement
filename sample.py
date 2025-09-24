menu = {"tea" : {"price" : 10, "stock": 10},
        "coffie" : {"price" : 20, "stock" : 12},
        "boost" : {"price" : 20, "stock": 10},
        "burger" : {"price": 50, "stock": 8},
        "pizza" : {"price" : 70, "stock": 4},
        "sandwich" : {"price" : 35, "stock": 10}}
def Cafe_menu():
    print("---------MENU----------")
    for i in menu:
        
        print(i,menu[i]["price"])
    print("-----------------------")
Cafe_menu()
choice = True
cart={}
def User_orders():
    order=(input("which product do you need ? "))

    if order in menu:
        
        qnt=int(input("enter the quantity : "))
    
        if order not in cart:
    
        
            if qnt <= menu[order]["stock"]:
            
                cart[order] = qnt
                menu[order]["stock"]-=qnt
        
            else:
            
                print("sorry not enough stock available")
                
        else:
            
        
            if qnt <= menu[order]["stock"]:
            
                cart[order]+=qnt
                menu[order]["stock"]-=qnt
                
            else:
                print("sorry not enough stock available")
     
    else:
    
        print("item not available")
        
User_orders()

def View_cart():
    
    print("---------your cart-----------")
    for i in cart:
        print(i,cart[i])
    print("-----------------------------")
    
def Edit_cart():
    
    edit=(input("do you want to make any changes in your cart (yes/no) : ")).lower()
    if (edit == "yes"):

        pref=(input("do you want to update quantity or remove any item from the cart (update/remove) : ")).lower()
        if pref== "update":
        
            item=(input("enter the name of item that you want to update the quantity : "))
            if item in cart:
                new_qnt=(int(input("enter the total quantity you need : ")))
        
                menu[item]["stock"]+=cart[item]
        
                if new_qnt<= menu[item]["stock"]:
            
                    cart[item]=new_qnt
                    menu[item]["stock"]-=new_qnt
                    
                    Edit_cart()
                else:
                    print("not enough stock for that quantity")
                    
                    Edit_cart()
            else:
                print("invalid input")
                View_cart()
                Edit_cart()
        elif pref == "remove":
            
            rem_item=(input("enter the name of the item that you want to remove : ")).lower()
            
            if rem_item in cart:
                
                menu[rem_item]["stock"]+=cart[rem_item]
                
                del cart[rem_item]
                
                View_cart()
                Edit_cart()
            else:
                print("invalid input")
                Edit_cart()
    else:
        bill()
 
def bill():
    total=0
    print("-----------Your bill-----------")
    for i in cart:
        price=menu[i]["price"]
        qunt= cart[i]
        item_total=price*qunt
        print(f"{i} x {qunt} = {item_total}")  
        total+=item_total
    print("-------------------------------")
    print(f"TOTAL AMOUNT = {total}")              
    print("-------------------------------")
    print("            thankyou           ")        
                     
while (choice ==True):
    
    usr=(input("do you want anything more (yes/no): "))


    if usr == "no":
    
        choice=False
        View_cart()
        Edit_cart()
        
    else:
        Cafe_menu()
    
        User_orders()
         