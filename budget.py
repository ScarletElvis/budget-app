import json

class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=""):
        self.ledger.append({'amount': amount, 'description': description})
        self.save()

    def withdraw(self, amount, description=""):
        if self.check_funds(amount):
            self.ledger.append({'amount': -amount, 'description': description}) 
            self.save()
            return True
        return False

    def get_balance(self):
        return sum(item['amount'] for item in self.ledger)  

    def transfer(self, amount, category):
        if self.withdraw(amount, 'Transfer to ' + category.name):
            category.deposit(amount, 'Transfer from ' + self.name)
            self.save()
            return True
        return False

    def check_funds(self, amount):
        if amount > self.get_balance():
            return False
        return True

    def __str__(self):
        title = self.name.center(30, '*') + '\n' 
        items = ''
        for item in self.ledger:
            items += item['description'][:23].ljust(23) + f"{item['amount']:.2f}".rjust(7) + '\n'
        total = 'Total: '  + f"{self.get_balance():.2f}"
        return title + items + total 
    
    def save(self):
        with open(self.name + '.json', 'w') as f:
            json.dump({'name': self.name, 'ledger': self.ledger}, f)

def load_category(name):
    try:
        with open(name + '.json', 'r') as f:
            data = json.load(f)
            category = Category(data['name'])
            category.ledger = data['ledger']
            return category
    except FileNotFoundError:
        return Category(name)

def create_spend_chart(categories):
    withdrawals = []
    for category in categories:
        spent = sum(-item['amount'] for item in category.ledger if item['amount'] < 0)
        withdrawals.append(spent)

    total = sum(withdrawals)

    percentages = [int((w / total) * 100) // 10 * 10 for w in withdrawals]

    chart = 'Percentage spent by category\n'

    for i in range(100, -1, -10):
        chart += str(i).rjust(3) + '|'
        for p in percentages:
            if p >= i:
                chart += ' o '
            else:
                chart += '   '
        chart += ' \n'

    chart += '    ' + '-' * (3 * len(categories) + 1) + '\n'

    names = [category.name for category in categories]
    max_len = max(len(name) for name in names)
    for i in range(max_len):
        chart += '    '
        for name in names:
            if i < len(name):
                chart += ' ' + name[i] + ' '
            else:
                chart += '   '
        chart += ' \n'

    return chart.rstrip('\n')


if __name__ == '__main__':
    name = input('Enter category name: ')
    category = load_category(name)
    
    while True:
        print('\n1. Deposit')
        print('2. Withdraw')
        print('3. View balance')
        print('4. Quit')
        choice = input('Choose: ')
        
        if choice == '1':
            amount = float(input('Amount: '))
            desc = input('Description: ')
            category.deposit(amount, desc)
        elif choice == '2':
            amount = float(input('Amount: '))
            desc = input('Description: ')
            category.withdraw(amount, desc)
        elif choice == '3':
            print(category)
        elif choice == '4':
            break