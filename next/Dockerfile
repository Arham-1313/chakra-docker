FROM node:24.24.0-bookworm-slim

LABEL maintainer="IMG, IIT Roorke <https://img.channeli.in>"

ARG IMAGETYPE

WORKDIR /

RUN yarn global add pm2@7.1.4

COPY ./package.json package.json
COPY ./yarn.lock yarn.lock

# Add some terminal jazz
RUN echo "PS1='docker@\$NAME:\w\$ '" >> /etc/bash.bashrc

# Enter the chakra directory
WORKDIR /chakra-frontend
