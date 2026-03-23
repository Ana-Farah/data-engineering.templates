# generating certs
keytool -v -genkeypair -noprompt \
    -alias trino_k8s \
    -dname "CN=trino-coordinator.trino.svc.cluster.local,OU=Users,OU=Sites,DC=neon,DC=local" \
    -keystore trino_keystore.jks \
    -storepass changeit \
    -keypass changeit \
    -keyalg RSA \
    -storetype jks \
    -validity 3650

# generating certs
keytool -v -genkeypair -noprompt \
    -alias trino_k8s_hml \
    -dname "CN=trino-coordinator.trino.svc.cluster.local,OU=Users,OU=Sites,DC=neon,DC=local" \
    -keystore trino_keystore.jks \
    -storepass changeit \
    -keypass changeit \
    -keyalg RSA \
    -storetype jks \
    -validity 3650

# generating certs
keytool -v -genkeypair -noprompt \
    -alias trino_dns_hml \
    -dname "CN=trino.dehml.in.devneon.com.br,OU=Users,OU=Sites,DC=neon,DC=local" \
    -keystore trino_keystore.jks \
    -storepass changeit \
    -keypass changeit \
    -keyalg RSA \
    -storetype jks \
    -validity 3650

# generating certs
keytool -v -genkeypair -noprompt \
    -alias trino_dns \
    -dname "CN=trino.de.in.devneon.com.br,OU=Users,OU=Sites,DC=neon,DC=local" \
    -keystore trino_keystore.jks \
    -storepass changeit \
    -keypass changeit \
    -keyalg RSA \
    -storetype jks \
    -validity 3650

# generating certs
keytool -genkeypair -noprompt \
    -alias trino_server \
    -dname "CN=*,OU=Users,OU=Sites,DC=neon,DC=local" \
    -keystore trino_keystore.jks \
    -keypass changeit \
    -storepass changeit \
    -keyalg RSA \
    -storetype jks \
    -validity 3650


keytool --exportcert \
    -rfc \
    -alias trino_k8s \
    -file trino_k8s.cer \
    -keystore trino_keystore.jks \
    -storepass changeit

keytool --exportcert \
    -rfc \
    -alias trino_k8s_hml \
    -file trino_k8s_hml.cer \
    -keystore trino_keystore.jks \
    -storepass changeit

keytool --exportcert \
    -rfc \
    -alias trino_dns \
    -file trino_dns.cer \
    -keystore trino_keystore.jks \
    -storepass changeit

keytool --exportcert \
    -rfc \
    -alias trino_dns_hml \
    -file trino_dns_hml.cer \
    -keystore trino_keystore.jks \
    -storepass changeit

keytool --exportcert \
    -rfc \
    -alias trino_dns \
    -file trino_dns.cer \
    -keystore trino_keystore.jks \
    -storepass changeit

keytool --exportcert \
    -rfc \
    -alias trino_dns_hml \
    -file trino_dns_hml.cer \
    -keystore trino_keystore.jks \
    -storepass changeit