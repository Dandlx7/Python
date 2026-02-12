import streamlit as st

def main():
    st.title("convertidor de varios sistemas")
    

    x = st.text_input("Ingrese el numero a convertir:") #dato importante es necesario convertir a number para calcular #se usa string por tema de los hexadecimales

    options = st.selectbox("Seleccione una operacion:", 
                  options=["Decimal/octal","Octal/decimal", "Decimal/binario",
                           "Decimal/hexadecimal","Hexadecimal/decimal","Octal/hexadecimal",
                           "Hexadecimal/octal", "Binario/octal", "Octal/binario", "Binario/decimal"])
    
    resultado = None
    
    # Solo procesa si hay input
    if x:
        if options == "Decimal/octal":
            try:
                temp_x = int(x)
                while temp_x > 0:
                    resultado = temp_x%8 + resultado*10 if resultado is not None else 0
                    temp_x //= 8
            except ValueError:
                st.error("Ingrese un nmero decimal valido")
                
        elif options == "Octal/decimal":
            try:
                temp_x = int(x)
                resultado = 0
                potencia = 1
                while temp_x > 0:
                    digito = temp_x % 10
                    resultado += digito * potencia
                    potencia *= 8
                    temp_x //= 10
            except ValueError:
                st.error("Ingrese un numero octal valido")
                
        elif options == "Decimal/binario":
            try:
                temp_x = int(x)
                if temp_x <= 0:
                    resultado = "0"
                else:
                    binario = ""
                    while temp_x > 0:
                        residuo = int(temp_x % 2)
                        binario = str(residuo) + binario
                        temp_x = int(temp_x // 2)
                    resultado = binario
            except ValueError:
                st.error("Ingrese un numero decimal valido")
                
        elif options == "Binario/decimal":
            try:
                temp_x = int(x)
                resultado = 0
                potencia = 1
                while temp_x > 0:
                    digito = temp_x % 10
                    resultado += digito * potencia
                    potencia *= 2
                    temp_x //= 10
            except ValueError:
                st.error("Ingrese un numero binario Valido")
                
        elif options == "Decimal/hexadecimal":
            try:
                hexadecial =[
                    "0", "1", "2", "3", "4", "5", "6", "7", "8", "9",
                    "A", "B", "C", "D", "E", "F"
                ]
                dato = ""
                
                temp_x = int(x)
                while temp_x > 0:
                    residuo = temp_x % 16 
                    dato = hexadecial[residuo] + dato
                    temp_x //= 16
                resultado = dato
            except ValueError:
                st.error("Ingrese un numero decimal valido")
            
        elif options == "Hexadecimal/decimal":
            try:
                hexadecial =[
                    "0", "1", "2", "3", "4", "5", "6", "7", "8", "9",
                    "A", "B", "C", "D", "E", "F"
                ]
                
                dato = x.upper()
                resultado = 0
                potencia = 1
                for digito in reversed(dato):
                    valor = hexadecial.index(digito)
                    resultado += valor * potencia
                    potencia *= 16
            except ValueError:
                st.error("Ingrese un numero hexadecimal valido")
        
        elif options == "Octal/hexadecimal":
            try:
                hexadecial =[
                    "0", "1", "2", "3", "4", "5", "6", "7", "8", "9",
                    "A", "B", "C", "D", "E", "F"
                ]
                # octal a decimal
                temp_x = int(x)
                decimal = 0
                potencia = 1
                while temp_x > 0:
                    digito = temp_x % 10
                    decimal += digito * potencia
                    potencia *= 8
                    temp_x //= 10
                
                # decimal a hexadecimal
                dato = ""
                while decimal > 0:
                    residuo = decimal % 16 
                    dato = hexadecial[residuo] + dato
                    decimal //= 16
                resultado = dato
            except ValueError:
                st.error("Ingrese un numero octal valido")
        
        elif options == "Hexadecimal/octal":
            try:
                hexadecial =[
                    "0", "1", "2", "3", "4", "5", "6", "7", "8", "9",
                    "A", "B", "C", "D", "E", "F"
                ]
                
                dato = x.upper()
                resultado = 0
                potencia = 1
                for digito in reversed(dato):
                    valor = hexadecial.index(digito)
                    resultado += valor * potencia
                    potencia *= 16
                
                octal = ""
                while resultado > 0:
                    residuo = resultado % 8
                    octal = str(residuo) + octal
                    resultado //= 8
                resultado = octal
            except ValueError:
                st.error("Ingrese un numero hexadecimal valido")
            
        elif options == "Binario/octal":
            try:
                temp_x = int(x)
                decimal = 0
                potencia = 1
                while temp_x > 0:
                    digito = temp_x % 10
                    decimal += digito * potencia
                    potencia *= 2
                    temp_x //= 10
                
                octal = ""
                while decimal > 0:
                    residuo = decimal % 8
                    octal = str(residuo) + octal
                    decimal //= 8
                resultado = octal
            except ValueError:
                st.error("Ingrese un numero binario valido")
        
        elif options == "Octal/binario":
            try:
                temp_x = int(x)
                decimal = 0
                potencia = 1
                while temp_x > 0:
                    digito = temp_x % 10
                    decimal += digito * potencia
                    potencia *= 8
                    temp_x //= 10
                
                binario = ""
                if decimal == 0:
                    binario = "0"
                else:
                    while decimal > 0:
                        residuo = decimal % 2
                        binario = str(residuo) + binario
                        decimal //= 2
                resultado = binario
            except ValueError:
                st.error("Ingrese un numero octal valido")
        

        

        # Mostrar resultado
        if resultado is not None:
            st.success(f"Resultado: {resultado}")
    else:
        st.info("Ingrese un numero para convertir")
        
    st.divider()  # Separador visual
    st.subheader("Calculadora binaria")
    
    bin1= st.number_input("Ingrese el primer numero:",value=0, step=1)
    bin2=st.number_input("Ingrese el segundo numero:", value=0, step=1)
    
    operacion = st.selectbox ("Seleccione la operacion:",
                          options =["Suma", "Resta"])    
    resultado = None

    if bin1 and bin2:
        try:
            # BINARIO -> DECIMAL (primer número)
            temp_x = int(bin1)
            decimal1 = 0
            potencia = 1

            while temp_x > 0:
                digito = temp_x % 10
                decimal1 += digito * potencia
                potencia *= 2
                temp_x //= 10

            # BINARIO -> DECIMAL (segundo número)
            temp_y = int(bin2)
            decimal2 = 0
            potencia = 1

            while temp_y > 0:
                digito = temp_y % 10
                decimal2 += digito * potencia
                potencia *= 2
                temp_y //= 10

            # OPERACIÓN
            if operacion == "Suma":
                resultado_decimal = decimal1 + decimal2
            else:  # Resta
                if decimal1 < decimal2:
                    st.error("El resultado de la resta es negativo")
                    resultado_decimal = None
                else:
                    resultado_decimal = decimal1 - decimal2

            # DECIMAL -> BINARIO
            if resultado_decimal is not None:
                if resultado_decimal == 0:
                    resultado = "0"
                else:
                    binario = ""
                    while resultado_decimal > 0:
                        residuo = resultado_decimal % 2
                        binario = str(residuo) + binario
                        resultado_decimal //= 2
                    resultado = binario

        except ValueError:
            st.error("Algo falló... reintenta")

        if resultado is not None:
            st.success(f"Resultado: {resultado}")


if __name__ == "__main__":
    main()

