# builds image for running python scripts with requirements.txt
FROM python:3.12

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# can be overriden by docker-compose command: 
CMD ["bash"]
