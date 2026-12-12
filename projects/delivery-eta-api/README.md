# Delivery ETA API

A small ML model that predicts how many minutes a food order will take to arrive, served as a FastAPI endpoint and packaged into a Docker image. It is a single container with no secrets and no database.

## Idea

The model is simple on purpose. The point is the packaging: anyone with Docker can run the same service without installing Python, scikit-learn or the right versions.

1. `train.py` generates 5000 rows of **synthetic** delivery data and trains a `RandomForestRegressor`, saved as `eta_model.pkl`.
2. `app.py` loads that file once at startup and exposes `GET /` (health) and `POST /predict`.
3. The `Dockerfile` installs the dependencies, copies the code, **runs `train.py` during the build**, and starts `uvicorn`.

What is new compared with the earlier projects:

- The code now runs inside a container instead of on my machine, so the Python environment ships with the app.
- **Build-time training:** the model is created while the image is built, so the container needs no extra files or downloads at runtime. Rebuild the image and you get a freshly trained model.
- **Layer caching:** `requirements.txt` is copied and installed before the rest of the code, so editing `app.py` does not reinstall scikit-learn.

## How the model works

The training data is generated from a formula, so the model has a known answer to learn:

```
eta = 8 + distance_km * 3 + prep_time_min * 0.7 + is_raining * 9 + (1 - rider_available) * 6 + noise
```

| Input | Range in training data | Effect on ETA |
|---|---|---|
| `distance_km` | 0.5 to 12 | +3 minutes per km |
| `prep_time_min` | 5 to 30 | +0.7 minutes per minute of prep |
| `rider_available` | 0 or 1 | +6 minutes when no rider is free (0) |
| `is_raining` | 0 or 1 | +9 minutes when raining (1) |

`noise` is random with a standard deviation of 2 minutes. For the sample request (4.5 km, 15 min prep, rider free, raining) the formula gives 8 + 13.5 + 10.5 + 9 = 41, and the model answered **40.5**. Flip `is_raining` to 0 and the answer drops by about 9 minutes.

## Files

| File | Role |
|---|---|
| [train.py](train.py) | Generates the synthetic data, trains a `RandomForestRegressor` (60 trees, `random_state=42`) and saves `eta_model.pkl`. Runs during `docker build`. |
| [app.py](app.py) | FastAPI service. Loads `eta_model.pkl` once, defines the `Order` input model, serves `GET /` and `POST /predict`. This is what the container runs. |
| [requirements.txt](requirements.txt) | Pinned dependencies. |
| [Dockerfile](Dockerfile) | Build recipe, explained below. |
| [.dockerignore](.dockerignore) | Keeps `__pycache__`, virtual environments, `.git`, `.env`, notebooks and any local `eta_model.pkl` out of the image. |
| [assets/](assets/) | Screenshots of the running container and both endpoints. |

## The Dockerfile, line by line

| Instruction | What it does | Why it is in this order |
|---|---|---|
| `FROM python:3.12-slim` | Starts from a small official Python image | The base layer never changes between builds |
| `WORKDIR /app` | Sets the folder inside the image | Later commands run here |
| `COPY requirements.txt .` then `RUN pip install --no-cache-dir -r requirements.txt` | Installs dependencies | Copied **before** the code, so this layer is cached until `requirements.txt` changes. `--no-cache-dir` keeps the image smaller |
| `COPY . .` | Copies the code | Changes often, so it comes after the install |
| `RUN python train.py` | Trains and saves the model inside the image | The model is baked in; it is the same in every container from this image |
| `EXPOSE 8000` | Documents the port | Documentation only; publishing happens with `-p` |
| `CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]` | Starts the API | `--host 0.0.0.0` is needed so the port is reachable from outside the container; the default `127.0.0.1` would not be |

## Libraries used and why

| Library | Why |
|---|---|
| `scikit-learn` | `RandomForestRegressor` |
| `pandas` | Builds the training table and the one-row input for prediction (the model was trained on named columns, so it is fed named columns) |
| `joblib` | Saves and loads the trained model |
| `fastapi` | The API, with automatic validation and a `/docs` page |
| `uvicorn` | The server that runs FastAPI |

`pydantic` and `numpy` come in as dependencies of the packages above. The `scikit-learn` version is pinned because a pickled model can break when loaded by a different version.

## Setup

Docker Desktop must be running. No Python install, virtual environment or API key is needed.

```
docker --version
```

## How to run

Run from this folder (`projects/delivery-eta-api`).

```
docker build -t delivery-eta-api:v1 .
docker run -d -p 8000:8000 --name delivery-eta-api delivery-eta-api:v1
```

- `-d` runs it in the background.
- `-p 8000:8000` maps port 8000 on my machine to port 8000 in the container.
- The build output ends the training step with `Model saved: eta_model.pkl`.

Check the health endpoint, then predict. The `curl` line below is the Command Prompt form (single line); in Git Bash or macOS use single quotes around the JSON. In Windows PowerShell `curl` is an alias for `Invoke-WebRequest`, so use `Invoke-RestMethod -Method Post -Uri http://localhost:8000/predict -ContentType 'application/json' -Body '{"distance_km": 4.5, "prep_time_min": 15, "rider_available": 1, "is_raining": 1}'` instead.

```
curl http://localhost:8000/
curl -X POST http://localhost:8000/predict -H "Content-Type: application/json" -d "{\"distance_km\": 4.5, \"prep_time_min\": 15, \"rider_available\": 1, \"is_raining\": 1}"
```

Or open <http://localhost:8000/docs> and use *Try it out* on `POST /predict`.

Useful commands while it runs:

```
docker ps                           # is it running
docker logs -f delivery-eta-api          # live logs
docker exec -it delivery-eta-api bash    # look inside: ls shows app.py and eta_model.pkl
```

Stop and clean up:

```
docker stop delivery-eta-api
docker rm delivery-eta-api
docker rmi delivery-eta-api:v1
```

To run without Docker (for comparison): `pip install -r requirements.txt`, `python train.py`, `uvicorn app:app --reload`.

## Output

![Container running in Docker Desktop](assets/delivery_eta_api_docker.png)

The container running with port 8000 published. The screenshots were taken before the project was renamed, so they show the old names (`eta-service`, `quickbite-eta:v1`, "QuickBite ETA is live"); after a rebuild the container is `delivery-eta-api`.

![GET health check](assets/delivery_eta_api_get.png)

`GET /` returns the health status.

![POST prediction](assets/delivery_eta_api_post.png)

`POST /predict` with 4.5 km, 15 min prep, rider available and raining returns `eta_minutes: 40.5` in about 33 ms.

## Common problems

| Problem | Fix |
|---|---|
| `Cannot connect to the Docker daemon` | Docker Desktop is not running. Start it and wait until it is ready. |
| `port is already allocated` | Something else uses 8000. Use another host port, for example `-p 8080:8000`, then call `localhost:8080`. |
| `container name "/delivery-eta-api" is already in use` | `docker rm -f delivery-eta-api` |
| Code change has no effect | The image is a snapshot. Rebuild (`docker build -t delivery-eta-api:v1 .`), remove the old container and run again. |
| Can reach the app inside the container but not from outside | The server must listen on `0.0.0.0`, as in the `CMD`. |

[← Back to main README](../../README.md)
