import sqlite3

def view_phone():
    conn = sqlite3.connect('Phonebook.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM Names')
    rows = cursor.fetchall()
    print(f"\n{'ID':<5} {'First Name':<15} {'Surname':<15} {'Phone Number':<15}")
    print("-" * 50)
    for row in rows:
        print(f"{row[0]:<5} {row[1]:<15} {row[2]:<15} {row[3]:<15}")
    conn.close()

def add_phone():
    conn = sqlite3.connect('Phonebook.db')
    cursor = conn.cursor()
    newID = input('Enter ID number: ')
    name = input('Enter First Name: ')
    newname = input('Enter Surname: ')
    newnum = input('Enter Number: ')
    cursor.execute('INSERT INTO Names (id, First_Name, Surname, Phone_Number) VALUES (?,?,?,?)', (newID, name, newname, newnum))
    conn.commit()
    conn.close()
    print('Contact added!')

def surname():
    conn = sqlite3.connect('Phonebook.db')
    cursor = conn.cursor()
    whichsur = input('Enter a surname: ')
    cursor.execute('SELECT * FROM Names WHERE Surname = ?', (whichsur,))
    for row in cursor.fetchall():
        print(row)
    conn.close()

def delete_contact():
    conn = sqlite3.connect('Phonebook.db')
    cursor = conn.cursor()
    delete = input('Enter ID to delete: ')
    cursor.execute('DELETE FROM Names WHERE id=?', (delete,))
    conn.commit()
    conn.close()
    print('Contact deleted!')

tryagain = True
while tryagain == True:
    print('\n1) View Phonebook')
    print('2) Add to Phonebook')
    print('3) Search by Surname')
    print('4) Delete Person from Phonebook')
    print('5) Quit')
    selection = int(input('Enter your selection: '))
    if selection == 1:
        view_phone()
    elif selection == 2:
        add_phone()
    elif selection == 3:
        surname()
    elif selection == 4:
        delete_contact()
    elif selection == 5:
        tryagain = False
    else:
        print('Error! Enter 1-5')
