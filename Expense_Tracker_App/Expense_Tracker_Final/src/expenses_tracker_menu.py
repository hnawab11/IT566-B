from file_manager import file_manager
from expenses import expenses
from datetime import datetime
from persistence.mysql_persistence_wrapper import MySQLPersistenceWrapper


class expenses_tracker_menu():

    def __init__(self):
        self.expenses_dictionary = {}
        self.expenses_dictionary_string = {}

    def prompt_user(self):
        print("WELCOME TO PYTHON EXPENSE TRACKER APP\nWhat would you like to do?")
        user_choice = "yes"
        while user_choice == "yes":
            user_choice = input("[CREATE] EXPENSE FILE |[LOAD] EXPENSE FILE |\n")
            match user_choice:
                case "create":
                    failure = True
                    filename = ""
                    while failure == True:
                        filename = input(
                            "Please enter a filename for expense tracker. Must end in .json\n"
                        )
                        if ".json" in filename:
                            failure = False
                    self.save_expense_file(filename)
                case "load":
                    failure = True
                    filename = ""
                    while failure == True:
                        filename = input(
                            "Please enter a filename for expense tracker. Must end in .json. Or type [quit] to exit\n"
                        )
                        if filename == "quit":
                            failure = False
                        if ".json" in filename:
                            failure = False
                            try:
                                self.load_expense_file(filename)
                                print(self.expenses_dictionary_string)
                                self.parse_dictionary_into_datetime_dictionary()
                                # print(self.expenses_dictionary)
                                print(f"Expense tracker file has been loaded\nExpense Tracker Options Menu")
                                failure = False
                            except:
                                print(
                                    "Error. File not found. Please create file first before loading or ensure filename is correct"
                                )
                                failure = True
                                break
                    user_expense_tracker_menu_choice = "yes"
                    while user_expense_tracker_menu_choice == "yes" and (
                        failure == False and filename != "quit"
                    ):  

                        user_expense_tracker_menu_choice = input(
                        "[Add] Adds an Expense [Search] Searches for expenses by date\n"
                        "[Filter] Filter expenses within a certain date range\n"
                        "[Save] Saves new expenses to file\n"
                        "[Print] Prints the entire expense tracker list\n"
                        "[Export to csv] Exports expenses to .csv file\n"
                        ) 
                        match user_expense_tracker_menu_choice:
                            case "add":
                                date_entry = ""
                                time_entry = ""
                                expense_entry = ""
                                bad_date_error = True
                                while bad_date_error == True:
                                    date_entry = input(
                                        "enter date for this entry in YYYYMMDD format. i.e 20261008\n"
                                    )
                                    time_entry = input(
                                        "enter time for this entry in HH:MM 24 hr format. i.e 16:30"
                                    )
                                    expense_entry = input(
                                        "Enter the expense for this entry in dollars. i.e 8.99\n"
                                    )
                                    try:
                                        datetime_key_object = datetime(
                                            int(date_entry[0:4]),
                                            int(date_entry[4:6]),
                                            int(date_entry[6:9]),
                                            int(time_entry[0:2]),
                                            int(time_entry[3:5]),
                                        )
                                        bad_date_error = False
                                    except:
                                        print("Please enter a valid date!")
                                        bad_date_error = True
                                category_entry = input("enter category for this expense\n")
                                expense_obj = expenses(datetime_key_object,float(expense_entry),category_entry)
                                self.add_expense_entry(expense_obj)
                                print("expense_dictionary after adding after again in main:\n",self.expenses_dictionary)

                            case "save":
                                self.sort_datetime_dictionary()
                                print("sorted expense dictionary in main:\n", self.expenses_dictionary)

                                # print(self.expenses_dictionary)
                                self.parse_datetime_dictionary_to_string_dictionary()
                                # print(self.expenses_dictionary_string)
                                save_choice = input("Save to [FILE] or [DATABASE]?\n") or "file"
                                if save_choice == "file":
                                    self.save_expense_file(filename)
                                elif save_choice == "database":
                                    self.perform_database_operation("print expenses by category")

                                    
                            case "search":
                                search_datetime = input(
                                    "Enter search date in YYYYMMDD format. i.e 20200130\n"
                                )
                                datetime_search_object = datetime(
                                    int(search_datetime[0:4]),
                                    int(search_datetime[4:6]),
                                    int(search_datetime[6:9]),
                                )
                                self.search_datetime_dictionary(datetime_search_object)
                                if self.search_results != {}:
                                    self.print_expense_dict_string(self.search_results)
                                    print(self.output)
                                else:
                                    print("Not found")
                                   
                            case "filter":
                                filter_choice = ""
                                while(
                                    filter_choice != "dates"
                                    and filter_choice != "category"
                                    and filter_choice != "both"
                                ):
                                    filter_choice = input(
                                        "Filter by [dates] or [category], or [both]?\n"
                                    )
                                if filter_choice == ("dates"):
                                    filter_start_date = input(
                                        "Enter start date in YYYYMMDD format. i.e 20200130\n"
                                    )
                                    filter_start_date_object = datetime(
                                        int(filter_start_date[0:4]),
                                        int(filter_start_date[4:6]),
                                        int(filter_start_date[6:9]),
                                    )
                                    filter_end_date = input(
                                        "Enter end date in YYYYMMDD format. i.e 20230528\n"
                                    )
                                    filter_end_date_object = datetime(
                                        int(filter_end_date[0:4]),
                                        int(filter_end_date[4:6]),
                                        int(filter_end_date[6:9]),
                                    )
                                    self.filter_by_date_range(filter_start_date_object,filter_end_date_object)
                                    self.print_expense_dict_string(self.filter_results)
                                elif filter_choice == ("category"):
                                    category_entry = input("enter category\n")
                                    self.filter_by_category(category_entry)
                                    self.print_expense_dict_string(self.filter_results)
                                    # print(self.output)
                                elif filter_choice == ("both"):
                                    filter_start_date = input(
                                        "Enter start date in YYYYMMDD format. i.e 20200130\n"
                                    )
                                    filter_start_date_object = datetime(
                                        int(filter_start_date[0:4]),
                                        int(filter_start_date[4:6]),
                                        int(filter_start_date[6:9]),
                                    )
                                    filter_end_date = input(
                                    "Enter end date in YYYYMMDD format. i.e 20230528\n"
                                    )
                                    filter_end_date_object = datetime(
                                        int(filter_end_date[0:4]),
                                        int(filter_end_date[4:6]),
                                        int(filter_end_date[6:9]),
                                    )
                                    category_entry = input("enter category\n")
                                    self.filter_by_date_range_and_category(filter_start_date_object,filter_end_date_object,category_entry)
                                    self.print_expense_dict_string(self.filter_results)
                                if self.filter_results != {}:
                                    # self.print_expense_dict_string()
                                    print(self.output)
                                else:
                                    print("No results for this query found")
                            case "print":
                                self.print_expense_dict_string()
                                print(self.output)
                            case _:
                                print("Error. Please select add, load, search, print")
                        user_expense_tracker_menu_choice = input(
                            "Continue in user diary menu? [YES] [NO] \n"   
                        )       
                case _:
                    print(
                        "Error. Please select create, load, or yes to continue. Type anything else to exit"
                    )
            self.expenses_dictionary_string = {}
            self.expenses_dictionary = {}
            user_choice = input("Continue in main menu? [YES] [NO]\n")

    def load_config_file(self, filename:str):
        file_manager_instance = file_manager()
        file_manager_instance.set_config_filename(filename)
        self.config = file_manager_instance.load_config_file()


    def perform_database_operation(self, operation:str):
        self.load_config_file("config/app_config_sample.yaml")
        
        db = MySQLPersistenceWrapper(config=self.config)
        if operation == "print all expenses":
            self.db_output = db.get_all_expenses()
            for line in self.db_output:
                print(line)
        elif operation == "print expenses by category":
            self.db_output = db.get_all_expenses_by_category(input("Enter category:\n"))
            for line in self.db_output:
                print(line)
        elif operation == "print expenses from date":
            self.db_output = db.get_all_expenses_by_date()
            for line in self.db_output:
                print(line)
        elif operation == "print expenses from date range":
            self.db_output = db.get_all_expenses_by_date_range()
            for line in self.db_output:
                print(line)
        elif operation == "print expenses from date range and category":
            self.db_output = db.get_all_expenses_by_date_range_and_category()
            for line in self.db_output:
                print(line)   
        elif operation == "insert category":
            self.db_output = db.insert_new_category()
        elif operation == "insert expense":
            self.db_output = db.insert_expense("2025-09-11","3:30",200,5)
        
            
    def create_expense_file(self, filename:str):
        if ".json" not in filename:
            raise Exception("Filename must end in .json\n")
        file_manager_instance = file_manager() 
        file_manager_instance.set_expense_filename(filename)
        file_manager_instance.save_expense_file(self.expenses_dictionary_string)

    def create_expense_dictionary(self):
        self.expenses_dictionary = {}

    def load_expense_file(self, filename:str):
        if ".json" not in filename:
            raise Exception("Filename must end in .json\n")
        file_manager_instance = file_manager()
        file_manager_instance.set_expense_filename(filename)
        self.expenses_dictionary_string = file_manager_instance.load_expense_file()
        

    def save_expense_file(self, filename:str):
        if ".json" not in filename:
            raise Exception("Filename must end in .json\n")
        file_manager_instance = file_manager()
        file_manager_instance.set_expense_filename(filename)
        file_manager_instance.save_expense_file(self.expenses_dictionary_string)


    def print_expense_dict_string(self,expense_dictionary={}):
        self.output = "|   Date  |  Time | Expense | Category\n"
        self.total = 0
        if expense_dictionary == {}:
            print("expense dict arg is empty")
            for line in self.expenses_dictionary:
                self.output += f'{line.strftime("%Y-%m-%d %I:%M%p")} ${self.expenses_dictionary[line][0]} {self.expenses_dictionary[line][1]}\n'
                self.total += self.expenses_dictionary[line][0]
        else:
            print("expense dict arg sent it")
            for line in expense_dictionary:
                self.output += f'{line.strftime("%Y-%m-%d %I:%M%p")} ${expense_dictionary[line][0]} {expense_dictionary[line][1]}\n'
                self.total += expense_dictionary[line][0]

        print("string dict:\n",self.expenses_dictionary_string)
        
        self.output += f"Total: ${round(self.total,2)}"
        
        
        

    def parse_datetime_dictionary_to_string_dictionary(self):
        self.expenses_dictionary_string = {}
        for line in self.expenses_dictionary:
            print(self.expenses_dictionary[line])
            self.expenses_dictionary_string[
                line.strftime("%Y-%m-%d %I:%M%p")
                # print(line.strftime("%Y-%m-%d %I:%M%p"))
                # print(self.expenses_dictionary)
            ] = self.expenses_dictionary[line]
            print(self.expenses_dictionary_string[line.strftime("%Y-%m-%d %I:%M%p")])
        print("supposedly parsed sorted expense dictionary string\n",self.expenses_dictionary_string)


    def parse_dictionary_into_datetime_dictionary(self):
        for line in self.expenses_dictionary_string:
            # print(line)
            parsed_datetime_key = datetime.strptime(line, "%Y-%m-%d %I:%M%p")
            self.expenses_dictionary[parsed_datetime_key] = self.expenses_dictionary_string[line]
       

    def add_expense_entry(self, expense_object:expenses):
        self.expenses_dictionary[expense_object.get_datetime_object()] = [expense_object.get_expense(),expense_object.get_category()]
        print("expense_dictionary after adding:\n",self.expenses_dictionary)


    def sort_datetime_dictionary(self):
        self.expenses_dictionary = dict(sorted(self.expenses_dictionary.items(), reverse = False))
        print("sorted expense dictionary:\n", self.expenses_dictionary)


    def search_datetime_dictionary(self,search_datetime_date):
        self.search_results = {}
        for dates in self.expenses_dictionary:
            if dates.date() == search_datetime_date.date():
                self.search_results[dates] = self.expenses_dictionary[dates]

        # if len(self.search_results) == 0:
        #     return "Not found"


    def filter_by_date_range(self, start_datetime_date, end_datetime_date):
        self.filter_results = {}
        for dates in self.expenses_dictionary:
            if(
                dates.date() >= start_datetime_date.date()
                and dates.date() <= end_datetime_date.date()
            ):
                self.filter_results[dates] = self.expenses_dictionary[dates]


    def filter_by_category(self, category:str):
        self.filter_results = {}
        for dates in self.expenses_dictionary:
            if self.expenses_dictionary[dates][1] == category:
                self.filter_results[dates] = self.expenses_dictionary[dates]


    def filter_by_date_range_and_category(self,start_datetime_date,end_datetime_date,category:str):
        self.filter_results = {}
        for dates in self.expenses_dictionary:
            if(
                dates.date() >= start_datetime_date.date()
                and dates.date() <= end_datetime_date.date()
                and self.expenses_dictionary[dates][1] == category
            ):
                self.filter_results[dates] = self.expenses_dictionary[dates]



    # test = expenses()