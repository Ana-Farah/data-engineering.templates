import pyodbc, boto3

# se ocorrer erro mudar a região default da aws para us-west-2 (local onde a secret de prod fica)
# no arquivo .aws/credencials

# Nome do seu segredo
SECRET_NAME = [
    'AUTOSERVACESSO,prod/engenhariadedados/trino/catalog/autoservacesso',
    'AUTOSERVICO,prod/engenhariadedados/trino/catalog/autoservico',
    'AUTOMATIC_SCHEDULING,prod/engenhariadedados/trino/catalog/meifacil_automatic_scheduling',
    'BILLING,prod/engenhariadedados/trino/catalog/billing',
    'BILLING_INTEGRATION,prod/engenhariadedados/trino/catalog/rscredicardprod',
    'BIORC_WEBSCM,prod/engenhariadedados/trino/catalog/biorc_webscm',
    'BUREAU_SERASA_INTEGRATION,prod/engenhariadedados/trino/catalog/bureau_serasa_integration',
    'CARD,prod/engenhariadedados/trino/catalog/card',
    'CCBINTEGRATION,prod/engenhariadedados/trino/catalog/ccb_integration',
    'CDB,prod/engenhariadedados/trino/catalog/cdb',
    'CHECKING_ACCOUNT,prod/engenhariadedados/trino/catalog/checking_account',
    'CITRINE,prod/engenhariadedados/trino/catalog/CITRINE',
    'CITRINE_CREDIT_CARD,prod/engenhariadedados/trino/catalog/citrine_credit_card',
    'COLLATERAL_CREDIT,prod/engenhariadedados/trino/catalog/collateral_credit',
    'CONTROLY,prod/engenhariadedados/trino/catalog/controly',
    'COURT_BLOCK_TRANSACTION,prod/engenhariadedados/trino/catalog/court_block_transaction',
    'CREDIT_ANALYSIS,prod/engenhariadedados/trino/catalog/rscredicardprod',
    'CREDIT_CARD_ACCOUNT,prod/engenhariadedados/trino/catalog/credit_card_account',
    'CREDIT_CARD_LIMIT,prod/engenhariadedados/trino/catalog/credit_card_limit',
    'CREDIT_LIMIT_ANALYSIS,prod/engenhariadedados/trino/catalog/rscreditprod',
    'CREDIT_MODEL_GENERAL,prod/engenhariadedados/trino/catalog/credit_model_general',
    'CREDIT_OPERATION,prod/engenhariadedados/trino/catalog/credit_operation',
    'CREDIT_OPERATION_ACCOUNTING,prod/engenhariadedados/trino/catalog/credit_operation_accounting',
    'CREDIT_OPERATION_CADOC,prod/engenhariadedados/trino/catalog/credit_operation_cadoc',
    'CREDIT_OPERATION_RISK,prod/engenhariadedados/trino/catalog/credit_operation_risk',
    'CRM,prod/engenhariadedados/trino/catalog/crm',
    'CUSTOMER_CONTACT_MANAGEMENT,prod/engenhariadedados/trino/catalog/customer_contact_management',
    'CUSTOMER_REGISTER,prod/engenhariadedados/trino/catalog/customer_register',
    'CUSTOMER_TAX_HANDLING,prod/engenhariadedados/trino/catalog/customer_tax_handling',
    'DATABASECORE,prod/engenhariadedados/trino/catalog/databasecore',
    'ENGINE_CREDIT_ANALYSIS,prod/engenhariadedados/trino/catalog/rscredicardprod',
    'EXTERNAL,prod/engenhariadedados/trino/catalog/glue_external',
    'FINANCIAL_COLLATERAL_CONTRACT,prod/engenhariadedados/trino/catalog/financial_collateral_contract',
    'HIVE,prod/engenhariadedados/trino/catalog/hive',
    'HUB_BENEFITS,prod/engenhariadedados/trino/catalog/hub_benefits',
    'IMDACESSOEMP,prod/engenhariadedados/trino/catalog/imdacessoemp',
    'IMDCDCEMP,prod/engenhariadedados/trino/catalog/imdcdcemp',
    'IMDCEP,prod/engenhariadedados/trino/catalog/imdcep',
    'IMDCNAB,prod/engenhariadedados/trino/catalog/imdcnab',
    'IMDCOMISSAO,prod/engenhariadedados/trino/catalog/imdcomissao',
    'IMDCTC,prod/engenhariadedados/trino/catalog/imdctc',
    'IMDGED,prod/engenhariadedados/trino/catalog/imdged',
    'IMDGV,prod/engenhariadedados/trino/catalog/imdgv',
    'IMDMONITOR,prod/engenhariadedados/trino/catalog/imdmonitor',
    'IMDPROPAUTEMP,prod/engenhariadedados/trino/catalog/imdpropautemp',
    'IMDSIC,prod/engenhariadedados/trino/catalog/imdsic',
    'IMDTABCORP,prod/engenhariadedados/trino/catalog/imdtabcorp',
    'IMDC3,prod/engenhariadedados/trino/catalog/imdc3',
    'INVESTMENT,prod/engenhariadedados/trino/catalog/investment',
    'ISSUED_DEVICE_TRACKING,prod/engenhariadedados/trino/catalog/issued_device_tracking',
    'LOANCORE,prod/engenhariadedados/trino/catalog/loancore',
    'LOYALTY_ACCOUNT,prod/engenhariadedados/trino/catalog/loyalty_account',
    'MARTECH,prod/engenhariadedados/trino/catalog/martech',
    'NEON_PAYMENT_SLIP,prod/engenhariadedados/trino/catalog/neon_payment_slip',
    'NEONPOTTENCIAL,prod/engenhariadedados/trino/catalog/neonpottencial',
    'OPBK_CONSENT_PAYMENT_INTEGRATION,prod/engenhariadedados/trino/catalog/opbk_consent_payment_integration',
    'OPBK_PIX_INTEGRATION,prod/engenhariadedados/trino/catalog/opbk_pix_integration',
    'PIX,prod/engenhariadedados/trino/catalog/pix',
    'POSITION_KEEPING,prod/engenhariadedados/trino/catalog/POSITION_KEEPING',
    'PRE_APPROVED_ANALYSIS,prod/engenhariadedados/trino/catalog/pre_approved_analysis',
    'PRODUCT_OFFER_INTEGRATION,prod/engenhariadedados/trino/catalog/product_offer_integration',
    'REFINED,prod/engenhariadedados/trino/catalog/refined',
    'RISCO_COBRANCA,prod/engenhariadedados/trino/catalog/risco_cobranca',
    'RISCODB,prod/engenhariadedados/trino/catalog/riscodb',
    'SCMNEONEMISSAO,prod/engenhariadedados/trino/catalog/SCMNeonEmissao',
    'SERVICENOW,prod/engenhariadedados/trino/catalog/servicenow',
    'SFINANCECP,prod/engenhariadedados/trino/catalog/sfinancecp',
    'SFINANCEEM,prod/engenhariadedados/trino/catalog/sfinanceem',
    'SFINANCE_AB,prod/engenhariadedados/trino/catalog/sfinance_ab',
    'SFINANCE_AC,prod/engenhariadedados/trino/catalog/sfinance_ac',
    'SFINANCE_CD,prod/engenhariadedados/trino/catalog/sfinance_cd',
    'SFINANCE_CM,prod/engenhariadedados/trino/catalog/sfinance_cm',
    'SFINANCE_CO,prod/engenhariadedados/trino/catalog/sfinance_co',
    'SFINANCE_DM,prod/engenhariadedados/trino/catalog/sfinance_dm',
    'SFINANCE_GA,prod/engenhariadedados/trino/catalog/sfinance_ga',
    'SFINANCE_MG,prod/engenhariadedados/trino/catalog/sfinance_mg',
    'SFINANCE_RF,prod/engenhariadedados/trino/catalog/sfinance_rf',
    'SFINANCE_SR,prod/engenhariadedados/trino/catalog/sfinance_sr',
    'SFINANCE_TE,prod/engenhariadedados/trino/catalog/sfinance_te',
    'SFINANCE_WF,prod/engenhariadedados/trino/catalog/sfinance_wf',
    'TRANSACTIONS,prod/engenhariadedados/trino/catalog/transactions',
    'TRANSACTIONS_STAGE,prod/engenhariadedados/trino/catalog/transactions_stage',
    'TRINO_MONITORING,prod/engenhariadedados/trino/catalog/trino_monitoring',
    'TRUSTED,prod/engenhariadedados/trino/catalog/trusted',
    'TRUSTED_ZONE,prod/engenhariadedados/trino/catalog/glue_iceberg',
    'WORKSPACE_ZONE,prod/engenhariadedados/trino/catalog/glue_iceberg',
    'WORKSPACE,prod/engenhariadedados/trino/catalog/workspace',
    'WORKSPACE2,prod/engenhariadedados/trino/catalog/workspace2'
]

