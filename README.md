Analizador de crypto monedas, que trae la informacion de una API, simulando un proyecto real con api, contiene menu interactivo que permite al usuario agregar mas cryptos, guardarlas en formato JSON para que perduren en la base de datos, las cuales se cargan al comenzar el programa.

Utilizacion de Apis, import Json, Request.
    
    
    
#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
    
    NOTAS PERSONALES:
    #pido crypto al user a traves de funcion con input.
    new_crypto=get_crypto_from_user()
    
    #la agrego a la lista
    user_cryptos.append(new_crypto)
    
    #guardo solo la crypto agregada por el user en archivo json para que perdure.
    save_cryptos_to_file(user_cryptos)
    
    #agrego la ultima crypto que agrego el usuario en memoria para realizar las operaciones, ya que crypto_data era la union de: api_cryptos+user_cryptos
    #pero en esa linea de codigo, aun no le habiamos pedido la crypto al usuario, por lo cual, si el usuario agrega una nueva crypto, no la estariamos
    #usando para las comparaciones de mas cara, mas barata y promedio/ranking.
    crypto_data.append(new_crypto)
    
    #calculo y guardo en las variables el diccionario de la crypto mas cara, mas barata. 
    #most_expensive=find_most_expensive(crypto_data)
    #cheapest=find_cheapest(crypto_data)
    
    #calculo y guardo como float el valor promedio del precio de todas las criptos.
    average_price=calculate_average(crypto_data)
    
    #ordeno la lista segun el precio de cada crypto.
    sorted_crypto_data=sort_crypto(crypto_data)
    
   
    #muestro la mas cara.
    #el if es por si contiene algo, significa si ES TRUE, lo muestro, else: print de error.
    
    if most_expensive:
       print(f"\nla criptomoneda: {most_expensive["name"]} es la mas cara con un valor de: ${most_expensive["price"]} USD.")
    else:
        print("No hay criptomonedas en la base de datos para mostrar.")
    #muestro la mas barata.
    if cheapest:
        print(f"\nla criptomoneda: {cheapest["name"]} es la mas barata con un valor de: ${cheapest["price"]} USD.")
    else:
        print("No hay criptomonedas en la base de datos para mostrar.")    
    #muestro promedio.
    if crypto_data:
        print(f"\nEl precio promedio de las cryptomonedas es: ${average_price} USD.")
    else:
        print("no se puede calcular el promedio ya que la base de datos esta vacia.")
    #muestro ranking ordenado.
    print_ranking(sorted_crypto_data)


