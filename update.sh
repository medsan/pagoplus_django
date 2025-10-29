#!/bin/bash
# ============================
#  update.sh - Auto Deploy Django + Docker
# ============================
# teste de script de atualização automática para um projeto Django rodando em Docker.
# O script verifica atualizações no repositório Git e, se houver mudanças,
# puxa as atualizações, reconstrói o container Docker e reinicia o servidor.
# ============================

# Caminho do projeto
PROJECT_DIR="/home/medicalsan/pagoplus_django"
LOG_FILE="$PROJECT_DIR/update.log"
BRANCH="main"  # altere se seu branch for outro

# Função de log com timestamp
log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" | tee -a "$LOG_FILE"
}

# Garante que está no diretório do projeto
cd "$PROJECT_DIR" || {
    log "ERRO: diretório $PROJECT_DIR não encontrado."
    exit 1
}

# Confere se Git e Docker estão disponíveis
if ! command -v git &> /dev/null; then
    log "ERRO: git não encontrado."
    exit 1
fi

if ! command -v docker &> /dev/null; then
    log "ERRO: docker não encontrado."
    exit 1
fi

log "==== Iniciando verificação de atualização ===="

# Verifica conectividade com o repositório
if ! git fetch origin "$BRANCH" > /dev/null 2>&1; then
    log "ERRO: falha ao buscar atualizações do repositório."
    exit 1
fi

OLD_HASH=$(git rev-parse HEAD)
NEW_HASH=$(git rev-parse "origin/$BRANCH")

log "Hash atual: $OLD_HASH"
log "Hash remoto: $NEW_HASH"

if [ "$OLD_HASH" != "$NEW_HASH" ]; then
    log "🚀 Atualização detectada — iniciando deploy..."

    if ! git pull origin "$BRANCH" >> "$LOG_FILE" 2>&1; then
        log "ERRO: git pull falhou."
        exit 1
    fi

    log "✅ Código atualizado. Iniciando rebuild do container..."

    # Para e sobe container
    if ! docker compose down >> "$LOG_FILE" 2>&1; then
        log "ERRO: docker compose down falhou."
        exit 1
    fi

    if ! docker compose up --build -d >> "$LOG_FILE" 2>&1; then
        log "ERRO: docker compose up falhou."
        exit 1
    fi

    log "✅ Build concluído e servidor reiniciado com sucesso."
else
    log "Nenhuma atualização detectada."
fi

log "==== Fim da execução ===="
