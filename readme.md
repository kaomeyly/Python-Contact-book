# Introduction

To run fastapi application, type the following command

```sh
# for local development
uvicorn main:app --reload --port=8000
python -m uvicorn main:app --reload --port=8000

# for production
uvicorn main:app --port=8000 --workers=4
```