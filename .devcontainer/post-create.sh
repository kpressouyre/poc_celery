#!/bin/bash

set -e

cd /workspace

echo "🚀 Initialisation du projet Django..."

if [ ! -f manage.py ]; then
    echo "📦 Création du projet Django..."
    django-admin startproject config .
fi

if [ ! -d api ]; then
    echo "📦 Création de l'application API..."
    python manage.py startapp api
fi

echo "🗄️ Migration SQLite..."
#python manage.py migrate

echo "✅ Initialisation terminée !"
