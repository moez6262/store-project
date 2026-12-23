import json
import os

class Product:
    def __init__(self, name, price, quantity):
        
        if price <= 0:
            raise ValueError("Invalid price")
        
        if quantity < 0:
            raise ValueError("Invalid quantity")
                   
        self.name = name
        self.price = price
        self.quantity = quantity
    
    def show_info(self):
        print(f"name: {self.name}")
        print(f"price: {self.price}")
        print(f"quantity: {self.quantity}") 

    
    def add_stock(self, amount):
        if amount <= 0:
            print("Invalid amount")
            return False

        self.quantity += amount
        return True
            

    def sell(self, amount): #وضیفه این تابع این است که موجودی محصول را کم کند و نتیجه را اعلام کند 
        if amount <= 0:
            print("Invalid amount")
            return False
        
        elif amount <= self.quantity:
            self.quantity -= amount
            return True
        
        else:
            return False
         

class Store:
    def __init__(self):
        self.products = []
        self.sales = []  

    def add_product(self, product):
        existing_product = self.find_product(product.name) #بررسی تکراری نبودن محصول 

        if existing_product:
            print("Product already exists")
            return
        
        self.products.append(product)
        
        if not self.save_data():
            self.products.remove(product)
            print("Product addition failed")
            return
        
        print("Product added successfully")

    
    def show_products(self):
        if not self.products:
            print("the store is empty")
            return

        for product in self.products:
            product.show_info()
            print("--------------")

    def find_product(self, name):
        for product in self.products:
            if product.name == name:
                return product
        return None    

    def search_product(self, name):
        product = self.find_product(name)

        if product:
            product.show_info()
        else:
            print("product not found") 

    def update_price(self, name, new_price):
        if new_price <= 0:
            print("Invalid price")
            return
        product = self.find_product(name)

        if not product:
            print("Product not found")
            return
        
        old_price = product.price

        product.price = new_price

        if not self.save_data():
            product.price = old_price
            print("Price update failed")
            return

        print("Price update successfully")

            
    def update_stock(self, name, new_quantity):
        if new_quantity < 0:  #اعتبار سنجی مقدار جدید موجودی 
            print("Invalid quantity")
            return 
        product = self.find_product(name)

        if not product:
            print("product not found")
            return

        old_quantity = product.quantity

        product.quantity = new_quantity

        if not self.save_data():
            product.quantity = old_quantity
            print("quantity update failed")
            return

        print("Quantity updated successfully")

    
    def restock_product(self, name, amount):
        product = self.find_product(name) 

        if not product:
            print("product not found")
            return   

        old_quantity = product.quantity

        if not product.add_stock(amount):
            return

        if not self.save_data():
            product.quantity = old_quantity
            print("quantity restock failed")
            return

        print("Quantity restock successfully")
         

    def delete_product(self, name):
        product = self.find_product(name)

        if not product:
            print("product not found")
            return

        backup_product = product

        self.products.remove(product) 

        if not self.save_data():
            self.products.append(backup_product)
            print("product deletion failed")
            return
        
        print("product deleted successfully")    

    def sell_product(self, name, amount): #وضیفه اش مدیریت کل عملیات فروش است
        product = self.find_product(name) 

        if not product:
            print("Product not found")
            return False   

        if amount <= 0:
            print("Invalid amount")
            return False

        if amount > product.quantity:
            print("quantity not enough")
            return False

        old_quantity = product.quantity

        total_price = product.price * amount

        result = product.sell(amount)
        if not result:
            return False 
        
        sale = {
            "name": product.name,
            "quantity": amount,
            "total_price": total_price
        }

        self.sales.append(sale)

        if not self.save_data():
            product.quantity = old_quantity
            self.sales.pop()
            print("sale cancelled: saving failed")
            return False

        print("sale successful")
        print(f"Product: {product.name}")
        print(f"Quantity sold: {amount}")
        print(f"Total price: {total_price}")
        
        return True
        

    def show_sales(self):
        total = 0
        sales_count = 0

        if not self.sales:
            print("No sales recorded")
            return

        for sale in self.sales:
            print(f"Product: {sale['name']}")
            print(f"Quantity: {sale['quantity']}")
            print(f"Total price: {sale['total_price']}")
            print("------------------")

            total += sale["total_price"]
            sales_count += 1

        average_sale = total / sales_count    

        print(f"Total sales: {total}") 
        print(f"Number of sales: {sales_count}")
        print(f"Average sale : {average_sale}")     

    
    def save_data(self):
        print("save_data called!")

        products_data = []

        for product in self.products:
            product_data = {
                "name": product.name,
                "price": product.price,
                "quantity": product.quantity
            }
                
            products_data.append(product_data)

        data = {
            "products": products_data,
            "sales": self.sales
        }    
        
        try:    
            with open("temp.json", "w", encoding="utf-8") as file:
                json.dump(data, file, ensure_ascii=False, indent=4)
            
            os.replace("temp.json", "store_data.json") # یک فایل را جایگرین فایل دیگر میکند
            return True
        
        except (OSError, TypeError, ValueError):
            print("Failed to save store data")
            
            try:
                if os.path.exists("temp.json"): # وجود فایل یا پوشه را بررسی میکند
                    os.remove("temp.json")

            except OSError:
                print("Failed to remove temporary file")

            return False            
        

    def load_data(self):
        try:
            with open("store_data.json", "r", encoding="utf-8") as file:
                data = json.load(file)

            if not isinstance(data, dict):
                print("Invalid data format")
                return   

            if "sales" not in data or "products" not in data:
                print("Required data is missing")
                return 

            if not isinstance(data["products"], list):
                print("Products data must be a list")
                return

            if not isinstance(data["sales"], list):
                print("Sales data must be a list")
                return

            loaded_products = []
            
            for item in data["products"]:
                if not isinstance(item, dict):
                    print("Invalid product data")
                    return

                if(
                    not isinstance(item["name"], str)
                    or not item["name"].strip()
                ):
                    print("Invalid product name")
                    return
                
                if(
                    not isinstance(item["price"], (int, float))
                    or isinstance(item["price"], bool)
                    or item["price"] <= 0
                ):
                    print("Invalid product price")
                    return

                if(
                    not isinstance(item["quantity"], int)
                    or isinstance(item["quantity"], bool)
                    or item["quantity"] < 0
                ):
                    print("Invalid product quantity")
                    return
                
                product = Product(
                    item["name"],
                    item["price"],
                    item["quantity"]
                )
            
                loaded_products.append(product)
            
            

            loaded_sales = []

            for sale in data["sales"]:
                if not isinstance(sale, dict):
                    print("Invalid sale data")
                    return 
                
                if(
                    not isinstance(sale["name"], str)
                    or not sale["name"].strip()
                ):
                    print("Invalid sale name")
                    return 

                if(
                    not isinstance(sale["quantity"], int)
                    or isinstance(sale["quantity"], bool)
                    or sale["quantity"] <= 0
                ):
                    print("Invalid sale quantity")
                    return

                if(
                    not isinstance(sale["total_price"], (int, float))
                    or isinstance(sale["total_price"], bool)
                    or sale["total_price"] <= 0
                ):
                    print("Invalid sale total price")
                    return 
 
                loaded_sales.append(sale)


            self.products = loaded_products
            self.sales = loaded_sales       

                                        
        except FileNotFoundError:
            print("store data file not found")
            return 
        except json.JSONDecodeError:
            print("store data file is corrupted")
            return 
        except KeyError:
            print("Required data is missing")
            return

