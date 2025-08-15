#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ARQV30 Enhanced v2.0 - Auto Save Manager
Sistema de salvamento automático e imediato de todos os resultados
"""

import os
import json
import time
import logging
import random
import string
import re
from datetime import datetime
from typing import Dict, Any, Optional, List
import uuid
from pathlib import Path
import shutil
import gzip
import traceback

# Configura o logger para este módulo
logger = logging.getLogger(__name__)

class AutoSaveManager:
    """Gerenciador de salvamento automático ultra-robusto e organizado por sessões."""

    def __init__(self):
        """Inicializa o gerenciador de salvamento, criando a estrutura de diretórios."""
        self.base_dir = Path("relatorios_intermediarios")
        self.base_dir.mkdir(exist_ok=True)

        # Subdiretórios para uma organização clara dos artefatos gerados
        self.subdirs = {
            'pesquisa_web': self.base_dir / 'pesquisa_web',
            'drivers_mentais': self.base_dir / 'drivers_mentais',
            'provas_visuais': self.base_dir / 'provas_visuais',
            'anti_objecao': self.base_dir / 'anti_objecao',
            'pre_pitch': self.base_dir / 'pre_pitch',
            'avatar': self.base_dir / 'avatar',
            'analise_completa': self.base_dir / 'analise_completa',
            'erros': self.base_dir / 'erros',
            'logs': self.base_dir / 'logs'
        }

        # Garante que todos os subdiretórios existam
        for subdir in self.subdirs.values():
            subdir.mkdir(exist_ok=True)

        self.current_session_id: Optional[str] = None
        self.analysis_id: Optional[str] = None
        logger.info(f"✅ Auto Save Manager inicializado. Diretório base: {self.base_dir}")

    def iniciar_sessao(self, session_id: Optional[str] = None) -> str:
        """
        Inicia uma nova sessão de salvamento, criando um ID de sessão único se não for fornecido.

        Args:
            session_id (Optional[str]): Um ID de sessão existente para continuar.

        Returns:
            str: O ID da sessão (novo ou existente).
        """
        if not session_id:
            timestamp = int(time.time() * 1000)
            random_id = ''.join(random.choices(string.ascii_lowercase + string.digits, k=9))
            session_id = f"session_{timestamp}_{random_id}"

        self.current_session_id = session_id
        self.analysis_id = f"analysis_{int(time.time())}_{uuid.uuid4().hex[:8]}"

        # Salva metadados da sessão para rastreamento
        self.salvar_etapa("session_metadata", {
            "session_id": self.current_session_id,
            "analysis_id": self.analysis_id,
            "started_at": datetime.now().isoformat(),
            "version": "ARQV30 Enhanced v2.0"
        }, categoria="logs")

        logger.info(f"🚀 Sessão iniciada: {self.current_session_id}")
        return self.current_session_id

    def salvar_etapa(
        self,
        nome_etapa: str,
        dados: Any,
        status: str = "sucesso",
        categoria: str = "geral",
        session_id: Optional[str] = None
    ) -> str:
        """
        Salva os dados de uma etapa específica da análise na sessão correta.

        Args:
            nome_etapa (str): Nome descritivo da etapa (ex: 'extracao_de_links').
            dados (Any): Os dados a serem salvos (dicionário, lista, etc.).
            status (str): O status da etapa ('sucesso', 'erro', 'fallback').
            categoria (str): A categoria para organizar o arquivo (ex: 'pesquisa_web').
            session_id (Optional[str]): ID da sessão para salvar. Usa a sessão atual se for None.

        Returns:
            str: O caminho do arquivo salvo ou uma string vazia em caso de falha.
        """
        active_session_id = session_id or self.current_session_id
        if not active_session_id:
            logger.error("Nenhuma sessão ativa. Não é possível salvar a etapa.")
            return ""

        timestamp = time.time()
        timestamp_str = datetime.fromtimestamp(timestamp).strftime("%Y%m%d_%H%M%S_%f")[:-3]
        
        save_dir = self.subdirs.get(categoria, self.base_dir)
        session_dir = save_dir / active_session_id
        session_dir.mkdir(exist_ok=True)

        filename = f"{nome_etapa}_{timestamp_str}.json"
        filepath = session_dir / filename

        try:
            # Limpa referências circulares para garantir a serialização JSON
            clean_dados = self._remove_circular_references_safe(dados)

            save_data = {
                "etapa": nome_etapa,
                "status": status,
                "timestamp_iso": datetime.fromtimestamp(timestamp).isoformat(),
                "session_id": active_session_id,
                "analysis_id": self.analysis_id,
                "categoria": categoria,
                "dados": clean_dados,
            }

            with open(filepath, "w", encoding="utf-8") as f:
                json.dump(save_data, f, ensure_ascii=False, indent=4, default=str)
            
            logger.info(f"💾 Etapa '{nome_etapa}' salva com sucesso em: {filepath}")
            return str(filepath)

        except Exception as e:
            logger.error(f"❌ Erro ao salvar a etapa '{nome_etapa}': {e}")
            self.salvar_erro("salvar_etapa_falhou", e, {"nome_etapa": nome_etapa})
            return ""

    def salvar_erro(self, etapa: str, erro: Exception, contexto: Optional[Dict[str, Any]] = None, session_id: Optional[str] = None) -> str:
        """
        Salva um erro detalhado, incluindo o stack trace e o contexto.

        Args:
            etapa (str): A etapa em que o erro ocorreu.
            erro (Exception): O objeto de exceção.
            contexto (Optional[Dict[str, Any]]): Dados contextuais para ajudar na depuração.
            session_id (Optional[str]): ID da sessão para salvar o erro.

        Returns:
            str: O caminho do arquivo de erro salvo.
        """
        erro_data = {
            "etapa_falha": etapa,
            "tipo_erro": type(erro).__name__,
            "mensagem_erro": str(erro),
            "stack_trace": traceback.format_exc(),
            "contexto": self._remove_circular_references_safe(contexto or {}),
        }
        
        # Garante que o session_id seja o correto, mesmo que a sessão atual tenha falhado
        active_session_id = session_id or self.current_session_id

        return self.salvar_etapa(f"ERRO_{etapa}", erro_data, status="erro", categoria="erros", session_id=active_session_id)

    def _remove_circular_references_safe(self, obj: Any, max_depth: int = 5, seen: Optional[set] = None) -> Any:
        """
        Remove referências circulares de um objeto para permitir a serialização JSON.
        Limita a profundidade para evitar recursão infinita.
        """
        if seen is None:
            seen = set()

        if max_depth <= 0:
            return f"<Profundidade máxima de recursão atingida: {type(obj).__name__}>"

        if obj is None or isinstance(obj, (str, int, float, bool)):
            return obj

        obj_id = id(obj)
        if obj_id in seen:
            return f"<Referência circular detectada: {type(obj).__name__}>"

        seen.add(obj_id)

        try:
            if isinstance(obj, dict):
                return {key: self._remove_circular_references_safe(value, max_depth - 1, seen.copy()) for key, value in obj.items()}
            elif isinstance(obj, (list, tuple)):
                return [self._remove_circular_references_safe(item, max_depth - 1, seen.copy()) for item in obj]
            elif hasattr(obj, '__dict__'):
                return {key: self._remove_circular_references_safe(value, max_depth - 1, seen.copy()) for key, value in obj.__dict__.items()}
            else:
                return str(obj)
        finally:
            seen.remove(obj_id)

    def limpar_sessoes_antigas(self, dias: int = 7):
        """Remove diretórios de sessão mais antigos que um número especificado de dias."""
        try:
            cutoff = datetime.now() - timedelta(days=dias)
            removidas = 0
            for subdir in self.subdirs.values():
                if subdir.is_dir():
                    for session_dir in subdir.iterdir():
                        if session_dir.is_dir():
                            try:
                                dir_time = datetime.fromtimestamp(session_dir.stat().st_mtime)
                                if dir_time < cutoff:
                                    shutil.rmtree(session_dir)
                                    removidas += 1
                                    logger.info(f"🗑️ Sessão antiga removida: {session_dir}")
                            except Exception as e:
                                logger.warning(f"Não foi possível remover o diretório {session_dir}: {e}")
            logger.info(f"🧹 Limpeza concluída: {removidas} sessões antigas removidas.")
        except Exception as e:
            logger.error(f"❌ Erro durante a limpeza de sessões antigas: {e}")

# --- Instância e Funções de Conveniência ---

# Instância global para ser usada em toda a aplicação
auto_save_manager = AutoSaveManager()

# Funções de wrapper para facilitar as chamadas
def iniciar_sessao(session_id: Optional[str] = None) -> str:
    return auto_save_manager.iniciar_sessao(session_id)

def salvar_etapa(nome_etapa: str, dados: Any, status: str = "sucesso", categoria: str = "geral", session_id: Optional[str] = None) -> str:
    return auto_save_manager.salvar_etapa(nome_etapa, dados, status, categoria=categoria, session_id=session_id)

def salvar_erro(etapa: str, erro: Exception, contexto: Optional[Dict[str, Any]] = None, session_id: Optional[str] = None) -> str:
    return auto_save_manager.salvar_erro(etapa, erro, contexto, session_id=session_id)
