FROM python:3.13-slim
LABEL authors="barsu"

EXPOSE 8000

WORKDIR DjangoProject/airport_project/
COPY requirements.txt requirements.txt
RUN pip install -r requirements.txt
COPY . .


CMD ["python", "manage.py", "runserver"]


