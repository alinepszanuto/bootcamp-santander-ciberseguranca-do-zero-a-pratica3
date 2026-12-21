# Interagindo com o Agente da DIO

## Objetivo do Projeto

O objetivo do projeto foi transformar o DIO Agent em um mentor de
cibersegurança que analisa vulnerabilidades conosco, da mesma forma que
um profissional de segurança faria.

## O que foi feito?

### 1. Preparação do ambiente

-   Instalado o Hermes seguindo a documentação indicada no README.
-   Baixado o DIO Agent utilizando `git clone` ou a opção **Download
    ZIP**.

### 2. Teste com código vulnerável

-   Criado um arquivo `app.py` com uma tela de login que monta uma
    consulta SQL concatenando diretamente os dados digitados pela pessoa
    usuária.
-   Solicitado ao agente, atuando como especialista em AppSec, que
    identificasse a vulnerabilidade, explicasse como ela poderia ser
    explorada, citasse a técnica correspondente do MITRE ATT&CK e
    reescrevesse o código de forma segura.

### 3. Correção e validação

-   Substituída a consulta vulnerável por uma consulta parametrizada.
-   Solicitada uma nova análise ao agente para confirmar que a
    vulnerabilidade de SQL Injection foi mitigada.
