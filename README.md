# Compliment Bot

![CI](https://github.com/Ram-L-3/compliment-bot/actions/workflows/ci.yml/badge.svg)

A tiny Flask app that hands out developer compliments, with a full CI pipeline.

## Pipeline

Every push triggers GitHub Actions:
1. **test**: runs the pytest suite
2. **docker**: builds the Docker image, starts the container and checks `/health`

## Run it locally

    docker build -t compliment-bot .
    docker run -p 5000:5000 compliment-bot

Then open http://localhost:5000