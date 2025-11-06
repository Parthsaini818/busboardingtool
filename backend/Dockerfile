FROM python:3.9-slim

# system deps for opencv
RUN apt-get update && apt-get install -y \
    libgl1-mesa-glx \
    libglib2.0-0 \
    libgtk2.0-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# copy requirements (if you don't have requirements.txt, I’ll give below)
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "app.py"]
