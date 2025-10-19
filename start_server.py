#!/usr/bin/env python3
"""
Script de démarrage simple pour le projet Backend-IA
Usage: python start_server.py
"""

import uvicorn
from app.main import app

if __name__ == "__main__":
    print("🚀 Démarrage du serveur FastAPI...")
    print("📡 URL: http://localhost:8000")
    print("📚 Documentation: http://localhost:8000/docs")
    print("🛑 Arrêt: Ctrl+C")
    print("-" * 50)
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
