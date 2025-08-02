FROM ubuntu:22.04

WORKDIR /bot

COPY requirements.txt /bot

RUN apt-get update && apt-get install -y python3 python3-pip sqlite3
RUN pip3 install -r requirements.txt

COPY . /bot

