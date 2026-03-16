# DNS Consultor

Ferramenta de linha de comando (CLI) desenvolvida em Python para realizar consultas DNS e resolver hostnames para endereços IP.

O objetivo do projeto é fornecer uma ferramenta simples para análise básica de rede e entendimento do funcionamento da resolução de domínios.

## Funcionalidades

* Consulta de hostname para endereço IP
* Exibição do IP público da máquina
* Interface simples via terminal
* Execução rápida sem necessidade de configuração complexa

## Tecnologias utilizadas

* Python 3
* Biblioteca `requests`
* Módulo nativo `socket`

## Instalação

Clone o repositório:

```bash
git clone https://github.com/SEUUSUARIO/dns-consultor.git
```

Entre na pasta do projeto:

```bash
cd dns-consultor
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

## Uso

Execute o script pelo terminal:

```bash
python dns_consultor.py
```

Digite o domínio ou hostname que deseja consultar.

## Exemplo de saída

```
Host: google.com
IP do host: 142.250.218.14
IP externo: 189.xxx.xxx.xxx
```

## Estrutura do projeto

```
dns-consultor
 ├─ dns_consultor.py
 ├─ README.md
 ├─ LICENSE
 ├─ requirements.txt
 └─ .gitignore
```

## Objetivo do projeto

Este projeto foi criado com fins educacionais e para prática de conceitos relacionados a:

* Redes de computadores
* Resolução de DNS
* Desenvolvimento de ferramentas em Python
* Automação de tarefas via CLI

## Autor

Duarte
