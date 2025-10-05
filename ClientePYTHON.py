from zeep import Client
#CREAR EL CLIENTE
cliente= Client('http://localhost:8080/TareaServerWebSOAP/WSOperaciones?WSDL')

#1.Login

if cliente.service.Login("kevin","kevin123"):
    print("CREDENCIALES CORRECTAS")
else:
    print("CREDENCIALES INCORRECTAS")

#2.PROCESAR PAGO

if cliente.service.ProcesarPago(200,250):
    print("PAGO REALIZADO")
else:
        print("PAGO NO REALIZADO")

