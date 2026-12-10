from file_manager import file_manager
from expenses import expenses
from datetime import datetime


class expenses_tracker_menu():

    def __init__(self):
        self.expenses_dictionary = {}
        self.expenses_dictionary_string = {}

    def prompt_user(self):
        pass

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
            for line in self.expenses_dictionary:
                self.output += f'{line.strftime("%Y-%m-%d %I:%M%p")} ${self.expenses_dictionary[line][0]} {self.expenses_dictionary[line][1]}\n'
                self.total += self.expenses_dictionary[line][0]
        else:
            for line in expense_dictionary:
                self.output += f'{line.strftime("%Y-%m-%d %I:%M%p")} ${expense_dictionary[line][0]} {expense_dictionary[line][1]}\n'
                self.total += expense_dictionary[line][0]
                
        self.output += f"Total: ${round(self.total,2)}"
        
        
        

    def parse_datetime_dictionary_to_string_dictionary(self):
        for line in self.expenses_dictionary:
            self.expenses_dictionary_string[
                line.strftime("%Y-%m-%d %I:%M%p")
            ] = self.expenses_dictionary[line]


    def parse_dictionary_into_datetime_dictionary(self):
        for line in self.expenses_dictionary_string:
            parsed_datetime_key = datetime.strptime(line, "%Y-%m-%d %I:%M%p")
            self.expenses_dictionary[parsed_datetime_key] = self.expenses_dictionary_string[line]
       

    def add_expense_entry(self, expense_object:expenses):
        self.expenses_dictionary[expense_object.get_datetime_object()] = [expense_object.get_expense(),expense_object.get_category()]


    def sort_datetime_dictionary(self):
        self.expenses_dictionary = dict(sorted(self.expenses_dictionary.items(), reverse = False))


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