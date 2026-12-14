#Variables a declarar
capitaltotal=10700     # int capital total mes 1
capital_mes=700        # int capital aportado al ahorro mensual
tipo_interes=2.5   # float tipo de interes anual

#Calculo del capital total al final del año 1, con interes mensual compuesto

for mes in range(12):
    capitaltotal = (capitaltotal + capital_mes) * (1 + tipo_interes / (12 * 100))

capital_final = capitaltotal
capital_final = round(capital_final, 2)
print(f"El capital final al final del año 1 es: {capital_final}")
