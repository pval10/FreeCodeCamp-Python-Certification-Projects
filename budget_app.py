class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def get_balance(self):
        amounts = [x['amount'] for x in self.ledger]
        return sum(amounts)

    def check_funds(self, amount):
        if amount > self.get_balance():
            return False
        else:
            return True

    def deposit(self, amount, description=""):
        if len(description.strip()) == 0:
            description = ""
        self.ledger.append({'amount': amount, 'description': description})

    def withdraw(self, amount, description=""):
        if not self.check_funds(amount):
            return False
        if len(description.strip()) == 0:
            description = ""
        self.ledger.append({'amount': -amount, 'description': description})
        return True

    def transfer(self, amount, destination):
        if not self.check_funds(amount):
            return False
        self.withdraw(amount, f'Transfer to {destination.name}')
        destination.deposit(amount, f'Transfer from {self.name}')
        return True

    def __str__(self):
        title = f'{self.name.center(30, "*")}'
        lines = [title]

        for item in self.ledger:
            nome = f'{item["description"][:23]:<23}'
            num = f'{item["amount"]:>7.2f}'
            lines.append(f'{nome}{num}')

        lines.append(f'Total: {self.get_balance():.2f}')
        return "\n".join(lines)

#hardest function ever to build :(
def create_spend_chart(categories):
    final_string = []
    chart_names = []
    chart_values = []
#separating objects in Category according to value and obj.name, 
#aiming to facilitate interpretation
    for categorie in categories:
        amounts = [x['amount'] for x in categorie.ledger if x['amount'] < 0]
        chart_names.append(categorie.name)
        chart_values.append(sum(amounts))
    total = sum(chart_values)
#title
    title = "Percentage spent by category"
    final_string.append(title)
#the graph itself
    bars = []
    n = 100
    while n >= 0:
        output = f'{n:>3}| '
        for x in chart_values:
            pct = int(((x * 100 / total) // 10) * 10) if total < 0 and x != 0 else 0
            if pct >= n:
                output += "o  "
            else:
                output += "   "
        bars.append(output)
        n -= 10
    final_string.extend(bars)
#the bars under the graph
    final_string.append(f'    {"-"*1 + "-"*3*len(chart_values)}')
#making a list which contains nested lists. Those nested lists
#contain one letter from each obj.name, positioned at the same
#index
    letters_list = []
    ultimate_list = []
    for index in range(max(len(a) for a in chart_names)):
        for i, word in enumerate(chart_names):
            if i == len(chart_names)-1:
                if index > (len(word)-1):
                    letters_list.append(' ')
                else:
                    letters_list.append(word[index])
                ultimate_list.append(letters_list)
                letters_list = []
                continue
            if index > (len(word)-1):
                letters_list.append(' ')
            else:
                letters_list.append(word[index])

    for line in ultimate_list:
        final_string.append(f'{" "*5}{("  ".join(line))}  ')
    return("\n".join(final_string))
    
    

#tests and stuff
food = Category('Food')
food.deposit(1000, 'initial deposit')
food.withdraw(10.15, 'groceries')
food.withdraw(15.89, 'restaurant and more food for dessert')

clothing = Category('Clothing')

food.transfer(50, clothing)

print(f'{food}\n')
print(f'{clothing}\n')
cat = [food, clothing]
print(create_spend_chart(cat))