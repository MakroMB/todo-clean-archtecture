"""Excecoes da camada de aplicacao.

Sao independentes de HTTP. A camada de interface (rotas Flask) e que
traduz estas excecoes em codigos de status apropriados, mantendo os
use cases livres de detalhes de framework.
"""


class EntityNotFoundError(Exception):
    """Levantada quando uma entidade referenciada nao existe."""
