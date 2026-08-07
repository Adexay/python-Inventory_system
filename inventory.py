inventory={}
def add():
  product=input('Enter product name: ')
  quantity=int(input('Enter the quantity:'))
  if product in inventory:
    print('Product already exist!')
    ask=input('Do you want to update it? Y/N: ')
    if ask.upper()=='Y':
      inventory[product]=quantity
      print('Product updated!')
    elif ask.upper()=='N':
      print('Ok')
    else:
      print('invalid input')
  else:
    inventory[product]=quantity
    print('Product added successfully!')
def view():
  for product,quantity in inventory.items():
    print(f'{product}: {quantity} in stock')
def search():
  product=input('Enter the name of the product: ')
  if product in inventory:
    print(f'{product}: {inventory[product]} in stock')
  else:
    print('product not found!')
def update():
  product=input('Enter the name of the product: ')
  new_quantity=int(input('Enter the new quantity: '))
  if product in inventory:
    inventory[product]=new_quantity
    print('Your product has been updated successfully!')
  else:
    print('product not found!')
def sell():
  product=input('Enter the product name: ')
  quantity=int(input('Enter the quantity of the product: '))
  if product in inventory:
    if inventory[product]>=quantity:
      inventory[product]-=quantity
      print('sale successful!')
    else:
      print('Not enough stock')
  else:
    print('Product not found')
def save():
  with open('inventory.txt','w') as file:
    for product,quantity in inventory.items():
      file.write(f'{product}:{inventory[product]}\n') 
    print('Inventory saved successfully!')
def main():
  while True:
    print('=== INVENTORY MANAGEMENT SYSTEM ===')
    print('1. Add Product')
    print('2. View Product')
    print('3. Search Product')
    print('4. Update Product')
    print('5. Sell Product')
    print('6. Save Inventory')
    print('7. Exit')
    choice=(input('Choose an option: '))
    if choice=='1':
      add()
    elif choice=='2':
      view()
    elif choice=='3':
      search()
    elif choice=='4':
      update()
    elif choice=='5':
      sell()
    elif choice=='6':
      save()
    elif choice=='7':
      print('Goodbye!')
      break
    else:
      print('Incorrect option')
if __name__=='__main__' :
  main()