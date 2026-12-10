import yaml
import json
from argparse import ArgumentParser
# from persistence.mysql_persistence_wrapper import MySQLPersistenceWrapper



class file_manager():

    def __init__(self):
        self._expense_file_name = ""
        self._config_file_name = ""

    def set_expense_filename(self, expense_file_name:str):
        self._expense_file_name = expense_file_name


    def set_config_filename(self, config_file_name:str):
        self._config_file_name = config_file_name

    
    def load_expense_file(self):
        with open(self._expense_file_name, "r") as f:
            return json.load(f)


    def save_expense_file(self, expense_entries:dict):
        with open(self._expense_file_name, "w") as f:
            json.dump(expense_entries, f, indent=4)


    def load_config_file(self):
        if self._config_file_name:
            # print(self._config_file_name)
            config = None
            with open(self._config_file_name, 'r') as f:
                config = yaml.load(f.read(), Loader=yaml.SafeLoader)
                # print(f'{config}')
                return config
            
            

    def __str__(self) -> str:
        return f'{self._config_file_name} {self._expense_file_name}'
