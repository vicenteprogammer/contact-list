
def menu():
  print(
    '---- Contacts Options ----\n'
    '1 - Add Contact\n'
    '2 - List Contacts\n'
    '3 - Update Contact\n'
    '4 - Delete Contact\n'
    '5 - Quit Options\n'
    )


def saveContact():
  nameContact = input('Enter contact name: \n')
  numberContact = input('Enter contact phone: \n')
  emailContact = input('Enter contact email: \n')

  print('\nContact created sucessful')

  with open("contacts.txt", "a") as archive:
    archive.write(f'\nName: {nameContact}')
    archive.write(f'\nPhone: {numberContact}')
    archive.write(f'\nEmail: {emailContact}\n')




def listContacts():
  with open("contacts.txt", "r") as archive:
    contacts = archive.read()
    print(contacts)


def updateContact(option, contactName):
  match option:
    case 1:
      newName = input('Enter your new name contact: \n')

      with open("contacts.txt", "r") as arquivo:
       conteudo = arquivo.read()
       conteudo = conteudo.replace(f"Name: {contactName}", f"Name: {newName} ")

      with open("contacts.txt", "w") as arquivo:
       arquivo.write(conteudo)

      print('Name updated')
    case 2:
      newPhone = input('Enter your new phone contact: \n')

      with open("contacts.txt", "r") as arquivo:
       linhas = arquivo.readlines()

      for i, linha in enumerate(linhas):
       if f"Name: {contactName}" in linha:
        linhas[i + 1] = f'Phone: {newPhone}\n'


      with open("contacts.txt", "w") as arquivo:
        arquivo.writelines(linhas)

      print('Phone updated')

    case 3:
      newEmail = input('Enter your new email contact: \n')

      with open("contacts.txt", "r") as arquivo:
       linhas = arquivo.readlines()

      for i, linha in enumerate(linhas):
       if f"Name: {contactName}" in linha:
        linhas[i + 2] = f'Email: {newEmail}\n'


      with open("contacts.txt", "w") as arquivo:
        arquivo.writelines(linhas)

      print('Emaill updated')

    case _:
      print('Invalid Option')

def deleteContact(contactName):
  with open("contacts.txt", "r") as arquivo:
    linhas = arquivo.readlines()

  for i, linha in enumerate(linhas):
    if f"Name: {contactName}" in linha:
      del linhas[i : i + 3]
  with open("contacts.txt", "w") as arquivo:
   arquivo.writelines(linhas)

  print('Contact deleted')




def quitSystem():
  print('Leaving')
  print('Thank you for using the system...')




quit = False
while not quit:
  menu()
  opt = int(input('Enter your option: \n'))
  match opt:
    case 1 :
      saveContact()
    case 2:
      listContacts()
    case 3:
      upName = input('Enter your name contact for update: \n')
      print(
        '--- Update Options ---\n'
        '1 - Update name\n'
        '2 - Update phone\n'
        '3 - Update email\n'
      )
      upOpt = int(input('Enter your option: ...\n'))
      updateContact(upOpt,upName)
    case 4:
      delName = input('Enter contact name want you delete: \n')
      deleteContact(delName)
    case 5:
     quitSystem()
     quit = not quit
    case _:
      print('*Option is invalid*')
