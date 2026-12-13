"""Defines the MySQLPersistenceWrapper.class."""

from mysql.connector.pooling import MySQLConnectionPool

class MySQLPersistenceWrapper():
    """Implements the MySQLPersistenceWrapper class."""

    def __init__(self, config:dict)->None:
        self._db_config = config["db"]

        self._db_pool = MySQLConnectionPool(
            pool_name=self._db_config["pool"]["pool_name"],
            pool_size=self._db_config["pool"]["pool_size"],
            pool_reset_session=self._db_config["pool"]["pool_reset_session"],
            connection_timeout=self._db_config["pool"]["connection_timeout"],
            autocommit=self._db_config["pool"]["autocommit"],
            host=self._db_config["connection"]["host"],
            port=self._db_config["connection"]["port"],
            database=self._db_config["connection"]["database"],
            user=self._db_config["connection"]["user"],
            password=self._db_config["connection"]["password"]
        )
        self._category = ""
        self._SELECT_ALL_EXPENSES = f'SELECT transaction_id, DATE_FORMAT(transaction_date, "%Y-%m-%d"), TIME_FORMAT(transaction_time,"%H:%i"), expenses.category_id, CONCAT("$", FORMAT(transaction_amount,2)) ' \
                                    f'FROM expenses, categories WHERE expenses.category_id = categories.category_id' 

        self._SELECT_ALL_EXPENSES_BY_CATEGORY = f'SELECT DATE_FORMAT(transaction_date, "%Y-%m-%d"), TIME_FORMAT(transaction_time,"%H:%i"), CONCAT("$", FORMAT(transaction_amount,2)),categories.category_name ' \
                                    f'FROM expenses, categories WHERE expenses.category_id = categories.category_id AND categories.category_name = '
        
        self._SELECT_ALL_EXPENSES_BY_DATE = f'SELECT DATE_FORMAT(transaction_date, "%Y-%m-%d"), TIME_FORMAT(transaction_time,"%H:%i"), CONCAT("$", FORMAT(transaction_amount,2)),categories.category_name ' \
                                    f'FROM expenses, categories WHERE expenses.category_id = categories.category_id AND expenses.transaction_date = '

        self._SELECT_ALL_EXPENSES_BY_DATE_RANGE = f'SELECT DATE_FORMAT(transaction_date, "%Y-%m-%d"), TIME_FORMAT(transaction_time,"%H:%i"), CONCAT("$", FORMAT(transaction_amount,2)),categories.category_name ' \
                                    f'FROM expenses, categories WHERE expenses.category_id = categories.category_id AND (expenses.transaction_date < '

        self._SELECT_ALL_EXPENSES_BY_DATE_RANGE_AND_CATEGORY = f'SELECT DATE_FORMAT(transaction_date, "%Y-%m-%d"), TIME_FORMAT(transaction_time,"%H:%i"), CONCAT("$", FORMAT(transaction_amount,2)),categories.category_name ' \
                                    f'FROM expenses, categories WHERE expenses.category_id = categories.category_id AND (expenses.transaction_date < '

        self._CHECK_IF_CATEGORY_EXISTS = f'SELECT * FROM categories WHERE categories.category_name = '

        #self._INSERT_ALL_EXPENSES = f'INSERT INTO expenses ()'

        self._INSERT_CATEGORY = f'INSERT INTO categories (category_name) VALUES ('


    def check_category_existence(self,category_name):
        with self._db_pool.get_connection() as connection:
            try:
                with connection.cursor(prepared=True) as cursor:
                    print(self._CHECK_IF_CATEGORY_EXISTS + "'" + category_name + "')")
                    cursor.execute(self._CHECK_IF_CATEGORY_EXISTS + "'" + category_name + "'")
                    return cursor.fetchall()

            except Exception as e:
                connection.rollback()
                print(f'Problem accessing database: {e}')

    
    def get_all_expenses(self):
        with self._db_pool.get_connection() as connection:
            try:
                with connection.cursor(prepared=True) as cursor:
                    cursor.execute(self._SELECT_ALL_EXPENSES)
                    return cursor.fetchall()
            except Exception as e:
                print(f'Problem accessing database: {e}')


    def get_all_expenses_by_category(self, category:str):
        with self._db_pool.get_connection() as connection:
            try:
                with connection.cursor(prepared=True) as cursor:
                    cursor.execute(self._SELECT_ALL_EXPENSES_BY_CATEGORY+'"' + category + '"')
                    return cursor.fetchall()
            except Exception as e:
                print(f'Problem accessing database: {e}')


    def get_all_expenses_by_date(self, date:str):
        with self._db_pool.get_connection() as connection:
            try:
                with connection.cursor(prepared=True) as cursor:
                    # self._date = "2026-12-08"
                    cursor.execute(self._SELECT_ALL_EXPENSES_BY_DATE+'"' + date + '"')
                    return cursor.fetchall()
            except Exception as e:
                print(f'Problem accessing database: {e}')


    def get_all_expenses_by_date_range(self, start_date:str, end_date:str):
        with self._db_pool.get_connection() as connection:
            try:
                with connection.cursor(prepared=True) as cursor:
                    # self._start_date = "2026-01-01"
                    # self._end_date = "2026-12-05"
                    cursor.execute(self._SELECT_ALL_EXPENSES_BY_DATE_RANGE+'"' + end_date + '"' + " AND expenses.transaction_date > " + '"' + start_date + '"' + ")")
                    # print(self._SELECT_ALL_EXPENSES_BY_DATE_RANGE+'"' + self._end_date + '"' + " AND expenses.transaction_date > " + '"' + self._start_date + '"' + ")")
                    return cursor.fetchall()
            except Exception as e:
                print(f'Problem accessing database: {e}')
        

    def get_all_expenses_by_date_range_and_category(self, start_date:str, end_date:str, category:str):
        with self._db_pool.get_connection() as connection:
            try:
                with connection.cursor(prepared=True) as cursor:
                    # self._start_date = "2026-01-01"
                    # self._end_date = "2026-12-05"
                    # self._category = "Groceries"
                    cursor.execute(self._SELECT_ALL_EXPENSES_BY_DATE_RANGE+'"' + end_date + '"' + " AND expenses.transaction_date > " + '"' + start_date + '"' + ") AND categories.category_name = " + '"' + category + '"')
                    # print(self._SELECT_ALL_EXPENSES_BY_DATE_RANGE+'"' + self._end_date + '"' + " AND expenses.transaction_date > " + '"' + self._start_date + '"' + ")")
                    return cursor.fetchall()
            except Exception as e:
                print(f'Problem accessing database: {e}')
            

    def insert_new_category(self, category_name):
        with self._db_pool.get_connection() as connection:
            try:
                with connection.cursor(prepared=True) as cursor:
                    # self._category = category_name
                    # print(self._INSERT_CATEGORY+"'" + self._category + "')")
                    # query = "INSERT INTO categories (category_name) VALUES (%s)"
                    # cursor.execute(query, ("Laundry",))
                    # connection.commit()
                    # cursor.execute("INSERT INTO categories (category_name) VALUES ('baqwaas')")
                    cursor.execute(self._INSERT_CATEGORY +"'" + category_name + "')")
                    # print(self._INSERT_CATEGORY +"'" + self._category + "')")
                    connection.commit()
                    # return cursor.fetchall()
                    
            except Exception as e:
                connection.rollback()
                print(f'Problem accessing database: {e}')



    def insert_expense(self,date,time,amount,category_id):
        with self._db_pool.get_connection() as connection:
            try:
                with connection.cursor(prepared=True) as cursor:
                    self.date = date
                    self.time = time
                    self.amount = str(amount)
                    self.category_id = str(category_id)
                    # cursor.execute("INSERT INTO expenses (transaction_date, transaction_time,transaction_amount, category_id) VALUES (" + "'" + date + "'",time,amount,category_id)")
                    cursor.execute("INSERT INTO expenses (transaction_date, transaction_time,transaction_amount, category_id) VALUES (" + "'" + date + "'," + "'" + time + "'," + "'" + self.amount + "'," + "'" + self.category_id + "')")
                    connection.commit()
                    
            except Exception as e:
                connection.rollback()
                print(f'Problem accessing database: {e}')

    