# Bank service: the Flask app with the Microsoft ODBC driver it needs to reach SQL Server
FROM python:3.12-slim-trixie

# Microsoft ODBC Driver 18 for SQL Server: same steps as on a local machine, for Debian 13
RUN apt-get update \
    && apt-get install -y --no-install-recommends curl ca-certificates \
    && curl -sSL -O https://packages.microsoft.com/config/debian/13/packages-microsoft-prod.deb \
    && dpkg -i packages-microsoft-prod.deb \
    && rm packages-microsoft-prod.deb \
    && apt-get update \
    && ACCEPT_EULA=Y apt-get install -y --no-install-recommends msodbcsql18 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Python libraries first, so Docker reuses this layer when only the code changes
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY bank_service ./bank_service

# Run as a normal user, not root
RUN useradd --create-home appuser
USER appuser

EXPOSE 5000

# Flask's built-in server; --host 0.0.0.0 makes it reachable from outside the container
CMD ["flask", "--app", "bank_service.app", "run", "--host", "0.0.0.0", "--port", "5000"]
