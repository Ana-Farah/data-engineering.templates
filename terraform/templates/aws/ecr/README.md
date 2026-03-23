# README #

## Objetivo do repositório ##

Repositório template de provisionamento dos repositórios ECR utilizando Terraform.


## O que ele faz? ##

- Cria os seguintes recursos com Terraform:
- Repositório ECR contendo o [padrão de nomenclaturas de recursos AWS](https://neonpagamentos.atlassian.net/wiki/spaces/TED/pages/2932146258/Nomenclatura+de+Recursos+AWS#ECR)
- Define mutabilidade da tag da imagem
- Define se a imagem é analisada após o push
- Utiliza o KMS como método de criptografia
- Tags obrigatórias
- Região onde o recurso será criado


## Requisitos e configurações iniciais ##

* Alterar o arquivo da pasta tfvars para o respectivo ambiente contendo os valores.

Ter instalado na máquina local.

* Git client (disponível em: Central de Software)
* Terraform CLI - [link externo](https://www.terraform.io/downloads.html)
* Acesso ao Github (solicitar acesso)
* Perfil de acesso AWS (IAM Role) para execução da atividade


Download do repositório. (HTTPS)
```console
$ git clone https://github.com/neon/data-engineering.templates.git
```

Acesse o diretório.
```console
$ cd terraform/
```

Configurar o arquivo `terraform_aply.sh` para o recurso criado. Exemplo: `templates/aws/ecr`.

## Contribuíram ##

* newton.horimouti@neon.com.br
* Dúvidas e sugestões sobre esta repo, procure o time de Data Platform (Slack: @dataplatform).