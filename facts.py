import requests
from colorama import Fore,Style
import os
clear =lambda:os.system('clear')
clear()
print(f'{Fore.BLUE}\n\n WELCOME TO THE RANDOM FACT GENERATOR! ')
#technology fact endpoint
url='https://uselessfacts.jsph.pl/random.json'
#function to fetch and display random technology fact
def get_random():
    response=requests.get(url)
    if response.status_code==200:
        fact_data=response.json()
        clear()
        print(f'\n\n{Style.RESET_ALL}Did you know?...{Fore.CYAN}\n{fact_data['text']}')
    else:
        print(f'{Fore.RED}ERROR! Failed to fetch facts!')
while True:
    user=input(f'\n{Fore.WHITE}Press ENTER to get random facts and type q to exit.')
    if user.lower()=='q':
        break
    get_random()
clear()
print(f'\n\n{Fore.YELLOW}Thanks for using this application which utilised Random Useless Facts API!')