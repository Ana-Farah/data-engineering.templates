# README #

## Avisos ##

Sempre ao criar uma instancia, adicionar todos os discos necessários. Caso sejam adicionados e/ou removidos discos posteriomente ao deploy da instancia, o servidor será destruido e criado um novo.

## Objetivo do repositório ##

Repositório template de provisionamento de recursos IaC utilizando Terraform.

Inclui:
- Template de criação de EC2.
- Backend com S3
- Bitbucket pipeline
- Configuração dos recursos via arquivos `.tfvars`
- Script shell para execução de deploy Terraform
- Arquivo padrão `.gitignore` para Terraform

Scripts para testes locais com Terraform
- `1-export-local.sh`
- `2-deploy.sh`


## O que ele faz? ##

Cria os seguintes recursos com Terraform:
- EC2 múltiplas instâncias


## Requisitos e configurações iniciais ##

Ter instalado na máquina local.
* Git client (disponível em: Central de Software)
* Terraform CLI - [link externo](https://www.terraform.io/downloads.html)
* Acesso ao BitBucket (solicitar acesso)

Download do repositório. (HTTPS)
```console
$ git clone https://<usuario>@bitbucket.org/neon-pagamentos-development/<repositorio>.git
```

Acesse o diretório.
```console
$ cd <repositorio>
```

Configurar o arquivo `bitbucket-pipelines.yml` para o ambiente-alvo.


## Testes ##

O repositório template inclui scripts para auxiliar na execução dos comandos básicos do Terraform em ambiente Lab de teste.

1. Navegar para o diretório do template.
2. Alterar os arquivos `provider.tf` e `backend.tf`
3. Executar os scripts na seguinte ordem:

```shell
$ source 1-export-local.sh       # carrega as variáveis de ambiente para uso em teste local com Terraform sem pipeline 
```
 
```shell
$ sh 2-deploy.sh <comando>      # comandos disponíveis: plan, apply, destroy, clean, reconfig     
```

O script de deploy possibilita a execução dos principais comandos:
- **fmt**: valida a formatação do código.
- **plan**: realiza o download dos providers e seus respectivos plugins e gera um arquivo de estratégia de deploy.
- **apply**: efetua o deploy do código de infraestrutura.
- **destroy**: destrói a infraestrutura existente.
- **clean**: limpa o diretório local dos arquivos gerados durante o deploy de testes.

## Contribuíram ##

* <email@contato.com> - equipe InfraCloud.
* Dúvidas e sugestões sobre <assunto>, procure <contato>.