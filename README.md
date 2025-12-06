# ml_grpc_service — gRPC-сервис с /health и /predict

Небольшой gRPC-сервис для инференса ML-модели.  
Реализованы два метода:

- `/health` — возвращает статус `"ok"` и версию модели;
- `/predict` — принимает список чисел `features` и возвращает `prediction`, `confidence` и `modelVersion`.

## Структура проекта

- `protos/model.proto` — контракт gRPC (сервис `PredictionService`, методы `Health` и `Predict`);
- `server/server.py` — реализация gRPC-сервера;
- `client/client.py` — Python-клиент для локального тестирования;
- `models/model.pkl` — заранее обученная модель;
- `Dockerfile` — сборка Docker-образа;
- `screenshots/` — скриншоты проверки работы сервиса.

## Как собрать и запустить Docker-контейнер

```bash
docker build -t grpc-ml-service .
docker run --rm -p 50051:50051 --name grpc-ml-service grpc-ml-service
