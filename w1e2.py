class User:

    def __init__(self, first_name, last_name, nick_name, age, brainrot):
        self.first_name = first_name
        self.last_name = last_name
        self.nick_name = nick_name
        self.age = age
        self.brainrot = brainrot

    def show_inf(self):
        information = f"First Name is {self.first_name}.\nLast Name is {self.last_name}.\nNick Name is {self.nick_name}.\nAge is {self.age}.\nBrainrot is {self.brainrot}."
        return information

barcelona = User('Wongsatorn', 'Phoowarachai', 'Man-U', '16', 'Tung Sahur')
manchester_united = User('Teruki', 'Sato', 'Arm', '16', '67')
liverpool = User('Phonlawat', 'Phoodokmai', 'Work', '17', 'Ta Ta Ta Sahur')
print(barcelona.show_inf())
print(manchester_united.show_inf())
print(liverpool.show_inf())