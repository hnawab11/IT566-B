from expenses import expenses
from datetime import datetime
from file_manager import file_manager
from argparse import ArgumentParser

date_entry = "20261208"
time_entry = "08:45"
test_date = datetime(int(date_entry[0:4]),int(date_entry[4:6]),int(date_entry[6:9]),int(time_entry[0:2]),int(time_entry[3:5]))
test_expense = float(35.50)
test_category = "food"
test_exp = expenses(test_date,test_expense,test_category)
print(test_exp.get_datetime_object())

test_fm = file_manager("config/app_config_sample.yaml", "tests/test.json")
test_loaded = test_fm.load_expense_file()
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

test_loaded2 =test_fm.load_config_file(args)
print(test_loaded)
print(test_loaded2["meta"])
print(test_fm)