from cryptography.fernet import Fernet
from cryptography.fernet import InvalidToken
from time import sleep
import pyperclip
import sys
from colorama import init, Fore , Style
init(autoreset=True)
#------------------------------------------
def banner():
    print(Fore.CYAN + Style.BRIGHT + "🔐 Simple Encryptor v1.0")
    print(Fore.WHITE + "Created by Amir7027\n")
#------------------------------------------
def show_menu():
    print(Fore.YELLOW + '[1]: generate key', end='\t')
    print(Fore.BLUE + '[2]: encrypt', end='\t')
    print(Fore.GREEN + '[3]: decrypt', end='\t')
    print(Fore.MAGENTA + '[4]: exit')
    print(Fore.RED + 'Note : the output will automatically be sent to your clipboard')
    try :
        choice = int(input('Enter your choice: '))
        if choice == 1:
            generate_key()
        elif choice == 2:
            encrypt()
        elif choice == 3:
            decrypt()
        elif choice == 4:
            print(Fore.MAGENTA + 'Goodbye!')
            sleep(1)
            sys.exit(0)
        else :
            print(Fore.RED + Style.BRIGHT + 'Invalid choice. Try again.')
    except ValueError:
        print(Fore.RED + Style.BRIGHT + 'You should select a number!!!')

#------------------------------------------
def generate_key():
    key = Fernet.generate_key()
    print(Fore.YELLOW + str(key , 'utf-8'))
    pyperclip.copy(str(key , 'utf-8'))
    print(Fore.CYAN + '✔ Copied to clipboard!')

def encrypt():
    try:
        message = input(Fore.GREEN +'enter message to encrypt: ')
        mb = message.encode('utf-8')
        key = Fernet(input(Fore.YELLOW + 'enter encryption key: '))
        output = key.encrypt(mb)
        print(Fore.BLUE + 'the encrypted message is : ' + str(output , 'utf-8'))
        pyperclip.copy(str(output , 'utf-8'))
        print(Fore.CYAN + '✔ Copied to clipboard!')
    except Exception as e:
        print(Fore.RED + Style.BRIGHT + f'Encryption failed: {e}')

def decrypt():
    try:
        message = input(Fore.BLUE + 'enter message to decrypt: ')
        mb = message.encode('utf-8')
        key = Fernet(input(Fore.YELLOW + 'enter encryption key: '))
        output = key.decrypt(mb)
        print(Fore.GREEN + 'the decrypted message is : ' + str(output , 'utf-8'))
        pyperclip.copy(str(output , 'utf-8'))
        print(Fore.CYAN + '✔ Copied to clipboard!')
    except InvalidToken:
        print(Fore.RED + Style.BRIGHT + 'Error: You don’t have the right key or the data is corrupted.')

#----------------------------------------------
def main():
    banner()
    first_time = True
    while True:
        if not first_time:
            print('\n')
        first_time = False
        show_menu()

if __name__ == "__main__":
    main()
#-----------------------------------------