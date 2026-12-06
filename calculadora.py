while(True):
 print('████████     ████     ██      ████████ ██   ██ ██         ████     ███████   ███████  ███████     ████')
 print('██    ██    ██  ██    ██      ██    ██ ██   ██ ██        ██  ██    ██    ██ ██     ██ ██   ██    ██  ██')
 print('██         ██    ██   ██      ██       ██   ██ ██       ██    ██   ██    ██ ██  █  ██ ███████   ██    ██')      
 print('██    ██  ██ ████ ██  ██      ██    ██ ██   ██ ██      ██ ████ ██  ██    ██ ██     ██ ██  ██   ██ ████ ██')      
 print('████████ ██        ██ ███████ ████████ ███████ ██████ ██        ██ ███████   ███████  ██   ██ ██        ██')
 print('[+] conta de mais......(+)')
 print('[/] conta de divisão...(/)')
 print('[*] conta de vezes.....(*)')
 print('[-] conta de menos.....(-)')
 print('[**] conta de potência..(**)')
 print('[0] sair...')

 escolha = int
 numero1 = float(input("Digite o primeiro número: "))
 operacao = input("Digite a operação (+, -, *, /): ")
 numero2 = float(input("Digite o segundo número: "))

 if(operacao == '+'):
  print(numero1 + numero2)
 elif(operacao == '-'):
  print(numero1 - numero2)
 elif(operacao == '/'):
  print(numero1 / numero2)
 elif(operacao == '*'):
  print(numero1 * numero2)
 elif(operacao == '**'):
  print(numero1 ** numero2)
 else:
  print('escolha inválida')

 print('histórico de cálcul0os')
 print(f'{numero1, operacao , numero2}')