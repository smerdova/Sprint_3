import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}


    @property
    def name_items(self):
        return self.__name_items
    
    
    @property
    def number_items(self):
        return self.__number_items
    
    
    def add_item_to_cheque(self, name):
        if len(name) == 0 or len(name) > 40:
            raise ValueError('Нельзя добавить товар, если в его названии нет символов или их больше 40')
        
        if name not in self.__item_price:
            raise NameError('Позиция отсутствует в товарном справочнике')
        
        self.__name_items.append(name)
        self.__number_items = self.__number_items + 1


    def delete_item_from_check(self, name):
        if name not in self.__name_items:
            raise NameError('Позиция отсутствует в чеке')
        
        self.__name_items.remove(name)
        self.__number_items = self.__number_items - 1
        
    def check_amount(self):
        total = []
        for name in self.__name_items:
            price = self.__item_price[name]
            total.append(price)

        if len(self.__name_items) > 10:
            return sum(total) * 0.9
        else:
            return sum(total)
        
    
        
    def twenty_percent_tax_calculation(self):
        twenty_percent_tax = []
        for name in self.__name_items:
            rate = self.__tax_rate[name]
            if rate == 20:
                twenty_percent_tax.append(name)
        
        total = []
        for name in twenty_percent_tax:
            price = self.__item_price[name]
            total.append(price)
        
        if len(self.__name_items) > 10:
            return sum(total) * 0.2 * 0.9
        else:
            return sum(total) * 0.2
        
        
    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        for name in self.__name_items:
            rate = self.__tax_rate[name]
            if rate == 10:
                ten_percent_tax.append(name)
        
        total = []
        for name in ten_percent_tax:
            price = self.__item_price[name]
            total.append(price)
        
        if len(self.__name_items) > 10:
            return sum(total) * 0.1 * 0.9
        else:
            return sum(total) * 0.1
        
        
    def total_tax(self):
        total_tax = self.ten_percent_tax_calculation() + self.twenty_percent_tax_calculation()
        return total_tax
    
    
    @staticmethod
    def get_telephone_number(telephone_number):
        if isinstance(telephone_number, int) == False:
            raise ValueError('Необходимо ввести цифры')
        
        if len(str(telephone_number)) > 10:
            raise ValueError('Необходимо ввести 10 цифр после "+7"')
        
        return f'+7{telephone_number}'
    
    
    @staticmethod
    def get_date_and_time():
        date_and_time = []
        now = datetime.datetime.now()
        date = [
            ['часы',   lambda x: x.hour   ],
            ['минуты', lambda x: x.minute ],
            ['день',   lambda x: x.day    ],
            ['месяц',  lambda x: x.month  ],
            ['год',    lambda x: x.year   ]
            ]
        
        for interval in date:
            date_and_time.append(f'{interval[0]}: {str(interval[1](now))}')

        return date_and_time
      

onlineSalesRegisterCollector = OnlineSalesRegisterCollector()


try:
    onlineSalesRegisterCollector.add_item_to_cheque('gfhdjshdgdgfhdjshdgdgfhdjshdgdgfhdj123123123123123123123123123shdgd')
except Exception as e:
    print(e)

try:
    onlineSalesRegisterCollector.add_item_to_cheque('')
except Exception as e:
    print(e)

try:
    onlineSalesRegisterCollector.add_item_to_cheque('dsfart')
except Exception as e:
    print(e)

try:
    onlineSalesRegisterCollector.add_item_to_cheque('чипсы')
    print('Успешно добавлен')
except Exception as e:
    print(e)

try:
    onlineSalesRegisterCollector.add_item_to_cheque('молоко')
    print('Успешно добавлен')
except Exception as e:
    print(e)

try:
    onlineSalesRegisterCollector.add_item_to_cheque('кола')
    print('Успешно добавлен')
except Exception as e:
    print(e)

try:
    onlineSalesRegisterCollector.add_item_to_cheque('кефир')
    print('Успешно добавлен')
except Exception as e:
    print(e)

try:
    onlineSalesRegisterCollector.add_item_to_cheque('печенье')
    print('Успешно добавлен')
except Exception as e:
    print(e)

try:
    onlineSalesRegisterCollector.add_item_to_cheque('кола')
    print('Успешно добавлен')
except Exception as e:
    print(e)

try:
    onlineSalesRegisterCollector.add_item_to_cheque('чипсы')
    print('Успешно добавлен')
except Exception as e:
    print(e)

try:
    onlineSalesRegisterCollector.add_item_to_cheque('молоко')
    print('Успешно добавлен')
except Exception as e:
    print(e)

try:
    onlineSalesRegisterCollector.add_item_to_cheque('печенье')
    print('Успешно добавлен')
except Exception as e:
    print(e)

try:
    onlineSalesRegisterCollector.add_item_to_cheque('молоко')
    print('Успешно добавлен')
except Exception as e:
    print(e)

try:
    onlineSalesRegisterCollector.add_item_to_cheque('печенье')
    print('Успешно добавлен')
except Exception as e:
    print(e)

try:
    onlineSalesRegisterCollector.add_item_to_cheque('чипсы')
    print('Успешно добавлен')
except Exception as e:
    print(e)

try:
    onlineSalesRegisterCollector.add_item_to_cheque('кефир')
    print('Успешно добавлен')
except Exception as e:
    print(e)

print(onlineSalesRegisterCollector.name_items)
print(onlineSalesRegisterCollector.number_items)

try:
    onlineSalesRegisterCollector.delete_item_from_check('кефир')
except Exception as e:
    print(e)

try:
    onlineSalesRegisterCollector.delete_item_from_check('чипсы')
    print('Успешно удален')
except Exception as e:
    print(e)

print(onlineSalesRegisterCollector.name_items)
print(onlineSalesRegisterCollector.number_items)
print(onlineSalesRegisterCollector.check_amount())

onlineSalesRegisterCollector.delete_item_from_check('кола')

print(onlineSalesRegisterCollector.name_items)
print(onlineSalesRegisterCollector.number_items)
print(onlineSalesRegisterCollector.check_amount())

print(onlineSalesRegisterCollector.name_items)
print(onlineSalesRegisterCollector.number_items)
print(onlineSalesRegisterCollector.twenty_percent_tax_calculation())

print(onlineSalesRegisterCollector.name_items)
print(onlineSalesRegisterCollector.number_items)
print(onlineSalesRegisterCollector.ten_percent_tax_calculation())

print(onlineSalesRegisterCollector.total_tax())

print(onlineSalesRegisterCollector.get_telephone_number(9657412879))
print(onlineSalesRegisterCollector.get_telephone_number(965741287))

try:
    onlineSalesRegisterCollector.get_telephone_number('9657412879')
except Exception as e:
    print(e)

try:
    onlineSalesRegisterCollector.get_telephone_number(214587458745)
except Exception as e:
    print(e)

for value in onlineSalesRegisterCollector.get_date_and_time():
    print(value)


