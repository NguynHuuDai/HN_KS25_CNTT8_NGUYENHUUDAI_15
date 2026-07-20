class BankAccountManager:
    
    def __int__(self, id, owner_name, bank_name, initial_balance, deposit_amount, withdraw_amount, transaction_fee, final_balance, balance_type):
        self.id = id,
        self.owner_name = owner_name,
        self.bank_name = bank_name,
        self.initial_balance = initial_balance,
        self.deposit_amount = deposit_amount,
        self.withdraw_amount = withdraw_amount,
        self.transaction_fee = transaction_fee,
        self.final_balance = final_balance
        self.balance_type = balance_type
        
    @property
    def id(self):
        return self.__owner_name
          
    def display(self):
        print(
            f"{self.id}"
            f"{self.owner_name}"
            f"{self.bank_name}"
            f"{self.initial_balance}"
            f"{self.deposit_amount}"
            f"{self.withdraw_amount}"
            f"{self.transaction_fee}"
            f"{self.final_balance}"
            f"{self.balance_type}"
            )
    @staticmethod
    def validate_id(id):
        return len(id) > 0

def printMenu():
    print("====================MENU====================")
    print("1. Hiển thị danh sách tài khoản")
    print("2. Thêm tài khoản mới")
    print("3. Cập nhập tài khoản")
    print("4. Xóa tài khoản")
    print("5. Tìm kiếm tài khoản")
    print("6. Thoát chương trình")
    print("============================================")
accounts = []
def search_account():
    keyword = input("Nhập vào thông tin muốn tìm kiếm (chủ tài khoản hoặc tên ngân hàng)").lower()

    found = False

    for owner_name in accounts:
        if keyword in accounts.owner_name.lower():
            accounts.display()
            found = True
        if keyword in accounts.bank_name.lower():
            accounts.display()
            found = True
    if not found:
        print("Không tìm thấy chủ tài khoản hay tên ngân hàng")

# def add_account():
#     while True:
#         new_id = input("Nhập vào id")
        
def delete_account():
    account_id = input("Nhập sinh viên id cần xóa")
    for account in accounts:
        if accounts.id == account_id:
            check = input("Bạn có chắc chắn muốn xóa tài khoản này không?(Y/N)")
            if check == "y":
                accounts.remove(account)
                print("Xóa tài khoản thành công")
                return
            elif check == "n":
                print("Hủy thao tác")
                return
            else:
                print("Lựa chọn của bạn không hợp lệ!")
                return
    print("Không thấy tài khoản")
def show_all():
    if len(accounts) == 0:
        print("Danh sách tài khoản đang rỗng")
        return
    for number in accounts:
        number.display()

while True:
    choice = input("Nhập lựa chọn của bạn: ")
    if choice == "1":
        show_all()
    elif choice == "2":
        # add_account()
        pass
    elif choice == "3":
        # update_account()
        pass
    elif choice == "4":
        delete_account()
    elif choice == "5":
        search_account()
    elif choice == "6":
        print("Cảm ơn bạn đã sử dụng hệ thống quản lý tài khoản ngân hàng!")
        break
    else: 
        print("Lựa chọn không hợp lệ! Vui lòng thử lại")
    