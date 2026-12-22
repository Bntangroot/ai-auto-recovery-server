FROM ubuntu:22.04

RUN apt-get update && apt-get install -y \
    openssh-server \
    sudo \
    curl \
    net-tools \
    && rm -rf /var/lib/apt/lists/*

ARG SSH_USER_PASSWORD=changeme_ssh
RUN useradd -m -s /bin/bash researcher && \
    echo "researcher:${SSH_USER_PASSWORD}" | chpasswd && \
    usermod -aG sudo researcher

RUN mkdir /var/run/sshd && \
    sed -i 's/#PermitRootLogin prohibit-password/PermitRootLogin no/' /etc/ssh/sshd_config && \
    sed -i 's/#PasswordAuthentication yes/PasswordAuthentication yes/' /etc/ssh/sshd_config && \
    sed -i 's/#PubkeyAuthentication yes/PubkeyAuthentication yes/' /etc/ssh/sshd_config

EXPOSE 22

CMD ["/usr/sbin/sshd", "-D"]
