

#Clase y metodos
class CuentaBancaria:
    def __init__(self, titular, saldo_inicial=0):
        self._titular = titular

        if saldo_inicial < 0:
            raise ValueError("El saldo inicial no puede ser negativo")
        self._saldo = saldo_inicial

    def depositar(self, cantidad):
        if cantidad > 0:
            self._saldo += cantidad
            return True
        return False

    def retirar(self, cantidad):
        if cantidad <= self._saldo:
            self._saldo -= cantidad
            return True
        return False    


#Prueba de la clase CuentaBancaria
miCuenta = CuentaBancaria("Rodrigo", 200)


# Metodo depositar
print(miCuenta.depositar(100))


# Metodo depositar(cantidad negativa)
print(miCuenta.depositar(-100))


# Metodo retirar
print(miCuenta.retirar(50))


# Metodo retirar (retiro mayor al saldo)
print(miCuenta.retirar(509000))

