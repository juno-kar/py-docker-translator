FROM python:3.11-slim
WORKDIR /kartava
COPY requirements.txt ./
RUN pip install --no-cache-dir --upgrade pip \
  && pip install --no-cache-dir -r requirements.txt
ADD . .
CMD [ "python", "lab2.py" ]