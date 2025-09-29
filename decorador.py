"""criar e entender o conceito de decoradores"""
# def meu_decorador(funcao):
#     def funcao_modificada():
#         print("Algo antes da execução da função original.")
#         funcao()
#         print("Algo após a execução da função original.")

#     return funcao_modificada

# @meu_decorador
# def minha_funcao():
#     print("A função original está sendo executada.")

# @meu_decorador
# def meu_apelido():
#     print("Mas uma outra função em execução.")

# minha_funcao()
# meu_apelido()



"""Decoradores usando a função wrapper sintaxe"""

# def nome(funcao):
#     def wrapper():
#         print("Oi como te chamas?")
#         funcao() #a funcao que vai ser criada usando o decorador
#         print("Foste chamado.")
      
#     return wrapper

# @nome
# def meu_nome():
#     print("Chamo me Joaquim Eliseu.")
# meu_nome()