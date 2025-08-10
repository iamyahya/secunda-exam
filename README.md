### Start local

```
docker compose -f docker/docker-compose-base.yml up         # Starts postgres + gis
pip install poetry                                          # Install python packages
poetry install
alembic upgrade head                                        # Runs DB migrations
uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload    # Starts webserver
```

### Documentation - [link](http://localhost:8000/docs)


### Start in docker

```
docker compose -f docker/docker-compose.yml build
docker compose -f docker/docker-compose.yml up           # Runs migrations and starts webserver
```


### List companies in building

```
curl localhost:8000/v1/building
curl localhost:8000/v1/building/01988c61-36da-7290-a571-6bf1e4f97acf/companies
```


### List companies in category

```
curl localhost:8000/v1/category
curl localhost:8000/v1/category/01988bc3-2e59-7670-b8c6-ca1827cd9e9a/companies?deep=1
curl localhost:8000/v1/category/01988bc3-2e59-7670-b8c6-ca1827cd9e9a/companies      # DEFAULT: deep=3
```


### List companies in radius

```
curl -X POST localhost:8000/v1/company \
     -H 'Content-Type: application/json' \
     -d '{"lat": 50, "lng": 60, "distance": 1, "shape": "circle"}'
```


### View one company

```
curl localhost:8000/v1/company/01988bc3-2e5e-7740-b3e3-b5b5b2a1eaad
```
