FROM python:3.10-bullseye
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
RUN python -m spacy download en_core_web_sm
COPY models/ /app/models/
COPY . .
EXPOSE 5000
CMD ["python", "web_demo.py"]
