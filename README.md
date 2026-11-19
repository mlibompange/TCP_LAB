# TCP_LAB

A simple TCP client-server lab in Python using the `socket` module.

## Files

- `tcp_server.py`: listens on 127.0.0.1:5000, accepts one connection, prints the client's message and replies "Message received by server".
- `tcp_client.py`: connects to the server, sends "Hello Server" and prints the reply.

## How to run

1. Start the server: `python tcp_server.py`
2. In a second terminal, run the client: `python tcp_client.py`

## Concepts covered

TCP sockets (AF_INET, SOCK_STREAM), bind, listen and accept on the server, connect on the client, and sending and receiving encoded messages.
