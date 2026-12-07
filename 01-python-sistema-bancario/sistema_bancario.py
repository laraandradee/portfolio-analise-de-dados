
class BankSystem:
    def __init__(self):
        self.users = {}

    def create_account(self):
        username = input("Digite o nome de usuário: ").strip()
        if username in self.users:
            print("Este usuário já existe.")
            return
        password = input("Digite a senha: ").strip()
        self.users[username] = {'password': password, 'balance': 0.0}
        print("Conta criada com sucesso!")

    def login(self):
        username = input("Digite o nome de usuário: ").strip()
        if username not in self.users:
            print("Este usuário não existe.")
            return None
        password = input("Digite a senha: ").strip()
        if self.users[username]['password'] == password:
            print("Login bem sucedido!")
            return username
        else:
            print("Senha incorreta.")
            return None

    def deposit(self, username):
        try:
            amount = float(input("Digite o valor do depósito: "))
            if amount <= 0:
                print("O depósito deve ser positivo!")
                return
            self.users[username]['balance'] += amount
            print("Depósito realizado com sucesso!")
        except ValueError:
            print("Valor inválido!")

    def withdraw(self, username):
        try:
            amount = float(input("Digite o valor do saque: "))
            if amount <= 0:
                print("O saque deve ser positivo!")
                return
            if amount > self.users[username]['balance']:
                print("Saldo insuficiente!")
                return
            self.users[username]['balance'] -= amount
            print("Saque realizado com sucesso!")
        except ValueError:
            print("Valor inválido")

    def check_balance(self, username):
        balance = self.users[username]['balance']
        print(f"Saldo atual: ${balance:.2f}")

    def run(self):
        while True:
            print("\n========== Bem-vindo ao Simulador de Banco ==========")
            print("1. Criar conta")
            print("2. Fazer login")
            print("3. Sair")
            choice = input("Escolha uma opção: ").strip()

            if choice == '1':
                self.create_account()
            elif choice == '2':
                username = self.login()
                if username:
                    while True:
                        print("\n========== Menu ==========")
                        print("1. Depositar")
                        print("2. Sacar")
                        print("3. Verificar saldo")
                        print("4. Fazer logout")
                        user_choice = input("Escolha uma opção: ").strip()

                        if user_choice == '1':
                            self.deposit(username)
                        elif user_choice == '2':
                            self.withdraw(username)
                        elif user_choice == '3':
                            self.check_balance(username)
                        elif user_choice == '4':
                            print("Logout realizado com sucesso!")
                            break
                        else:
                            print("Opção inválida")
            elif choice == '3':
                print("Obrigado por usar o Simulador de Banco. Volte sempre!")
                break
            else:
                print("Opção inválida!")


if __name__ == "__main__":
    bank_system = BankSystem()
    bank_system.run()
