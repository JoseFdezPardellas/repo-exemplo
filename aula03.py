"""
operadores matematicos

Principais operadores:
Operador    Exemplo     Resultado
+           10 + 5      15
-           10 - 5      5
*           10 * 5      50
/           10 / 3      3.333...
//          10 // 3     3 (divisão inteira)
%           10 % 3      1 (resto da divisão)
*           2 ** 3      8 (potência)

Usados para comparar valores + retornam True ou False.
Operador        Signifilado     Exemplo      
==              igualdade       10 = 10 →   True
!=              Diferente       10 != 5 -› True       
>               Maior que       10 > 5 → True
>               Menor que       10 ‹ 5 → False
>=              Maior ou igual  10 >= 10 → True
<=              Menor ou igual  5 ‹= 7 -› True

Usados para combinar expressões booleanas.
Operador    Significado                                                 Exemplo
and         Verdadeiro se **as duas condições** forem verdadeiras       (10 > 5) and (8 › 3) → True
or          Verdadeiro se **pelo menos uma condição** for verdadeira    (10 › 5) or (8 < 3)" + True
not         Inverte o valor lógico not (10 > 5)→ False                  not (10 > 5) -> False

"""
# Operaçoes básicas

idade_marcos = 10
idade_lucas = 20
# print("soma ", idade_marcos + idade_lucas)
# print("subraçao ", idade_marcos - idade_lucas)
# print("multiplicaçao ", idade_marcos * idade_lucas)
# print("divisao ", idade_marcos / idade_lucas)
# print("resto ", idade_marcos % idade_lucas)
# print("divisao inteira ", idade_marcos // idade_lucas)
# print("potencia ", idade_marcos ** idade_lucas)

# print(idade_marcos == idade_lucas)
# print(idade_marcos != idade_lucas)
# print(idade_marcos > idade_lucas)
# print(idade_marcos < idade_lucas)
# print(idade_marcos >= idade_lucas)
# print(idade_marcos <= idade_lucas)

id_true = True
id_false = False
# print("and ", id_true and id_false)
# print("or ", id_true or id_false)
# print("not false ", not id_false)

idade = 20
tem_carteira = True

print(idade >= 21 and tem_carteira)

print("=================================")

"""
Desafio:
- Criar duas variáveis notal e nota2.
Calcular a média.
Usar operadores relacionais e lógicos para verificar se o aluno foi aprovado:
Aprovado se média ›= 7 e presença ›= 75%

https://www.youtube.com/watch?v=VUVcwdbk_58
"""
nota1 = 8
nota2 = 7.5
media = 7
presenca = 80
print("média ", (nota1 + nota2)/ 2)
medialuno = (nota1 + nota2)/ 2
print("Aprovado ", media <= medialuno )

print("Aprovado ", medialuno >= media  and presenca >= 75 )
