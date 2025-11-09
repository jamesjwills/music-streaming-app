# Music streaming app

This app reads a radio stream, extracts audio tracks and stores them alongside their metadata.

## Running Python scripts in Docker container

### Build-time
Dockerfile installs python and imports from requirements.txt

docker-compose.yaml mounts the scripts directory for the runtime of the container and starts the container with an interactive shell so you can get into it and run whatever python scripts.

`docker compose up -d` builds the image from the Dockerfile


### Run-time
volumes:
      - ./scripts:/app/scripts

mounts the python scripts to the scripts directory in the container so that you can cd into them and run them. Simply add or modify the scripts on your host machine in the scripts directory and those changed scripts can be access immediately in the container because that directory was mounted as a volume to the container. This way, you can keep iterating and running your scripts in the container while it is running while editing them on your host.

`docker-compose exec app bash` to open the bash session in the container. cd to scripts and python script.py.

`docker-compose stop` to stop the container and not remove it

`docker compose start` to start the container again

`docker-compose down` stops and removes the container. You would then have to run `docker-compose up` to create the container again from the image.

`docker-compose build` rebuild the image (Dockerfile or requirements change) but does not run anything

`docker-compose up --build` rebuilds the image from the Dockerfile and starts everything all in one command





