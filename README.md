<h1 align="center">FASTAPI APP</h1>



## 🚀 Запуск проекта локально без Docker

Следуйте этим шагам, чтобы запустить проект у себя на компьютере.

### 1. Клонируйте репозиторий

```bash
git clone https://github.com/anywaymy/fastapi_app.git
cd fastapi_app
```

### 2. Создайте виртуальное окружение

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux/macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Установите зависимости

```bash
pip install -r requirements.txt
```

### 4. Запустите проект

```bash
uvicorn main:app --reload
```

Или же можете запустить исполняемый файл main.py

После запуска проекта результат можно увидеть по данной ссылке - http://127.0.0.1:8000/docs


## 🚀 Запуск проекта с использованием Docker


### 1. Клонируйте репозиторий

```bash
git clone https://github.com/anywaymy/fastapi_app.git
cd fastapi_app
```

### 2. Соберите Docker образ

```bash
docker build -t fastapi_app . 
```

### 3. Запустите контейнер

```bash
docker run -d -p 8000:8000 --name myfastapi fastapi_app 
```
После запуска проекта результат можно увидеть по данной ссылке - http://127.0.0.1:8000/docs

## Остановка и удаление Docker контейнера

```bash
docker stop myfastapi
docker rm myfastapi
```










