#!/bin/bash

cd /home/medicalsan/pagoplus_django || exit

# Guarda o estado anterior
OLD_HASH=$(git rev-parse HEAD)

# Atualiza do GitHub
git fetch origin main > /dev/null 2>&1

# Verifica se há novos commits
NEW_HASH=$(git rev-parse origin/main)

if [ "$OLD_HASH" != "$NEW_HASH" ]; then
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] Atualização detectada. Aplicando nova versão..." >> /home/medicalsan/pagoplus_django/update.log

    # Puxa e faz merge
    git pull > /dev/null 2>&1

    # Reconstrói e reinicia o container
    docker compose down
    docker compose up --build -d

    echo "[$(date '+%Y-%m-%d %H:%M:%S')] Atualização concluída com sucesso." >> /home/medicalsan/pagoplus_django/update.log
else
    # Nenhuma mudança, nada registrado
    exit 0
fi