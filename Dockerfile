FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends libgl1 libegl1 libxrender1 libsm6 libxext6 && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY printready printready
COPY tests tests
ENV PYVISTA_OFF_SCREEN=true
CMD ["python","-m","printready.demo"]
