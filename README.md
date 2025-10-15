# 🏦 Sistema Bancário - Desafio DIO Backend Python

## 📋 Descrição do Projeto

Este projeto é parte de um desafio da Digital Innovation One (DIO) focado em backend Python. O objetivo é desenvolver e otimizar um Sistema Bancário utilizando funções Python para aprimorar a estrutura e eficiência do código.

Neste desafio, você terá a oportunidade de refatorar um sistema bancário, implementando as operações de depósito, saque e extrato em funções específicas e reutilizáveis. O projeto demonstra conceitos avançados de programação Python, com foco em:

- 🔄 Refatoração de código
- 🎯 Criação de funções modulares e reutilizáveis
- 📊 Estruturação de dados com dicionários
- ✅ Validação de dados e regras de negócio
- 🎨 Interface de usuário via terminal

## ✨ Funcionalidades

### Gerenciamento de Usuários
- **Criar Usuário**: Cadastro de novos usuários com validação de CPF único
  - Nome completo
  - Data de nascimento
  - CPF (apenas números)
  - Endereço completo

### Gerenciamento de Contas
- **Criar Conta Corrente**: Criação de contas vinculadas a usuários cadastrados
  - Agência fixa: 0001
  - Número de conta sequencial
  - Vinculação por CPF do usuário

### Operações Bancárias
- **Depósito**: Adicionar valores à conta
  - Validação de valores positivos
  - Registro no extrato

- **Saque**: Retirar valores da conta
  - Limite de R$ 500,00 por saque
  - Máximo de 3 saques por sessão
  - Validação de saldo disponível
  - Registro no extrato

- **Extrato**: Visualizar todas as movimentações
  - Histórico de depósitos e saques
  - Saldo atual da conta

## 🚀 Como Executar

### Pré-requisitos
- Python 3.x instalado

### Executando o Projeto

1. Clone o repositório ou baixe o arquivo `desafio.py`

2. Navegue até o diretório do projeto:
```bash
cd desafio-sistema-bancario-dio-backend-python
```

3. Execute o programa:
```bash
python desafio.py
```

## 🎮 Como Usar

Ao executar o programa, você verá um menu interativo:

```
[u] Criar Usuário
[c] Criar Conta Corrente
[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair
```

### Fluxo Recomendado

1. **Primeiro**: Criar um usuário (opção `u`)
2. **Segundo**: Criar uma conta corrente (opção `c`)
3. **Depois**: Realizar operações bancárias (depósito, saque, extrato)

### Exemplos de Uso

#### Criar Usuário
```
=> u
CPF (somente números): 12345678900
Informe seu nome: João Silva
data de nascimento: 01/01/1990
endereço (logradouro, nº - bairro - cidade/sigla estado): Rua ABC, 123 - Centro - São Paulo/SP
```

#### Realizar Depósito
```
=> d
Informe o valor do depósito: 1000.00
```

#### Realizar Saque
```
=> s
Informe o valor do saque: 200.00
```

## 🏗️ Estrutura do Código

### Funções Principais

- `main()`: Função principal que gerencia o menu e fluxo do programa
- `criar_usuario(usuarios)`: Cadastra novos usuários com validação de CPF
- `criar_conta_corrente(contas, usuarios)`: Cria contas correntes vinculadas a usuários
- `deposito(saldo, valor, extrato)`: Processa depósitos e atualiza extrato
- `saque(saldo, valor, limite, extrato, numero_saques, LIMITE_SAQUES)`: Processa saques com validações
- `mostrar_extrato(saldo, extrato)`: Exibe o extrato formatado

## 📊 Regras de Negócio

- **CPF**: Deve ser único no sistema
- **Conta Corrente**: Só pode ser criada para usuários cadastrados
- **Limite de Saque**: R$ 500,00 por operação
- **Limite de Saques**: 3 saques por sessão
- **Depósitos**: Apenas valores positivos são aceitos
- **Agência**: Fixa em "0001" para todas as contas

## 🛠️ Tecnologias Utilizadas

- **Python 3.x**: Linguagem de programação principal
- **Estruturas de Dados**: Listas e Dicionários
- **Programação Funcional**: Organização em funções modulares

## 📝 Aprendizados

Este projeto demonstra:
- ✅ Refatoração de código para melhor manutenibilidade
- ✅ Uso de funções com diferentes parâmetros e retornos
- ✅ Manipulação de estruturas de dados complexas
- ✅ Validação de entrada de dados
- ✅ Implementação de regras de negócio
- ✅ Boas práticas de programação Python

## 🎯 Melhorias Futuras

Possíveis extensões do projeto:
- [ ] Persistência de dados em banco de dados ou arquivo
- [ ] Sistema de autenticação por senha
- [ ] Transferências entre contas
- [ ] Relatórios detalhados
- [ ] Interface gráfica (GUI)
- [ ] Tratamento de exceções mais robusto
- [ ] Histórico de transações por data
- [ ] Múltiplas contas por usuário

## 👨‍💻 Autor

Desenvolvido como parte do desafio da Digital Innovation One (DIO) - Bootcamp Backend Python
@luizhenriqueoliv

## 📄 Licença

Este projeto é de código aberto e está disponível para fins educacionais.

---

⭐ Se este projeto foi útil para você, considere dar uma estrela no repositório!
