import requests

def fetch_crypto_prices():
    
    #guardamos la URL de la api que vamos a usar en la variable URL.
    url="https://api.coingecko.com/api/v3/simple/price"
    
    #creamos el diccionario con los parametros que tendra.
    parameters={
        "ids":"bitcoin,ethereum,solana",
        "vs_currencies":"usd"
    }
    
    #get es un método HTTP para pedir información. Los argumentos que recibe son:
    #url → la dirección del servidor (la variable en donde guadamos la url, o sino podriamos ponerla directamente)
    #params → parámetros que agregamos a la URL
    #---------------------------------------------------------------------------------------------------------
    #pd: cuando igualamos response a request.get convertimos la variable response en un objeto de request, que
    #en donde hereda sus metodos y propiedades, como por ejemplo, estos:
    #response.status_code / response.text / response.json()
    try:
        response= requests.get(url,params=parameters,timeout=5)
        #lanza error si el servidor devuelve 400, 401, 404 o 500
        response.raise_for_status()
        #convertir la respuesta de la api en JSON y la guardamos en otra nueva variable llamada "data"
        data=response.json()
    #manejo de errores por si la api no responde, devolvemos lista vacia que en el main controlamos.   
    #Capturar cualquier error de requests 
    except requests.exceptions.RequestException as error:
        print("Error al conectar la API",error) 
        return[]   
    
    #creamos lista vacia y la cargamos con los datos de la api. 
    crypto_list=[]
        
    #data es un diccionario, y con items permite recorrer su CLAVE y VALOR.
    for name,info in data.items():
        #guardamos la clave valor de cada diccionario que recorremos de los diccionarios que tiene la var DATA.
        crypto= {
        "name":name.capitalize(),
        "price":info["usd"]
        }
        #guardamos los clave valor como crypto y los agregamos a la lista de crpyto_list.
        crypto_list.append(crypto)
    #retornamos la lista que luego se guardara en la variable a la cual le igualemos esta funcion.
    return crypto_list







