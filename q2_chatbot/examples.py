"""
Example Q&A pairs demonstrating the Python programming chatbot.
These examples cover common Python topics: lists, dicts, functions, 
list comprehension, and exception handling.
"""

# Example conversations demonstrating the chatbot's capabilities
EXAMPLES = [
    {
        "question": "Como criar uma lista em Python?",
        "answer": """Para criar uma lista em Python, você usa colchetes []. Aqui estão alguns exemplos:

```python
# Lista vazia
lista_vazia = []

# Lista com elementos
frutas = ["maçã", "banana", "laranja"]

# Lista com diferentes tipos
misturada = [1, "texto", 3.14, True]

# Lista usando o construtor list()
numeros = list(range(1, 6))  # [1, 2, 3, 4, 5]
```

Você também pode adicionar elementos depois:
```python
frutas = []
frutas.append("maçã")      # Adiciona no final
frutas.insert(0, "banana") # Adiciona na posição 0
```"""
    },
    
    {
        "question": "What's the difference between a list and a dictionary in Python?",
        "answer": """Great question! Lists and dictionaries are both collections, but they work differently:

**Lists:**
- Ordered collection indexed by position (0, 1, 2, ...)
- Access elements by numeric index
- Good for sequences of items

```python
fruits = ["apple", "banana", "orange"]
print(fruits[0])  # "apple"
```

**Dictionaries:**
- Unordered collection of key-value pairs
- Access elements by key (can be string, number, etc.)
- Good for associating data

```python
person = {"name": "John", "age": 30, "city": "NYC"}
print(person["name"])  # "John"
```

Use lists when order matters and you have a sequence. Use dictionaries when you need to look up values by meaningful keys."""
    },
    
    {
        "question": "Como criar uma função em Python?",
        "answer": """Para criar uma função em Python, use a palavra-chave `def`:

```python
# Função simples sem parâmetros
def saudar():
    print("Olá!")

# Função com parâmetros
def saudar_pessoa(nome):
    print(f"Olá, {nome}!")

# Função que retorna um valor
def somar(a, b):
    return a + b

# Função com valor padrão
def saudar_com_titulo(nome, titulo="Sr."):
    return f"Olá, {titulo} {nome}!"
```

Como usar:
```python
saudar()                           # Olá!
saudar_pessoa("Maria")             # Olá, Maria!
resultado = somar(5, 3)            # resultado = 8
msg = saudar_com_titulo("Silva")   # Olá, Sr. Silva!
```

Dicas:
- Use nomes descritivos para funções (verbos geralmente)
- Docstrings ajudam a documentar: coloque uma string logo após `def`
- Funções devem fazer uma coisa bem feita"""
    },
    
    {
        "question": "What is list comprehension and how do I use it?",
        "answer": """List comprehension is a concise way to create lists in Python. It's more readable and often faster than traditional loops.

**Basic syntax:**
```python
[expression for item in iterable if condition]
```

**Examples:**

1. **Square numbers:**
```python
# Traditional way
squares = []
for x in range(10):
    squares.append(x**2)

# List comprehension
squares = [x**2 for x in range(10)]
# [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
```

2. **Filter even numbers:**
```python
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = [x for x in numbers if x % 2 == 0]
# [2, 4, 6, 8, 10]
```

3. **Transform strings:**
```python
names = ["alice", "bob", "charlie"]
uppercase = [name.upper() for name in names]
# ["ALICE", "BOB", "CHARLIE"]
```

4. **Nested comprehension:**
```python
matrix = [[i*j for j in range(3)] for i in range(3)]
# [[0, 0, 0], [0, 1, 2], [0, 2, 4]]
```

List comprehensions are powerful but keep them readable - if it gets too complex, use a regular loop!"""
    },
    
    {
        "question": "Como fazer tratamento de exceções em Python?",
        "answer": """O tratamento de exceções em Python usa os blocos `try`, `except`, `else` e `finally`:

**Estrutura básica:**
```python
try:
    # Código que pode gerar erro
    numero = int(input("Digite um número: "))
    resultado = 10 / numero
except ValueError:
    # Trata erro de conversão
    print("Isso não é um número válido!")
except ZeroDivisionError:
    # Trata divisão por zero
    print("Não pode dividir por zero!")
except Exception as e:
    # Captura qualquer outra exceção
    print(f"Erro inesperado: {e}")
else:
    # Executa se NÃO houver exceção
    print(f"Resultado: {resultado}")
finally:
    # SEMPRE executa (com ou sem erro)
    print("Operação finalizada")
```

**Exemplo prático - leitura de arquivo:**
```python
try:
    with open("dados.txt", "r") as arquivo:
        conteudo = arquivo.read()
        print(conteudo)
except FileNotFoundError:
    print("Arquivo não encontrado!")
except PermissionError:
    print("Sem permissão para ler o arquivo!")
```

**Lançar suas próprias exceções:**
```python
def validar_idade(idade):
    if idade < 0:
        raise ValueError("Idade não pode ser negativa!")
    if idade > 150:
        raise ValueError("Idade inválida!")
    return True
```

Dicas:
- Seja específico nas exceções que captura
- Não use `except:` genérico (dificulta debug)
- Use `finally` para limpeza (fechar arquivos, conexões, etc.)"""
    }
]


def print_examples():
    """
    Print all example Q&A pairs in a formatted way.
    """
    print("=" * 80)
    print("Python Programming Chatbot - Example Q&A Pairs")
    print("=" * 80)
    print()
    
    for i, example in enumerate(EXAMPLES, 1):
        print(f"Example {i}:")
        print(f"Q: {example['question']}")
        print(f"\nA: {example['answer']}")
        print("\n" + "-" * 80 + "\n")


if __name__ == "__main__":
    print_examples()
