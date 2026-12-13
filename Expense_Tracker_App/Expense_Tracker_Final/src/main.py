"""Entry Point for Expenses Application."""
import yaml
from argparse import ArgumentParser
from persistence.mysql_persistence_wrapper import MySQLPersistenceWrapper


def main():
	args = configure_and_parse_commandline_arguments()

	if args.configfile:
		config = None
		with open(args.configfile, 'r') as f:
			config = yaml.load(f.read(), Loader=yaml.SafeLoader)
			# print(f'{config}')

		#------- TEMPORARY TEST ---------
		db = MySQLPersistenceWrapper(config=config)
		# print(f'{db.get_all_expenses()}')
		tt = db.check_category_existence("kuthameat")
		# print(tt)
		for line in tt:
			print(line)
		 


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



if __name__ == "__main__":
	main()