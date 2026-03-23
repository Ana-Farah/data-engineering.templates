FROM trinodb/trino:422

# Installing Ranger Plugin
ENV RANGER_VERSION=3.0.0-SNAPSHOT
ENV CACERTS_PATH=/opt/java/openjdk/lib/security/cacerts

USER root:root
ADD ./ranger-${RANGER_VERSION}-trino-plugin.tar.gz /root/ranger-${RANGER_VERSION}-trino-plugin.tar.gz

RUN cd /root && tar xvf ranger-${RANGER_VERSION}-trino-plugin.tar.gz
COPY ./install.properties /root/ranger-${RANGER_VERSION}-trino-plugin/install.properties
RUN chown root:root -R /root/ranger-${RANGER_VERSION}-trino-plugin/*

# Installing JMX Exporter
# ENV JMX_PROMETHEUS_JAVAAGENT_VERSION 0.19.0
# ENV JMX_PROMETHEUS_JAVAAGENT_HOME /etc/trino/jmx_prometheus_javaagent
# ENV JMX_PROMETHEUS_JAVAAGENT_PORT 5557
# ENV JMX_PROMETHEUS_JAVAAGENT_CONFIG ${JMX_PROMETHEUS_JAVAAGENT_HOME}/jmx_config.yaml

# RUN mkdir -p ${JMX_PROMETHEUS_JAVAAGENT_HOME} && \
#     curl -s https://repo1.maven.org/maven2/io/prometheus/jmx/jmx_prometheus_javaagent/${JMX_PROMETHEUS_JAVAAGENT_VERSION}/jmx_prometheus_javaagent-${JMX_PROMETHEUS_JAVAAGENT_VERSION}.jar > ${JMX_PROMETHEUS_JAVAAGENT_HOME}/jmx_prometheus_javaagent.jar

#RUN cp -r /ranger/ranger-trino-plugin/lib /usr/lib/trino/plugin/ranger/
RUN /root/ranger-${RANGER_VERSION}-trino-plugin/enable-trino-plugin.sh
#RUN /ranger/ranger-trino-plugin/enable-trino-plugin.sh && mkdir /usr/lib/trino/plugin/ranger/ranger-trino-plugin-impl/conf
#RUN cp /etc/trino/etc/* /usr/lib/trino/plugin/ranger/ranger-trino-plugin-impl/conf/

# RUN chown trino:trino --recursive /ranger
# RUN chown trino:trino --recursive /etc/trino

# Importing certificates
COPY certs/NeonLocal.cer /tmp/NeonLocal.cer
COPY certs/NeonLocal_root.cer /tmp/NeonLocal_root.cer
COPY certs/trino_keystore.jks /tmp/trino_keystore.jks
RUN chown root:root -R /tmp/*


RUN $JAVA_HOME/bin/keytool -v -importcert -noprompt \
    -alias ldap_server_root \
    -keystore $CACERTS_PATH \
    -trustcacerts \
    -file /tmp/NeonLocal_root.cer \
    -storepass changeit \
    -keypass changeit

RUN $JAVA_HOME/bin/keytool -v -importcert -noprompt \
    -alias ldap_server \
    -keystore $CACERTS_PATH \
    -trustcacerts \
    -file /tmp/NeonLocal.cer \
    -storepass changeit \
    -keypass changeit

RUN $JAVA_HOME/bin/keytool -importkeystore \
    -deststorepass changeit \
    -destkeypass changeit \
    -destkeystore $CACERTS_PATH \
    -srckeystore /tmp/trino_keystore.jks \
    -srcstoretype JKS \
    -srcstorepass changeit

ENV JAVA_OPTS "-server"

RUN cp /tmp/trino_keystore.jks /usr/lib/trino/trino_keystore.jks && chown -R "root:root" /usr/lib/trino/trino_keystore.jks
#RUN cp /tmp/trino_keystore.jks /usr/lib/trino/trino_keystore.jks
#RUN ls -lha /etc/trino && exit 1

#USER trino:trino