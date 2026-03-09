from utils import (load_cryptos_from_file,)

from menu import (main_menu)

from api_clients import fetch_crypto_prices

 #--------------------------------------------------IMPORTS-------------------------------------------------------------------------

def main():
    
    #cargamos las crypto del archivo: EN LA PRIMERA VUELTA, esto no crea ningun archivo, por lo que retorna una lista vacia por except.
    #luego de ejecutar la funcion "save_cryptos_to_file" recien ahi se crea el archivo, entonces la segunda vez que ejecutemos el programa...
    #va a poder leer el archivo creado y traerlo.
    user_cryptos = load_cryptos_from_file()
    
    #traemos las cryptos de la API.
    api_cryptos=fetch_crypto_prices()
    
    #unimos ambas listas: al principio la user_crypto esta vacia.
    crypto_data = api_cryptos + user_cryptos
    
    #--------------------------------------------------MAIN MENU-------------------------------------------------------------------------
    main_menu(crypto_data,user_cryptos) 
    
main()