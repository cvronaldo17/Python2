#PROGRAMA7
#CristianRonaldoVillavazoGonzalez
pi=float(input("Ingrese precio de las pizzas"))
re=float(input("Ingrese precio de el refresco"))
capi=float(input("Ingrese pizzas vendidos"))
care=float(input("Ingrese refrescos vendidos"))
vepi=pi*capi
vere=re*care
total=vepi+vere
print("El pago total es: ",total)
if total>=500 :
    des=total*0.80
    print("El total de venta es: ",des,"ya con el 20% de descuento")
else :
    des=total*0.90
    print("El total de venta es: ",des,"ya con el 10% de descuento")
print("FIN DEL PROGRAMA")