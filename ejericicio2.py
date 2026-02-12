transacciones = [
    ("2024-01-10", "Ana", "deposito", 5000, "MXN"),
    ("2024-01-12", "Luis", "retiro", 1500, "MXN"),
    ("2024-01-15", "Ana", "retiro", 2000, "MXN"),
    ("2024-01-18", "Carlos", "deposito", 7000, "MXN")
]

balances = {}

for fecha, cliente, tipo, monto, moneda in transacciones:
    
    if cliente not in balances:
        balances[cliente] = 0
    
    if tipo == "deposito":
        balances[cliente] += monto
    else:
        balances[cliente] -= monto

print("Balances finales:")
print(balances)

cliente_mayor, mayor_balance = max(balances.items(), key=lambda x: x[1])

print("\nCliente con mayor balance:", cliente_mayor)
print("Balance:", mayor_balance)
