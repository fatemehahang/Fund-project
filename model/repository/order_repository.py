import sqlite3

class OrderRepository:
    def connect(self):
        self.connection = sqlite3.connect("./db/selling.db")
        self.cursor = self.connection.cursor()

    def disconnect(self):
        self.cursor.close()
        self.connection.close()

    def save(self, order):
        self.connect()
        self.cursor.execute("insert into orders (customer, employee, order_item_list , date_time) values (?, ?, ?, ?)",
                            [order.customer, order.employee, order.order_item_list, order.date_time])
        self.connection.commit()
        self.disconnect()

    def update(self, order):
        self.connect()
        self.cursor.execute("update orders set customer=?,employee=?,order_item_list=?,date_time=? where id=?",
                            [order.customer, order.employee, order.order_item_list, order.date_time])
        self.connection.commit()
        self.disconnect()

    def delete(self, id):
        self.connect()
        self.cursor.execute("delete from orders where id=?",
                            [id])
        self.connection.commit()
        self.disconnect()

    def find_all(self):
        self.connect()
        self.cursor.execute("select * from orders")
        order_list = [order(*order) for order in self.cursor.fetchall()]
        self.disconnect()
        return order_list

    def find_by_id(self, id):
        self.connect()
        self.cursor.execute("select * from orders where id=?",
                            [id])
        order_list = [order(*order) for order in self.cursor.fetchall()]
        self.disconnect()
        return order_list