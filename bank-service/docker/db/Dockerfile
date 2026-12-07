# SQL Server with init.sql already applied at build time
FROM mcr.microsoft.com/mssql/server:2022-latest

# Values from .env. Build args are visible in "docker history": local development only
ARG MSSQL_SA_PASSWORD
ARG DB_NAME
ARG DB_APP_USER
ARG DB_APP_PASSWORD

ENV ACCEPT_EULA=Y
ENV PATH="$PATH:/opt/mssql/bin:/opt/mssql-tools18/bin"

COPY init.sql /init.sql

# Start the server, wait 20s, run init.sql, shut down (SHUTDOWN always exits with an error, hence "|| true")
RUN export SQLCMDPASSWORD="$MSSQL_SA_PASSWORD"; \
    sqlservr & \
    sleep 20 && \
    sqlcmd -S localhost -U sa -C -b -i /init.sql && \
    (sqlcmd -S localhost -U sa -C -Q "SHUTDOWN" || true) && \
    sleep 5
