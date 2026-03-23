# README #

## Objetivo do repositório ##

Repositório template de provisionamento de recursos IaC utilizando Terraform.


## O que ele faz? ##

- Cria os seguintes recursos com Terraform:
- Cluster EKS
- ADD ON do cluster EKS
- KMS para o cluster EKS
- ACM para utilização do INGRESS CONTROLLER
- IAM ROLES necessária para o EKS, já com permissão de SSM
- WORKER NODES com Launch template
- 
- Além disso tem o código do ingress.yaml que faz a configuração do ingress-controller criando um NLB

## Próximos passos ##
- Após a criação do cluster EKS, worker, é necessário os seguintes steps
- 1) Liberar no SG do EKS o IP da VPN ou attachar um SG adicional com essa liberação
- 2) Atualizar o kubeconfig apontando para o nome do cluster aws eks --region sa-east-1 update-kubeconfig --name cluster-eks-hml-datalake
- 3) Inserir role/users IAM no arquivo configmap/aws kubectl edit -n kube-system configmap/aws-auth
- 4) Cadastrar e validar o certificado do acm (*dehml.in.devneon.com.br) no Route53. Obs apesar de ser na zonainterna in.devneon.com.br, essa validação do ACM deve ser cadastrada na zona publica devneon.com.br
- 5) Editar o arquivo de ingress-controler.yaml (Ajustando: arn certificado, subnets, cidr vpc, config nlb interno)
- 6) Subir o Ingress via kubectl kubectl apply -f ingress.yaml ()
- 7) Validar e fazer as liberações no SG necessárias para o ingress, caso o usuário não tenha permissão. 
- 8) Cadastrar o endpoint do NLB(ingress-controller) na zona especifica no Route53 (Conta Prod LEGADO)




## Requisitos e configurações iniciais ##

* Alterar o arquivo do tfvars e ingress.yaml, para o respectivo ambiente com os valores de sg, subnet, etc

Ter instalado na máquina local.

* Git client (disponível em: Central de Software)
* Terraform CLI - [link externo](https://www.terraform.io/downloads.html)
* Acesso ao BitBucket (solicitar acesso)
* 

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

* guilherme.marcelino@neon.com.br / tales.brondani@neon.com.br /daniel.abreu@neon.com.br -
* Dúvidas e sugestões sobre <assunto>, procure <contato>.