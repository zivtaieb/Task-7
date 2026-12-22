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
    print(db.get_contact_from_phone('051556006'))
    print(db.contact_exists('051556006'))
    print(db.contact_exists('0000000000'))