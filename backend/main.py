from inventory import add_vegetable,view_vegetable,search_vegetable,update_vegetable,delete_vegetable
from supplier import add_supplier,view_suppliers,search_supplier,update_supplier,delete_supplier
from purchase import add_purchase,view_purchases
from sales import add_sale,view_sales
from reports import stock_report,low_stock_report, total_sales_report,total_purchase_report,profit_report
while True:
        print("--------------Vegetable Inventory System----------------")
        print('1.Add vegetable')
        print('2.view vegetable')
        print('3.search vegetable')
        print('4.update vegetable')
        print('5.delete vegetable')
        print('6.Add supplier')
        print('7.view supplier')
        print('8.search supplier')
        print('9.update supplier')
        print('10.delete supplier')
        print('11.Add purchase')
        print('12.view purchase')
        print('13.Add sale')
        print('14.view sales')
        print('15.stock report')
        print('16.Low Stock Alert')
        print('17.Total sale report')
        print("18. Total Purchase Report")
        print("19. Profit Report")
        print('20.Exit')
        choice=int(input('Enter the your choice: '))
        if choice==1:
                add_vegetable()
        elif choice==2:
                view_vegetable()
        elif choice==3:
                search_vegetable()
        elif choice==4:
                update_vegetable()
        elif choice==5:
                delete_vegetable()
        elif choice==6:
                add_supplier()
        elif  choice==7:
                view_suppliers()
        elif choice==8:
                search_supplier()
        elif choice==9:
                update_supplier()
        elif choice==10:
                delete_supplier()
        elif choice == 11:
                add_purchase()
        elif choice == 12:
                view_purchases()
        elif choice==13:
                add_sale()
        elif choice==14:
                view_sales()
        elif choice==15:
                stock_report()
        elif choice==16:
                low_stock_report()
        elif choice==17:
                 total_sales_report()
        elif choice==18:
                total_purchase_report()
        elif choice==19:
                profit_report()
        elif choice==20:
                print("Thank You!")
                break
        else:
                print("Invalid choice")

