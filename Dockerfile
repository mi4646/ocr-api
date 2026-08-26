FROM python:3.11-slim

WORKDIR /app

RUN sed -i 's/deb.debian.org/mirrors.ustc.edu.cn/g' /etc/apt/sources.list.d/debian.sources
RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
COPY wheels/ wheels/
RUN pip install --no-cache-dir --no-index --find-links=wheels/ -r requirements.txt

COPY app/ app/

ENV PORT=8000
EXPOSE ${PORT}

CMD sh -c "uvicorn app.main:app --host 0.0.0.0 --port ${PORT}"
