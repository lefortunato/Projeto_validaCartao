# Projeto_validaCartao
Desafio Dio - Criar um validador de cartão que identifica a bandeira

# 💳 Validador de Bandeira de Cartão de Crédito

Aplicação web desenvolvida em **Python** utilizando o framework **Flask** para identificar a bandeira de um cartão de crédito a partir do seu número. O algoritmo utiliza regras de prefixos e intervalos de BIN (Bank Identification Number) para determinar a emissora do cartão.

---

## 🚀 Bandeiras Suportadas

A aplicação valida e identifica as seguintes bandeiras de cartão de crédito:

- **Visa** (inicia com `4`)
- **MasterCard** (inicia entre `51-55` ou faixa `2221-2720`)
- **Elo** (inicia com prefixos específicos como `4011`, `4312`, `4389`, `6504`, entre outros)
- **American Express** (inicia com `34` ou `37`)
- **Discover** (inicia com `6011`, `65` ou faixa `644-649`)
- **Hipercard** (inicia com `6062`)
- **Diners Club** (inicia entre `300-305`, `36` ou `38`)
- **JCB** (inicia na faixa `3528-3589`)
- **EnRoute** (inicia com `2014` ou `2149`)
- **Voyager** (inicia com `8699`)
- **Aura** (inicia com `50`)

---

## 📂 Estrutura de Pastas do Projeto

Este projeto foi criado e testado no VSCode.

```text
validador_cartao/
├── app.py              # Servidor Flask e gerenciamento de rotas
├── validator.py        # Lógica de validação das bandeiras por prefixo
└── templates/
    └── index.html      # Interface gráfica web (HTML/CSS)
```

## 🛠️ Como Executar o Projeto

### Pré-requisitos
* **Python 3.8+** instalado.

### Passo a Passo

1. **Clonar o repositório:**

    ```bash
    git clone [https://github.com/seu-usuario/validador-cartao.git](https://github.com/seu-usuario/validador-cartao.git)
    cd validador-cartao 
    ```
3. **(Opcional) Criar e ativar um ambiente virtual:**

    * **Linux/macOS:** </br>
   
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```
    
    * **Windows:** </br>

   ```bash
    python -m venv venv
    venv\Scripts\activate
    ```
5. **Instalar as dependências:**
    ```bash
    pip install flask
    ```
6. **Iniciar a aplicação:**
   ```bash
   python app.py  
   ```
7. **Acessar a interface web:**  
   Abra o seu navegador e acesse: `http://127.0.0.1:5000`

## 🧪 Como Gerar Números para Teste

Para realizar testes práticos com números válidos de diferentes bandeiras, utilize o gerador gratuito do **4Devs**:

👉 [**Gerador de Número de Cartão de Crédito - 4Devs**](https://www.4devs.com.br/gerador_de_numero_cartao_credito)

### Instruções de Teste:
1. Acesse o link acima.
2. Escolha a bandeira desejada (ex: Visa, MasterCard, Elo, Amex).
3. Clique em **"Gerar Cartão"**.
4. Copie o número gerado e insira no campo de entrada da sua aplicação web para validar o resultado.

---

## 📄 Licença

Este projeto está sob a licença MIT. Sinta-se livre para usar, modificar e contribuir!  
