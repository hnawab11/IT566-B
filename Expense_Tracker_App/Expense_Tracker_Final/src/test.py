from expenses import expenses
from datetime import datetime
from file_manager import file_manager
from argparse import ArgumentParser
from expenses_tracker_menu import expenses_tracker_menu
from persistence.mysql_persistence_wrapper import MySQLPersistenceWrapper


# date_entry = "20261208"
# time_entry = "08:45"
# test_date = datetime(int(date_entry[0:4]),int(date_entry[4:6]),int(date_entry[6:9]),int(time_entry[0:2]),int(time_entry[3:5]))
# test_expense = float(35.50)
# test_category = "food"
# test_exp = expenses(test_date,test_expense,test_category)
# print(test_exp.get_datetime_object())

# test_fm = file_manager("config/app_config_sample.yaml", "tests/test.json")
# test_loaded = test_fm.load_expense_file()
def configure_and_parse_commandline_arguments():
	"""Configure and parse command-line arguments."""
	parser = ArgumentParser(
	prog='main.py',
	description='Start Expenses Application from Configuration File',
	epilog='POC: Rick Miller | rick@pulpfreepress.com')
	
	parser.add_argument('-c','--configfile', 
					help="Configuration file to load.",  
					required=True)
	args = parser.parse_args()
	return args

args = configure_and_parse_commandline_arguments()
# test_fm = file_manager()
# test_fm.set_config_filename(args.configfile)
# config = test_fm.load_config_file()
# print(config)
# print(test_fm._config_file_name)
# db = MySQLPersistenceWrapper(config=config)
#     # print(f'{db.get_all_expenses()}')
# tt = db.get_all_expenses()
# for line in tt:
#     print(line)
# print(test_fm._config_file_name)
# test_loaded2 =test_fm.load_config_file(args)
# print(test_loaded)
# print(test_loaded2["meta"])
# print(test_fm)
# meep = {"brand": "Ford","model": "Mustang","year": 1964}
# test_expense_main = expenses_tracker_menu().create_expense_file("beet.json",meep)
#test_expense_main = expenses_tracker_menu().load_expense_file("beet.json")
# print(test_expense_main)

test_expense_main = expenses_tracker_menu()
test_expense_main.prompt_user()
# test_expense_main.load_config_file(args.configfile)
# test_expense_main.perform_database_operation("print all expenses")
# test_expense_main.perform_database_operation("print expenses by category")
# test_expense_main.perform_database_operation("print expenses from date")
# test_expense_main.perform_database_operation("print expenses from date range")
# test_expense_main.perform_database_operation("print expenses from date range and category")
# test_expense_main.perform_database_operation("insert category")
# test_expense_main.perform_database_operation("insert expense")
# test_expense_main.config
# db = MySQLPersistenceWrapper(config=test_expense_main.config)
    # print(f'{db.get_all_expenses()}')
# tt = db.get_all_expenses()
# for line in tt:
#     print(line)
# test_expense_main.create_expense_file("tests/expenses.json")
# dt0 = datetime(int(2026),int(12), int(9),int(13),int(11))
# # print(datetime_obj)
# teo0 = expenses(dt0,10.99,"food")
# # print(test_expense_object.get_datetime_object())
# test_expense_main.add_expense_entry(teo0)
# # print(test_expense_main.expenses_dictionary)
# dt1 = datetime(int(2026),int(6),int(2),int(17),int(00))
# teo1 = expenses(dt1,20.44,"gas")
# test_expense_main.add_expense_entry(teo1)
# test_expense_main.sort_datetime_dictionary()
# # print(test_expense_main.expenses_dictionary)
# test_expense_main.parse_datetime_dictionary_to_string_dictionary()
# # print(test_expense_main.expenses_dictionary_string)
# test_expense_main.save_expense_file("tests/expenses.json")

# test_expense_main.load_expense_file("tests/expenses.json")
# # # print(test_expense_main.expenses_dictionary_string)
# test_expense_main.parse_dictionary_into_datetime_dictionary()
# # test_expense_main.filter_by_category("food")
# dt0 = datetime(int(2026),int(12), int(9),int(20),int(42))
# te0 = expenses(dt0, 40.00, "lacoste")
# test_expense_main.add_expense_entry(te0)
# # test_expense_main.parse_datetime_dictionary_to_string_dictionary()
# test_expense_main.print_expense_dict_string()
# print(test_expense_main.output)
# test_expense_main.parse_datetime_dictionary_to_string_dictionary()
# test_expense_main.save_expense_file("tests/expenses.json")
# print(test_expense_main.expenses_dictionary_string)
# print(test_expense_main.expenses_dictionary)
# dt1 = datetime(int(2025),int(9),int(11),int(1),int(00))
# test_expense_main.filter_by_date_range(dt0,dt1)
# test_expense_main.filter_by_date_range_and_category(dt0,dt1,"groceries")
# test_expense_main.print_expense_dict_string(test_expense_main.filter_results)
# print(test_expense_main.output)
# # print(test_expense_main.filter_results)

# test_expense_main.search_datetime_dictionary(dt1)
# # print(test_expense_main.search_results)
# test_expense_main.print_expense_dict_string(test_expense_main.search_results)
# print(test_expense_main.output)

# test_expense_main.print_expense_dict_string()
# print(test_expense_main.output)