def main(store):
    while True:
        print("==== STORE MENU ====")
        print("1. Add product")
        print("2. Show products")
        print("3. Sell product")
        print("4. Update price")
        print("5. Update stock")
        print("6. Delete product")
        print("7. Show sales")
        print("8. Restock product")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            while True:
                name = input("Enter product name: ")

                if not name.strip():
                    print("Invalid product name")
                    continue
                
                name = name.strip()
                break
                
            while True:
                try:    
                    price = int(input("Enter product price: "))

                    if price <= 0:
                        print("Invalid price")
                        continue
                    
                    break
                
                except ValueError:
                    print("Please enter a valid price")

            while True:    
                try:
                    quantity = int(input("Enter product quantity: "))

                    if quantity < 0:
                        print("Invalid quantity")
                        continue

                    break
                
                except ValueError:
                    print("Please enter a valid quantity")
            
            new_product = Product(name, price, quantity)

            store.add_product(new_product)

        elif choice == "2":
            store.show_products()

        elif choice == "3":
            while True:
                name = input("Enter product name: ")

                if not name.strip():
                    print("Invalid product name")
                    continue

                name = name.strip()
                break

            product = store.find_product(name)

            if not product:
                print("Product not found")
                continue
            
            while True:
                try:
                    amount = int(input("Enter quantity to sell: "))

                    if amount <= 0:
                        print("Invalid amount")
                        continue
                    if amount > product.quantity:
                        print("Not enough stock")
                        continue

                    break
                
                except ValueError:
                    print("please enter a valid quantity")

            store.sell_product(name, amount) 

        elif choice == "4":
            while True:
                name = input("Enter product name: ")

                if not name.strip():
                    print("Invalid product name")
                    continue

                name = name.strip()
                break

            product = store.find_product(name)

            if not product:
                print("product not found")
                continue
                
            while True:    
                try:
                    new_price = int(input("Enter new price: ")) 

                    if new_price <= 0:
                        print("Invalid new price")
                        continue
                    
                    break

                except ValueError:
                    print("please enter a valid new price")
                    
            store.update_price(name, new_price) 

        elif choice == "5":
            while True:
                name = input("Enter product name: ")

                if not name.strip():
                    print("Invalid product name")
                    continue

                name = name.strip()
                break

            product = store.find_product(name)

            if not product:
                print("Product not found")
                continue

            while True:
                try:    
                    new_quantity = int(input("Enter new quantity: "))

                    if new_quantity < 0:
                        print("Invalid new quantity")
                        continue
                    
                    break
                
                except ValueError:
                    print("please enter a valid new quantity")

            store.update_stock(name, new_quantity) 

        elif choice == "6":
            while True:
                name = input("Enter product name: ")

                if not name.strip():
                    print("Invalid product name")
                    continue

                name = name.strip()
                break

            product = store.find_product(name)

            if not product:
                print("product not found")
                continue

            store.delete_product(name)            

        elif choice == "7":
            store.show_sales() 

        elif choice == "8":
            while True:
                name = input("Enter product name: ")  

                if not name.strip():
                    print("Invalid product name")
                    continue   
                
                name = name.strip() 
                break   

            while True:
                try:
                    amount = int(input("Enter amount: "))

                    if amount <= 0:
                        print("Invalid amount")
                        continue
                    
                    break

                except ValueError:
                    print("please enter a valid amount")

            store.restock_product(name, amount)        

        elif choice == "9":
            break

        else:
            print("Invalid choice")        