# Crie um cliente para o AWS Secrets Manager
client = boto3.client("secretsmanager", region_name='sa-east-1')
secret_error = []

response = client.list_secrets(
    Filters=[
        {
            'Key': 'tag-key',
            'Values': ['database']
        },
        {
            'Key': 'tag-value',
            'Values': ['sql-server']
        }
    ]
)

# Obtém o valor atual do segredo
for secret in SECRET_NAME:
    try:
        secret_name_atual = secret.split(',')[1]
        response = client.get_secret_value(SecretId=secret_name_atual)
        current_secret_value = response["SecretString"]
        res = [] 
        for sub in current_secret_value.split('\n'): 
            if '=' in sub: 
                res.append(map(str.strip, sub.split('=', 1))) 
        res = dict(res)
        if res.get('connector.name') == 'sqlserver':
            query = 'select name from sys.tables'
            driver = '{ODBC Driver 17 for SQL Server}'
            host_name = res.get('connection-url').split(';')[0].replace('jdbc:sqlserver://', '').replace(':1433', '')
            database_name = res.get('connection-url').split(';')[1].replace('databaseName=', '')
            user_name = res.get('connection-user')
            user_password = res.get('connection-password')
            cnxn = pyodbc.connect(f'DRIVER={driver};SERVER={host_name};DATABASE={database_name};UID={user_name};PWD={user_password}')
            cursor = cnxn.cursor()
            cursor.execute(query)
            row = cursor.fetchone()
            if row:
                print(row)
            else:
                secret_error.append(secret)
                print('Nenhuma tabela encontrada')
    except Exception as e:
        secret_error.append(secret)
        print(e)

print(f'Segredos com erro: {secret_error}')