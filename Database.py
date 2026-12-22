import sqlite3

class Database:
    def __init__(self):
        self.connection = sqlite3.connect('contacts.db')

    def get_contact_from_phone(self, phone):
        cursor = self.connection.cursor()
        cursor.execute('''select first_name, last_name, age, phone
                          from contacts
                          where phone = ?''', (phone,))
        result = cursor.fetchone()
        return result

    def contact_exists(self, phone):
        return self.get_contact_from_phone(phone) is not None

    def add_contact(self, first_name, last_name, phone, age=None):
        if self.contact_exists(phone):
            return False
        cursor = self.connection.cursor()
        cursor.execute('''insert into contacts (first_name, last_name, phone, age)
                          values (?, ?, ?, ?)''', (first_name, last_name, phone, age))
        self.connection.commit()
        return True

    def update_contact(self, phone, first_name, last_name, age=None):
        if not self.contact_exists(phone):
            return False
        cursor = self.connection.cursor()
        cursor.execute('''update contacts
                          set first_name = ?, last_name = ?, age = ?
                          where phone = ?''', (first_name, last_name, age, phone))
        self.connection.commit()
        return True

    def delete_contact_by_phone(self, phone):
        if self.contact_exists(phone):
            cursor = self.connection.cursor()
            cursor.execute('''delete from contacts
                              where phone = ?''', (phone, ))
            self.connection.commit()
            return True
        else:
            return False


if __name__ == '__main__':
    db = Database()
    #print(db.get_contact_from_phone('051556006'))
    #print(db.contact_exists('051556006'))
    #print(db.contact_exists('0000000000'))
    print(db.add_contact('Test', 'User', '0500000000'))
    print(db.get_contact_from_phone('0500000000'))
    print(db.update_contact('0500000000', 'Test', 'Updated', 30))
    print(db.get_contact_from_phone('0500000000'))