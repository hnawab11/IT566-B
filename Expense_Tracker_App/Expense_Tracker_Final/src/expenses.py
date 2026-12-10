from datetime import datetime

class expenses:
    
    def __init__(self, datetime_object:datetime, expense:float, category:str):
        self._datetime_object = datetime_object
        self._expense = expense
        self._category = category

    def get_datetime_object(self):
        return self._datetime_object

    def get_expense(self):
        return self._expense

    def get_category(self):
        return self._category
    
    def __str__(self) -> str:
        return f'{self._datetime_object} {self._expense} {self._category}'
