from utils import (
get_crypto_from_user,
    calculate_average,
    find_most_expensive,
    find_cheapest,
    sort_crypto,
    print_ranking,
    save_cryptos_to_file,
)


def main_menu(crypto_data, user_cryptos):
    
    while True:
        print("\n==== CRYPTO ANALYZER ====")
        print("1 - Ver ranking")
        print("2 - Agregar crypto")
        print("3 - Ver estadísticas")
        print("4 - Salir")
        
        option = input ("Seleccione una opcion: ")
        
        if option == "1":
            sorted_crypto_data=sort_crypto(crypto_data)
            print_ranking(sorted_crypto_data)   
               
        elif option == "2":
            new_crypto=get_crypto_from_user(crypto_data)
            user_cryptos.append(new_crypto)
            crypto_data.append(new_crypto)
            save_cryptos_to_file(user_cryptos)
            print("\nCriptomoneda agregada a la base de datos.")
            
        elif option == "3":
            most_expensive=find_most_expensive(crypto_data)
            cheapest=find_cheapest(crypto_data)   
            average_price=calculate_average(crypto_data)
            
            if most_expensive:
                print(f"\nla criptomoneda: {most_expensive["name"]} es la mas cara con un valor de: ${most_expensive["price"]} USD.")
            else:
                print("No hay criptomonedas en la base de datos para mostrar.")
                
            if cheapest:
                 print(f"\nla criptomoneda: {cheapest["name"]} es la mas barata con un valor de: ${cheapest["price"]} USD.")
            else:
                print("No hay criptomonedas en la base de datos para mostrar.")    
                
            if crypto_data:
                 print(f"\nEl precio promedio de las cryptomonedas es: ${average_price} USD.")
            else:
                print("no se puede calcular el promedio ya que la base de datos esta vacia.")
        
        elif option=="4":
            print("Saliendo del programa...")
            break
        
        else:
            print("Opcion invalida, por favor, vuelva a intentarlo: ")