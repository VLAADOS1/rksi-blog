FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
RUN useradd --uid 10001 --create-home app && mkdir -p /app/data /app/staticfiles && chown -R app:app /app/data /app/staticfiles
USER app
CMD ["gunicorn","blog.wsgi:application","--bind","0.0.0.0:8000","--workers","1","--threads","4","--timeout","60"]
