# Base image — Python 3.11 kullanıyoruz
FROM python:3.11-alpine

# Çalışma dizini
WORKDIR /app

# uv kur
RUN pip install uv

# Bağımlılıkları kopyala ve kur
COPY pyproject.toml .
COPY uv.lock .
RUN uv sync --frozen

# Uygulama kodunu kopyala
# .env KASITLI OLARAK kopyalanmıyor — secrets image layer'ına gömülmesin diye.
# Çalıştırırken: docker run --env-file .env ...  ya da orkestrasyon katmanının
# secret/environment mekanizmasını kullan.
COPY app/ ./app/

# Port 8000'i aç
EXPOSE 8000

# Uygulamayı başlat
CMD ["uv", "run", "uvicorn", "app.api:app", "--host", "0.0.0.0", "--port", "8000"]