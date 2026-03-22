
FROM python:3.10
WORKDIR /app
COPY . .
RUN pip install -r python-core/requirements.txt
CMD ["python","python-core/reconstruction.py"]
