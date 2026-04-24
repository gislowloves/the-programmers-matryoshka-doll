FROM gcc:latest

RUN apt-get update && apt-get install -y python3

WORKDIR /matryoshechka

COPY step3.py .

RUN python3 step3.py && bash step2.sh && ls -R

RUN chmod +x rsp.sh

CMD ["./rsp.sh"]