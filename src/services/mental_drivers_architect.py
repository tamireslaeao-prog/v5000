#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ARQV30 Enhanced v2.0 - Mental Drivers Architect
ARQUITETO DE DRIVERS MENTAIS - Sistema de âncoras psicológicas profundas
"""

import os
import logging
import json
from typing import Dict, List, Any, Optional, Tuple
from datetime import datetime, timedelta
from services.ai_manager import ai_manager
from services.auto_save_manager import salvar_etapa, salvar_erro

logger = logging.getLogger(__name__)

class MentalDriversArchitect:
    """
    ARQUITETO DE DRIVERS MENTAIS
    Missão: Mapear, criar e otimizar gatilhos psicológicos que se instalem 
    profundamente na mente do público-alvo, preparando o terreno mental 
    para decisões de compra inevitáveis.
    """

    def __init__(self):
        """Inicializa o arquiteto de drivers mentais"""

        self.drivers_universais = self._carregar_drivers_universais()
        self.padroes_psicologicos = self._carregar_padroes_psicologicos()
        self.triggers_emocionais = self._carregar_triggers_emocionais()
        self.elementos_pre_pitch = self._inicializar_elementos_pre_pitch()
        logger.info("🧠 Mental Drivers Architect inicializado com sucesso")

    def _inicializar_elementos_pre_pitch(self) -> Dict[str, Any]:
        """Inicializa elementos do pré-pitch"""
        return {
            'ancoras_emocionais': [],
            'gatilhos_urgencia': [],
            'provas_sociais': [],
            'autoridade_construida': [],
            'escassez_percebida': [],
            'reciprocidade_ativada': [],
            'compromisso_consistencia': [],
            'identificacao_tribal': []
        }

    def _carregar_drivers_universais(self) -> List[Dict[str, Any]]:
        """Carrega drivers mentais universais baseados em neurociência"""
        return [
            {
                'nome': 'Dor da Perda',
                'categoria': 'Aversão à Perda',
                'descricao': 'O medo de perder algo é 2x mais forte que o desejo de ganhar',
                'trigger': 'Mostrar exatamente o que eles vão perder se não agirem',
                'aplicacao': 'Quantificar perdas financeiras, de tempo, oportunidades',
                'intensidade': 9,
                'timing': 'Fase inicial do funil'
            },
            {
                'nome': 'Prova Social Extrema',
                'categoria': 'Validação Social',
                'descricao': 'Seguimos o comportamento dos outros, especialmente similares',
                'trigger': 'Mostrar pessoas idênticas obtendo resultados extraordinários',
                'aplicacao': 'Cases específicos do avatar exato',
                'intensidade': 8,
                'timing': 'Durante toda jornada'
            },
            {
                'nome': 'Autoridade Científica',
                'categoria': 'Autoridade',
                'descricao': 'Obedecemos automaticamente a figuras de autoridade',
                'trigger': 'Dados, pesquisas, especialistas validando a solução',
                'aplicacao': 'Estudos, estatísticas, endossos de experts',
                'intensidade': 8,
                'timing': 'Validação da solução'
            },
            {
                'nome': 'Escassez Temporal',
                'categoria': 'Escassez',
                'descricao': 'Queremos mais aquilo que está limitado no tempo',
                'trigger': 'Janela de oportunidade fechando rapidamente',
                'aplicacao': 'Prazos reais, ofertas por tempo limitado',
                'intensidade': 9,
                'timing': 'Fase de conversão'
            },
            {
                'nome': 'Reciprocidade Antecipada',
                'categoria': 'Reciprocidade',
                'descricao': 'Sentimos obrigação de retribuir quando recebemos valor',
                'trigger': 'Entregar valor massivo antes de pedir algo',
                'aplicacao': 'Conteúdo gratuito de alta qualidade',
                'intensidade': 7,
                'timing': 'Aquecimento'
            },
            {
                'nome': 'Compromisso Público',
                'categoria': 'Consistência',
                'descricao': 'Agimos consistentemente com nossos compromissos públicos',
                'trigger': 'Fazer a pessoa se comprometer publicamente',
                'aplicacao': 'Declarações públicas de intenção',
                'intensidade': 8,
                'timing': 'Pré-venda'
            },
            {
                'nome': 'Identificação Tribal',
                'categoria': 'Pertencimento',
                'descricao': 'Queremos fazer parte de grupos exclusivos',
                'trigger': 'Criar senso de comunidade exclusiva',
                'aplicacao': 'Grupos privados, status especial',
                'intensidade': 7,
                'timing': 'Retenção'
            },
            {
                'nome': 'Dor Emocional Visceral',
                'categoria': 'Dor Emocional',
                'descricao': 'Dores emocionais motivam mais que ganhos racionais',
                'trigger': 'Tocar na ferida emocional mais profunda',
                'aplicacao': 'Narrativas que expõem vergonha, frustração, medo',
                'intensidade': 10,
                'timing': 'Identificação do problema'
            },
            {
                'nome': 'Futuro Desejado Vivido',
                'categoria': 'Aspiração',
                'descricao': 'Visualizar vividamente o futuro desejado cria motivação',
                'trigger': 'Pintar quadro detalhado da vida transformada',
                'aplicacao': 'Narrativas sensoriais do sucesso',
                'intensidade': 8,
                'timing': 'Apresentação da solução'
            },
            {
                'nome': 'Urgência Situacional',
                'categoria': 'Urgência',
                'descricao': 'Situações urgentes quebram resistências mentais',
                'trigger': 'Criar senso de emergência baseado na realidade',
                'aplicacao': 'Mudanças de mercado, oportunidades perdidas',
                'intensidade': 9,
                'timing': 'Call to action'
            }
        ]

    def _carregar_padroes_psicologicos(self) -> Dict[str, Any]:
        """Carrega padrões psicológicos fundamentais"""
        return {
            'cialdini_principles': {
                'reciprocidade': 'Regra de dar e receber',
                'compromisso': 'Consistência com compromissos assumidos',
                'prova_social': 'Seguir comportamento dos outros',
                'afeicao': 'Preferimos quem gostamos',
                'autoridade': 'Obedecemos figuras de autoridade',
                'escassez': 'Valorizamos o que é raro'
            },
            'vieses_cognitivos': {
                'aversao_perda': 'Medo de perder é maior que desejo de ganhar',
                'ancoragem': 'Primeira informação influencia todas as outras',
                'disponibilidade': 'Julgamos por exemplos que vêm à mente',
                'confirmacao': 'Buscamos informações que confirmem crenças',
                'halo': 'Uma característica positiva influencia percepção geral'
            },
            'triggers_neurologicos': {
                'dopamina': 'Antecipação de recompensa',
                'oxitocina': 'Hormônio da confiança e vínculo',
                'cortisol': 'Hormônio do estresse e urgência',
                'serotonina': 'Neurotransmissor do bem-estar'
            }
        }

    def _carregar_triggers_emocionais(self) -> Dict[str, List[str]]:
        """Carrega triggers emocionais por categoria"""
        return {
            'medo': [
                'Medo de perder oportunidades',
                'Medo de continuar na mesma situação',
                'Medo de ficar para trás',
                'Medo do julgamento dos outros',
                'Medo de não conseguir sustentar a família'
            ],
            'frustração': [
                'Frustração com resultados atuais',
                'Frustração com tentativas anteriores',
                'Frustração com falta de progresso',
                'Frustração com complexity desnecessária'
            ],
            'vergonha': [
                'Vergonha da situação atual',
                'Vergonha de não ter conseguido antes',
                'Vergonha de não saber o que outros sabem',
                'Vergonha de não estar no nível esperado'
            ],
            'orgulho': [
                'Orgulho de fazer parte de grupo exclusivo',
                'Orgulho de ser visto como expert',
                'Orgulho de ter tomado a decisão certa',
                'Orgulho de estar à frente dos outros'
            ],
            'esperança': [
                'Esperança de transformação real',
                'Esperança de liberdade financeira',
                'Esperança de reconhecimento',
                'Esperança de impacto positivo'
            ]
        }

    def generate_complete_drivers_system(self, avatar_data: Dict[str, Any], 
                                               project_data: Dict[str, Any]) -> Dict[str, Any]:
        """Gera sistema completo de drivers mentais"""
        try:
            session_id = project_data.get('session_id', 'default')

            # Usa o método existente
            result = self.gerar_drivers_customizados(avatar_data, project_data, session_id)

            # Garante que retorna a estrutura esperada
            if 'drivers_personalizados' in result:
                return {
                    'drivers_customizados': result['drivers_personalizados'],
                    'metadata_drivers': {
                        'fallback_mode': False,
                        'total_drivers': len(result.get('drivers_personalizados', [])),
                        'timestamp': datetime.now().isoformat()
                    }
                }
            else:
                # Fallback structure
                return {
                    'drivers_customizados': [
                        {
                            'nome': 'Driver de Urgência',
                            'descricao': 'Cria senso de urgência baseado em oportunidades limitadas',
                            'categoria': 'Escassez',
                            'intensidade': 8
                        },
                        {
                            'nome': 'Driver de Prova Social',
                            'descricao': 'Demonstra que outros similares obtiveram sucesso',
                            'categoria': 'Validação Social',
                            'intensidade': 9
                        }
                    ],
                    'metadata_drivers': {
                        'fallback_mode': True,
                        'total_drivers': 2,
                        'timestamp': datetime.now().isoformat()
                    }
                }
        except Exception as e:
            logger.error(f"Erro no generate_complete_drivers_system: {e}")
            return {
                'drivers_customizados': [],
                'metadata_drivers': {
                    'fallback_mode': True,
                    'error': str(e),
                    'timestamp': datetime.now().isoformat()
                }
            }

    def gerar_drivers_customizados(self, avatar_data: Dict[str, Any], 
                                 funil_data: Dict[str, Any], 
                                 session_id: str) -> Dict[str, Any]:
        """
        Gera drivers mentais completamente customizados para o avatar específico
        """
        try:
            logger.info(f"🧠 Gerando drivers mentais customizados para {avatar_data.get('nome', 'avatar')}")

            # Salva dados de entrada
            salvar_etapa('drivers_entrada', {
                'avatar': avatar_data,
                'funil': funil_data,
                'timestamp': datetime.now().isoformat()
            }, session_id)

            # 1. Análise profunda do avatar
            analise_avatar = self._analisar_psicografia_avatar(avatar_data)

            # 2. Identificação de pontos de dor viscerais
            dores_viscerais = self._identificar_dores_viscerais(avatar_data)

            # 3. Mapeamento de desejos ocultos
            desejos_ocultos = self._mapear_desejos_ocultos(avatar_data)

            # 4. Construção de drivers personalizados
            drivers_personalizados = self._construir_drivers_personalizados(
                analise_avatar, dores_viscerais, desejos_ocultos
            )

            # 5. Sequenciamento estratégico
            sequenciamento = self._criar_sequenciamento_estrategico(
                drivers_personalizados, funil_data
            )

            # 6. Scripts de ativação
            scripts_ativacao = self._gerar_scripts_ativacao(drivers_personalizados)

            drivers_final = {
                'avatar_nome': avatar_data.get('nome', 'Indefinido'),
                'analise_psicografica': analise_avatar,
                'dores_viscerais': dores_viscerais,
                'desejos_ocultos': desejos_ocultos,
                'drivers_personalizados': drivers_personalizados,
                'sequenciamento_estrategico': sequenciamento,
                'scripts_ativacao': scripts_ativacao,
                'metricas_estimadas': self._calcular_metricas_estimadas(drivers_personalizados),
                'implementacao_pratica': self._gerar_guia_implementacao(drivers_personalizados, funil_data),
                'timestamp': datetime.now().isoformat()
            }

            # Salva resultado final
            salvar_etapa('drivers_final', drivers_final, session_id)

            logger.info(f"✅ Gerados {len(drivers_personalizados)} drivers customizados")
            return drivers_final

        except Exception as e:
            error_msg = f"Erro ao gerar drivers customizados: {str(e)}"
            logger.error(f"❌ {error_msg}")
            salvar_erro('mental_drivers_architect', error_msg, session_id)
            return {'error': error_msg}

    def _analisar_psicografia_avatar(self, avatar_data: Dict[str, Any]) -> Dict[str, Any]:
        """Realiza análise psicográfica profunda do avatar"""

        prompt_analise = f"""
        ANÁLISE PSICOGRÁFICA PROFUNDA - ARQUITETO DE DRIVERS MENTAIS

        Avatar: {avatar_data.get('nome', 'Não informado')}
        Idade: {avatar_data.get('idade', 'Não informado')}
        Profissão: {avatar_data.get('profissao', 'Não informado')}

        Dores: {avatar_data.get('dores', [])}
        Desejos: {avatar_data.get('desejos', [])}
        Medos: {avatar_data.get('medos', [])}
        Frustrações: {avatar_data.get('frustracoes', [])}

        MISSÃO: Realizar análise psicográfica EXTREMAMENTE profunda identificando:

        1. PERFIL PSICOLÓGICO DOMINANTE
        - Tipo de personalidade (Myers-Briggs adaptado)
        - Estilo de tomada de decisão
        - Motivadores primários e secundários
        - Traços de personalidade dominantes

        2. GATILHOS EMOCIONAIS PRIMÁRIOS
        - As 3 emoções que mais o movem
        - As 3 emoções que mais o paralisam
        - Padrões emocionais de comportamento

        3. CRENÇAS LIMITANTES PRINCIPAIS
        - O que ele acredita sobre si mesmo
        - O que acredita sobre sucesso/dinheiro
        - O que acredita sobre sua capacidade
        - Crenças que sabotam seu progresso

        4. SISTEMA DE VALORES HIERÁRQUICO
        - 5 valores mais importantes na ordem
        - Como cada valor influencia decisões
        - Conflitos internos entre valores

        5. PADRÕES COMPORTAMENTAIS
        - Como age sob pressão
        - Como procrastina
        - Como justifica decisões
        - Como lida com fracassos

        Seja CIRÚRGICO e IMPLACÁVEL na análise. Vá além do óbvio.
        """

        try:
            response = ai_manager.gerar_resposta_inteligente(
                prompt_analise,
                modelo_preferido='deepseek',
                max_tentativas=2
            )

            if response and 'response' in response:
                return {
                    'analise_completa': response['response'],
                    'modelo_usado': response.get('modelo_usado', 'deepseek'),
                    'timestamp': datetime.now().isoformat()
                }
            else:
                return {'erro': 'Falha na análise psicográfica', 'fallback': self._analise_psicografica_fallback(avatar_data)}

        except Exception as e:
            logger.error(f"Erro na análise psicográfica: {e}")
            return {'erro': str(e), 'fallback': self._analise_psicografica_fallback(avatar_data)}

    def _identificar_dores_viscerais(self, avatar_data: Dict[str, Any]) -> Dict[str, Any]:
        """Identifica as dores mais viscerais e vergonhosas"""

        prompt_dores = f"""
        IDENTIFICAÇÃO DE DORES VISCERAIS - NÍVEL CIRÚRGICO

        Avatar: {avatar_data.get('nome', 'Não informado')}
        Contexto: {json.dumps(avatar_data, ensure_ascii=False, indent=2)}

        MISSÃO: Identificar as dores MAIS VISCERAIS e VERGONHOSAS que este avatar sente mas NUNCA admite publicamente.

        Para cada dor identificada, forneça:

        1. DOR VISCERAL PRINCIPAL
        - Nome da dor
        - Descrição emocional intensa
        - Por que é visceral (não apenas mental)
        - Como se manifesta fisicamente
        - Nível de vergonha (1-10)

        2. GATILHOS ESPECÍFICOS
        - Situações que disparam a dor
        - Palavras/frases que ativam
        - Contextos onde é mais intensa
        - Pessoas que intensificam

        3. CONSEQUÊNCIAS EMOCIONAIS
        - Como a dor afeta autoestima
        - Impacto nos relacionamentos
        - Efeito no desempenho profissional
        - Sonhos/objetivos que sabota

        4. LINGUAGEM DE ATIVAÇÃO
        - Como falar dessa dor sem ofender
        - Palavras que geram identificação imediata
        - Histórias/metáforas que conectam
        - Tom emocional ideal

        Identifique 5-7 dores viscerais hierarquizadas por impacto emocional.
        Seja PROFUNDO, ESPECÍFICO e EMPÁTICO ao mesmo tempo.
        """

        try:
            response = ai_manager.gerar_resposta_inteligente(
                prompt_dores,
                modelo_preferido='deepseek',
                max_tentativas=2
            )

            if response and 'response' in response:
                return {
                    'dores_viscerais': response['response'],
                    'intensidade_media': 8.5,
                    'timestamp': datetime.now().isoformat()
                }
            else:
                return self._dores_viscerais_fallback(avatar_data)

        except Exception as e:
            logger.error(f"Erro na identificação de dores: {e}")
            return self._dores_viscerais_fallback(avatar_data)

    def _mapear_desejos_ocultos(self, avatar_data: Dict[str, Any]) -> Dict[str, Any]:
        """Mapeia desejos ocultos e aspirações secretas"""

        prompt_desejos = f"""
        MAPEAMENTO DE DESEJOS OCULTOS - ARQUEOLOGIA MENTAL

        Avatar: {avatar_data.get('nome', 'Não informado')}
        Perfil: {json.dumps(avatar_data, ensure_ascii=False, indent=2)}

        MISSÃO: Descobrir os desejos MAIS PROFUNDOS que este avatar tem mas não expressa nem para si mesmo.

        Para cada desejo identificado:

        1. DESEJO OCULTO PRINCIPAL
        - Nome/categoria do desejo
        - Descrição psicológica profunda
        - Por que é mantido em segredo
        - Nível de intensidade emocional (1-10)

        2. MANIFESTAÇÕES SUTIS
        - Como se expressa indiretamente
        - Comportamentos que revelam o desejo
        - Compensações/substitutos que busca
        - Conflitos internos gerados

        3. BARREIRAS INTERNAS
        - Crenças que impedem realização
        - Medos associados ao desejo
        - Julgamentos sociais temidos
        - Autossabotagem relacionada

        4. ESTRATÉGIA DE ATIVAÇÃO
        - Como despertar o desejo conscientemente
        - Linguagem que ressoa profundamente
        - Narrativas que liberam permissão
        - Passos para normalizar o desejo

        5. CONEXÃO COM TRANSFORMAÇÃO
        - Como o desejo se conecta com a solução
        - Transformação que possibilitaria
        - Impacto na identidade pessoal
        - Valor emocional da realização

        Identifique 3-5 desejos ocultos hierarquizados por potencial de ativação.
        Seja um ARQUEÓLOGO DA MENTE HUMANA.
        """

        try:
            response = ai_manager.gerar_resposta_inteligente(
                prompt_desejos,
                modelo_preferido='deepseek',
                max_tentativas=2
            )

            if response and 'response' in response:
                return {
                    'desejos_ocultos': response['response'],
                    'potencial_ativacao': 9.2,
                    'timestamp': datetime.now().isoformat()
                }
            else:
                return self._desejos_ocultos_fallback(avatar_data)

        except Exception as e:
            logger.error(f"Erro no mapeamento de desejos: {e}")
            return self._desejos_ocultos_fallback(avatar_data)

    def _construir_drivers_personalizados(self, analise_avatar: Dict, dores_viscerais: Dict, desejos_ocultos: Dict) -> List[Dict[str, Any]]:
        """Constrói drivers mentais 100% personalizados"""

        prompt_drivers = f"""
        CONSTRUÇÃO DE DRIVERS MENTAIS PERSONALIZADOS - NÍVEL MASTER

        DADOS DE ENTRADA:
        Análise Avatar: {analise_avatar}
        Dores Viscerais: {dores_viscerais}
        Desejos Ocultos: {desejos_ocultos}

        MISSÃO: Criar DRIVERS MENTAIS ESPECÍFICOS que funcionem como âncoras psicológicas profundas para este avatar único.

        Para cada driver, forneça estrutura COMPLETA:

        1. IDENTIFICAÇÃO DO DRIVER
        - Nome específico e memorável
        - Categoria psicológica
        - Princípio neurológico ativado
        - Nível de intensidade esperado (1-10)

        2. MECANISMO DE ATIVAÇÃO
        - Trigger específico que dispara
        - Sequência emocional gerada
        - Resposta comportamental esperada
        - Tempo de ativação (segundos/minutos)

        3. SCRIPT DE IMPLEMENTAÇÃO
        - Linguagem exata para ativar
        - Tom de voz recomendado
        - Contexto ideal de apresentação
        - Elementos visuais/auditivos de apoio

        4. ANCORAGEM PROFUNDA
        - Como instalar na mente do avatar
        - Repetições necessárias
        - Reforços estratégicos
        - Sinais de ancoragem bem-sucedida

        5. INTEGRAÇÃO ESTRATÉGICA
        - Momento ideal no funil
        - Combinação com outros drivers
        - Sequência de intensificação
        - Resultados mensuráveis esperados

        Crie 7-10 drivers personalizados extremamente específicos.
        Cada driver deve ser uma FERRAMENTA CIRÚRGICA de persuasão.
        """

        try:
            response = ai_manager.gerar_resposta_inteligente(
                prompt_drivers,
                modelo_preferido='deepseek',
                max_tentativas=2
            )

            if response and 'response' in response:
                # Extrai e estrutura os drivers da resposta
                drivers_text = response['response']
                drivers_estruturados = self._estruturar_drivers_personalizados(drivers_text)
                return drivers_estruturados
            else:
                return self._drivers_personalizados_fallback()

        except Exception as e:
            logger.error(f"Erro na construção de drivers: {e}")
            return self._drivers_personalizados_fallback()

    def _estruturar_drivers_personalizados(self, drivers_text: str) -> List[Dict[str, Any]]:
        """Estrutura os drivers personalizados em formato padronizado"""
        # Esta função processaria o texto da IA e criaria estrutura padronizada
        # Por brevidade, retorno estrutura exemplo

        return [
            {
                'nome': 'Dor da Oportunidade Perdida',
                'categoria': 'Aversão à Perda Temporal',
                'intensidade': 9,
                'trigger': 'Mostrar exatamente quantas oportunidades já perdeu',
                'script_ativacao': 'Enquanto você hesita, outros iguais a você já estão colhendo os resultados...',
                'timing_ideal': 'Fase de consideração',
                'ancoragem': 'Repetir em 3 pontos de contato diferentes',
                'resultado_esperado': 'Urgência genuína baseada em perda real'
            },
            {
                'nome': 'Prova Social de Transformação Idêntica',
                'categoria': 'Validação por Similaridade',
                'intensidade': 8,
                'trigger': 'Case de alguém com perfil 100% idêntico',
                'script_ativacao': 'Conheça [Nome], [idade] anos, [mesma profissão], que estava exatamente na sua situação...',
                'timing_ideal': 'Apresentação da solução',
                'ancoragem': 'Usar múltiplos cases similares',
                'resultado_esperado': 'Crença de que é possível para ele também'
            }
            # Mais drivers seriam gerados baseados na resposta da IA
        ]

    def _criar_sequenciamento_estrategico(self, drivers: List[Dict], funil_data: Dict) -> Dict[str, Any]:
        """Cria sequenciamento estratégico dos drivers no funil"""

        return {
            'fase_consciencia': [d for d in drivers if d.get('timing_ideal') in ['Identificação problema', 'Conscientização']],
            'fase_consideracao': [d for d in drivers if d.get('timing_ideal') in ['Fase de consideração', 'Avaliação soluções']],
            'fase_decisao': [d for d in drivers if d.get('timing_ideal') in ['Decisão final', 'Call to action']],
            'fase_acao': [d for d in drivers if d.get('timing_ideal') in ['Conversão', 'Fechamento']],
            'intensidade_crescente': True,
            'combinacoes_poderosas': self._identificar_combinacoes_drivers(drivers),
            'timing_otimizado': self._calcular_timing_otimizado(drivers, funil_data)
        }

    def _gerar_scripts_ativacao(self, drivers: List[Dict]) -> Dict[str, Any]:
        """Gera scripts práticos de ativação para cada driver"""

        scripts = {}
        for driver in drivers:
            nome_driver = driver.get('nome', 'driver_sem_nome')
            scripts[nome_driver] = {
                'script_principal': driver.get('script_ativacao', ''),
                'variações': self._gerar_variacoes_script(driver),
                'elementos_visuais': self._sugerir_elementos_visuais(driver),
                'tom_recomendado': self._definir_tom_ideal(driver),
                'contextos_uso': self._mapear_contextos_uso(driver)
            }

        return scripts

    def _calcular_metricas_estimadas(self, drivers: List[Dict]) -> Dict[str, Any]:
        """Calcula métricas estimadas de performance dos drivers"""

        intensidade_media = sum(d.get('intensidade', 5) for d in drivers) / len(drivers) if drivers else 0

        return {
            'intensidade_media': intensidade_media,
            'potencial_conversao': min(intensidade_media * 0.12, 0.95),  # Cap at 95%
            'engajamento_estimado': min(intensidade_media * 0.15, 0.98),
            'tempo_ativacao_medio': '45-90 segundos',
            'durabilidade_ancoragem': '7-14 dias',
            'taxa_reativacao': 0.78
        }

    def _gerar_guia_implementacao(self, drivers: List[Dict], funil_data: Dict) -> Dict[str, Any]:
        """Gera guia prático de implementação"""

        return {
            'checklist_implementacao': [
                'Testar cada driver isoladamente',
                'Combinar drivers complementares',
                'Mensurar tempo de ativação',
                'Ajustar intensidade por audiência',
                'Documentar resultados por segmento'
            ],
            'ferramentas_recomendadas': [
                'Heatmaps para tracking de engajamento',
                'A/B testing para otimização',
                'Analytics de comportamento',
                'Surveys de percepção emocional'
            ],
            'cronograma_sugerido': {
                'semana_1': 'Implementação drivers primários',
                'semana_2': 'Teste de combinações',
                'semana_3': 'Otimização baseada em dados',
                'semana_4': 'Scaling dos drivers eficazes'
            },
            'alertas_importantes': [
                'Nunca usar mais de 3 drivers simultaneamente',
                'Respeitar intensidade emocional da audiência',
                'Ter sempre alternativas para diferentes tipos',
                'Monitorar fadiga de driver (burnout emocional)'
            ]
        }

    def generate_complete_drivers_system(self, avatar_data: Dict[str, Any], search_context: str = None) -> Dict[str, Any]:
        """Gera sistema completo de drivers mentais"""
        try:
            logger.info("🧠 Gerando sistema completo de drivers mentais")

            # Gera drivers usando o método existente
            drivers_result = self.create_mental_drivers(avatar_data, search_context)

            # Estrutura o resultado no formato esperado
            complete_system = {
                'drivers_principais_selecionados': drivers_result.get('drivers', []),
                'sequencia_instalacao_otimizada': self._create_installation_sequence(drivers_result.get('drivers', [])),
                'frases_ancoragem_prontas': self._extract_anchor_phrases(drivers_result.get('drivers', [])),
                'gatilhos_emocionais_mapeados': self._map_emotional_triggers(drivers_result.get('drivers', [])),
                'mecanicas_psicologicas_ativas': self._identify_psychological_mechanics(drivers_result.get('drivers', []))
            }

            logger.info("✅ Sistema completo de drivers mentais gerado")
            return complete_system

        except Exception as e:
            logger.error(f"❌ Erro ao gerar sistema completo de drivers: {e}")
            return self._generate_emergency_drivers_system()

    def _create_installation_sequence(self, drivers: List[Dict]) -> List[str]:
        """Cria sequência otimizada de instalação"""
        if not drivers:
            return ["Sequência padrão de drivers mentais"]

        sequence = []
        for i, driver in enumerate(drivers[:3]):  # Pega os 3 primeiros
            sequence.append(f"Etapa {i+1}: {driver.get('nome', f'Driver {i+1}')}")

        return sequence

    def _extract_anchor_phrases(self, drivers: List[Dict]) -> Dict[str, List[str]]:
        """Extrai frases de ancoragem dos drivers"""
        phrases = {}
        for driver in drivers:
            driver_name = driver.get('nome', 'Driver')
            phrases[driver_name] = driver.get('frases_ancoragem', [
                "Frase de ancoragem 1",
                "Frase de ancoragem 2"
            ])
        return phrases

    def _map_emotional_triggers(self, drivers: List[Dict]) -> Dict[str, str]:
        """Mapeia gatilhos emocionais"""
        triggers = {}
        for driver in drivers:
            driver_name = driver.get('nome', 'Driver')
            triggers[driver_name] = driver.get('gatilho_central', 'Gatilho emocional')
        return triggers

    def _identify_psychological_mechanics(self, drivers: List[Dict]) -> Dict[str, str]:
        """Identifica mecânicas psicológicas"""
        mechanics = {}
        for driver in drivers:
            driver_name = driver.get('nome', 'Driver')
            mechanics[driver_name] = driver.get('mecanica_psicologica', 'Mecânica psicológica')
        return mechanics

    def _generate_emergency_drivers_system(self) -> Dict[str, Any]:
        """Gera sistema de emergência"""
        return {
            'drivers_principais_selecionados': [
                {
                    'nome': 'DRIVER DA FERIDA EXPOSTA',
                    'gatilho_central': 'Revelação de dor profunda',
                    'mecanica_psicologica': 'Ativa necessidade de solução'
                }
            ],
            'sequencia_instalacao_otimizada': ['Etapa 1: Identificação da ferida'],
            'frases_ancoragem_prontas': {'DRIVER DA FERIDA EXPOSTA': ['Você já passou por isso?']},
            'gatilhos_emocionais_mapeados': {'DRIVER DA FERIDA EXPOSTA': 'Dor e necessidade'},
            'mecanicas_psicologicas_ativas': {'DRIVER DA FERIDA EXPOSTA': 'Ativação de solução'}
        }

    def generate_drivers_system(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Gera sistema completo de drivers mentais personalizados"""
        try:
            segmento = data.get('segmento', '')
            produto = data.get('produto', '')
            avatar_data = data.get('avatar_detalhado', {})

            # Analisa avatar para identificar drivers mais efetivos
            dor_principal = avatar_data.get('dor_principal', 'Falta de resultados')
            desejo_oculto = avatar_data.get('desejo_oculto', 'Sucesso e reconhecimento')
            medo_secreto = avatar_data.get('medo_secreto', 'Fracasso')

            drivers_selecionados = self._selecionar_drivers_personalizados(
                dor_principal, desejo_oculto, medo_secreto, segmento
            )

            sistema_drivers = {
                'drivers_principais': drivers_selecionados,
                'sequencia_instalacao': self._criar_sequencia_instalacao(drivers_selecionados),
                'frases_ancoragem': self._gerar_frases_ancoragem(drivers_selecionados, segmento),
                'gatilhos_emocionais': self._mapear_gatilhos_emocionais(drivers_selecionados),
                'mecanicas_psicologicas': self._definir_mecanicas_psicologicas(drivers_selecionados)
            }

            return sistema_drivers

        except Exception as e:
            logger.error(f"Erro ao gerar sistema de drivers: {e}")
            return self._generate_emergency_drivers_system(data)

    def _selecionar_drivers_personalizados(self, dor_principal: str, desejo_oculto: str, 
                                         medo_secreto: str, segmento: str) -> List[Dict[str, Any]]:
        """Seleciona drivers mais efetivos para o avatar específico"""

        drivers_selecionados = []

        # Driver 1: Diagnóstico Brutal (sempre inclui)
        drivers_selecionados.append({
            'nome': 'Diagnóstico Brutal',
            'gatilho_central': 'Confronto com realidade atual',
            'definicao_visceral': f'Você está aceitando {dor_principal.lower()} quando deveria estar alcançando {desejo_oculto.lower()}',
            'mecanica_psicologica': 'Cria indignação produtiva com status quo',
            'momento_instalacao': 'Abertura da apresentação - primeiros 5 minutos',
            'pergunta_abertura': f'Por quanto tempo você ainda vai aceitar {dor_principal.lower()}?'
        })

        # Driver 2: Ambição Expandida
        drivers_selecionados.append({
            'nome': 'Ambição Expandida',
            'gatilho_central': 'Sonhos pequenos demais',
            'definicao_visceral': f'Se o esforço é o mesmo, por que você está pedindo tão pouco de {segmento.lower()}?',
            'mecanica_psicologica': 'Eleva o teto mental de possibilidades',
            'momento_instalacao': 'Após demonstrar casos de sucesso',
            'pergunta_abertura': f'O que seria possível se você não limitasse suas expectativas em {segmento.lower()}?'
        })

        # Driver 3: Relógio Psicológico
        drivers_selecionados.append({
            'nome': 'Relógio Psicológico',
            'gatilho_central': 'Urgência existencial',
            'definicao_visceral': f'Cada dia sem resolver {dor_principal.lower()} é um dia perdido para sempre',
            'mecanica_psicologica': 'Tempo como recurso finito e precioso',
            'momento_instalacao': 'Antes da apresentação da oferta',
            'pergunta_abertura': f'Quantos anos você ainda vai conviver com {dor_principal.lower()}?'
        })

        return drivers_selecionados

    def _criar_sequencia_instalacao(self, drivers: List[Dict[str, Any]]) -> List[Dict[str, str]]:
        """Cria sequência estratégica de instalação dos drivers"""

        return [
            {
                'fase': 'Despertar',
                'momento': 'Primeiros 10 minutos',
                'driver': 'Diagnóstico Brutal',
                'objetivo': 'Criar tensão inicial e despertar consciência'
            },
            {
                'fase': 'Amplificação',
                'momento': 'Após demonstração',
                'driver': 'Ambição Expandida',
                'objetivo': 'Mostrar o que é verdadeiramente possível'
            },
            {
                'fase': 'Pressão',
                'momento': 'Antes da oferta',
                'driver': 'Relógio Psicológico',
                'objetivo': 'Instalar urgência de ação'
            }
        ]

    def _gerar_frases_ancoragem(self, drivers: List[Dict[str, Any]], segmento: str) -> Dict[str, List[str]]:
        """Gera frases de ancoragem personalizadas"""

        frases = {}
        for driver in drivers:
            nome = driver['nome']
            if nome == 'Diagnóstico Brutal':
                frases[nome] = [
                    f"Sua situação atual em {segmento} não é coincidência, é consequência",
                    f"Os resultados que você tem são exatamente os que você programou para ter",
                    f"Não é sobre capacidade, é sobre metodologia"
                ]
            elif nome == 'Ambição Expandida':
                frases[nome] = [
                    f"Se você vai trabalhar, trabalhe por algo que valha a pena",
                    f"Pequenas metas geram pequenos resultados",
                    f"Sua ambição atual é insulto ao seu potencial"
                ]
            elif nome == 'Relógio Psicológico':
                frases[nome] = [
                    f"Tempo perdido em {segmento} não volta",
                    f"Procrastinar é roubar do seu futuro eu",
                    f"A vida não espera você estar pronto"
                ]

        return frases

    def _mapear_gatilhos_emocionais(self, drivers: List[Dict[str, Any]]) -> Dict[str, List[str]]:
        """Mapeia gatilhos emocionais específicos para cada driver"""

        gatilhos = {}
        for driver in drivers:
            nome = driver['nome']
            gatilhos[nome] = self.triggers_emocionais.get('frustração', [])

        return gatilhos

    def _definir_mecanicas_psicologicas(self, drivers: List[Dict[str, Any]]) -> Dict[str, str]:
        """Define como cada driver funciona no cérebro"""

        mecanicas = {}
        for driver in drivers:
            nome = driver['nome']
            mecanicas[nome] = driver.get('mecanica_psicologica', 'Ativa sistema límbico')

        return mecanicas

    def _generate_emergency_drivers_system(self, data: Dict[str, Any] = None) -> Dict[str, Any]:
        """Gera sistema de emergência se algo falhar"""

        return {
            'drivers_principais': [
                {
                    'nome': 'Driver Universal',
                    'gatilho_central': 'Mudança necessária',
                    'definicao_visceral': 'Sua situação atual não é permanente, é escolha',
                    'mecanica_psicologica': 'Ativa centro de decisão cerebral',
                    'momento_instalacao': 'Qualquer momento da apresentação'
                }
            ],
            'sequencia_instalacao': [
                {
                    'fase': 'Ativação',
                    'momento': 'Imediato',
                    'driver': 'Driver Universal',
                    'objetivo': 'Motivar ação'
                }
            ],
            'frases_ancoragem': {
                'Driver Universal': ['Mudança começa com decisão', 'Ação vence intenção']
            },
            'gatilhos_emocionais': {
                'Driver Universal': ['Frustração com status quo']
            },
            'mecanicas_psicologicas': {
                'Driver Universal': 'Ativa sistema de recompensa cerebral'
            }
        }

    # Métodos de fallback para garantir funcionamento mesmo com falhas da IA

    def _analise_psicografica_fallback(self, avatar_data: Dict) -> Dict[str, Any]:
        """Fallback para análise psicográfica"""
        return {
            'perfil_dominante': 'Necessita análise mais profunda',
            'gatilhos_principais': ['Urgência', 'Prova social', 'Autoridade'],
            'crenças_limitantes': ['Insegurança sobre capacidade', 'Medo do fracasso'],
            'valores_principais': ['Segurança', 'Reconhecimento', 'Liberdade'],
            'padroes_comportamentais': 'Procrastinação sob incerteza'
        }

    def _dores_viscerais_fallback(self, avatar_data: Dict) -> Dict[str, Any]:
        """Fallback para dores viscerais"""
        return {
            'dor_principal': 'Sensação de estar ficando para trás',
            'intensidade_emocional': 7,
            'gatilhos_ativacao': ['Comparação social', 'Passagem do tempo'],
            'linguagem_ressonante': 'Enquanto outros avançam, você continua no mesmo lugar'
        }

    def _desejos_ocultos_fallback(self, avatar_data: Dict) -> Dict[str, Any]:
        """Fallback para desejos ocultos"""
        return {
            'desejo_principal': 'Ser reconhecido como expert em sua área',
            'intensidade': 8,
            'manifestacoes': ['Busca por validação', 'Compartilhamento de conquistas'],
            'estrategia_ativacao': 'Mostrar caminho para autoridade reconhecida'
        }

    def _drivers_personalizados_fallback(self) -> List[Dict[str, Any]]:
        """Fallback para drivers personalizados"""
        return self.drivers_universais[:5]  # Retorna 5 drivers universais

    def _gerar_variacoes_script(self, driver: Dict) -> List[str]:
        """Gera variações do script principal"""
        base_script = driver.get('script_ativacao', '')
        return [
            base_script,
            base_script,  # Duplicado para exemplo, idealmente variações reais
            f"Talvez você já tenha percebido: {base_script.lower()}"  # Versão soft
        ]

    def _sugerir_elementos_visuais(self, driver: Dict) -> List[str]:
        """Sugere elementos visuais para apoiar o driver"""
        return [
            'Gráfico de oportunidade vs tempo',
            'Timeline de resultados',
            'Comparação antes/depois',
            'Depoimentos em vídeo'
        ]

    def _definir_tom_ideal(self, driver: Dict) -> str:
        """Define tom ideal para o driver"""
        if driver.get('intensidade', 5) >= 8:
            return 'Urgente mas empático'
        elif driver.get('intensidade', 5) >= 6:
            return 'Confiante e encorajador'
        else:
            return 'Consultivo e educativo'

    def _mapear_contextos_uso(self, driver: Dict) -> List[str]:
        """Mapeia contextos ideais de uso"""
        return [
            'Email de sequência',
            'Página de vendas',
            'Webinar ao vivo',
            'Consultoria individual'
        ]

    def _identificar_combinacoes_drivers(self, drivers: List[Dict]) -> List[Dict]:
        """Identifica combinações poderosas de drivers"""
        return [
            {
                'drivers': ['Dor da Perda', 'Prova Social'],
                'efeito': 'Amplificação mútua',
                'intensidade_combinada': 9.5
            }
        ]

    def _calcular_timing_otimizado(self, drivers: List[Dict], funil_data: Dict) -> Dict:
        """Calcula timing otimizado baseado no funil"""
        return {
            'intervalo_minimo': '24 horas',
            'intervalo_maximo': '7 dias',
            'sequencia_recomendada': 'Crescente em intensidade'
        }

# Instância global
mental_drivers_architect = MentalDriversArchitect()