# --- EXERCÍCIO 1: Criação básica ---
print("=== EXERCÍCIO 1 ===")
filmes = ["Interestelar", "Matrix", "A Origem"]
filmes.append("Vingadores")
print("Lista de filmes:", filmes)

# --- EXERCÍCIO 2: Lista de Listas ---
print("\n=== EXERCÍCIO 2 ===")
livros = [
    [1, "Dom Casmurro", "Machado de Assis", 1899],
    [2, "1984", "George Orwell", 1949],
    [3, "O Pequeno Príncipe", "Antoine de Saint-Exupéry", 1943]
]
print("Biblioteca inicial criada.")

# --- EXERCÍCIO 3: Acesso a Índices ---
print("\n=== EXERCÍCIO 3 ===")
# Segundo livro é índice 1, Autor é índice 2
print("Autor do segundo livro:", livros[1][2])

# --- EXERCÍCIO 4: Iteração e f-strings ---
print("\n=== EXERCÍCIO 4 ===")
for livro in livros:
    print(f'ID: {livro[0]} | O livro "{livro[1]}" foi escrito por {livro[2]} em {livro[3]}.')

# --- EXERCÍCIO 5: Alteração Direta ---
print("\n=== EXERCÍCIO 5 ===")
# Primeiro livro é índice 0, Ano é índice 3
livros[0][3] = 2024
print("Ano atualizado do primeiro livro:", livros[0])

# --- EXERCÍCIO 6: Busca Simples ---
print("\n=== EXERCÍCIO 6 ===")
titulo_procurado = "1984"
for livro in livros:
    if livro[1] == titulo_procurado:
        print("Livro localizado!")
        break

# --- EXERCÍCIO 7: Tratamento de "Não Encontrado" ---
print("\n=== EXERCÍCIO 7 ===")
id_procurado = 99
encontrado = False

for livro in livros:
    if livro[0] == id_procurado:
        print("Livro localizado:", livro)
        encontrado = True
        break

if not encontrado:
    print("Livro não encontrado")

# --- EXERCÍCIO 8: Remoção de Registro ---
print("\n=== EXERCÍCIO 8 ===")
id_remover = 2
for indice, livro in enumerate(livros):
    if livro[0] == id_remover:
        livros.pop(indice)
        break

print("Lista de livros após remoção:", livros)

# --- EXERCÍCIO 9: Operações Combinadas (Cadastro) ---
print("\n=== EXERCÍCIO 9 ===")
funcionarios = []
funcionarios.append([1, "Carlos Silva", "Analista", 3500.00])
funcionarios.append([2, "Mariana Costa", "Desenvolvedora", 4800.00])

for func in funcionarios:
    print(f"ID: {func[0]} | Nome: {func[1]} | Cargo: {func[2]} | Salário: R$ {func[3]:.2f}")

# --- EXERCÍCIO 10: Desafio de Atualização Condicional ---
print("\n=== EXERCÍCIO 10 ===")
for func in funcionarios:
    if func[0] == 2:
        func[3] += 500
        print(f"Aumento aplicado! Novo salário de {func[1]}: R$ {func[3]:.2f}")
        break
