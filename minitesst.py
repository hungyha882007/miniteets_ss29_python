
class Product:
    def __init__(self, product_id, name, price, quantity_sold, discount):
        self.id = product_id
        self.name = name
        self.price = price
        self.quantity_sold = quantity_sold
        self.discount = discount

        self.total_revenue = 0
        self.revenue_type = ""

        self.calculate_revenue()
        self.classify_revenue()

    def calculate_revenue(self):
        revenue = self.price * self.quantity_sold - self.discount

        if revenue < 0:
            revenue = 0

        self.total_revenue = revenue

    def classify_revenue(self):
        if self.total_revenue < 5_000_000:
            self.revenue_type = "Thấp"

        elif self.total_revenue < 20_000_000:
            self.revenue_type = "Trung bình"

        elif self.total_revenue < 50_000_000:
            self.revenue_type = "Khá"

        else:
            self.revenue_type = "Cao"


class ProductManager:
    def __init__(self):
        self.products = []

    def find_by_id(self, product_id):
        for product in self.products:
            if product.id == product_id:
                return product
        return None

    def add_product(self):
        print("\n===== THÊM SẢN PHẨM =====")

        product_id = input("Nhập mã sản phẩm: ").strip()

        if product_id == "":
            print("Mã sản phẩm không được để trống!")
            return

        if self.find_by_id(product_id):
            print("Mã sản phẩm đã tồn tại!")
            return

        name = input("Nhập tên sản phẩm: ").strip()

        if name == "":
            print("Tên sản phẩm không được để trống!")
            return

        try:
            price = float(input("Nhập giá bán: "))

            if price < 0:
                print("Giá bán phải >= 0!")
                return

            quantity_sold = int(input("Nhập số lượng đã bán: "))

            if quantity_sold < 0 or quantity_sold > 10000:
                print("Số lượng bán phải từ 0 đến 10000!")
                return

            discount = float(input("Nhập giảm giá: "))

            if discount < 0:
                print("Giảm giá phải >= 0!")
                return

        except ValueError:
            print("Dữ liệu nhập không hợp lệ!")
            return

        product = Product(
            product_id,
            name,
            price,
            quantity_sold,
            discount
        )

        self.products.append(product)

        print("Thêm sản phẩm thành công!")

    def show_all(self):
        print("\n===== DANH SÁCH SẢN PHẨM =====")

        if not self.products:
            print("Danh sách sản phẩm đang rỗng!")
            return

        print(
            f"{'Mã SP':<10}"
            f"{'Tên sản phẩm':<25}"
            f"{'Giá bán':<15}"
            f"{'SL bán':<10}"
            f"{'Giảm giá':<15}"
            f"{'Doanh thu':<15}"
            f"{'Phân loại'}"
        )

        for product in self.products:
            print(
                f"{product.id:<10}"
                f"{product.name:<25}"
                f"{product.price:<15,.0f}"
                f"{product.quantity_sold:<10}"
                f"{product.discount:<15,.0f}"
                f"{product.total_revenue:<15,.0f}"
                f"{product.revenue_type}"
            )

    def update_product(self):
        print("\n===== CẬP NHẬT SẢN PHẨM =====")

        product_id = input("Nhập mã sản phẩm: ").strip()

        product = self.find_by_id(product_id)

        if not product:
            print("Không tìm thấy sản phẩm cần cập nhật!")
            return

        try:
            new_price = float(input("Giá bán mới: "))

            if new_price < 0:
                print("Giá bán phải >= 0!")
                return

            new_quantity = int(
                input("Số lượng bán mới: ")
            )

            if new_quantity < 0 or new_quantity > 10000:
                print("Số lượng bán phải từ 0 đến 10000!")
                return

            new_discount = float(
                input("Giảm giá mới: ")
            )

            if new_discount < 0:
                print("Giảm giá phải >= 0!")
                return

        except ValueError:
            print("Dữ liệu nhập không hợp lệ!")
            return

        product.price = new_price
        product.quantity_sold = new_quantity
        product.discount = new_discount

        product.calculate_revenue()
        product.classify_revenue()

        print("Cập nhật sản phẩm thành công!")

    def delete_product(self):
        print("\n===== XÓA SẢN PHẨM =====")

        product_id = input("Nhập mã sản phẩm: ").strip()

        product = self.find_by_id(product_id)

        if not product:
            print("Không tìm thấy sản phẩm cần xóa!")
            return

        confirm = input(
            "Bạn có chắc muốn xóa sản phẩm này không? (Y/N): "
        )

        if confirm.lower() == "y":
            self.products.remove(product)
            print("Xóa sản phẩm thành công!")

        elif confirm.lower() == "n":
            print("Đã hủy thao tác xóa!")

        else:
            print("Lựa chọn không hợp lệ!")

    def search_product(self):
        print("\n===== TÌM KIẾM SẢN PHẨM =====")

        keyword = input(
            "Nhập từ khóa tìm kiếm: "
        ).strip().lower()

        results = []

        for product in self.products:
            if keyword in product.name.lower():
                results.append(product)

        if not results:
            print("Không tìm thấy sản phẩm phù hợp!")
            return

        print(
            f"{'Mã SP':<10}"
            f"{'Tên sản phẩm':<25}"
            f"{'Doanh thu':<15}"
            f"{'Phân loại'}"
        )

        for product in results:
            print(
                f"{product.id:<10}"
                f"{product.name:<25}"
                f"{product.total_revenue:<15,.0f}"
                f"{product.revenue_type}"
            )

    def statistics(self):
        print("\n===== THỐNG KÊ DOANH THU =====")

        if not self.products:
            print("Chưa có dữ liệu để thống kê!")
            return

        low = 0
        medium = 0
        good = 0
        high = 0

        for product in self.products:
            if product.revenue_type == "Thấp":
                low += 1

            elif product.revenue_type == "Trung bình":
                medium += 1

            elif product.revenue_type == "Khá":
                good += 1

            elif product.revenue_type == "Cao":
                high += 1

        print(f"{'Phân loại':<20}{'Số lượng'}")
        print(f"{'Thấp':<20}{low}")
        print(f"{'Trung bình':<20}{medium}")
        print(f"{'Khá':<20}{good}")
        print(f"{'Cao':<20}{high}")


def show_menu():
    print("\n================ MENU ================")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật sản phẩm")
    print("4. Xóa sản phẩm")
    print("5. Tìm kiếm sản phẩm")
    print("6. Thống kê doanh thu")
    print("7. Thoát")
    print("======================================")


def main():
    manager = ProductManager()

    while True:
        show_menu()

        choice = input(
            "Nhập lựa chọn của bạn: "
        ).strip()

        if choice == "1":
            manager.show_all()

        elif choice == "2":
            manager.add_product()

        elif choice == "3":
            manager.update_product()

        elif choice == "4":
            manager.delete_product()

        elif choice == "5":
            manager.search_product()

        elif choice == "6":
            manager.statistics()

        elif choice == "7":
            print(
                "Cảm ơn bạn đã sử dụng hệ thống quản lý sản phẩm!"
            )
            break

        else:
            print(
                "Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 7."
            )


if __name__ == "__main__":
    main()