store = Store()
store.load_data()
#store.restock_product("لنت ترمز", 5)


main(store)

#store.delete_product("فیلتر کابین")
#store.update_price("فیلتر روغن", 300000)
#store.update_stock("فیلتر روغن", 30)


#new_product = Product("فیلتر هوا", 250000, 10)
#store.sell_product("فیلتر هوا", 250000, 10)
#store.add_product(new_product)
#store.show_products()
#store.show_sales()
#new_product = Product("فیلتر بنزین", 150000, 5)
#new_product = Product("فیلتر کابین", 250000, 4)

#store.add_product(new_product)
#store.show_products()
#store.show_sales()            

            

           

















#try:
#    product1 = Product("لنت ترمز", 500000, 10)
#    product2 = Product("فیلتر روغن", 200000, 22)
    
#    store = Store()
    
#    store.add_product(product1)
#    store.add_product(product2)
    
#    store.show_products()
#    store.sell_product("فیلتر روغن", 3)
    
#    print(f"Remaining stock: {product2.quantity}")
    
#    store.show_sales()

#    store.save_data()

#    import os
#    print(os.getcwd())


#except ValueError as error:
#    print(f"Error: {error}") 
    


#store.add_product(product1)
#store.sell_product("فیلتر روغن", 3)
#print(f"Remaining stock: {product1.quantity}")
#store.show_sales()

#store.update_stock("فیلتر روغن", 0)


#print(product1.quantity)



























