# Calculadora com algumas funções

Projeto de estudo de lógica e interface gráfica em Python: uma calculadora com as operações
básicas (adição, subtração, multiplicação e divisão) e interface feita com Tkinter.

## Estrutura

| Caminho | Conteúdo |
| ------- | -------- |
| `calculadora_v0.1.py` a `calculadora_v0.4.py` | Versões da calculadora, da primeira à mais recente |
| `logica/operacoes/` | Uma função por operação (`adicao`, `subtracao`, `multiplicacao`, `divisao`, `potenciacao`, `raiz`) |
| `logica/calculadora_backend_v1.py` | Primeira versão da lógica separada da interface |
| `interface_test.py` | Testes de layout da janela |
| `logo.png` | Ícone da janela |

## Como rodar

Requer Python 3 com Tkinter (já incluído no instalador do Python para Windows; no Linux, instale
o pacote `python3-tk`).

```bash
python calculadora_v0.4.py
```

Rode a partir da pasta do projeto, para que o ícone `logo.png` e o pacote `logica` sejam
encontrados.

## Licença

Código distribuído sob a licença [MIT](LICENSE).
