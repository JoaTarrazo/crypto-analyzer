import json

#funciones.
#-----------------------------------------------------------------------------------------------------  

#-----------------------------------------------------------------------------------------------------  
#pedir cripto al user y validar datos.
def get_crypto_from_user(crypto_data):
    while True:
        new_name_crypto=input("Ingrese el nombre de su nueva cryptomoneda: ").strip()
        
        if new_name_crypto=="":
            print("Error, el nombre no puede estar vacio.")
        
        elif any(c["name"].lower() == new_name_crypto.lower() for c in crypto_data):
            print("La criptomoneda ya existe.")
        else:
            break
            
        
    #pido precio de la crypto al user y valido que sea un numero lo que ingresa.
    while True:
        try:            
            new_price_crypto=float(input("Ingrese el precio de su nueva cryptomoneda: "))
            if new_price_crypto <= 0:
                print("El precio debe ser mayor a 0")
                continue      
            break
        except ValueError:
            print("Error, ingrese un numero valido.")
            
    return {"name":new_name_crypto,"price":new_price_crypto}
  
            
#-----------------------------------------------------------------------------------------------------     
#calcular promedio y devolvemos el valor del promedio.
def calculate_average(crypto_data):
    
    total_price=0
    
    if len(crypto_data) == 0:
        return 0
    
    for crypto in crypto_data:
        total_price+=crypto["price"] 
    
    return total_price / len(crypto_data)

#-----------------------------------------------------------------------------------------------------  
#escuentra la cripto con mas valor en la lista y devuelve el diccionario de la cripto mas cara.

def find_most_expensive(crypto_data):
    
    most_expensive=None
    
    if not crypto_data:
        return None
    
    for crypto in crypto_data:
        if most_expensive is None:
            most_expensive = crypto
        elif crypto["price"] > most_expensive["price"]:
            most_expensive=crypto
            
    return most_expensive
            


#-----------------------------------------------------------------------------------------------------  
#escuentra la cripto con menos precio en la lista y devuelve el diccionario de la cripto mas barata.
def find_cheapest(crypto_data):
    
    
    cheapest=None
    
    if not crypto_data:
        return None
    
    for crypto in crypto_data:
        if cheapest is None:
            cheapest = crypto
        elif crypto["price"] < cheapest["price"]:
            cheapest=crypto
            
    return cheapest

#-----------------------------------------------------------------------------------------------------  
#ordena una lista por su key: "price" y la devuelve.
def sort_crypto(crypto_data):
    
    return sorted(crypto_data,key=lambda crypto: crypto["price"],reverse=True)

#-----------------------------------------------------------------------------------------------------  
#muestra el ranking de cryptos segun su precio.
def print_ranking(sorted_crypto_data):
    print("\nRanking de cryptomonedas:\n")
    potition=1
    
    if not sorted_crypto_data:
        print("No hay criptomonedas para mostrar.")
        return
    
    for crypto in sorted_crypto_data:
        print(f"{potition} -- {crypto["name"]} -- ${crypto["price"]} USD")
        potition+=1

#-----------------------------------------------------------------------------------------------------  
#guarda CRYPTOS en archivo de manera persistente aunque se cierre el program.
def save_cryptos_to_file(crypto_data_list,filename="cryptos.json"):
    
    with open(filename,"w") as file:
        #open abre el archivo, y "w" es modo escritura, que; si no existe el archivo, LO CREA con el nombre de "crpytos.json"
        #y si ya existiera, lo sobreescribe.
        json.dump(crypto_data_list,file,indent=4)
        #json.dump 1er argumento:recibe una lista python 2do arg: archivo json donde lo guardara, 3er arg: cambia esteticamente el texto.


#-----------------------------------------------------------------------------------------------------  
#cargar las crypto desde archivo json
def load_cryptos_from_file(filename="cryptos.json"):
    
    try:
        with open(filename,"r") as file:
            #open abre el archivo, "r" es modo lectura.
            return json.load(file)
            
        
    except FileNotFoundError:
        #retornamos en caso de error una lista vacia.
        return []    


#-----------------------------------------------------------------------------------------------------  
            
    

#-----------------------------------------------------------------------------------------------------  



#-----------------------------------------------------------------------------------------------------  



#-----------------------------------------------------------------------------------------------------  



#-----------------------------------------------------------------------------------------------------  



#-----------------------------------------------------------------------------------------------------  



#-----------------------------------------------------------------------------------------------------  



#-----------------------------------------------------------------------------------------------------  



#-----------------------------------------------------------------------------------------------------  



#-----------------------------------------------------------------------------------------------------  
       