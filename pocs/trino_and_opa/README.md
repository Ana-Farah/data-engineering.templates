### **Configurações Necessárias**

1. **Podman Machine**  
   Configuração recomendada com base nos testes:  
   `CPU(s) = 5`  
   `Disk size = 48.79 GB`  
   `Memory = 9.69 GB`  

2. **Configuração Inicial do Minikube**  
   **Iniciar o Minikube**: Certifique-se de que o Minikube está instalado e inicie-o com recursos adequados para suportar o ambiente de desenvolvimento.  
   ```bash
   minikube start --vm-driver='podman' --container-runtime='containerd' --cpus='4'
   ```  
   **Verifique se está no contexto do Minikube**:  
   ```bash
   kubectl config current-context
   ```  

3. **Configuração do Servidor SQL Server**  
   ```bash
   kubectl apply -f mssql-deployment.yaml
   ```  

4. **Configuração do OPA (Open Policy Agent)**  
   ```bash
   kubectl apply -f opa-deployment.yaml
   ```  

5. **Configuração do Servidor Trino**  
   Utilize o arquivo `values.yaml` para o Helm chart do Trino.  
   ```bash
   helm repo add trino https://trinodb.github.io/charts/
   ```  
   ```bash
   helm install trino-local trino/trino --version 1.35.0 -f values.yaml
   ```  

### **Execução da PoC**

1. **Criando um Tunnel com o Minikube**  
   Em um terminal separado, execute o seguinte comando (mantenha o terminal aberto, pois o processo não pode ser encerrado):  
   ```bash
   minikube tunnel
   ```  
   Isso alocará um IP externo para cada serviço do tipo LoadBalancer. Consulte o serviço para encontrar os IPs externos respectivos através do seguinte comando:  
   ```bash
   kubectl get svc
   ```  
   Utilize os IPs externos e suas respectivas portas para acessar os serviços através do seu host onde o Minikube está rodando.  

2. **Criando o Banco de Dados de Teste**  
   Acesse o servidor SQL Server através do DBeaver (por exemplo) e crie o banco de dados `employee` com o script contido no arquivo `employee_table.sql`.  

3. **Configurando a Política de Acesso aos Dados da Tabela Employee**  
   A configuração das políticas deve ser feita no arquivo `trino_policies.rego`. Para aplicar, faça um POST à API REST do OPA com o seguinte comando:  
   Observação: Caso seu IP externo não seja o localhost, utilize o IP disponível para o serviço do OPA no cluster Kubernetes.  
   ```bash
   curl -X PUT --data-binary @trino_policies.rego http://localhost:8181/v1/policies/main
   ```  

4. **Conferindo, via Trino, as Políticas Aplicadas à Tabela**  
   Acesse o serviço do Trino através do DBeaver (por exemplo) utilizando qualquer nome de usuário. Note que, se o nome for diferente do `admin` definido no arquivo `trino_policies.rego`, algumas colunas estarão mascaradas.  

### **Destruindo o Ambiente da PoC**

Para destruir o ambiente criado para a PoC, basta rodar o seguinte comando:  
```bash
minikube delete
```

### **Eventuais Problemas**

- **Resolução de Problemas de Conectividade**  
    Ajuste de Memória: O aumento de memória para 9.69 GB ajudou a resolver problemas de timeout de TLS. Esse ajuste é crucial para garantir que o Java, no qual Trino é executado, tenha memória suficiente para gerenciar comunicações seguras.
