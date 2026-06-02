# Ejercicio 10 - Ejemplo de Programación Orientada a Objetos

# Clase simple para simular una cuenta bancaria

class CuentaBancaria:
    def __init__(self, titular, saldo_inicial=0):
        self.titular = titular
        self.saldo = saldo_inicial
        print(f"Cuenta creada para {self.titular}")

    def depositar(self, cantidad):
        """Método para depositar dinero"""
        if cantidad > 0:
            self.saldo += cantidad
            print(f"Se depositaron ${cantidad}. Saldo actual: ${self.saldo}")
        else:
            print("La cantidad debe ser mayor a 0")

    def retirar(self, cantidad):
        """Método para retirar dinero"""
        if cantidad > 0 and cantidad <= self.saldo:
            self.saldo -= cantidad
            print(f"Se retiraron ${cantidad}. Saldo actual: ${self.saldo}")
        else:
            print("No tienes suficiente saldo o cantidad inválida")

    def mostrar_saldo(self):
        """Método para ver el saldo"""
        print(f"Saldo actual de {self.titular}: ${self.saldo}")


# Ejemplo de uso
if __name__ == "__main__":
    # Crear una cuenta
    mi_cuenta = CuentaBancaria("Anderson", 1000)
    
    mi_cuenta.mostrar_saldo()
    mi_cuenta.depositar(500)
    mi_cuenta.retirar(300)
    mi_cuenta.mostrar_saldo()
