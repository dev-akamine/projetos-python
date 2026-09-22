import calendar
import locale

try:
    locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')
except locale.Error:
    pass  

print('\n Gerador de Calendário \n')

while True:
    try:
        mes = int(input('Digite um mês entre 1 - 12: '))
        if 1 <= mes <= 12:
            break
        print('Mês inválido! Digite um valor entre 1 e 12.')
    except ValueError:
        print('Digite apenas números.')

try:
    ano = int(input('Digite um ano: '))
except ValueError:
    print('Ano inválido!')
    exit()

print('\n Seu calendário \n')
print(calendar.month(ano, mes))